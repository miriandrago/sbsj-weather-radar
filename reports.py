"""Download airport observations locally. Do not save raw reports in the repository."""
from pathlib import Path
from http.client import IncompleteRead
from urllib.error import HTTPError, URLError
from time import sleep
from urllib.parse import urlencode
from urllib.request import urlopen
from datetime import datetime, timezone, timedelta
import csv
import io
import re

CACHE = Path(__file__).resolve().parent / ".cache"
ENDPOINT = "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
PERIODS = {"jan01-15": ((2020, 1, 1), (2020, 1, 16)),
           "jan16-31": ((2020, 1, 16), (2020, 2, 1)),
           "march": ((2020, 3, 17), (2020, 3, 18))}
TS = re.compile(r"[+-]?TS(?:(?:RA|DZ|SN|SG|PL|GR|GS|UP))*")


def query(period):
    start, end = PERIODS[period]
    params = dict(station="SBSJ", data="metar", year1=start[0], month1=start[1],
                  day1=start[2], year2=end[0], month2=end[1], day2=end[2],
                  tz="Etc/UTC", format="onlycomma", latlon="no", elev="no",
                  missing="M", trace="T", direct="no", report_type=[3, 4])
    return ENDPOINT + "?" + urlencode(params, doseq=True)


def current_ts(message):
    """A TS group in present weather. Ignore VCTS, RETS, remarks and forecasts."""
    present = re.split(r"\s(?:RMK|TEMPO|BECMG|NOSIG)\b", message)[0]
    return any(TS.fullmatch(token) for token in present.rstrip("=").split())


def _download(period):
    """Retry temporary server errors without caching partial downloads."""
    for attempt in range(4):
        try:
            with urlopen(query(period), timeout=60) as response:
                return response.read().decode("utf-8-sig")
        except (TimeoutError, URLError, IncompleteRead) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 3:
                raise RuntimeError(f"IEM request failed. Retry later or save {query(period)} "
                                   f"as {CACHE / ('sbsj-' + period + '.csv')}") from exc
            sleep(3 * 2**attempt)


def hourly(period):
    """Return UTC observation times mapped to current TS flags. Missing stays missing."""
    if period == "january":
        return hourly("jan01-15") | hourly("jan16-31")
    path = CACHE / f"sbsj-{period}.csv"
    if path.exists():
        data = path.read_text(encoding="utf-8")
    else:
        data = _download(period)
    records = {}
    for item in csv.DictReader(io.StringIO(data)):
        when = datetime.fromisoformat(item["valid"]).replace(tzinfo=timezone.utc)
        message = item["metar"].strip()
        if item["station"] != "SBSJ" or when.minute or when.second:
            continue
        if when.strftime("%d%H%MZ") not in message.split() or "NIL" in message.split():
            continue
        if when in records and records[when] != message:
            raise ValueError(f"Conflicting reports for {when}")
        records[when] = message
    start, end = (datetime(*date, tzinfo=timezone.utc) for date in PERIODS[period])
    expected = {start + timedelta(hours=i) for i in range(24 * (end - start).days)}
    if records.keys() != expected:
        raise ValueError(f"IEM coverage changed for {period}. Check missing or extra hours.")
    CACHE.mkdir(exist_ok=True)
    if not path.exists():
        path.write_text(data, encoding="utf-8")
    return {when: current_ts(message) for when, message in records.items()}
