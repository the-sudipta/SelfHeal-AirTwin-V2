# Changelog

All notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [3.0.0] - 2026-12-04

A better correction after the alarm, chosen by the same design study, and a test of the unchanged twin in another country.

### Changed (results change: major version)

- The self-healer estimates the gain as `mean(raw) / mean(expected)` on the pairs since the drift began (`twin.heal.fit_model: ratio`). A least-squares slope is pulled towards 1 when the expected value is noisy (regression dilution), so it under-corrected; the ratio is not. The old fit stays as the ablation variant `linear_fit`.
- After a correction is accepted, a one-number Kalman filter follows the gain every hour (`twin.heal.track: true`, `track_q: 1.0e-7`). It starts from the fit's own uncertainty, so a drift that keeps growing stays corrected. The daily refit becomes a review that only checks the tracked drift is still large enough; otherwise the correction is retired. Without tracking is the ablation variant `no_tracking`.
- EWMA smoothing factor 0.10 (`twin.drift.ewma_lambda`).
- These three settings were chosen on Beijing year 2 only, with the rule fixed in v2.0.0 (highest F1 among settings that catch at least 85 % of drifts). Years 3–4 and the US network were not used to choose anything.

### Added

- Eleven more design candidates (fit model, tracking, its speed, EWMA smoothing); each candidate is now a small mapping in `experiments.design.candidates`. 25 candidates, 750 runs.
- `airtwin.experiments.transfer` and `airtwin transfer`: the twin, every setting unchanged, on hourly PM2.5 of seven US EPA monitors in Las Vegas, Nevada (2018 trains the models, January 2019 is the baseline, February–December 2019 is scored), with the same injected drifts as Beijing, 30 seeds per drift type. `reproduce` writes `tables/transfer_methods.csv` and `tables/transfer_detection.csv`. Weather is not used there.
- `airtwin.data.transfer_network`: how the network was cut from the public EPA files; the small result is kept in `data/transfer/` with its own SHA-256, because EPA rebuilds its files.
- `fig10_transfer`: the error each method leaves, as a share of the error with no correction, in Beijing and in Las Vegas.
- The README results block shows the transfer test; README section "Use it on your own city".
- Tests for the ratio fit, hourly tracking, the review and retirement of a tracked correction, the transfer test, the transfer command and the new figure.

### Results

Full run: years 3–4, 400 runs; design study, year 2, 750 runs; transfer test, 90 runs.

- Design study (year 2): the selected setting catches 90 % of drifts with F1 0.59 and 0.037 false alarms per 1,000 sensor-hours; the published values of drifting sensors are correct in 90 % of hours (the best v2.0.0 setting under the same rule: F1 0.50, 74 %).
- Beijing PM2.5, years 3–4: recall 0.86–0.92, precision 0.34–0.39, F1 0.48–0.55, false alarms 0.022–0.026 per 1,000 sensor-hours; median delay 653 h step, 1,727 h linear, 2,402 h exponential.
- RMSE of published values over all sensors 3.8–4.6 µg/m³ (raw 7.2–7.7, Kalman gain tracking 12.5–12.8); hours with a correct value 98.1–98.8 % (raw 90.1–90.5, Kalman 95.9–96.3); R² 0.990–0.994 (Kalman 0.971–0.972). The twin is now the best of all methods on all three measures over all sensors, and significantly better than every baseline in every drift type (paired Wilcoxon, p < 0.001).
- Drifting sensors: RMSE 12.7–14.5 µg/m³ against 13.2–13.4 for Kalman gain tracking; the difference is not significant (p = 0.19–0.72). Kalman still has more correct hours there (94.6–96.0 % against 88.7–91.9 %), but it runs on every sensor all the time and costs healthy sensors 12.6–13.1 µg/m³ of error, where the twin adds 1.8–2.3.
- Ablation: without hourly tracking the drifting sensors' RMSE rises from 11.7 to 19.7 µg/m³ and with the old slope fit to 17.3 (both p < 0.001); without weather the twin is as good (no significant difference), which is why weather is not needed on the transfer network.
- What-if error at 30 days 0.09–0.12 (trend rule 0.12–0.15).
- UCI Air Quality is unchanged: NO₂ 39.3 against 59.1 for one-time calibration (R² 0.37 against −0.43); NOx worse than the baselines (212.4 against 186.9); CO 1.13, equal to one-time calibration.
- Transfer test, Las Vegas (USA, every setting unchanged, 90 runs): the air is about twelve times cleaner than in Beijing (mean PM2.5 6.7 µg/m³), so a 20–50 % drift is only 1–3 µg/m³. The twin still catches 49–59 % of drifts, with precision 0.46–0.56 and 0.024–0.031 false alarms per 1,000 sensor-hours, but later (median 3,675–3,922 h). Over all sensors its RMSE (1.11–1.20 µg/m³) is the lowest of the four correction methods (Kalman gain tracking 1.30–1.40, one-time calibration 1.78–1.87, rolling recalibration 1.89–1.98), but about 15 % above leaving the data uncorrected (0.93–1.07): on the drifting sensors it removes 12–17 % of the error (Kalman 45–50 %), and its corrections of healthy sensors add about 0.5 µg/m³. This is reported as measured; nothing was retuned on this network.
- `verify`: PASS on the full and the smoke set (16 tables each); 179 tests pass. Throughput about 14,000 readings per second on the memory backend (machine-dependent).

## [2.0.0] - 2026-12-03

The detector chosen by a reproducible design study on held-out data. Development moves to this repository, SelfHeal-AirTwin-V2; v1.0.0 stays archived in the original repository and on Zenodo.

### Changed (results change: major version)

- The drift detector is an EWMA with alarm limit 6 (`twin.drift.method: ewma`, `ewma_limit: 6.0`), chosen on Beijing year 2 only by the design study below. EWMA together with CUSUM is kept as the ablation variant `with_cusum` (it replaces `ewma_only`, which is now the full twin).
- A new fit that replaces an active correction is reported as a refit ("correction replaced"), not as a new heal, so one drift is no longer counted as many alarms.
- The what-if holds the latest estimated error constant (`twin.what_if.use_trend: false`); the trend of recent corrections was 2–14 times less accurate at 30 days on the design year and on the evaluation years.
- The web-twin replay ends 7 days after the first injected drift is healed (`experiments.beijing.replay_after_heal_days`), so it always shows a whole detect–heal cycle.
- Links, badges, citation metadata and the release image (`ghcr.io/the-sudipta/selfheal-airtwin-v2`) point to this repository.
- The repository uses SHA-256 object names; the history of v0.1.0–v1.0.0 is carried over and signed again with the current key (see INTEGRITY.md, section 3).

### Added

- `airtwin.experiments.design`: the design study. Fourteen detector settings run on the same seeded drifts in Beijing year 2 (year 1 trains the models; years 3–4 are never used); the rule fixed beforehand picks the highest F1 among settings that catch at least 85 % of drifts. `reproduce` writes `tables/design.csv`, verified like every other table, with `eligible`, `selected` and `in_config` columns.
- `runner.run_scenarios`: one parallel run loop shared by the experiments and the design study.
- The what-if checks record the projection of both rules (`projected`, `projected_trend`) and `tables/what_if.csv` both errors (`abs_error_mean`, `abs_error_trend_mean`).
- `airtwin.experiments.online` and `tables/online_vs_fixed.csv`: a +30 % step drift on all 12 Beijing PM2.5 sensors seen by the fixed LightGBM and by a real-time model (recursive least squares updated every hour). The fixed model keeps seeing 27–32 % of the 30 % drift for six months; the real-time model sees 3 % after two months and none after three, although it is slightly more accurate while the sensors are healthy (12.5 against 13.1 µg/m³).
- `airtwin.experiments.figures`: nine figures with no titles or notes inside the image (captions belong to the paper), the value on every bar or point and our method in the same blue everywhere: `fig1_workflow` (the twin loop from the sensors back to the technician), `fig2_case_study` (one drifting sensor caught and corrected, with its drift score), `fig3_correct_hours` (share of hours with a correct published value for every method), `fig4_detection_time` (the three drift shapes and the days until each is caught), `fig5_detectors` (EWMA against CUSUM: recall, precision, F1 and false alarms), `fig6_ablation` (correct hours with one part removed), `fig7_forecast` (30-day what-if against the real error), `fig8_real_drift` (UCI, R² against the certified analyzer) and `fig9_fixed_vs_realtime` (fixed against real-time expected-value model). Sensitivity is reported as a table.
- Two more measures for published values: `correct`, the share of hours within 25 % of the true value or 5 µg/m³ when the air is clean (`experiments.beijing.accuracy_relative`, `accuracy_absolute`; EU Directive 2008/50/EC data-quality objective and the US EPA PM2.5 sensor targets), and `r2`. `beijing_methods.csv` and `ablation.csv` carry both; `uci_methods.csv` carries `r2`.
- `tables/online_example.csv`: weekly means of the true value, the faulty sensor and both models for one sensor, eight weeks before to six months after the fault.
- `experiments.design`, `experiments.online` and `experiments.smoke.design_candidates` configuration sections; tests for the design study, the online comparison, the refit rule and the what-if switch (164 tests).

### Fixed

- The architecture diagram, README, site and folder guides no longer describe the detector as "EWMA + CUSUM".

### Results (full run, years 3–4, 340 runs; design study, year 2, 420 runs)

- Beijing PM2.5: precision 0.26–0.31, false alarms 0.03–0.04 per 1,000 sensor-hours, recall 0.88–0.91, median delay 570 h step, 1,586 h linear, 2,221 h exponential.
- RMSE of published values over all sensors 5.1–6.0 µg/m³, the lowest of all methods (raw 7.2–7.7); healthy sensors 1.6–1.9; drifting sensors 20.2–22.5 (Kalman gain tracking 13.2–13.4 is lower there and 12.6–13.1 on healthy sensors).
- Hours with a correct published value over all sensors 93.8–95.5 % (raw 90.1–90.5, one-time calibration 77.2–78.7, rolling recalibration 77.7–77.8, Kalman gain tracking 95.9–96.3, the highest); healthy sensors 99.1–99.4 %; drifting sensors 67.8–74.1 % (Kalman 94.6–96.0). R² over all sensors 0.981–0.987, the highest of all methods (Kalman 0.971–0.972).
- What-if error at 30 days 0.06–0.09 (trend rule 0.19–0.89).
- UCI Air Quality: NO₂ 39.4 against 59.1 for one-time calibration (R² 0.36 against −0.43); NOx worse than the baselines (221.0 against 186.9); CO is no longer corrected (1.13, equal to one-time calibration).
- `verify`: PASS on the full and the smoke set (14 tables each). Throughput about 10,000–16,000 readings per second on the memory backend (machine-dependent).

[2.0.0]: https://github.com/the-sudipta/SelfHeal-AirTwin-V2/releases/tag/v2.0.0

## [1.0.0] - 2026-10-31

The complete research software: every result of the paper from one command, verified, released and archived.

### Fixed

- A drift confirmed while a correction is active is reported as "published values read high/low": the detector then watches the corrected value, so the direction describes the correction, not the raw sensor.

### Verified

- Final full `reproduce` of this code: all 11 result tables match the reference (`PASS`); tables, statistics and figures are byte-identical to v0.10.0 and to the release run on GitHub's runner. Results committed; the replay regenerated with the corrected event text.
- Coverage of `airtwin.twin` 99 %; ruff and mypy clean; CI green on both backends.

### Changed

- Final cleanup of the README status and the folder guides; `INTEGRITY.md` complete.

### Archived

- The source of this release is archived on Zenodo, DOI [10.5281/zenodo.23839854](https://doi.org/10.5281/zenodo.23839854) (in `CITATION.cff` and the README); `INTEGRITY.md` shows how to compare the archive with the tag.
- Software Heritage archived the repository; the v1.0.0 tag is `swh:1:rel:4ead9712705fffd173382128dbf882bee63d1a7a` (badge in the README, identifier in `CITATION.cff`).

[1.0.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v1.0.0

## [0.10.0] - 2026-10-31

Visuals, the project site and release automation.

### Added

- Project site on GitHub Pages (`site/`, `.github/workflows/pages.yml`): problem and contribution, the web twin replaying a recorded experiment run, architecture and the five V's, results read from the reference tables, how to reproduce and verify, downloads and citation.
- The web twin plays `data/replay.json` when no live API answers, with `?start=` and `?step=` to choose where and how fast.
- README visuals (`assets/`): animated twin-loop hero and architecture diagram in dark and light variants, and a demo GIF recorded from the real replay.
- Release workflow (`.github/workflows/release.yml`): on every tag, the image is built from the tag, pushed to GitHub Container Registry, given a signed build-provenance attestation and an SPDX SBOM; every experiment is rerun inside it and must pass `verify`; `results.tar.gz`, `SHA256SUMS`, `sbom.spdx.json` and `IMAGE_DIGEST.txt` are attached to the release.
- `INTEGRITY.md`: how to check data, results, image provenance and release checksums.

### Changed

- The replay carries the live API's fields: the original reading, whether the drift has begun, the maintenance list per hour and the network error.
- README restructured: badges, hero, demo, quick start, how it works with a Mermaid diagram and the five V's, results, reproducibility and data availability, repository map, citation.

### Fixed

- A full `reproduce` in the container no longer fails at the end on the read-only README and site files.
- The live twin smoke test can no longer fail when `grep` closes its input early.

### Verified

- A second full `reproduce` run reproduced all 11 reference tables exactly (`PASS`).

[0.10.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.10.0

## [0.9.0] - 2026-10-31

The live twin: API and interactive web twin.

### Added

- `airtwin serve` (now the container's default command): the live twin and the web twin at `http://localhost:8080`; with the `kafka` profile the same twin runs on Kafka + Spark at port 8081.
- `airtwin.api`: a background run that replays the calibration year and the drift baseline at full speed and then one hour of Beijing data per second; REST endpoints for state, history, maintenance list, events and what-if; Server-Sent Events with one update per hour, resumable after a reconnect; commands to pause, inject a labelled demonstration drift and mark a sensor recalibrated. The network error of raw and published values is measured against the original readings. Docs at `/api/docs`.
- `web/`: the interactive 3D Beijing twin (plain HTML, CSS, ES modules and SVG, no build step, no external downloads): ring roads, landmarks and buildings; site pins with readings rising to the Twin Core and corrections flying back; the "What is happening now" story (watch, detect, heal, feedback); site panel with raw, expected and corrected values, 48-hour chart and drift score; maintenance list with "Mark recalibrated"; event log; what-if slider. Keyboard access, visible focus, reduced motion and phone layout.
- `airtwin.data.datasets`: loads either dataset by name for the CLI and the API.
- `api` configuration section.
- CI starts the live twin on both backends and checks the API, the page and a command.

### Changed

- `TwinEngine.what_if()` accepts any horizon (the experiments keep 7, 14 and 30 days).

### Fixed

- The Kafka stream no longer counts the time its consumer spends on ticks (a paced or paused twin) as Kafka idle time, which could stop a slow consumer with an idle-timeout error.

[0.9.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.9.0

## [0.8.0] - 2026-10-31

The experiments: every result in the paper from one command.

### Added

- `airtwin.experiments.drift_injection`: step, linear and exponential multiplicative drifts with signed sizes, injected into chosen sensors from a seeded plan.
- `airtwin.experiments.metrics`: RMSE, MAE and detection scoring (delay, precision, recall, F1, false alarms per 1,000 sensor-hours).
- `airtwin.experiments.stats`: mean with t-based 95 % confidence interval; paired Wilcoxon signed-rank test with rank-biserial effect size.
- `airtwin.experiments.baselines`: one-time calibration, rolling linear recalibration and Kalman-filter gain tracking.
- `airtwin.experiments.ablation`: seven variants (full, no neighbours, no weather, EWMA only, CUSUM only, no self-healing, no trust substitution) and the threshold and EWMA sensitivity settings.
- `airtwin.experiments.runner`, `report` and `verify`: UCI and Beijing runs on parallel worker processes, tables, figures (PNG and SVG), the README results block, the web-twin replay file and value-by-value verification.
- `airtwin reproduce` (`--smoke`, `--kafka`, `--update-reference`), `airtwin verify` and `airtwin report`.
- Reference tables in `results/reference/full` and `results/reference/smoke`, `results/SHA256SUMS`, and `site/data/replay.json`.
- CI runs `reproduce --smoke` in the Docker image on every push.
- `experiments` configuration section; `twin.heal.enabled`; `twin.what_if.min_trend_r2`.

### Changed

- The engine accepts a shared, already calibrated model bank; with healing disabled the detector restarts after each alarm.
- What-if uses the trend of recent corrections only when it explains at least half of their variation (R² ≥ 0.5); otherwise it holds the current error.
- SciPy and Matplotlib added to the locked dependencies.

### Results (full run, 370 runs)

- Beijing PM2.5, 30 seeds per drift type: all 270 injected drifts detected; median delay 150 h (step), 742 h (linear), 1,268 h (exponential); 0.49–0.56 false alarms per 1,000 sensor-hours. RMSE over all sensors is the lowest of all methods for every drift type (5.9–6.9 µg/m³ against 7.2–17.4).
- UCI Air Quality (real drift): better than one-time calibration for CO and NO₂, equal for benzene, worse for NOx.
- Throughput: about 11,000 readings per second on the memory backend (machine-dependent).

[0.8.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.8.0

## [0.7.0] - 2026-10-31

The closed loop: self-healing, maintenance feedback, what-if and the twin engine.

### Added

- `airtwin.twin.self_healer`: on confirmed drift, a robust fit of `raw = gain * expected + offset` on the pairs since the drift began (offset only until 72 pairs, then gain and offset), proposed with its evidence and refitted daily while active.
- `airtwin.twin.feedback`: the maintenance list — sensors ranked by relative error × (1 + days faulty / 7), each with a one-line reason.
- `airtwin.twin.what_if`: projection of a sensor's relative error 7, 14 and 30 days ahead from the trend of its recent corrections.
- `airtwin.twin.engine`: the only module that wires the twin parts, with
  - **trust substitution**: a sensor with confirmed drift or a correction enters its neighbours' models as its virtual value, so it cannot mislead them;
  - **fault isolation**: when a sensor is confirmed, its dependants restart their drift evidence;
  - **correction guards**: a correction is applied only if it changes readings by at least 10 %, cuts the residual by at least 30 % and agrees with the alarm's direction; otherwise the alarm is dismissed. Corrections are retired once the shift is gone;
  - events (calibrated, watch, detect, heal, refit, dismissed, recovered, recalibrated) and `mark_recalibrated` for serviced sensors.
- `airtwin twin`: runs the twin over a dataset and prints events, the maintenance list and a what-if.
- `twin.heal`, `twin.feedback`, `twin.what_if` and `twin.trust_substitution` configuration.

### Evidence (development runs, not final results)

- Four years of Beijing, calibration year 1: corrections on healthy stations 1.08 per 1,000 hours per sensor (11,213 → 1,997 thanks to the guards); 8 of 72 sensors corrected at the end. An injected +30 % PM2.5 drift at Dongsi was confirmed after 43 hours, corrected to a final gain of 1.337 (true 1.30) and ranked first, with no extra alarms at the other PM2.5 sites.
- UCI Air Quality: the maintenance list ends with S3 (NOx, −30 %) and S4 (NO₂, −22 %).
- Open: residual false corrections, many confirmations on UCI (30-day calibration), what-if stability — to be quantified in the experiments.

[0.7.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.7.0

## [0.6.0] - 2026-10-31

Drift detection.

### Added

- `airtwin.twin.drift_detector`: per-sensor detector that learns the normal residual level and robust spread in a 30-day baseline, smooths the residual with a 24-hour rolling median, and runs an EWMA and a two-sided CUSUM with limits measured on the baseline (real air-quality residuals are autocorrelated, so textbook limits for independent noise do not apply). One drift score (1.0 = alarm line) drives healthy, watch and drifting; drift is confirmed after 24 consecutive alarm hours and stays confirmed until reset by the self-healer.
- `twin.drift` configuration section with range checks.

### Changed

- The calibration window of the expected-value models is now set per dataset: one year for Beijing, so the models see every season; 30 days for UCI.

### Design evidence

- Selected on years 1–2 of Beijing only (years 3–4 untouched): with the defaults, 5.9 confirmed alarms per 1,000 hours per sensor without injected drift, and all 216 injected step drifts of 10 %, 20 % and 30 % confirmed with median delays of 98, 58 and 60 hours. A 30-day calibration produced 12–34 alarms per 1,000 hours; neighbour consensus and an adapting baseline did not help.

[0.6.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.6.0

## [0.5.0] - 2026-10-31

Twin state and the expected-value model (the virtual entity).

### Added

- `airtwin.twin.state`: `SensorKey`, `SensorStatus`, `Correction` (offset and gain), `SensorState` with derived residual and corrected value, and the frozen hourly `TwinSnapshot`, the typed interface between all twin parts.
- `airtwin.twin.expected_model`: one deterministic, single-threaded LightGBM regressor per sensor predicts the value the sensor should read from the same variable at neighbouring sites, local weather, the reference analyzer and the hour of day; a sensor's own reading is never an input. `ExpectedValueBank` learns from a 720-hour calibration window and then predicts every hour.
- `twin` section in `configs/default.yaml`: calibration window, LightGBM parameters, and per dataset the twinned variables and the `use_neighbours`, `use_weather`, `use_reference` and `use_time` switches used later for ablation. 72 Beijing sensors (12 sites × 6 pollutants) and 5 UCI sensors are twinned.
- LightGBM 4.7.0 in the hashed lock; `libgomp1` in the image.

[0.5.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.5.0

## [0.4.0] - 2026-10-31

Docker image, compose and the Kafka + Spark Structured Streaming backend.

### Added

- Multi-stage `Dockerfile`: Python 3.11 and Java 17 base images pinned by digest, hashed dependency install, the four Spark-Kafka connector JARs verified with `ADD --checksum`, datasets downloaded and verified at build time, non-root user, OCI labels, `HEALTHCHECK`, `EXPOSE 8080`. The container runs offline.
- `docker-compose.yml`: `twin` on the memory backend; profile `kafka` with Apache Kafka 4.3.2 (single-node KRaft, pinned by digest) and `twin-kafka` on Kafka + Spark. Results are mounted to `./results`.
- `airtwin.stream.kafka_stream`: readings published as JSON to a fresh topic, read back by Spark Structured Streaming in local mode, reassembled into the same hourly ticks as the memory backend. Full Beijing replay through Kafka + Spark: 35,064 ticks, 420,768 readings.
- `create_stream` factory, `stream.kafka` configuration section with `AIRTWIN_KAFKA_BOOTSTRAP` override, `--backend` option and `check` command.
- CI job that builds the image, runs the health check, replays on both backends and runs a real Kafka + Spark test inside the image.
- PySpark 4.3.0 and confluent-kafka 2.16.1 in the hashed lock.

[0.4.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.4.0

## [0.3.0] - 2026-10-31

Stream interface and in-memory replay backend.

### Added

- `airtwin.stream.interface`: the contract every backend follows. `Reading` (one site, one hour, read-only values, NaN for missing), `Tick` (one twinning cycle with readings sorted by unique site), the runtime-checkable `StreamSource` protocol and `check_order` for strictly increasing time.
- `airtwin.stream.memory_stream`: `MemoryStream`, the default backend, replays a long table as one tick per hour with an optional pause, a tick limit and clean shutdown; `from_wide` adapts the single-site UCI table.
- `stream` section in `configs/default.yaml` (backend, replay pause, UCI site name), validated at start-up.
- `airtwin replay` streams a verified dataset and reports ticks, readings and readings per second. On the real data: UCI 9,357 ticks; Beijing 35,064 ticks with 420,768 readings.

[0.3.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.3.0

## [0.2.0] - 2026-10-30

Verified data download, loaders and cleaning.

### Added

- `configs/default.yaml` and `airtwin.config`: one YAML file loaded into typed, immutable settings with clear errors for missing or mistyped keys.
- Pinned SHA-256 checksums for both UCI archives in `data/checksums.sha256`, and `data/README.md` with licences (CC BY 4.0) and required citations.
- `airtwin.data.download`: download through a temporary file, verification against the pinned checksums, deletion and a hard stop on any mismatch.
- `airtwin.data.uci_loader`: UCI Air Quality read straight from its archive, `-200` turned into NaN, clean column names (reference analyzer vs low-cost sensors), regular hourly index. The real file gives 9,357 consecutive hours.
- `airtwin.data.beijing_loader`: the 12 Beijing station files read from the nested archive (unrelated files ignored), `NA` turned into NaN, one long table sorted by station and time. The real archive gives 420,768 rows, 35,064 hours per station.
- `airtwin` command with `download` and `prepare`.
- Runtime dependencies numpy, pandas and PyYAML in the hashed lock.

[0.2.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.2.0

## [0.1.0] - 2026-10-30

Repository foundation.

### Added

- Repository scaffolding: LF line endings for all text files, ignore rules for data, results and caches, editor settings.
- MIT licence, citation metadata (`CITATION.cff`) and the first root README with problem, contribution and roadmap.
- Contributing guide, code of conduct, security policy and the first version of `INTEGRITY.md` (signed commits and tags, protected `main`, no history rewrites, SHA-pinned CI).
- `pyproject.toml` with ruff, strict mypy, pytest and coverage settings.
- Hashed dependency lock (`requirements.lock`) for Python 3.11, installed with `--require-hashes`.
- `airtwin` package skeleton with a version-consistency test across the package, `pyproject.toml` and `CITATION.cff`.
- CI workflow (ruff, format check, mypy, pytest with coverage), dependabot, issue forms and pull request template.

[0.1.0]: https://github.com/the-sudipta/SelfHeal-AirTwin/releases/tag/v0.1.0
