# `airtwin.experiments`

The reproducible experiments behind every number in the paper: inject known drift, run the twin and the baselines, score them, test the differences, and draw the figures.

| File | What it does |
|---|---|
| `drift_injection.py` | Step, linear and exponential multiplicative drifts with signed magnitudes; seeded planning of which sensors drift and when; injection into a copy of the data |
| `baselines.py` | Linear calibration fitted once or refitted on a rolling window, and a scalar Kalman filter that tracks a sensor's gain against the twin's expected value |
| `metrics.py` | RMSE, MAE, R² and the share of correct hours (within a relative or absolute band) with gaps, and detection scoring: detected drifts, delays, false alarms, precision, recall, F1, false alarms per 1,000 sensor-hours |
| `stats.py` | Mean with a t-based 95% confidence interval; paired Wilcoxon signed-rank test with rank-biserial effect size |
| `ablation.py` | The nine variants (full; four with one part removed; the two alternative detectors with CUSUM; the correction without hourly tracking; a slope fit instead of the ratio) and the sensitivity settings as configuration changes |
| `design.py` | The design study on Beijing year 2 only: every candidate setting of the detector and the correction (fit model, hourly tracking and its speed) on the same seeded drifts, the selection rule (highest F1 with recall of at least 85 %), and the hold-versus-trend comparison of the what-if |
| `runner.py` | UCI experiment against the reference analyzer; Beijing runs (main, ablation, sensitivity) in parallel with shared, once-trained models (`run_scenarios`, also used by the design study); what-if checks with both projection rules, replay capture around the first healed drift, throughput; summary tables |
| `transfer.py` | The transfer test: the twin, with every setting unchanged, on seven US EPA PM2.5 monitors in Las Vegas (2018 trains, January 2019 is the baseline, the rest is scored) with the same injected drifts as Beijing; nothing is tuned on this network |
| `online.py` | Why the expected-value model is fixed: a +30 % step drift on every Beijing PM2.5 sensor, seen by the fixed LightGBM and by a real-time model (recursive least squares updated every hour); the drift each one can still see month by month |
| `colocation.py` | Real drift between two co-location campaigns (SensEURCity, AirHeritage), with the rules of `docs/real_drift_protocol.md`: one calibration per unit, the drift label from the second campaign, the case-aware twin (one unit drifts, the whole network drifts, or no reference monitor is near) and every competing method on the same units |
| `colocation_methods.py` | Its building blocks: calibration with the Köhler growth term and the oxidant signal, the move against the anchor, network consensus, the Kalman tracker against the other units, importance weighting, the Kolmogorov-Smirnov test and the EU expanded uncertainty |
| `figures.py` | Ten figures (`fig1_workflow` to `fig10_transfer`) with no titles or notes inside the image, the value on every bar or point and our method in the same blue everywhere (Okabe-Ito palette, PNG and SVG without timestamps) |
| `report.py` | The README results block and the replay JSON; re-exports `make_figures` for the command line |
| `verify.py` | Value-by-value comparison of regenerated and reference tables, and `SHA256SUMS` lines |

## How it connects

- Settings come from the `experiments` section of `configs/default.yaml`; the twin itself is used only through `airtwin.twin.engine`.
- `airtwin reproduce`, `airtwin verify` and `airtwin report` in `cli.py` call these modules; outputs go to `results/` (see its README).
- Runs are seeded and every model is deterministic and single-threaded, so a rerun reproduces every table exactly.
