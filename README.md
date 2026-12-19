# Does a motion filter improve radar thunderstorm signals at SBSJ?

In January 2020, the filter modestly reduced signals without a thunderstorm report at the cost of one confirmed signal; with 23 confirmed cases, the result is inconclusive.

## When a radar echo moves away from SBSJ

On 17 March 2020, a radar echo’s centroid moved from **18.9 to 23.4 km** away from São José dos Campos Airport, Brazil. Two pixels of the ≥40 dBZ core stayed inside the 20 km circle. The nearest was **19.3 km** away. The proximity rule kept the signal. The motion filter dropped it. The 21:00 UTC airport report recorded a thunderstorm. In this case, the scans at 20:20 and 20:30 UTC are evaluated against the 21:00 UTC report.

![Radar panels for 20:20 and 20:30 UTC on 17 March 2020 showing a ≥40 dBZ echo near SBSJ, its centroid moving outside the dashed 20 km circle while part of the core remains inside the circle.](figures/sbsj-echo.png)

*Figure: São Roque radar at 20:20 and 20:30 UTC on 17 March 2020. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.*

The March case illustrates the failure mode in the January numbers — the filter drops a signal in an hour with a thunderstorm report.

## January 2020

In January 2020 there were 27 hours with a thunderstorm report; 23 had a proximity signal and 4 had none. All 27 January thunderstorm hours were classifiable, so the 4 without a signal are genuine misses of the proximity rule, not missing radar files. The filter cannot recover those 4 hours; it can only reduce the 23 confirmed signals. They were not investigated case by case in this study.

|  | Before filter | After filter |
|---|---|---|
| Signals with matching report (of 27 thunderstorm hours) | 23 | 22 |
| Signals without matching report | 84 | 72 |

The filter removed 12 of 84 signals without a matching thunderstorm report (about 14%) and 1 of 23 signals with a matching report (about 4%). With only 23 confirmed signals in a single month, losing one does not support a rate claim. The 107 signals (84 + 23) come from the 447 classifiable hours.

| January 2020 hours | Count |
|---|---:|
| Classifiable | 447 |
| No T−30 file | 2 |
| No usable pixels in circle (fill/-99, likely calm but ambiguous) | 295 |
| Total | 744 |

Truly missing data is 2 hours (about 0.3%). The 295 hours with no usable pixels inside the 20 km circle have fill/-99 values covering the whole circle, which can mean no detectable return or no observation; usable excludes the declared fill value and the ambiguous -99 code. The median number of usable pixels is 9 of the 1,235 pixels in the circle over all January hours with a T−30 file, and 69 over the 447 classifiable hours. Among classifiable hours, 211 have fewer than 50 usable pixels and 81 fewer than 10, so many classifiable hours have little room for a 4-pixel core; 101 have 500 or more. That 0 of the 27 thunderstorm hours fall in the no-usable-pixel group supports, but does not prove, the calm reading of those hours. The 447 classifiable hours are therefore a weather-selected subset, and rates computed on them must be read with that selection in mind.

A signal without a matching report is not necessarily a false alarm: the station reports weather at the airport and its immediate vicinity, while the 20 km circle covers a much larger area, so a thunderstorm 15 km away may not appear in the METAR. As limitations, VCTS/RETS hours stay in the no-matching-report group, so some of the 84 signals may coincide with vicinity or recent thunderstorm, and intermediate SPECI reports are ignored by the hourly reference. These hourly comparisons cannot establish false alarm rates or warning lead times.

## Terms

- **Signal (proximity rule):** an hour in which a connected core of at least 4 pixels with reflectivity ≥40 dBZ (8-connectivity, labelled on the full crop before intersecting with the circle) has at least one pixel within 20 km of the airport. The minimum applies to the whole core, not only the part inside the circle — that is why the March case, with two pixels inside, is coherent.
- **Candidate core:** a ≥40 dBZ core with at least one pixel within 20 km in the later scan.
- **Approach:** the reduction in centroid–airport distance between the two scans.
- **Motion filter:** the filter drops a signal only when every candidate core has a unique match in the previous scan (see Method) and no matched centroid approached the airport by at least 1 km. If matching is absent or ambiguous, the proximity signal is kept. The filter also drops stationary or slow-moving echoes (1 km in 10 min is 6 km/h) and cells already over the airport that start moving away; summer convective cells are often slow, so this may be part of the failure mode, and a variant could apply the filter only to cores farther than some distance.
- **Matching report:** a current thunderstorm in the present weather of the hourly airport report at hour T. Accepted codes are any present-weather group matching an optional `+`/`-` intensity, `TS`, followed by any combination of `RA`, `DZ`, `SN`, `SG`, `PL`, `GR`, `GS`, `UP` (for example `TS`, `TSRA`, `+TSRA`, `TSGR`, `TSSN`). Recent thunderstorm (`RETS`) and vicinity thunderstorm (`VCTS`) do not count.
- **Temporal alignment:** for a surface report at hour T, the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes. Only the report on the full hour is used — intermediate SPECI reports between full hours are not part of the hourly reference.
- **Indeterminate:** two cases: (a) missing file — the T−30 scan needed for the proximity rule is missing; (b) no usable pixels — the T−30 scan has no usable pixels inside the 20 km circle, where usable excludes the declared fill value and the ambiguous -99 code, which may mean no detectable return or no observation. A missing T−40 scan does not make the hour indeterminate; it only prevents the motion test, so the proximity signal is kept.

## Method

- Radar: São Roque radar (DECEA)
- Product: CAPPI reflectivity at the 3 km level
- Grid: native 1 km grid
- Crop: about 146 × 144 km centred near SBSJ (145×144 native grid points, roughly ±73 km east–west and ±72 km north–south); cores truncated at the crop edge keep the signal
- Threshold: 40 dBZ
- Minimum core: connected core of at least 4 pixels (8-connectivity, labelled on the full crop before intersecting with the circle)
- Radius: 20 km around the SBSJ reference point
- Timing: for a surface report at hour T, the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes. Sampling 30 minutes before the report gives an approaching echo time to reach the airport and mirrors a short-range nowcast setup; this is a pragmatic, exploratory choice and does not by itself establish warning lead time, because thunder onset and file availability are unknown.
- Motion: measured between two consecutive scans 10 minutes apart
- Linking distance: 15 km
- Matching: a candidate core in the later scan is matched to a core in the previous scan only when exactly one previous core centroid is within 15 km and that previous core matches only this current core (unique in both directions); if there is no unique match, the signal is kept, and cores truncated at the crop edge keep the signal. 15 km in 10 min allows fast-moving systems (90 km/h) to still link, at the cost of possible false links, which the uniqueness requirement guards against. See [radar.py](radar.py) for the implementation.
- Minimum approach: 1 km (the centroid is computed from pixel positions, so this criterion is not limited to whole-pixel steps)

These thresholds and choices, including the T−30 sampling, the 15 km linking distance and the 1 km minimum approach, are exploratory choices. The São Roque radar is about 130 km from SBSJ, where a 1-degree beam is roughly 2 km wide, so the effective resolution is coarser than the 1 km grid and the 1 km minimum-approach criterion sits at the limit of what the data resolves — another reason the thresholds are exploratory.

[Explore the Python notebook](SBSJ_radar.ipynb) · [Data sources and processing](data/README.md)

## Quick start

With Python 3.12, run

```bash
git clone https://github.com/miriandrago/sbsj-weather-radar.git
cd sbsj-weather-radar
python -m pip install -r requirements.txt
python -m pytest
python -m jupyterlab SBSJ_radar.ipynb
```

The radar data extracts are already in `data/`. The notebook executes in about 15 seconds once dependencies are installed and with the data already in `data/`; the first run downloads [SBSJ reports from Iowa State University](https://mesonet.agron.iastate.edu/request/download.phtml), and that METAR download adds network time. The exact METAR query parameters are in [reports.py](reports.py) (`reports.query`), and the radar sources with SHA-256 hashes are in [data/sources.csv](data/sources.csv). Radar data and figure adapted from DECEA / [INPE CAPPI](https://data.inpe.br/dados/radares-meteorologicos/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Next steps

- Test nearest-pixel distance instead of centroid motion, as the March case suggests.
- Extend the comparison to more months before any conclusion about rates.

## License

The code is MIT-licensed; see [LICENSE](LICENSE). This is separate from the CC BY 4.0 data attribution above.
