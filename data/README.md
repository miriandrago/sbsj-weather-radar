# Reproducing the inputs

## Radar

São Roque radar, DECEA. Instituto Nacional de Pesquisas Espaciais (INPE), Programa Nowcasting and Programa BIG, [Rede Brasileira de Radares Meteorológicos – CAPPI](https://data.inpe.br/dados/radares-meteorologicos/), Cachoeira Paulista, SP. Accessed 18–19 December 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The radar extracts and figure are adaptations under the same licence. The original provider does not endorse this analysis.

The [STAC collection](https://data.inpe.br/bdc/stac/v1/collections/br-weather-radar-cappi-1) supplies the `cappi15l` files. [sources.csv](sources.csv) lists UTC scan times and SHA-256 digests for the original NetCDF files. Two blank digests mark scans missing from the archived query. Data and methods here reproduce that snapshot. The catalogue can change.

- [March scan at 20:20 UTC](https://data.inpe.br/bdc/data/br-weather-radar-cappi/decea/saoroque/cappi/cappi15l/2020/03/R13537460_202003172020.nc) and [20:30 UTC](https://data.inpe.br/bdc/data/br-weather-radar-cappi/decea/saoroque/cappi/cappi15l/2020/03/R13537460_202003172030.nc). The two cropped reflectivity fields in `march.npz` are stored in dBZ with the native latitude and longitude axes.
- `january.npz` holds 849 cropped scans on the same grid. Two bit masks encode usable values and reflectivity ≥40 dBZ. The first mask excludes the declared fill value and the ambiguous −99 code. A masked cell may have no detectable return or no observation. No inference of clear weather is made. The binary masks support this threshold only.
- The radar for hour T is sampled at T−30 minutes. The earlier scan at T−40 is needed only for the 107 proximity signals in January. All 742 available T−30 images and all 107 required T−40 images are included as masks. Two missing T−30 images and 295 without usable pixels inside the circle remain indeterminate.
- The grid is cropped before segmentation with a margin of more than 60 km on every side of SBSJ. Each scan uses its native grid orientation. Because the vertical coordinate in these 2020 files contains zeros, the extraction checks the complete level order in the recorded CDO merge command. Only the nominal 3 km layer is used.

To check against the public NetCDF files, run `python verify_sources.py` from the project folder. This downloads the two March files and verifies the hashes, coordinates and reflectivity. Add `--all` to compare all 851 source files, including the January masks. This optional check transfers over 1 GB. Routine notebook use needs no NetCDF downloads.

## Airport observations

[DECEA AISWEB](https://aisweb.decea.mil.br/index.cfm?codigo=SBSJ&i=aerodromos) gives the airport reference point at 23°13′44″ S, 45°52′16″ W. Pixel distances use the spherical great-circle formula with Earth radius 6,371.0088 km. East and north coordinates use the corresponding azimuthal equidistant projection.

[The Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/request/download.phtml) provides the SBSJ observations. [Usage information](https://mesonet.agron.iastate.edu/disclaimer.php). Only the download code and derived comparisons are shared here. The notebook retrieves the reports into a local ignored cache. To refresh, remove that cache locally. The exact URLs are available from `reports.query`. January is fetched in two parts to keep requests small.

We use on-the-hour reports in UTC. A current thunderstorm group such as TS or TSRA counts as positive. VCTS indicates vicinity and RETS indicates recent weather. Forecasts and remarks are excluded. See [DECEA ICA 105-15/2021](https://portalac.decea.mil.br/doc/legislacao/1629813017-ica-105-15.pdf), Annex A. Missing hours or conflicting messages stop the comparison instead of counting as negative.

The two rules use radar only. Reports are joined afterwards for a retrospective comparison. The observation time, the first thunder and the availability of each radar file can differ. Adjacent positive hours can describe a single storm.
