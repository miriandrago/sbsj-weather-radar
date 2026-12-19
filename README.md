# Does a motion filter improve radar thunderstorm signals at SBSJ?

In January 2020, the filter modestly reduced signals without a thunderstorm report at the cost of one confirmed signal; with 23 confirmed cases, the result is inconclusive.

## Terms

- **Signal (proximity rule):** an hour in which a connected core of at least 4 pixels with reflectivity ≥40 dBZ (8-connectivity, labelled on the full crop before intersecting with the circle) has at least one pixel within 20 km of the airport. The minimum applies to the whole core, not only the part inside the circle — that is why the March case, with two pixels inside, is coherent.
- **Candidate core:** a ≥40 dBZ core with at least one pixel within 20 km in the later scan.
- **Motion filter:** the filter drops a signal only when every candidate core has a unique match in the previous scan and no matched centroid approached the airport by at least 1 km. If matching is absent or ambiguous, the proximity signal is kept.
- **Matching report (temporal alignment):** for a surface report at hour T, the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes; a matching report is a current thunderstorm in the present weather of the hourly airport report at T (TS, TSRA and similar present-weather codes). Recent thunderstorm (RETS) and vicinity thunderstorm (VCTS) do not count as a matching report, and only the report on the full hour is used — intermediate SPECI reports between full hours are not part of the hourly reference.
- **Indeterminate:** an hour is indeterminate when the T−30 scan needed for the proximity rule is missing or uninterpretable within the 20 km circle — not an hour without echo. A missing T−40 scan does not make the hour indeterminate; it only prevents the motion test, so the proximity signal is kept.

## When a radar echo moves away from SBSJ

On 17 March 2020, a radar echo’s centroid moved from **18.9 to 23.4 km** away from São José dos Campos Airport, Brazil. Two pixels of the ≥40 dBZ core stayed inside the 20 km circle. The nearest was **19.3 km** away. The proximity rule kept the signal. The motion filter dropped it. The 21:00 UTC airport report recorded a thunderstorm. In this case, the scans at 20:20 and 20:30 UTC are evaluated against the 21:00 UTC report.

![Radar panels for 20:20 and 20:30 UTC on 17 March 2020 showing a ≥40 dBZ echo near SBSJ, its centroid moving outside the dashed 20 km circle while part of the core remains inside the circle.](figures/sbsj-echo.png)

*Figure: São Roque radar at 20:20 and 20:30 UTC on 17 March 2020. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.*

The March case illustrates the failure mode in the January numbers — the filter drops a signal in an hour with a thunderstorm report.

## January 2020

In January 2020 there were 27 hours with a thunderstorm report; 23 had a proximity signal and 4 had none. All 27 January thunderstorm hours were classifiable (they are within the 447 classifiable hours), so the 4 without a signal are genuine misses of the proximity rule, not missing radar files. The filter cannot recover those 4 hours; it can only reduce the 23 confirmed signals. They were not investigated case by case in this study. Across January 2020, the filter reduced signals without a matching thunderstorm report from **84 to 72**: it removed 12 of 84 such signals (about 14%). It also removed 1 of 23 signals with a matching report (about 4%). With only 23 confirmed signals in a single month, losing one does not support a rate claim. The 107 signals (84 + 23) come from the 447 classifiable hours (744 − 297); of 744 hours in January 2020, 297 were indeterminate, about 40% of the month: those hours could not be classified because the radar file was missing or had no interpretable pixel values within the 20 km circle, not because there was no echo. A signal without a matching report is not necessarily a false alarm: the station reports weather at the airport and its immediate vicinity, while the 20 km circle covers a much larger area, so a thunderstorm 15 km away may not appear in the METAR. These hourly comparisons cannot establish false alarm rates or warning lead times.

## Method

- Radar: São Roque radar (DECEA)
- Product: CAPPI reflectivity at the 3 km level
- Grid: native 1 km grid
- Threshold: 40 dBZ
- Minimum core: connected core of at least 4 pixels (8-connectivity, labelled on the full crop before intersecting with the circle)
- Radius: 20 km around the SBSJ reference point
- Timing: for a surface report at hour T, the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes
- Motion: measured between two consecutive scans 10 minutes apart
- Matching: a candidate core in the later scan is matched to a core in the previous scan by unique centroid association within 15 km; if there is no unique match, the signal is kept. See [radar.py](radar.py) for the implementation.
- Minimum approach: 1 km (the centroid is computed from pixel positions, so this criterion is not limited to whole-pixel steps)

These thresholds, including the 1 km minimum approach, are exploratory choices. The São Roque radar is over 100 km from SBSJ, where the beam is wide, so the effective resolution is coarser than the 1 km grid and the 1 km minimum-approach criterion sits at the limit of what the data resolves — another reason the thresholds are exploratory.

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

The radar data extracts are already in `data/`. The first run downloads [SBSJ reports from Iowa State University](https://mesonet.agron.iastate.edu/request/download.phtml). The notebook executes in about 15 seconds (measured) once dependencies are installed. Radar data and figure adapted from DECEA / [INPE CAPPI](https://data.inpe.br/dados/radares-meteorologicos/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Next steps

- Test nearest-pixel distance instead of centroid motion, as the March case suggests.
- Extend the comparison to more months before any conclusion about rates.

## License

The code is MIT-licensed; see [LICENSE](LICENSE). This is separate from the CC BY 4.0 data attribution above.
