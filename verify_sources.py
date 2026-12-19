"""Optional check against the original public INPE NetCDF files."""
import argparse
import csv
from datetime import datetime
from hashlib import sha256
import re
from urllib.request import urlopen

import netCDF4
import numpy as np

from radar import DATA, LAT, LON

BASE = ("https://data.inpe.br/bdc/data/br-weather-radar-cappi/decea/"
        "saoroque/cappi/cappi15l/")


def extract(timestamp, checksum):
    url = BASE + timestamp.strftime("%Y/%m/R13537460_%Y%m%d%H%M.nc")
    with urlopen(url, timeout=120) as src:
        raw = src.read()
    if sha256(raw).hexdigest() != checksum:
        raise ValueError(f"Unexpected source hash at {url}")
    with netCDF4.Dataset("scan.nc", memory=raw) as ds:
        time = ds["time"]
        observed = netCDF4.num2date(time[0], time.units)
        assert observed.strftime("%Y%m%d%H%M") == timestamp.strftime("%Y%m%d%H%M")
        levels = np.asarray(ds["sfc"][:])
        if not levels.any():
            line = next(s for s in ds.history.splitlines() if "cdo -O merge" in s)
            levels = np.array([int(v) for v in re.findall(r"cappi_CZ_(\d{5})_", line)])
        np.testing.assert_array_equal(levels, np.arange(2000, 16001, 1000))
        lat, lon = np.array(ds["lat"][:]), np.array(ds["lon"][:])
        y = np.flatnonzero(np.abs(lat - LAT) < .65)
        x = np.flatnonzero(np.abs(lon - LON) < .72)
        z = ds["dbz"][0, levels.tolist().index(3000), y[0]:y[-1]+1, x[0]:x[-1]+1]
        z = np.ma.filled(z, np.nan)
        return lat[y], lon[x], np.where(z == -99, np.nan, z)


def verify(all_scans=False):
    with (DATA / "sources.csv").open() as file:
        rows = list(csv.DictReader(file))
    with np.load(DATA / "march.npz") as case, np.load(DATA / "january.npz") as month:
        masks = month["masks"]
        indices = {int(stamp): i for i, stamp in enumerate(month["scan"])}
        verified = 0
        for row in rows:
            time = datetime.fromisoformat(row["scan_utc"])
            if not row["source_sha256"] or (time.month == 1 and not all_scans):
                continue
            lat, lon, z = extract(time, row["source_sha256"])
            np.testing.assert_array_equal(lat, case["lat"])
            np.testing.assert_array_equal(lon, case["lon"])
            key = int(time.strftime("%Y%m%d%H%M"))
            if time.month == 3:
                np.testing.assert_array_equal(z, case["dbz"][case["scan"].tolist().index(key)])
            else:
                bits = np.packbits(np.stack([np.isfinite(z), z >= 40]), axis=-1)
                np.testing.assert_array_equal(bits, masks[indices[key]])
            verified += 1
    assert verified == (851 if all_scans else 2)
    print(f"Verified {verified} original files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="Also verify the entire January subset")
    verify(parser.parse_args().all)
