# SelfHeal-AirTwin

**A self-healing digital twin that detects drift in low-cost urban air-quality sensors, corrects it while data streams in, and tells the city which sensor to recalibrate first.**

[![CI](https://github.com/the-sudipta/SelfHeal-AirTwin-V2/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/the-sudipta/SelfHeal-AirTwin-V2/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/the-sudipta/SelfHeal-AirTwin-V2?sort=semver)](https://github.com/the-sudipta/SelfHeal-AirTwin-V2/releases/latest)
[![Image](https://img.shields.io/badge/image-ghcr.io-2496ED?logo=docker&logoColor=white)](https://github.com/the-sudipta/SelfHeal-AirTwin-V2/pkgs/container/selfheal-airtwin-v2)
[![Live twin](https://img.shields.io/badge/live%20twin-GitHub%20Pages-2DD4BF)](https://the-sudipta.github.io/SelfHeal-AirTwin-V2/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24835773.svg)](https://doi.org/10.5281/zenodo.24835773)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/twin-loop-light.svg">
  <img src="assets/twin-loop-dark.svg" alt="The closed loop: low-cost sensors stream through Kafka and Spark into the digital twin, which detects and heals drift and sends corrections and a maintenance list back to the city." width="100%">
</picture>

> **Status:** `v3.0.0`: after an alarm the twin now estimates the sensor's gain as a ratio and follows it every hour, chosen like every other setting by the design study on held-out data (Beijing year 2); the unchanged twin is also tested on a US monitoring network (Las Vegas) to show it works outside Beijing. Every experiment is reproduced by one command and verified against the committed reference tables. See [CHANGELOG.md](CHANGELOG.md).

## The problem

Cities fill the gaps between a few expensive reference stations with many low-cost air-quality sensors. These sensors drift: their readings slowly move away from the truth, and nobody notices until decisions have already been made on wrong numbers. Existing big-data air-quality work forecasts pollution well but assumes the sensor data is correct.

## What is new

- **A drift-aware twin per sensor:** a virtual entity predicts the value each sensor *should* read from neighbouring sensors, weather and the reference analyzer, and turns the residual into a smoothed drift score (EWMA).
- **Self-healing in the stream:** once drift is confirmed, the twin estimates the sensor's gain, publishes corrected values, and then follows the gain every hour, so a drift that keeps growing stays corrected.
- **Works beyond one city:** every setting is chosen once on held-out Beijing data and then used unchanged on a US network (Las Vegas) with a different climate, pollution level and monitoring agency.
- **Feedback to the physical network:** a ranked maintenance list says which sensor to recalibrate first and why, and a what-if module shows how error grows if a sensor is left uncorrected. This closed loop is what makes the system a digital twin rather than a digital shadow.

## Why it matters

Air-quality alerts, traffic restrictions and health advice are only as good as the sensor data behind them. Catching and correcting drift automatically keeps low-cost networks trustworthy at a fraction of the cost of constant manual calibration.

## See it

![The web twin replaying a recorded experiment run: an injected drift is detected, healed and ranked for maintenance](assets/demo.gif)

The interactive twin of Beijing's 12 monitoring sites, replaying a recorded experiment run: **[open it on the project site](https://the-sudipta.github.io/SelfHeal-AirTwin-V2/twin/)**. Every value is real pipeline output. Run it yourself (below) to stream the live twin, inject drift and mark sensors recalibrated.

## Quick start

Install only [Docker](https://docs.docker.com/get-docker/). The image downloads both datasets during the build, verifies their SHA-256 checksums and then runs fully offline.

```powershell
docker compose up                    # the live twin and the web twin at http://localhost:8080
docker compose --profile kafka up    # adds Apache Kafka (KRaft) and the same twin on Kafka + Spark at http://localhost:8081
docker compose run --rm twin reproduce   # reruns every experiment, rewrites results/, then verifies against the reference
```

Open `http://localhost:8080` once the log shows the server is up. The twin first replays the calibration year and the drift baseline at full speed (about 15–30 seconds), then streams one hour of Beijing data per second: an interactive 3D city with the twin's expected, raw and corrected values for the 12 PM2.5 sites, its events, the maintenance list and the what-if. Press **Inject drift** to make the selected sensor read 40 % too high and watch the twin detect it, correct it and rank it for a field visit; **Mark recalibrated** closes the loop. The API is documented at `http://localhost:8080/api/docs`. `reproduce` takes about 1.5 hours on a laptop and ends with `PASS` when every regenerated table matches the committed reference. Generated outputs land in `./results` on your own disk.

Release images are on GitHub Container Registry; pull them by the digest in each release's `IMAGE_DIGEST.txt` (`ghcr.io/the-sudipta/selfheal-airtwin-v2@sha256:…`), not by tag.

<details>
<summary>Without Docker (Windows PowerShell)</summary>

Inside the virtual environment from [CONTRIBUTING.md](CONTRIBUTING.md):

```powershell
$env:PYTHONPATH = "src"
python -m airtwin.cli download   # downloads both archives and checks their SHA-256
python -m airtwin.cli prepare    # writes cleaned hourly tables to data/processed/
python -m airtwin.cli serve      # the live twin at http://localhost:8080
python -m airtwin.cli reproduce  # every experiment, then verify
```

</details>

## Use it on your own city

The twin is not tied to Beijing. It needs only hourly readings of a few nearby sensors of the same pollutant; weather helps but is optional. Its settings were chosen once on Beijing data and are used unchanged elsewhere: the transfer test runs them on seven US EPA monitors in Las Vegas.

1. Make an hourly CSV with three columns: `timestamp` (UTC), `site` (any name) and `pm25` (empty when missing). At least about 13 months: one year to learn each sensor, one month to learn its normal error, then the period to watch. [`transfer_network.py`](src/airtwin/data/transfer_network.py) shows how one was cut from the public EPA files.
2. Copy `configs/default.yaml` and set `experiments.transfer`: the file, its SHA-256 (`Get-FileHash file -Algorithm SHA256`) and the first hour to score.
3. Run the unchanged twin on it, with the same injected drifts as in Beijing:

```powershell
docker compose run --rm -v ${PWD}/my:/app/my twin --config my/my.yaml transfer
```

It writes `results/tables/transfer_methods.csv` (error, correct hours and R² of every method) and `transfer_detection.csv` (how many drifts were caught, how fast, and false alarms).

What to expect: the cleaner the air, the smaller a drift is in µg/m³ and the harder it is to see. In Las Vegas (about twelve times cleaner than Beijing) the unchanged twin still had the lowest error of the four correction methods, but it caught only about half of the drifts, late, and over all sensors it was about 15 % worse than no correction (see the results below and `fig10_transfer`). Choosing the settings again on a held-out year of your own data, as the design study did for Beijing, is the honest way to adapt it.

## How it works

```mermaid
flowchart LR
    subgraph City["Physical city"]
        S["Low-cost sensors<br/>12 Beijing sites · UCI device"]
    end
    subgraph Stream["Big-data stream"]
        M["In-memory replay"]
        K["Apache Kafka (KRaft)<br/>+ Spark Structured Streaming"]
    end
    subgraph Twin["Digital twin · engine.py"]
        E["Expected value<br/>LightGBM per sensor"]
        D["Drift detector<br/>EWMA"]
        H["Self-healer<br/>gain, tracked hourly"]
        F["Feedback<br/>maintenance · what-if"]
    end
    S -->|hourly readings| M
    S -->|hourly readings| K
    M --> E
    K --> E
    E -->|residual| D
    D -->|confirmed drift| H
    H -->|corrected values| F
    F -->|maintenance list, recalibration| S
    Twin --> API["FastAPI · REST + SSE"] --> W["Web twin<br/>3D Beijing"]
```

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/architecture-light.svg">
  <img src="assets/architecture-dark.svg" alt="Architecture: verified datasets are streamed in memory or through Kafka and Spark into the twin engine, which wires the expected-value model, drift detector, self-healer and feedback; an API serves the web twin; the experiments reproduce every result." width="100%">
</picture>

Each hour, every sensor's reading passes the same cycle: the virtual entity predicts the expected value from neighbouring sites and the weather; the active correction turns the raw reading into the published value; the drift detector watches the residual of the published value; on confirmed drift the self-healer estimates the gain as `mean(raw) / mean(expected)` and publishes `raw / gain`, but only when the correction is large, clearly better and points the right way; after that, a one-number Kalman filter updates the gain every hour and a daily review retires the correction once the drift is gone; untrusted sensors enter their neighbours' models as virtual values (trust substitution); and the maintenance list ranks the sensors to service.

| Big-data V | In SelfHeal-AirTwin |
|---|---|
| **Volume** | 420,768 hourly rows from 12 Beijing sites over four years, a year of UCI Air Quality and two years of 7 US EPA monitors in Las Vegas; 1,240 seeded experiment runs (400 on the Beijing evaluation years, 750 in the design study, 90 on the US network) |
| **Velocity** | Every reading streamed hour by hour through Apache Kafka and Spark Structured Streaming (or an in-memory replay) into the twin |
| **Variety** | Neighbouring sites' readings, weather, low-cost sensor responses and a certified reference analyzer from three networks in three countries, combined in each sensor's expected value |
| **Veracity** | The main goal: detect drifting sensors and correct their data while it streams |
| **Value** | A ranked maintenance list, corrected published values and a what-if of the error if a sensor is not visited |

## Results

<!-- results:start -->
### UCI Air Quality (real drift): RMSE against the reference analyzer

| Sensor | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| s1_co | 0.86 | 1.13 | 0.70 | 0.73 | 1.13 |
| s2_nmhc | 1.45 | 1.46 | 1.61 | 1.65 | 1.46 |
| s3_nox | 194.09 | 186.92 | 162.21 | 214.60 | 212.35 |
| s4_no2 | 62.95 | 59.11 | 32.80 | 38.75 | 39.34 |

### Beijing PM2.5 (injected drift, years 3-4): detection, mean over runs

| Drift | Runs | Recall | Precision | False alarms / 1,000 h | Median delay (h) |
|---|---|---|---|---|---|
| exponential | 30 | 0.86 | 0.34 | 0.03 | 2403 |
| linear | 30 | 0.92 | 0.39 | 0.02 | 1728 |
| step | 30 | 0.91 | 0.37 | 0.02 | 653 |

### Beijing PM2.5: RMSE of published values, drifting sensors (µg/m³, mean [95% CI])

| Drift | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| exponential | 35.8 [34.0, 37.6] | 33.5 [31.3, 35.8] | 18.4 [17.1, 19.6] | 13.2 [12.1, 14.3] | 14.5 [12.8, 16.1] |
| linear | 39.5 [37.3, 41.7] | 37.9 [35.6, 40.1] | 17.8 [16.6, 19.1] | 13.4 [12.0, 14.8] | 12.9 [11.5, 14.3] |
| step | 39.9 [37.6, 42.1] | 38.2 [35.6, 40.8] | 18.0 [16.8, 19.2] | 13.4 [12.2, 14.5] | 12.7 [11.5, 13.9] |

### Beijing PM2.5: RMSE of published values, healthy sensors (µg/m³, mean [95% CI])

| Drift | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| exponential | 0.0 [0.0, 0.0] | 6.4 [6.2, 6.6] | 17.0 [16.3, 17.7] | 12.6 [12.0, 13.2] | 2.3 [1.8, 2.7] |
| linear | 0.0 [0.0, 0.0] | 6.6 [6.5, 6.8] | 17.6 [17.0, 18.2] | 12.9 [12.3, 13.4] | 1.8 [1.5, 2.1] |
| step | 0.0 [0.0, 0.0] | 6.6 [6.5, 6.8] | 17.6 [16.7, 18.5] | 13.0 [12.3, 13.8] | 1.9 [1.6, 2.2] |

### Beijing PM2.5: RMSE of published values, all sensors (µg/m³, mean [95% CI])

| Drift | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| exponential | 7.2 [6.8, 7.7] | 11.6 [11.2, 12.1] | 17.1 [16.6, 17.5] | 12.5 [12.1, 12.9] | 4.6 [4.1, 5.2] |
| linear | 7.7 [7.2, 8.2] | 12.5 [11.9, 13.0] | 17.4 [16.9, 17.8] | 12.7 [12.3, 13.2] | 3.8 [3.4, 4.2] |
| step | 7.7 [7.2, 8.3] | 12.5 [11.9, 13.0] | 17.4 [16.8, 17.9] | 12.7 [12.2, 13.3] | 3.9 [3.6, 4.2] |

### Beijing PM2.5: hours with a correct published value, all sensors (%, within 25 % of the true value or 5 µg/m³)

| Drift | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| exponential | 90.4 | 78.7 | 77.8 | 96.0 | 98.1 |
| linear | 90.1 | 78.0 | 77.7 | 95.9 | 98.5 |
| step | 90.5 | 77.2 | 77.8 | 96.3 | 98.8 |

### Ablation (mean over runs)

| Variant | F1 | False alarms / 1,000 h | RMSE drifted | RMSE healthy | RMSE all |
|---|---|---|---|---|---|
| cusum_only | 0.16 | 0.15 | 10.7 | 5.7 | 6.6 |
| full | 0.56 | 0.02 | 11.7 | 1.9 | 3.7 |
| linear_fit | 0.50 | 0.03 | 17.3 | 3.1 | 5.8 |
| no_neighbours | 0.35 | 0.00 | 35.3 | 0.0 | 6.9 |
| no_self_healing | 0.44 | 0.03 | 37.6 | 0.0 | 7.4 |
| no_tracking | 0.51 | 0.03 | 19.7 | 1.1 | 4.8 |
| no_trust_substitution | 0.30 | 0.07 | 13.2 | 6.2 | 7.4 |
| no_weather | 0.59 | 0.02 | 11.4 | 2.0 | 3.8 |
| with_cusum | 0.16 | 0.15 | 10.7 | 5.7 | 6.6 |

### Transfer test, Las Vegas PM2.5 (USA, every setting unchanged): detection

| Drift | Runs | Recall | Precision | False alarms / 1,000 h | Median delay (h) |
|---|---|---|---|---|---|
| exponential | 30 | 0.49 | 0.46 | 0.03 | 3818 |
| linear | 30 | 0.54 | 0.56 | 0.02 | 3922 |
| step | 30 | 0.59 | 0.54 | 0.03 | 3675 |

### Transfer test, Las Vegas PM2.5: RMSE of published values, all sensors (µg/m³, mean [95% CI])

| Drift | Raw | One-time calibration | Rolling recalibration | Kalman gain tracking | SelfHeal-AirTwin |
|---|---|---|---|---|---|
| exponential | 0.93 [0.87, 1.00] | 1.78 [1.72, 1.85] | 1.88 [1.82, 1.93] | 1.30 [1.23, 1.37] | 1.14 [1.02, 1.25] |
| linear | 1.01 [0.93, 1.08] | 1.82 [1.75, 1.88] | 1.89 [1.83, 1.95] | 1.35 [1.27, 1.42] | 1.11 [0.98, 1.23] |
| step | 1.07 [1.00, 1.14] | 1.87 [1.80, 1.93] | 1.98 [1.91, 2.04] | 1.40 [1.33, 1.47] | 1.20 [1.05, 1.35] |

All numbers are produced by `airtwin reproduce`; statistics, figures and the full tables are listed in [results/README.md](results/README.md).
<!-- results:end -->

## Reproducibility and integrity

- **One command reruns everything.** `docker compose run --rm twin reproduce` regenerates every table, statistic and figure and compares them with the committed reference value by value; CI reruns a seeded slice on every push, and each release reruns all of it inside the released image.
- **Every change is visible.** Signed commits and tags, a protected `main`, no rewritten history, actions pinned by commit, release images with build-provenance attestations and an SBOM, and SHA-256 sums for data, tables and figures. [INTEGRITY.md](INTEGRITY.md) shows how to check each one.

**Data availability.** Both datasets are public on the UCI Machine Learning Repository under CC BY 4.0: [Beijing Multi-Site Air Quality](https://archive.ics.uci.edu/dataset/501) (12 sites, hourly, 2013–2017; controlled drift-injection experiments and the web twin) and [Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality) (real sensor drift with a co-located reference analyzer). The transfer network, hourly PM2.5 of 7 US EPA monitors in Las Vegas (2018–2019, public domain, [EPA Air Quality System](https://aqs.epa.gov/aqsweb/airdata/download_files.html)), is kept in [data/transfer](data/transfer/README.md) with its SHA-256. Their checksums, provenance and required citations are in [data/README.md](data/README.md). **Code availability.** All code, configuration and reference results are in this repository under the MIT License; release images are on GitHub Container Registry.

## Repository map

| Folder | Purpose |
|---|---|
| [`src/airtwin/`](src/airtwin/README.md) | The Python package: data, streams, the twin, experiments, the API |
| [`web/`](web/README.md) | The interactive web twin (plain HTML, CSS, ES modules) |
| [`site/`](site/README.md) | The GitHub Pages project site and the recorded replay |
| [`configs/`](configs/README.md) | The one configuration file with every tunable value |
| [`data/`](data/README.md) | Dataset provenance, licences, checksums |
| [`results/`](results/README.md) | Reference tables, checksums and where every result comes from |
| [`tests/`](tests/README.md) | One test file per module |
| [`assets/`](assets/README.md) | README and site visuals |
| [`.github/`](.github/README_FILE.md) | CI, Pages and Release workflows, contributor forms |

## Roadmap

| Release | Content |
|---|---|
| v0.1.0 | Repository foundation, signed history, CI |
| v0.2.0 | Verified data download, loaders, cleaning |
| v0.3.0 | Stream interface and in-memory backend |
| v0.4.0 | Docker image, Kafka and Spark backend |
| v0.5.0 – v0.7.0 | Twin state, expected-value model, drift detector, self-healer, feedback, what-if |
| v0.8.0 | Experiments, baselines, statistics, verification |
| v0.9.0 | API and interactive web twin |
| v0.10.0 | Visuals, project site, release automation |
| v1.0.0 | Full reproduction run, final results, archived release ([original repository](https://github.com/the-sudipta/SelfHeal-AirTwin)) |
| v2.0.0 | Design study on held-out data, EWMA detector, refits counted as updates, what-if that holds the current error, fixed against real-time model, nine one-finding figures |
| v3.0.0 | Ratio gain tracked every hour after an alarm (chosen in the design study), transfer test of the unchanged twin on a US network, correct hours and R² for every method, a tenth figure |

## How to cite

If you use this software, please cite it using [CITATION.cff](CITATION.cff) (GitHub's "Cite this repository" button gives APA and BibTeX). The source of this release is archived on Zenodo as an immutable `git archive` of the tag `v3.0.0`, DOI [10.5281/zenodo.24835773](https://doi.org/10.5281/zenodo.24835773) (see [INTEGRITY.md](INTEGRITY.md), section 8). Released under the [MIT License](LICENSE).

**Acknowledgements.** The data come from the UCI Machine Learning Repository: Chen, S. (2017), *Beijing Multi-Site Air Quality*, [doi:10.24432/C5RK5G](https://doi.org/10.24432/C5RK5G), with Zhang et al. (2017), *Proc. R. Soc. A* 473: 20170457; and Vito, S. (2008), *Air Quality*, [doi:10.24432/C59K5F](https://doi.org/10.24432/C59K5F), with De Vito et al. (2008), *Sensors and Actuators B* 129(2): 750–757.
