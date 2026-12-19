"""SBSJ proximity and motion rules for the 3 km São Roque CAPPI product."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import ndimage
from scipy.spatial.distance import cdist

DATA = Path(__file__).resolve().parent / "data"
LAT = -(23 + 13/60 + 44/3600)
LON = -(45 + 52/60 + 16/3600)
RADIUS = 20.0
DBZ = 40
MIN_SIZE = 4
LINK = 15.0
INWARD = 1.0
SIGNAL, NO_SIGNAL, UNKNOWN = "Signal", "No signal", "Indeterminate"


def grid(lat, lon):
    """Spherical azimuthal equidistant projection in km, centred on the airport."""
    p0, l0 = np.deg2rad([LAT, LON])
    p, l = np.meshgrid(np.deg2rad(lat), np.deg2rad(lon), indexing="ij")
    a = np.sin((p-p0)/2)**2 + np.cos(p)*np.cos(p0)*np.sin((l-l0)/2)**2
    distance = 2 * 6371.0088 * np.arcsin(np.sqrt(a))
    azimuth = np.arctan2(np.sin(l-l0)*np.cos(p),
                         np.cos(p0)*np.sin(p) - np.sin(p0)*np.cos(p)*np.cos(l-l0))
    return distance*np.sin(azimuth), distance*np.cos(azimuth), distance


@dataclass
class Scan:
    available: int
    centres: np.ndarray
    touches: np.ndarray
    truncated: np.ndarray
    labels: np.ndarray
    ids: np.ndarray


def identify(valid, strong, geometry):
    """Label before applying the radius so cores crossing the circle stay intact."""
    x, y, distance = geometry
    inside = distance <= RADIUS
    labels, count = ndimage.label(valid & strong, structure=np.ones((3, 3), int))
    sizes = np.bincount(labels.ravel(), minlength=count+1)
    ids = np.flatnonzero(sizes >= MIN_SIZE)
    ids = ids[ids != 0]  # background
    centres = np.column_stack([
        np.bincount(labels.ravel(), weights=coord.ravel())[ids] / sizes[ids]
        for coord in (x, y)
    ])
    edge = np.r_[labels[0], labels[-1], labels[:, 0], labels[:, -1]]
    return Scan(int(valid[inside].sum()), centres, np.isin(ids, labels[inside]),
                np.isin(ids, edge), labels, ids)


def decide(previous, current):
    """Return proximity, filtered decision, and explanation. No look-ahead."""
    if current is None:
        return UNKNOWN, UNKNOWN, "Missing current scan"
    if not current.available:
        return UNKNOWN, UNKNOWN, "No usable pixels in radius"
    if not current.touches.any():
        return NO_SIGNAL, NO_SIGNAL, "No qualifying core in usable pixels"
    if previous is None:
        return SIGNAL, SIGNAL, "Keep proximity (missing earlier scan)"
    pairs = cdist(current.centres, previous.centres) <= LINK
    change = []
    for i in np.flatnonzero(current.touches):
        matches = np.flatnonzero(pairs[i])
        if len(matches) != 1:
            return SIGNAL, SIGNAL, "Keep proximity (unresolved track)"
        j = matches[0]
        if pairs[:, j].sum() != 1 or current.truncated[i] or previous.truncated[j]:
            return SIGNAL, SIGNAL, "Keep proximity (unresolved track)"
        change.append(np.linalg.norm(previous.centres[j]) - np.linalg.norm(current.centres[i]))
    if max(change) >= INWARD:
        return SIGNAL, SIGNAL, "At least one core approached"
    return SIGNAL, NO_SIGNAL, "No core approached by 1 km"


def march():
    with np.load(DATA / "march.npz", allow_pickle=False) as data:
        geometry = grid(data["lat"], data["lon"])
        dbz = data["dbz"]
        assert list(data["scan"]) == [202003172020, 202003172030]
    return geometry, dbz, [identify(np.isfinite(z), z >= DBZ, geometry) for z in dbz]


def core_metrics(scan, geometry):
    """Measure the only core intersecting the circle in each March image."""
    x, y, d = geometry
    index, = np.flatnonzero(scan.touches)
    mask = (scan.labels == scan.ids[index])
    closest = np.unravel_index(np.where(mask, d, np.inf).argmin(), mask.shape)
    return dict(centroid_km=np.linalg.norm(scan.centres[index]),
                nearest_km=d[closest], pixels_inside=int((mask & (d <= RADIUS)).sum()),
                pixels_total=int(mask.sum()), x=x[closest], y=y[closest])


def january():
    """Apply the two rules on a fixed hourly grid, without using any METAR."""
    if DBZ != 40 or RADIUS != 20 or MIN_SIZE != 4:
        raise ValueError("The January cache is specific to the documented proximity rule.")
    geometry, _, _ = march()
    with np.load(DATA / "january.npz", allow_pickle=False) as data:
        indices = {int(stamp): i for i, stamp in enumerate(data["scan"])}
        masks = data["masks"]

    def read(when):
        index = indices.get(int(when.strftime("%Y%m%d%H%M")))
        if index is None:
            return None
        valid, strong = np.unpackbits(masks[index], axis=-1, count=geometry[0].shape[1])
        return identify(valid.astype(bool), strong.astype(bool), geometry)

    rows = []
    for hour in range(31 * 24):
        t = datetime(2020, 1, 1, tzinfo=timezone.utc) + timedelta(hours=hour)
        current = read(t - timedelta(minutes=30))
        # Motion can only remove an existing proximity signal.
        previous = None
        if current is not None and current.touches.any():
            previous = read(t - timedelta(minutes=40))
            if previous is None:
                raise ValueError(f"Expected earlier input missing for {t}")
        a, b, reason = decide(previous, current)
        rows.append(dict(utc=t, proximity=a, motion=b, reason=reason,
                         usable_pixels=None if current is None else current.available))
    return pd.DataFrame(rows).set_index("utc")
