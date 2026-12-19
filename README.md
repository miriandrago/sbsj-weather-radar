# Does a motion filter improve radar thunderstorm signals at SBSJ?

In January 2020, the filter modestly reduced signals without a thunderstorm report at the cost of one confirmed signal; with 23 confirmed cases, the result is inconclusive.

## Terms

- **Signal (proximity rule):** an hour in which a connected core of at least 4 pixels with reflectivity ≥40 dBZ (8-connectivity, labelled on the full crop before intersecting with the circle) has at least one pixel within 20 km of the airport. The minimum applies to the whole core, not only the part inside the circle — that is why the March case, with two pixels inside, is coherent.
- **Candidate core:** a ≥40 dBZ core with at least one pixel within 20 km in the later scan.
- **Motion filter:** the filter drops a signal only when every candidate core has a unique match in the previous scan and no matched centroid approached the airport by at least 1 km. If matching is absent or ambiguous, the proximity signal is kept.
- **Matching report:** a thunderstorm recorded in the airport METAR/SPECI report at hour T.
- **Temporal alignment:** for a surface report at hour T (METAR/SPECI on the full hour), the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes; a matching report is a thunderstorm recorded in the report at hour T.
- **Indeterminate:** an hour that could not be classified because the radar file was missing or had no interpretable pixel values within the 20 km circle — not an hour without echo.

## When a radar echo moves away from SBSJ

On 17 March 2020, a radar echo’s centroid moved from **18.9 to 23.4 km** away from São José dos Campos Airport, Brazil. Two pixels of the ≥40 dBZ core stayed inside the 20 km circle. The nearest was **19.3 km** away. The proximity rule kept the signal. The motion filter dropped it. The 21:00 UTC airport report recorded a thunderstorm. In this case, the scans at 20:20 and 20:30 UTC are evaluated against the 21:00 UTC report.

![São Roque radar at 20:20 and 20:30 UTC on 17 March 2020. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.](figures/sbsj-echo.png)

*Figure: São Roque radar at 20:20 and 20:30 UTC on 17 March 2020. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.*

The March case illustrates the failure mode in the January numbers — the filter drops a signal in an hour with a thunderstorm report.

## January 2020

In January 2020 there were 27 hours with a thunderstorm report; 23 had a proximity signal and 4 had none. Those 4 hours had no proximity signal at all, independently of the motion filter — the filter can only remove signals, so it can only worsen that count — and they were not investigated case by case in this study. Across January 2020, the filter reduced signals without a matching thunderstorm report from **84 to 72**: it removed 12 of 84 such signals (about 14%). It also removed 1 of 23 signals with a matching report (about 4%). With only 23 confirmed signals in a single month, losing one does not support a rate claim. The 107 signals (84 + 23) come from the 447 classifiable hours (744 − 297); of 744 hours in January 2020, 297 were indeterminate, about 40% of the month: those hours could not be classified because the radar file was missing or had no interpretable pixel values within the 20 km circle, not because there was no echo. These hourly comparisons cannot establish false alarm rates or warning lead times.

## Method

- Radar: São Roque radar (DECEA)
- Product: CAPPI reflectivity at the 3 km level
- Grid: native 1 km grid
- Threshold: 40 dBZ
- Minimum core: connected core of at least 4 pixels (8-connectivity, labelled on the full crop before intersecting with the circle)
- Radius: 20 km around the SBSJ reference point
- Timing: for a surface report at hour T, the proximity rule uses the nominal radar scan at T−30 minutes and the motion test also uses T−40 minutes
- Motion: measured between two consecutive scans 10 minutes apart
- Minimum approach: 1 km (the centroid is computed from pixel positions, so this criterion is not limited to whole-pixel steps)

These thresholds, including the 1 km minimum approach, are exploratory choices.

[Explore the Python notebook](SBSJ_radar.ipynb) · [Data sources and processing](data/README.md)

## Quick start

With Python 3.12, run

```bash
git clone https://github.com/miriandrago/sbsj-weather-radar.git
cd sbsj-weather-radar
python -m pip install -r requirements.txt
python -m jupyterlab SBSJ_radar.ipynb
```

The first run downloads [SBSJ reports from Iowa State University](https://mesonet.agron.iastate.edu/request/download.phtml). Radar data and figure adapted from DECEA / [INPE CAPPI](https://data.inpe.br/dados/radares-meteorologicos/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## License

The code is MIT-licensed; see [LICENSE](LICENSE). This is separate from the CC BY 4.0 data attribution above.
