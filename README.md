# When a radar echo moves away from SBSJ

On 17 March 2020, a radar echo’s centroid moved from **18.9 to 23.4 km** away from São José dos Campos Airport, Brazil. Two pixels of the ≥40 dBZ core stayed inside the 20 km circle. The nearest was **19.3 km** away. The proximity rule kept the signal. The motion filter dropped it. The 21:00 UTC airport report recorded a thunderstorm.

![São Roque radar at 20:20 and 20:30 UTC. The centroid crosses the dashed 20 km boundary while the nearest core pixel remains inside.](figures/sbsj-echo.png)

Across January 2020, the filter reduced signals without a matching thunderstorm report from **84 to 72**. It also removed one of 23 signals with a matching report. Of 744 hours, 297 were indeterminate. These hourly comparisons cannot establish false alarm rates or warning lead times.

[Explore the Python notebook](SBSJ_radar.ipynb) · [Data sources and processing](data/README.md)

From this folder with Python 3.12, run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab SBSJ_radar.ipynb
```

The first run downloads [SBSJ reports from Iowa State University](https://mesonet.agron.iastate.edu/request/download.phtml). Radar data and figure adapted from DECEA / [INPE CAPPI](https://data.inpe.br/dados/radares-meteorologicos/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
