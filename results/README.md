# Results

Outputs of `airtwin reproduce`. Everything here is generated; only this file, `SHA256SUMS` and the reference tables in `reference/` are tracked by Git.

| Path | Made by | Content |
|---|---|---|
| `tables/uci_methods.csv` | `airtwin reproduce` | UCI Air Quality: RMSE and MAE against the reference analyzer for each sensor and method (raw, one-time calibration, rolling recalibration, Kalman gain tracking, SelfHeal-AirTwin) |
| `stats/uci_wilcoxon.csv` | `airtwin reproduce` | UCI: paired Wilcoxon signed-rank tests over days, SelfHeal-AirTwin against each baseline, with rank-biserial effect size |
| `tables/beijing_runs.csv` | `airtwin reproduce` | Beijing: one row per run (drift type, seed, variant, sensitivity setting) with detection metrics and RMSE of every method |
| `tables/beijing_detection.csv` | `airtwin reproduce` | Beijing: precision, recall, F1, false alarms per 1,000 sensor-hours and median delay per drift type, mean and 95% CI over seeds |
| `tables/beijing_methods.csv` | `airtwin reproduce` | Beijing: RMSE of published values on drifting and on healthy sensors per drift type and method, mean and 95% CI |
| `stats/beijing_wilcoxon.csv` | `airtwin reproduce` | Beijing: paired Wilcoxon tests over seeds, SelfHeal-AirTwin against each baseline |
| `tables/ablation.csv` | `airtwin reproduce` | Ablation: each variant with one part removed, mean and 95% CI |
| `stats/ablation_wilcoxon.csv` | `airtwin reproduce` | Ablation: paired tests, full twin against each variant (RMSE and F1) |
| `tables/sensitivity.csv` | `airtwin reproduce` | Sensitivity: alarm-threshold scale and EWMA smoothing factor sweeps |
| `tables/what_if.csv` | `airtwin reproduce` | What-if: projected against actual relative error 7, 14 and 30 days after the check, for the configured rule (hold the current error) and for the trend rule |
| `tables/online_vs_fixed.csv` | `airtwin reproduce` | Fixed against real-time expected-value model: the share of a +30 % step drift each can still see, month by month after the onset (median over the 12 Beijing PM2.5 sensors), and each model's error while the sensors are healthy |
| `tables/design.csv` | `airtwin reproduce` | Design study on Beijing year 2 only: every candidate detector setting with recall, precision, F1, false alarms, delay, errors and what-if accuracy; which candidates were eligible, which one the rule selects and which one the configuration uses |
| `benchmark/throughput.csv` | `airtwin reproduce` (`--kafka` adds the Kafka + Spark backend) | Readings per second and milliseconds per hourly cycle; machine-dependent, so not verified |
| `figures/*.png`, `figures/*.svg` | `airtwin report` (called by `reproduce`) | Nine figures, one finding each: `fig1_how_it_works` (one faulty sensor caught and repaired), `fig2_whole_network` (error of every method over all sensors), `fig3_healthy_vs_faulty` (healthy against faulty sensors), `fig4_detection_time` (days until a drift is caught), `fig5_choosing_the_setting` (the design study), `fig6_every_part_matters` (ablation), `fig7_forecast` (what-if), `fig8_real_drift` (UCI) and `fig9_fixed_vs_realtime` (fixed against real-time model) (300 dpi PNG and SVG) |
| `replay.json` | `airtwin reproduce` | Thirty days of the twin ending a week after the first injected drift is healed, replayed by the web twin (copied to `site/data/replay.json` by `report`) |
| `SHA256SUMS` | `airtwin reproduce` | SHA-256 of every table, figure and the replay |
| `reference/full/`, `reference/smoke/` | `airtwin reproduce --update-reference` | Reference tables that `airtwin verify` compares with, value by value |
| `smoke/` | `airtwin reproduce --smoke` | The small seeded slice run by CI |

## How it connects

- Settings of every experiment are in the `experiments` section of `configs/default.yaml`; the code is in `src/airtwin/experiments/`.
- `airtwin verify` checks the dataset checksums and compares the regenerated tables with `reference/` within an absolute tolerance of 1e-6, printing PASS or every difference.
- For every release tag, the Release workflow reruns all experiments inside the released image and attaches the tables, statistics, figures and checksums to the GitHub Release (`results.tar.gz`, `SHA256SUMS`).
