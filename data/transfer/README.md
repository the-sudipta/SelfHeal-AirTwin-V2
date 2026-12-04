# Transfer network: Las Vegas, Nevada, USA

`las_vegas_pm25_2018_2019.csv.gz` holds hourly PM2.5 (µg/m³) from the 7 US EPA monitors in Clark County, Nevada, that reported at least 85 % of all hours in 2018 and 2019. Columns: `timestamp` (UTC), `site` (EPA state-county-site code), `pm25` (empty when the monitor did not report).

The twin runs on it **unchanged**: every setting was chosen on Beijing year 2. 2018 trains the expected-value models, January 2019 is the baseline, and February 2019 on is scored with the same injected drifts as Beijing. It shows whether the method works in another country, climate and monitoring network without retuning.

## Source

US Environmental Protection Agency, Air Quality System, pre-generated hourly data files, parameter 88101 (PM2.5 FRM/FEM): `https://aqs.epa.gov/aqsweb/airdata/hourly_88101_2018.zip` and `hourly_88101_2019.zip`, downloaded on 2026-12-04. US federal data, public domain.

| File | SHA-256 on 2026-12-04 |
|---|---|
| `hourly_88101_2018.zip` | `cc8186bd6ccea2869f4411588e95fdf4ad955ac19a4f80c6514c35d6b8ac5cdb` |
| `hourly_88101_2019.zip` | `1c2d306270f64d1ce1eec3e3b527f94f4ece4db3c6f765292aa28ff690377e6e` |

The EPA rebuilds these files from time to time, so their checksums change. That is why the small network cut from them is kept here, with its own SHA-256 in `configs/default.yaml` (the experiment refuses a file that does not match).

## How it was made

```bash
python -m airtwin.data.transfer_network las_vegas_pm25_2018_2019.csv 32 003 hourly_88101_2018.zip hourly_88101_2019.zip
gzip -n -9 las_vegas_pm25_2018_2019.csv
```

`32` is Nevada and `003` is Clark County. See [`src/airtwin/data/transfer_network.py`](../../src/airtwin/data/transfer_network.py) for each step.
