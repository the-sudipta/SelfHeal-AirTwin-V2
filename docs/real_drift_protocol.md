# Real-drift protocol, version 5

This file fixes every rule of the real-drift comparison **before it is run**. It is committed
before the run that produces the results, so the order can be checked in the signed history.
The run is made once. Its numbers are reported as they come out, for every method and every
dataset, including the ones where the twin is not the best.

## Why version 5

The version 4 results (runs 11, 12 and 15) showed that the twin finds a unit that drifts away
from its neighbours, but misses a drift that the whole network shares: the neighbours drift
too, so nothing disagrees. On SensEURCity it caught 23% of the drifted units; on AirHeritage
it caught none. Version 5 is a new design made **after** those results, so the paper states
this openly. It adds three things:

1. a twin that first decides **which kind of drift** it faces, then picks a matching fix;
2. the published methods of the AirHeritage authors and standard baselines, run on the same
   data with the same rules;
3. the accuracy measures of the field: the EU data quality objective for indicative
   measurements, next to RMSE, MAE and R².

## Data

SensEURCity (Antwerp, Oslo, Zagreb; hourly tables of run 7) and AirHeritage (Portici, two
pairs of campaigns; hourly tables of run 14). Pollutants: PM2.5 and NO2. Every unit that meets
the version 4 rules is used: one week of paired hours in each campaign and half of the
deployment hours reported. No unit, city or period is removed after seeing a result.

## Calibration (shared by every method)

Each unit is calibrated once on its first campaign by least squares:

* **PM2.5**: `reference ~ raw + raw*k(RH) + T + RH + 1`, with `k(RH) = h^2 / (1 - h)` and
  `h = min(RH/100, 0.95)`. The `raw*k(RH)` term is the linear form of the Köhler growth of
  particles in humid air, as used by the SensEURCity authors.
* **NO2**: `reference ~ raw + T + RH + 1`, plus the unit's oxidant signal `ox` when it is
  present in at least 90% of the unit's NO2 hours in both the first campaign and the
  deployment (SensEURCity only; the NO2 cell also reacts to ozone).

## Label: did the unit drift?

As in version 4: at the second campaign, `change = sum(calibrated) / sum(reference) - 1` over
hours with a reference of at least 5 µg/m³. A unit drifted when `|change| >= 0.20`.

## Windows

* **baseline**: the first 720 hours (30 days) of the deployment;
* **late**: the last 672 hours (28 days) of the deployment, just before the second campaign.

## The case-aware twin (ours)

For each city and pollutant:

* **Anchor**: every hour, the median reference of the city's monitors other than the unit's
  own co-located one (as in version 4). It is *available* when it covers at least half of the
  deployed unit-hours in both windows.
* For each unit, `d = (mean unit / mean anchor in late) / (mean unit / mean anchor in
  baseline) - 1`, over hours where both are present. The network drift is the median `d`.

Then:

| Case | When | What the twin does |
|---|---|---|
| **A**, one unit drifts | anchor available and `abs(median d) < 0.20` | the version 4 twin, which compares each unit with its neighbours, heals the unit that disagrees |
| **B**, the whole network drifts | anchor available and `abs(median d) >= 0.20` | every unit with `abs(d) >= 0.20` is corrected by the gain `1 + d` and flagged |
| **C**, no anchor for this pollutant | anchor not available | the version 4 twin runs; in addition, when the operating conditions have moved away from the calibration (two-sample Kolmogorov-Smirnov statistic of temperature or humidity, first campaign against late window, at least 0.30), the unit is flagged as *recalibration needed* and its value is not changed |

The thresholds are not tuned: 0.20 is the label tolerance and 0.30 is the Kolmogorov-Smirnov
threshold of D'Elia et al. (2024).

## Methods compared (all with the same calibration)

| Method | Source | Uses during deployment |
|---|---|---|
| One-time calibration | standard | nothing |
| Twin, version 4 | ours | neighbours |
| **Case-aware twin, version 5** | ours | neighbours, anchor, weather |
| Continuous recalibration (Kalman) | standard; as in the Beijing tests | median of the other units |
| Network consensus | blind calibration (Balzano and Nowak 2007; Concas et al. 2021) | median of the other units |
| General model | D'Elia et al. (2024) | nothing (one model from the hourly medians of the co-located units) |
| Importance weighting | D'Elia et al. (2024) | the unit's own estimates |
| Kolmogorov-Smirnov drift test | D'Elia et al. (2024) | raw signal and temperature |
| Flag every unit / flag no unit | trivial baselines | nothing |

Rules of the competing methods:

* **Kalman**: the expected value of a unit is the hourly median of the other units; the gain
  follows a random walk with variance 1e-5 per hour; the measurement noise is the variance of
  `unit - expected` in the baseline window; tracking starts after it. Flag: `abs(g - 1) >=
  0.20` at the end.
* **Network consensus**: `g = (median of unit / others in late) / (same in baseline)`; the
  unit is divided by `g`. Flag: `abs(g - 1) >= 0.20`.
* **General model**: one calibration fitted on the hourly medians, over the co-located
  units, of the inputs and of the reference in the first campaign; applied to every unit.
* **Importance weighting**: the calibration is refitted on the first campaign with weights
  `p_late(y) / p_first(y)` from 20 equal bins over the pooled range, clipped to [0.1, 10];
  `y` is the reference in the first campaign and the one-time estimate in the late window.
* **Kolmogorov-Smirnov test**: flag when the statistic of the raw signal or of the
  temperature, first campaign against late window, is at least 0.30. Values are unchanged.

Methods of D'Elia et al. that need reference values after the drift ("Last", "Next",
"Mixed" and stacking) cannot run here, because no unit has a reference during the deployment.
The paper says so.

## Measures, at the second campaign

* Error and agreement: RMSE, MAE, R² and the share of correct hours (within 25% or 5 µg/m³),
  per unit, then averaged.
* **EU data quality objective** (Directive 2008/50/EC, Annex I, indicative measurements),
  computed with the orthogonal-regression method of the EC Guide to the Demonstration of
  Equivalence (2010), with no reference uncertainty: NO2 from hourly values at the limit
  value 200 µg/m³, objective 25%; PM2.5 from daily means (at least 18 hours) at 30 µg/m³,
  objective 50%. Reported as the expanded relative uncertainty per unit and the share of units
  that meet the objective.
* Detection, for methods that flag: precision, recall, F1 and accuracy against the label, with
  the two trivial baselines beside them.
* How often each case (A, B, C) happened, per city and pollutant.

The primary measures are the share of units that meet the EU objective and the RMSE. All
others are reported in full in the tables.
