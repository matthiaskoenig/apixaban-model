# Fit

The adopted fits with their parameters and the figures of their reports. Every figure is interactive: a click on a legend entry hides its curves, a click on a curve selects it and the pointer reads out the point under it.

## PK_20261209_022217__2152a

[Fit report](https://matthiaskoenig.github.io/apixaban-model/fit/PK_20261209_022217__2152a/index.html) · [Methods report (PDF)](https://matthiaskoenig.github.io/apixaban-model/fit/PK_20261209_022217__2152a/report.pdf)

| Parameter | Value | Unit | Confidence interval | Identifiability |
| --- | --- | --- | --- | --- |
| `D50_dis_api` | 9.503 | mg | 6.674 - 13.3 | identifiable |
| `GU__APISEC_k` | 0.3054 | 1/min | 0.1218 - 0.5859 | identifiable |
| `Ka_dis_api` | 1.021 | 1/hr | 0.8269 - 1.304 | identifiable |
| `Kp_api` | 0.2249 | dimensionless | 0.198 - 0.2562 | identifiable |
| `LI__API2M_k` | 0.07641 | 1/min | 0.05809 - 0.09435 | identifiable |
| `LI__M1EXBI_k` | 0.03726 | 1/min | 0.02143 - 0.06112 | identifiable |
| `LI__M22M1_k` | 0.00573 | 1/min | 0.004134 - 0.008313 | identifiable |
| `LI__M7EXBI_k` | 0.1323 | 1/min | 0.07668 - 0.2155 | identifiable |
| `fabs_api` | 0.7107 | dimensionless | 0.6169 - 0.826 | identifiable |
| `ftissue_api` | 12.64 | l/min | 9.082 - 19.14 | identifiable |
| `fu_ref_api_m1` | 0.04123 | dimensionless | 0.02905 - 0.05499 | identifiable |
| `fu_ref_api_m7` | 0.001288 | dimensionless | open - open | non_identifiable |
| `ka_api` | 2.629 | 1/hr | 1.841 - 3.829 | identifiable |

### Goodness of fit

<figure class="release-figure" data-figure="fit/PK_20261209_022217__2152a/plots/goodness_of_fit" data-figure-spec-src="fit/PK_20261209_022217__2152a/plots/goodness_of_fit.spec.js"><img src="fit/PK_20261209_022217__2152a/plots/goodness_of_fit.svg" alt="Goodness of fit" loading="lazy"><figcaption>Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel.</figcaption></figure>

### Bland-Altman

<figure class="release-figure" data-figure="fit/PK_20261209_022217__2152a/plots/bland_altman" data-figure-spec-src="fit/PK_20261209_022217__2152a/plots/bland_altman.spec.js"><img src="fit/PK_20261209_022217__2152a/plots/bland_altman.svg" alt="Bland-Altman" loading="lazy"><figcaption>Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel.</figcaption></figure>

### Profile likelihood

<figure class="release-figure" data-figure="fit/PK_20261209_022217__2152a/plots/profiles" data-figure-spec-src="fit/PK_20261209_022217__2152a/plots/profiles.spec.js"><img src="fit/PK_20261209_022217__2152a/plots/profiles.svg" alt="Profile likelihood" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

## PD_20261209_023047__ed100

[Fit report](https://matthiaskoenig.github.io/apixaban-model/fit/PD_20261209_023047__ed100/index.html) · [Methods report (PDF)](https://matthiaskoenig.github.io/apixaban-model/fit/PD_20261209_023047__ed100/report.pdf)

| Parameter | Value | Unit | Confidence interval | Identifiability |
| --- | --- | --- | --- | --- |
| `COAG__EC50_api_aPTT` | 0.000741 | mmol/l | 0.0003359 - 0.002121 | identifiable |
| `COAG__EC50_api_mPT` | 0.001954 | mmol/l | 0.000643 - 0.004023 | identifiable |
| `COAG__Emax_aPTT` | 0.3633 | dimensionless | 0.2353 - 0.7451 | identifiable |
| `COAG__Emax_mPT` | 6.12 | dimensionless | 2.836 - open | non_identifiable_upper |
| `COAG__antiXa_gram_slope` | 4.279e+05 | ng/ml/(mmol/l) | 3.791e+05 - 4.764e+05 | identifiable |
| `COAG__antiXa_slope` | 5400 | 1/ml/(mmol/l) | 4999 - 5802 | identifiable |
| `COAG__slope_api_INR` | 481.2 | 1/(mmol/l) | 428.3 - 533.8 | identifiable |
| `COAG__slope_api_PT` | 967 | 1/(mmol/l) | open - 3646 | non_identifiable_lower |

### Waterfall

<figure class="release-figure" data-figure="fit/PD_20261209_023047__ed100/plots/waterfall" data-figure-spec-src="fit/PD_20261209_023047__ed100/plots/waterfall.spec.js"><img src="fit/PD_20261209_023047__ed100/plots/waterfall.svg" alt="Waterfall" loading="lazy"><figcaption>Cost of the optimization runs, ordered.</figcaption></figure>

### Goodness of fit

<figure class="release-figure" data-figure="fit/PD_20261209_023047__ed100/plots/goodness_of_fit" data-figure-spec-src="fit/PD_20261209_023047__ed100/plots/goodness_of_fit.spec.js"><img src="fit/PD_20261209_023047__ed100/plots/goodness_of_fit.svg" alt="Goodness of fit" loading="lazy"><figcaption>Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel.</figcaption></figure>

### Bland-Altman

<figure class="release-figure" data-figure="fit/PD_20261209_023047__ed100/plots/bland_altman" data-figure-spec-src="fit/PD_20261209_023047__ed100/plots/bland_altman.spec.js"><img src="fit/PD_20261209_023047__ed100/plots/bland_altman.svg" alt="Bland-Altman" loading="lazy"><figcaption>Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel.</figcaption></figure>

### Profile likelihood

<figure class="release-figure" data-figure="fit/PD_20261209_023047__ed100/plots/profiles" data-figure-spec-src="fit/PD_20261209_023047__ed100/plots/profiles.spec.js"><img src="fit/PD_20261209_023047__ed100/plots/profiles.svg" alt="Profile likelihood" loading="lazy"><figcaption>Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval.</figcaption></figure>

<script src="figures.js" defer></script>
