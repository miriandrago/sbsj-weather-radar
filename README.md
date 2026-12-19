# Does a motion filter improve radar thunderstorm signals at SBSJ?

## Terms

- **Signal:** an hour with ≥40 dBZ pixels within 20 km of the airport.
- **Proximity rule:** the rule that keeps a signal when ≥40 dBZ pixels are within 20 km of the airport, regardless of the echo’s motion.
- **Motion filter:** a filter that drops the signal when every candidate echo centroid is moving away from the airport / does not approach it.
- **Matching report:** an airport METAR/SPECI report recording a thunderstorm for that hour.
- **Indeterminate:** an hour that could not be classified because the radar file was missing or had no interpretable pixel values within the 20 km circle — not an hour without echo.

## When a radar echo moves away from SBSJ

On 17 March 2020, a radar echo’s centroid moved from **18.9 to 23.4 km** away from São José dos Campos Airport, Brazil. Two pixels of the ≥40 dBZ core stayed inside the 20 km circle. The nearest was **19.3 km** away. The proximity rule kept the signal. The motion filter dropped it. The 21:00 UTC airport report recorded a thunderstorm.

![São Roque radar at 20:20 and 20:30 UTC. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.](figures/sbsj-echo.png)

*Figure: São Roque radar at 20:20 and 20:30 UTC on 17 March 2020. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.*

The March case illustrates the failure mode behind the January numbers below, in which the motion filter drops a signal for an hour with a thunderstorm report.

## January 2020

Across January 2020, the filter reduced signals without a matching thunderstorm report from **84 to 72**: it removed 12 of 84 such signals (about 14%). It also removed 1 of 23 signals with a matching report (about 4%). With only 23 confirmed signals in a single month, losing one does not support a rate claim. Of 744 hours in January 2020, 297 were indeterminate: those hours could not be classified because the radar file was missing or had no interpretable pixel values within the 20 km circle, not because there was no echo. These hourly comparisons cannot establish false alarm rates or warning lead times.

## Method

- Radar: São Roque radar (DECEA)
- Product: CAPPI reflectivity at the 3 km level
- Grid: native 1 km grid
- Threshold: 40 dBZ
- Minimum core: 4-pixel core
- Radius: 20 km around the SBSJ reference point

These thresholds are exploratory choices.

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
