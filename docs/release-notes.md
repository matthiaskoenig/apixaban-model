# Release notes

## Release notes for apixaban-model 0.9.0

Made from pkdb_models 2302502652 with pkpdsim 0.67.0.

App: <https://matthiaskoenig.github.io/apixaban-model/apixaban_app.html>

This release adds the figures of the apixaban manuscript and the pages of the questions of the model to the app, and runs the model on the engine core of sbmlsim with refitted parameters. The model is described in the preprint doi:10.20944/preprints202605.0249.v1, which the models now name.

**The figures of the manuscript.** The action `manuscript` (`run_simulation pkdb_models.models.apixaban --action manuscript`) draws figures 1 to 7 of the preprint with the current model, and the site of the release shows them on the page Manuscript figures. Figure 1 is the interactive whole-body model; figures 2 to 7 are the scans of the dose, the pharmacodynamics, the renal function, the Child-Pugh severity, the food and the body weight with the means of the studies and the timecourses of the studies of each question. The caption of every figure states how it differs from the preprint: the drawings of panel A are not reproduced, the dose is scanned up to 50 mg (the largest dose of the studies, the preprint scanned up to 100 mg), the renal function from 0.1 to 2, hepatic impairment by the Child-Pugh severity of the library instead of a cirrhosis degree, and food as the switch from fasted to fed.

**The app.** The app has pages of the questions the model answers: the dose (with the food and the body weight), renal and hepatic impairment, the comedications (CYP3A4 and P-gp), the coagulation readouts, the dosing regimens and the body figure of both builds, on which a click on an organ shows its readouts. The study data of a page are drawn at the state of the knobs their experiment runs, the conditions of the data are offered per build (male and female), and a page can be linked directly (`apixaban_app.html?page=body`).

**The data.** The dose table gave the healthy 5 mg group of Wang2016 the INR, PT and aPTT ratio maxima of its ESRD group; they are now those of the healthy group. The anti-factor Xa maximum of Frost2014 (1.12 IU/ml) stood in the column of the SD and is now its geometric mean. The scans read the geometric means of the dose table, which were left out of the dose figures before.

**The fits.** The PK and the PD were refitted on 2026-12-09 (PK_20261209_022217__2152a, PD_20261209_023047__ed100). The refit of the PK raised the efflux of the mucosa, so the factors of the regional absorption were derived again from Byon2018 (lower ileum 0.149 to 0.159, colon 0.0567 to 0.0596) and the PK fitted to the fixed point (`fabs_api` 0.711, `ka_api` 2.63 1/hr); the PD is fitted on it with the weighted least squares, since an effect can be 0 or negative. A refit of the PK under the log-normal error model is not adopted: it puts `fabs_api` at its upper bound, so the absorbed fraction no longer falls with the dose (see the TODO of the model).

**The sensitivity analysis.** The global sensitivity analysis varies 31 parameters in seven groups (the control, three classes of renal and three Child-Pugh classes of hepatic impairment) as a Latin hypercube with the correlations of its points and as the first order and total indices of a polynomial chaos expansion, in place of the local analysis, FAST and Sobol of the control alone.

**The engine core.** The models are simulated with the engine core of sbmlsim (sbmlsim-core) instead of libroadrunner, in the build of the release as in the app.

**Contexts of use.** The verdicts of the assessment are those of 0.8.0: the doses and the interactions are supported, the renal function and the anti-factor Xa activity not supported, the description of the data and the coagulation have insufficient evidence.

The changes since 0.8.0.

### Core libraries

pkpdsim 0.25.0 → 0.67.0 (latest 5 of 232):

- **The engine is only permissive code.**
- The default app of a model, written by sbmlsim 0.78.0, embeds sbmlsim-web 0.15.0 and ends in the footer of the lab.
- **The form fields of the lobes explorer have an id and a name** (#401).
- **The body of the cardiovascular dashboard starts below its heading** (#401).
- The libsbml document stays bound while its model is read (`accumulating_states` and the tests of the proteins), which crashed a worker of the tests on windows (#400).

sbmlsim 0.23.0 → 0.80.0 (latest 5 of 641):

- A link opens the web app on a page (#985).
- The HTML reports have the icon of sbmlsim (#982).
- sbmlsim-core 0.91.1 (#981, #983, #984).
- A native model calls the functions of mathlib for every non-exact function (0.88.0), so its results equal the ones of `engine.wasm` on every CPU; the results of wasm are unchanged.
- The trust region and the other optimizers test their cost relative to the misfit of the data, and a fit of every parameter with the trust region solves its subproblem in the two-dimensional subspace (0.91.0); the fit fixtures pass unchanged.

sbmlutils 0.17.2 → 0.23.0 (latest 5 of 49):

- **sbmlsim-core 0.82.0 or newer is required**, formerly 0.74.0.
- `jinja2` and `xmltodict` are no longer dependencies (#558).
- **Removed:** `Model.get_json` and the deprecated name `sbmlutils.factory.xmltodict` (#558).
- The citation information carries the release 0.22.0 (#559), and a test of the downloads closes the connections of its responses, so the tests pass with warnings treated as errors.
- Nothing changes in the written SBML or in what is read back.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `markdown-it-py` | 4.2.0 | 4.3.0 |
| `numpy` | 2.5.4 | 2.5.5 |
| `pandas` | 3.1.0 | 3.1.2 |
| `petab` | 0.10.0 | 0.11.0 |
| `pkpdsim` | 0.25.0 | 0.67.0 |
| `pkpdutils` | 1.4.0 | 2.0.2 |
| `pymetadata` | 0.8.3 | 0.10.0 |
| `python-libsbml` | 5.21.2 | 5.22.0 |
| `sbmlsim` | 0.23.0 | 0.80.0 |
| `sbmlsim-core` | - | 0.92.1 |
| `sbmlutils` | 0.17.2 | 0.23.0 |
| `typst` | 0.15.0 | 0.15.2 |
| `xarray` | 2026.9.0 | 2026.12.0 |

39 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `certifi` | 2026.10.23 | - |
| `charset-normalizer` | 3.5.2 | - |
| `click` | 8.5.0 | 8.5.1 |
| `cloudpickle` | 3.1.2 | 3.1.3 |
| `cycler` | 0.12.1 | - |
| `deepmerge` | 4.0.0 | - |
| `dill` | 0.4.1 | - |
| `fonttools` | 4.68.0 | - |
| `h5netcdf` | 1.8.2 | 1.8.3 |
| `httpcore2` | 2.16.0 | 2.18.1 |
| `httpx2` | 2.16.0 | 2.18.1 |
| `kiwisolver` | 1.5.1 | - |
| `libroadrunner` | 2.11.1.dev670 | - |
| `markdown` | 3.11.2 | 3.11.3 |
| `markdown-it-py` | 4.2.0 | 4.3.0 |
| `matplotlib` | 3.11.2 | - |
| `multiprocess` | 0.70.19 | - |
| `narwhals` | 2.28.0 | 2.29.0 |
| `numpy` | 2.5.4 | 2.5.5 |
| `packaging` | 26.3 | 26.4 |
| `pandas` | 3.1.0 | 3.1.2 |
| `petab` | 0.10.0 | 0.11.0 |
| `pkdb` | 0.12.19 | 0.12.20 |
| `pkpdsim` | 0.25.0 | 0.67.0 |
| `pkpdutils` | 1.4.0 | 2.0.2 |
| `pkpdutils-core` | - | 0.8.0 |
| `platformdirs` | 4.14.3 | 4.14.8 |
| `pydantic` | 2.14.2 | 2.14.4 |
| `pydantic-core` | 2.50.2 | 2.50.5 |
| `pymdown-extensions` | 12.3 | 13.1.2 |
| `pymetadata` | 0.8.3 | 0.10.0 |
| `pymetadata-core` | - | 0.5.0 |
| `pyparsing` | 3.3.3 | - |
| `python-libsbml` | 5.21.2 | 5.22.0 |
| `pyyaml` | 6.0.3 | 6.0.4 |
| `requests` | 2.34.2 | - |
| `salib` | 1.6.0 | - |
| `sbmlmath` | 0.4.1 | 0.6.0 |
| `sbmlode` | 0.3.2 | - |
| `sbmlsim` | 0.23.0 | 0.80.0 |
| `sbmlsim-core` | - | 0.92.1 |
| `sbmlutils` | 0.17.2 | 0.23.0 |
| `seaborn` | 0.13.2 | - |
| `simrun` | - | 0.7.0 |
| `threadpoolctl` | 3.7.0 | 3.8.0 |
| `typing-inspection` | 0.4.4 | 0.4.5 |
| `typst` | 0.15.0 | 0.15.2 |
| `urllib3` | 2.8.0 | - |
| `xarray` | 2026.9.0 | 2026.12.0 |
| `xmltodict` | 1.0.4 | - |
| `zensical` | 0.0.74 | 0.1.3 |
| `zensical-ui` | 0.0.41 | 0.0.43 |

</details>

### Data

No changes.

### Analysis

#### Models

- `apixaban_body.xml`: added 5 parameters; changed values `D50_dis_api` 9.0956 → 9.5035, `Ka_dis_api` 1.08229 → 1.02087, `Kp_api` 0.226161 → 0.224903, `f_ka_colon_api` 0.0567 → 0.0596, `f_ka_ile2_api` 0.149 → 0.159, `fabs_api` 0.682971 → 0.710699, `ftissue_api` 12.9389 → 12.6366, `fu_ref_api_m1` 0.0417292 → 0.041226, `fu_ref_api_m7` 0.001285 → 0.00128846, `ka_api` 2.77586 → 2.62943
- `apixaban_body_female.xml`: added 5 parameters; changed values `D50_dis_api` 9.0956 → 9.5035, `Ka_dis_api` 1.08229 → 1.02087, `Kp_api` 0.226161 → 0.224903, `f_ka_colon_api` 0.0567 → 0.0596, `f_ka_ile2_api` 0.149 → 0.159, `fabs_api` 0.682971 → 0.710699, `ftissue_api` 12.9389 → 12.6366, `fu_ref_api_m1` 0.0417292 → 0.041226, `fu_ref_api_m7` 0.001285 → 0.00128846, `ka_api` 2.77586 → 2.62943
- `apixaban_body_female_flat.xml`: added 5 parameters; changed values `COAG__EC50_api_aPTT` 0.00072065 → 0.000740971, `COAG__EC50_api_mPT` 0.0019122 → 0.00195392, `COAG__Emax_aPTT` 0.359659 → 0.363299, `COAG__Emax_mPT` 6.05369 → 6.11997, `COAG__antiXa_gram_slope` 430017 → 427921, `COAG__antiXa_slope` 5429.39 → 5399.68, `COAG__slope_api_INR` 485.386 → 481.216, `COAG__slope_api_PT` 974.832 → 966.973, `D50_dis_api` 9.0956 → 9.5035, `GU__APISEC_k` 0.269457 → 0.305389, `Ka_dis_api` 1.08229 → 1.02087, `Kp_api` 0.226161 → 0.224903, `LI__API2M_k` 0.0787734 → 0.0764109, `LI__M1EXBI_k` 0.0372352 → 0.0372603, `LI__M22M1_k` 0.00568318 → 0.00573027, `LI__M7EXBI_k` 0.132284 → 0.132276, `f_ka_colon_api` 0.0567 → 0.0596, `f_ka_ile2_api` 0.149 → 0.159, `fabs_api` 0.682971 → 0.710699, `ftissue_api` 12.9389 → 12.6366, `fu_ref_api_m1` 0.0417292 → 0.041226, `fu_ref_api_m7` 0.001285 → 0.00128846, `ka_api` 2.77586 → 2.62943
- `apixaban_body_flat.xml`: added 5 parameters; changed values `COAG__EC50_api_aPTT` 0.00072065 → 0.000740971, `COAG__EC50_api_mPT` 0.0019122 → 0.00195392, `COAG__Emax_aPTT` 0.359659 → 0.363299, `COAG__Emax_mPT` 6.05369 → 6.11997, `COAG__antiXa_gram_slope` 430017 → 427921, `COAG__antiXa_slope` 5429.39 → 5399.68, `COAG__slope_api_INR` 485.386 → 481.216, `COAG__slope_api_PT` 974.832 → 966.973, `D50_dis_api` 9.0956 → 9.5035, `GU__APISEC_k` 0.269457 → 0.305389, `Ka_dis_api` 1.08229 → 1.02087, `Kp_api` 0.226161 → 0.224903, `LI__API2M_k` 0.0787734 → 0.0764109, `LI__M1EXBI_k` 0.0372352 → 0.0372603, `LI__M22M1_k` 0.00568318 → 0.00573027, `LI__M7EXBI_k` 0.132284 → 0.132276, `f_ka_colon_api` 0.0567 → 0.0596, `f_ka_ile2_api` 0.149 → 0.159, `fabs_api` 0.682971 → 0.710699, `ftissue_api` 12.9389 → 12.6366, `fu_ref_api_m1` 0.0417292 → 0.041226, `fu_ref_api_m7` 0.001285 → 0.00128846, `ka_api` 2.77586 → 2.62943

#### Experiments

- Added: `Fig2DoseDependency`, `Fig3Pharmacodynamics`, `Fig4RenalImpairment`, `Fig5HepaticImpairment`, `Fig6Food`, `Fig7BodyWeight`
- Changed figures: `Abdollahizad2025`, `Bashir2018`, `Chang2016`, `Cui2013`, `DoseDependencyExperiment`, `Frost2013`, `Frost2013a`, `Frost2014`, `Frost2014a`, `Frost2015`, `Frost2015a`, `Frost2015b`, `Frost2017`, `Frost2018`, `Frost2021`, `Frost2021a`, `Garonzik2019`, `Jeong2019`, `Kreutz2017`, `Lenard2024`, `Lenard2025`, `Leong2024`, `Metze2021`, `Mikus2019`, `Raghavan2009`, `Rohr2024`, `Shaikh2021`, `Song2015`, `Song2016`, `Tirona2018`, `Upreti2013`, `Upreti2013a`, `Vakkalagadda2016`, `VandenBosch2021`, `Wang2014`, `Wang2016`
- Changed simulations: `ApixabanParameterScan`

#### Fits

- `PD`: `PD_20261104_193909__02221` → `PD_20261209_023047__ed100`, moved `COAG__EC50_api_aPTT` 0.00072065 → 0.000740971, `COAG__EC50_api_mPT` 0.0019122 → 0.00195392, `COAG__Emax_aPTT` 0.359659 → 0.363299, `COAG__Emax_mPT` 6.05369 → 6.11997, `COAG__antiXa_gram_slope` 430017 → 427921, `COAG__antiXa_slope` 5429.39 → 5399.68, `COAG__slope_api_INR` 485.386 → 481.216, `COAG__slope_api_PT` 974.832 → 966.973
- `PK`: `PK_20261031_104725__64222` → `PK_20261209_022217__2152a`, moved `D50_dis_api` 9.0956 → 9.5035, `GU__APISEC_k` 0.269457 → 0.305389, `Ka_dis_api` 1.08229 → 1.02087, `Kp_api` 0.226161 → 0.224903, `LI__API2M_k` 0.0787734 → 0.0764109, `LI__M1EXBI_k` 0.0372352 → 0.0372603, `LI__M22M1_k` 0.00568318 → 0.00573027, `LI__M7EXBI_k` 0.132284 → 0.132276, `fabs_api` 0.682971 → 0.710699, `ftissue_api` 12.9389 → 12.6366, `fu_ref_api_m1` 0.0417292 → 0.041226, `fu_ref_api_m7` 0.001285 → 0.00128846, `ka_api` 2.77586 → 2.62943

## Release notes for apixaban-model 0.8.0

Made from pkdb_models a509edcd58 with pkpdsim 0.25.0.

The changes since 0.7.0.

### Core libraries

pkpdsim 0.11.0 → 0.25.0 (latest 5 of 169):

- **The option `--progress` says how the progress of the runs of a command is shown** ([#190](https://github.com/matthiaskoenig/pkpdsim/pull/190)).
- `sbmlsim>=0.23.0`, which carries `sbmlsim.progress`, the progress of the long runs, and writes the uniform of the bounds for a parameter whose standard error covers them, so a model with a rank deficient Fisher information can be built.
- **The models of the library compile at `O0`** ([#187](https://github.com/matthiaskoenig/pkpdsim/pull/187)).
- **Every action of the workflows is pinned by the commit of its release** ([#187](https://github.com/matthiaskoenig/pkpdsim/pull/187)), with the version in the comment next to it: a tag and a branch move, and the release job of `ci-cd.yml` carries the identity of the trusted publisher of PyPI (`id-token: write`) and may create a release (`contents: write`), so a tag moved under it would hand both to whoever moved it.
- **The text of a definition cannot leave the attribute of an SVG node or the `<script>` block of an interactive figure** ([#187](https://github.com/matthiaskoenig/pkpdsim/pull/187)).

sbmlsim 0.13.0 → 0.23.0 (latest 5 of 106):

- **One progress report for the long runs** ([#509](https://github.com/matthiaskoenig/sbmlsim/pull/509)).
- **The workers of a fit report to the reporter of the parent** ([#510](https://github.com/matthiaskoenig/sbmlsim/pull/510)).
- **The README and the site of a release show the diagrams of the models** ([#513](https://github.com/matthiaskoenig/sbmlsim/pull/513)).
- **A standard error which covers the bounds of a parameter is a uniform** ([#512](https://github.com/matthiaskoenig/sbmlsim/pull/512)).
- **The pool of a fit is stopped and its forwarding thread closed**.

sbmlutils 0.17.0 → 0.17.2 (latest 5 of 12):

- `flatten_sbml` and `flatten_sbml_doc` no longer validate the comp model unless asked.
- a document with errors from reading it is refused before the flattening, and an error which libsbml's converter only logs, e.g. a replaced element, port or deletion it cannot resolve, now fails the flattening instead of being dropped in silence (#522)
- `ValidationOptions(comp_flat_model=False)` skips the check of the flat model when a comp document is validated: libsbml flattens a copy of a comp document and checks the flat model (`CompFlatModelNotValid`), which a workflow that flattens the model and validates the flat model anyway does twice.
- the rest of the validation time of a comp model with many model definitions is libsbml checking every model definition in a copy of the whole document, which is quadratic in their number, reported as [sbmlteam/libsbml#505](https://github.com/sbmlteam/libsbml/issues/505)
- `requests>=2.33.0` instead of `requests>=2.32.4`: requests before 2.33.0 extracts a file of a zip archive in `extract_zipped_paths` to a predictable path in the temporary directory and reuses a file which already exists there (GHSA-gc5v-m9x4-r6x2, CVE-2026-25645).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.11.0 | 2.11.1.dev670 |
| `numpy` | 2.5.3 | 2.5.4 |
| `pandas` | 3.0.6 | 3.1.0 |
| `petab` | 0.9.0 | 0.10.0 |
| `pillow` | 12.3.0 | 13.0.0 |
| `pint` | 0.26.1 | 0.26.2 |
| `pkpdsim` | 0.11.0 | 0.25.0 |
| `pkpdutils` | 1.3.0 | 1.4.0 |
| `pymetadata` | 0.8.1 | 0.8.3 |
| `sbmlode` | 0.3.0 | 0.3.2 |
| `sbmlsim` | 0.13.0 | 0.23.0 |
| `sbmlutils` | 0.17.0 | 0.17.2 |

36 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `antimony` | 3.1.3 | 3.3.0 |
| `anyio` | - | 4.16.0 |
| `backoff` | 2.2.1 | - |
| `certifi` | 2026.10.19 | 2026.10.23 |
| `chardet` | 7.6.0 | - |
| `colorbrewer` | 0.3 | - |
| `colour` | 0.1.5 | - |
| `decorator` | 5.3.1 | - |
| `deepmerge` | 3.0.1 | 4.0.0 |
| `fastexcel` | - | 0.21.0 |
| `fonttools` | 4.66.1 | 4.68.0 |
| `h11` | - | 0.16.0 |
| `h5netcdf` | 1.8.1 | 1.8.2 |
| `hdf5plugin` | - | 7.1.0 |
| `httpcore2` | - | 2.16.0 |
| `httpx2` | - | 2.16.0 |
| `httpx2-jsfetch` | - | 1.0 |
| `igraph` | 1.0.0 | - |
| `libroadrunner` | 2.11.0 | 2.11.1.dev670 |
| `markdown` | 3.11 | 3.11.2 |
| `narwhals` | 2.26.0 | 2.28.0 |
| `networkx` | 3.7 | - |
| `numpy` | 2.5.3 | 2.5.4 |
| `pandas` | 3.0.6 | 3.1.0 |
| `petab` | 0.9.0 | 0.10.0 |
| `pillow` | 12.3.0 | 13.0.0 |
| `pint` | 0.26.1 | 0.26.2 |
| `pkdb` | - | 0.12.19 |
| `pkpdsim` | 0.11.0 | 0.25.0 |
| `pkpdutils` | 1.3.0 | 1.4.0 |
| `platformdirs` | 4.12.4 | 4.14.3 |
| `polars` | - | 1.44.2 |
| `polars-runtime-32` | - | 1.44.2 |
| `py4cytoscape` | 1.13.0 | - |
| `pydantic` | 2.14.1 | 2.14.2 |
| `pydantic-core` | 2.50.1 | 2.50.2 |
| `pymdown-extensions` | 12.1 | 12.3 |
| `pymetadata` | 0.8.1 | 0.8.3 |
| `python-dateutil` | 2.9.0.post0 | 4.0.0 |
| `sbmlode` | 0.3.0 | 0.3.2 |
| `sbmlsim` | 0.13.0 | 0.23.0 |
| `sbmlutils` | 0.17.0 | 0.17.2 |
| `six` | 1.17.0 | - |
| `texttable` | 1.7.0 | - |
| `truststore` | - | 0.10.5 |
| `tzdata` | 2026.5 | 2026.6 |
| `zensical` | 0.0.70 | 0.0.74 |
| `zensical-ui` | - | 0.0.41 |

</details>

### Data

- Changed: `apixaban/Abdollahizad2025`, `apixaban/Bashir2018`, `apixaban/Chang2016`, `apixaban/Cui2013`, `apixaban/Frost2013`, `apixaban/Frost2013a`, `apixaban/Frost2014`, `apixaban/Frost2014a`, `apixaban/Frost2015`, `apixaban/Frost2015a`, `apixaban/Frost2015b`, `apixaban/Frost2017`, `apixaban/Frost2018`, `apixaban/Frost2021`, `apixaban/Frost2021a`, `apixaban/Garonzik2019`, `apixaban/Jeong2019`, `apixaban/Kreutz2017`, `apixaban/Leong2024`, `apixaban/Raghavan2009`, `apixaban/Shaikh2021`, `apixaban/Song2015`, `apixaban/Song2016`, `apixaban/Tirona2018`, `apixaban/Upreti2013`, `apixaban/Upreti2013a`, `apixaban/Vakkalagadda2016`, `apixaban/VandenBosch2021`, `apixaban/Wang2014`, `apixaban/Wang2016`, `edoxaban/Lenard2024`, `edoxaban/Lenard2025`, `edoxaban/Metze2021`, `edoxaban/Mikus2019`, `edoxaban/Rohr2024`

### Analysis

#### Models

- `apixaban_body.xml`: added 19 species, 1 reaction, 323 parameters; removed 34 species, 45 reactions, 62 parameters; changed values `BW` 75 → 73, `BW_ref` 75 → 73, `HEIGHT` 170 → 176, `HEIGHT_ref` 170 → 176, `Kp_api` 1.39939 → 0.226161, `ftissue_api` 4.89532 → 12.9389
- `apixaban_body_female.xml`: new, 24 species, 1 reaction, 356 parameters
- `apixaban_body_female_flat.xml`: new, 170 species, 312 reactions, 510 parameters
- `apixaban_body_flat.xml`: added 165 species, 308 reactions, 473 parameters; removed 44 species, 66 reactions, 81 parameters; changed values `BW` 75 → 73, `BW_ref` 75 → 73, `GU__APISEC_k` 0.426931 → 0.269457, `HEIGHT` 170 → 176, `HEIGHT_ref` 170 → 176, `Kp_api` 1.39939 → 0.226161, `LI__API2M_k` 0.0875891 → 0.0787734, `LI__M22M1_k` 0.000493194 → 0.00568318, `ftissue_api` 4.89532 → 12.9389
- `apixaban_coagulation.xml`: removed
- `apixaban_intestine.xml`: removed
- `apixaban_kidney.xml`: removed
- `apixaban_liver.xml`: removed

#### Experiments

No changes.

#### Fits

- `PD`: `PD_20261017_121913__2536d` → `PD_20261104_193909__02221`, moved `COAG__EC50_api_aPTT` none → 0.00072065, `COAG__EC50_api_mPT` none → 0.0019122, `COAG__Emax_aPTT` none → 0.359659, `COAG__Emax_mPT` none → 6.05369, `COAG__antiXa_gram_slope` none → 430017, `COAG__antiXa_slope` none → 5429.39, `COAG__slope_api_INR` none → 485.386, `COAG__slope_api_PT` none → 974.832, `EC50_api_INR` 0.00198645 → none, `EC50_api_PT` 0.000172288 → none, `EC50_api_aPTT` 0.00057679 → none, `EC50_api_mPT` 0.00169467 → none, `Emax_INR` 1.20702 → none, `Emax_PT` 0.299362 → none, `Emax_aPTT` 0.308174 → none, `Emax_mPT` 5.30233 → none, `antiXa_gram_slope` 420606 → none, `antiXa_slope` 5728.15 → none
- `PK`: `PK_20261017_103232__85dfa` → `PK_20261031_104725__64222`, moved `D50_dis_api` none → 9.0956, `GU__APIABS_k` 0.0185164 → none, `GU__APISEC_k` 0.426931 → 0.269457, `GU__Ka_dis_api` 1.6299 → none, `GU__Ka_sol_api` 6.40581 → none, `GU__PODOSE_50` 5.74096 → none, `GU__SITRANS_k` 0.00735101 → none, `KI__APIEX_f` 1.01497 → none, `KI__M1EX_f` 0.0459801 → none, `KI__M7EX_f` 0.0141866 → none, `Ka_dis_api` none → 1.08229, `Kp_api` 1.39939 → 0.226161, `LI__API2M_k` 0.0875891 → 0.0787734, `LI__M1EXBI_k` none → 0.0372352, `LI__M22M1_k` 0.000493194 → 0.00568318, `LI__M7EXBI_k` none → 0.132284, `LI__MXEXBI_k` 0.002451 → none, `fabs_api` none → 0.682971, `ftissue_api` 4.89532 → 12.9389, `fu_ref_api_m1` none → 0.0417292, `fu_ref_api_m7` none → 0.001285, `ka_api` none → 2.77586

## Release notes for apixaban-model 0.7.0

Made from pkdb_models 3a0b49144b with pkpdsim 0.11.0.

The changes since 0.6.0.

### Core libraries

pkpdsim 0.11.0: not used by the previous release.

sbmlsim 0.4.0 → 0.13.0 (latest 5 of 428):

- **The experiments of a run run in a pool of worker processes** ([#387](https://github.com/matthiaskoenig/sbmlsim/pull/387)).
- **A figure of the serializer is saved without a second drawing** ([#388](https://github.com/matthiaskoenig/sbmlsim/pull/388)).
- **Formulas are parsed without importing the package petab** ([#389](https://github.com/matthiaskoenig/sbmlsim/pull/389)).
- **The points of a PK observable are analysed in padded groups** ([#390](https://github.com/matthiaskoenig/sbmlsim/pull/390)).
- **The derived units of a model are matched without `areIdentical` of libsbml** ([#383](https://github.com/matthiaskoenig/sbmlsim/pull/383)).

sbmlutils 0.9.6 → 0.17.0 (latest 5 of 260):

- `certifi>=2026.10.19` is a dependency: sbmlutils reaches the network through requests, which verifies with the CA bundle of certifi, and certifi 2026.10.19 removes the distrusted emSign root (GHSA-6q48-6c7w-9gw2) (#510)
- continuous integration, the documentation and the release are built with uv 0.13.4, whose bundled CA store removes the emSign root (GHSA-hq85-5cpj-mr62) (#510)
- model creation returns immutable, grouped construction diagnostics separately from the final validation; the opt-in `strict=True` rejects reported input losses, failed checked libSBML operations and undeclared targets of rules and initial assignments before writing, preserving an existing output file; the default continues to create missing target parameters; `ConstructionError` exposes the findings, annotation resources retained verbatim are informational (#509)
- the SBML parser reports grouped known round-trip losses through `Model.preservation_diagnostics`; factory results carry them independently from the construction and validation findings, also after merging models; the opt-in `strict_preservation=True` of parsing or model creation raises `PreservationError`, and a strict write rejects known source losses before touching its destination; default parsing and writing remain permissive (#509)
- `FactoryResult.validation` exposes the validation result of the final file, after annotations; `create_model(raise_on_error=True)` raises on validation errors while leaving the file available for diagnosis (#509)

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.9.2 | 2.11.0 |
| `matplotlib` | 3.10.8 | 3.11.2 |
| `numpy` | 2.4.2 | 2.5.3 |
| `pandas` | 3.0.1 | 3.0.6 |
| `petab` | 0.8.2 | 0.9.0 |
| `pillow` | 12.1.1 | 12.3.0 |
| `pint` | 0.25.2 | 0.26.1 |
| `pkpdsim` | - | 0.11.0 |
| `pkpdutils` | - | 1.3.0 |
| `pymetadata` | 0.5.11 | 0.8.1 |
| `python-libsbml` | 5.21.0 | 5.21.2 |
| `rich` | 14.3.3 | 15.0.0 |
| `sbmlode` | - | 0.3.0 |
| `sbmlsim` | 0.4.0 | 0.13.0 |
| `sbmlutils` | 0.9.6 | 0.17.0 |
| `scikit-learn` | 1.8.0 | 1.9.1 |
| `scipy` | 1.17.1 | 1.18.1 |
| `typst` | 0.14.8 | 0.15.0 |
| `xarray` | 2026.2.0 | 2026.9.0 |

97 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `altair` | 6.0.0 | - |
| `annotated-doc` | 0.0.4 | - |
| `annotated-types` | 0.7.0 | 0.8.0 |
| `antimony` | 3.1.1 | 3.1.3 |
| `anyio` | 4.12.1 | - |
| `asttokens` | 3.0.1 | - |
| `attrs` | 25.4.0 | 26.1.0 |
| `bottleneck` | 1.6.0 | - |
| `certifi` | 2026.2.25 | 2026.10.19 |
| `cffi` | 2.0.0 | - |
| `chardet` | 5.2.0 | 7.6.0 |
| `charset-normalizer` | 3.4.4 | 3.5.2 |
| `click` | 8.3.1 | 8.5.0 |
| `cloudpickle` | - | 3.1.2 |
| `coloredlogs` | 15.0.1 | - |
| `contourpy` | 1.3.3 | 1.4.0 |
| `cryptography` | 46.0.5 | - |
| `decorator` | 5.2.1 | 5.3.1 |
| `deepmerge` | - | 3.0.1 |
| `depinfo` | 2.2.0 | - |
| `elementpath` | 5.1.1 | - |
| `executing` | 2.2.1 | - |
| `fastapi` | 0.135.1 | - |
| `fastobo` | 0.14.1 | - |
| `fonttools` | 4.61.1 | 4.66.1 |
| `google-auth` | 2.48.0 | - |
| `google-auth-oauthlib` | 1.3.0 | - |
| `gspread` | 5.12.4 | - |
| `gspread-pandas` | 3.3.0 | - |
| `h11` | 0.16.0 | - |
| `h5netcdf` | - | 1.8.1 |
| `h5py` | - | 3.16.0 |
| `humanfriendly` | 10.0 | - |
| `idna` | 3.11 | 3.20 |
| `ipython` | 9.11.0 | - |
| `ipython-pygments-lexers` | 1.1.1 | - |
| `jedi` | 0.19.2 | - |
| `joblib` | 1.5.3 | 1.6.0 |
| `kiwisolver` | 1.4.9 | 1.5.1 |
| `latex2mathml` | - | 3.81.1 |
| `libroadrunner` | 2.9.2 | 2.11.0 |
| `lxml` | 6.0.2 | 6.1.3 |
| `markdown` | - | 3.11 |
| `markdown-it-py` | 4.0.0 | 4.2.0 |
| `markupsafe` | 3.0.3 | 3.0.4 |
| `matplotlib` | 3.10.8 | 3.11.2 |
| `matplotlib-inline` | 0.2.1 | - |
| `narwhals` | 2.17.0 | 2.26.0 |
| `networkx` | 3.6.1 | 3.7 |
| `numpy` | 2.4.2 | 2.5.3 |
| `oauthlib` | 3.3.1 | - |
| `packaging` | 26.0 | 26.3 |
| `pandas` | 3.0.1 | 3.0.6 |
| `parso` | 0.8.6 | - |
| `pathspec` | - | 1.1.1 |
| `patsy` | 1.0.2 | - |
| `petab` | 0.8.2 | 0.9.0 |
| `pexpect` | 4.9.0 | - |
| `pillow` | 12.1.1 | 12.3.0 |
| `pint` | 0.25.2 | 0.26.1 |
| `pkdb-analysis` | 0.3.1 | - |
| `pkpdsim` | - | 0.11.0 |
| `pkpdutils` | - | 1.3.0 |
| `platformdirs` | 4.9.2 | 4.12.4 |
| `plotly` | 6.6.0 | - |
| `prompt-toolkit` | 3.0.52 | - |
| `pronto` | 2.7.3 | - |
| `psutil` | 7.2.2 | - |
| `ptyprocess` | 0.7.0 | - |
| `pure-eval` | 0.2.3 | - |
| `pyasn1` | 0.6.2 | - |
| `pyasn1-modules` | 0.4.2 | - |
| `pycparser` | 3.0 | - |
| `pydantic` | 2.12.5 | 2.14.1 |
| `pydantic-core` | 2.41.5 | 2.50.1 |
| `pydoe` | 0.9.7 | - |
| `pygments` | 2.19.2 | 2.21.0 |
| `pymdown-extensions` | - | 12.1 |
| `pymetadata` | 0.5.11 | 0.8.1 |
| `pyparsing` | 3.3.2 | 3.3.3 |
| `pyreadline3` | 3.5.4 | - |
| `python-libnuml` | 1.1.7 | - |
| `python-libsbml` | 5.21.0 | 5.21.2 |
| `python-libsedml` | 2.0.33 | - |
| `python-multipart` | 0.0.22 | - |
| `requests` | 2.32.5 | 2.34.2 |
| `requests-oauthlib` | 2.0.0 | - |
| `rich` | 14.3.3 | 15.0.0 |
| `rpds-py` | 0.30.0 | 2026.9.1 |
| `rsa` | 4.9.1 | - |
| `salib` | 1.5.2 | 1.6.0 |
| `sbmlmath` | - | 0.4.1 |
| `sbmlode` | - | 0.3.0 |
| `sbmlsim` | 0.4.0 | 0.13.0 |
| `sbmlutils` | 0.9.6 | 0.17.0 |
| `scikit-learn` | 1.8.0 | 1.9.1 |
| `scipy` | 1.17.1 | 1.18.1 |
| `setproctitle` | 1.3.7 | - |
| `setuptools` | 82.0.0 | - |
| `stack-data` | 0.6.3 | - |
| `starlette` | 0.52.1 | - |
| `statsmodels` | 0.14.6 | - |
| `threadpoolctl` | 3.6.0 | 3.7.0 |
| `tomli` | - | 2.5.0 |
| `traitlets` | 5.14.3 | - |
| `typing-extensions` | 4.15.0 | 4.16.0 |
| `typing-inspection` | 0.4.2 | 0.4.4 |
| `typst` | 0.14.8 | 0.15.0 |
| `tzdata` | 2025.3 | 2026.5 |
| `urllib3` | 2.6.3 | 2.8.0 |
| `uvicorn` | 0.41.0 | - |
| `wcwidth` | 0.6.0 | - |
| `xarray` | 2026.2.0 | 2026.9.0 |
| `xlsxwriter` | 3.2.9 | - |
| `xmlschema` | 4.3.1 | - |
| `zensical` | - | 0.0.70 |

</details>

### Data

- Changed: `apixaban/Abdollahizad2025`, `apixaban/Bashir2018`, `apixaban/Chang2016`, `apixaban/Cui2013`, `apixaban/Frost2013a`, `apixaban/Frost2014`, `apixaban/Frost2014a`, `apixaban/Frost2015`, `apixaban/Frost2015a`, `apixaban/Frost2017`, `apixaban/Frost2018`, `apixaban/Frost2021`, `apixaban/Frost2021a`, `apixaban/Jeong2019`, `apixaban/Kreutz2017`, `apixaban/Leong2024`, `apixaban/Raghavan2009`, `apixaban/Shaikh2021`, `apixaban/Song2015`, `apixaban/Song2016`, `apixaban/Tirona2018`, `apixaban/Upreti2013`, `apixaban/Upreti2013a`, `apixaban/Vakkalagadda2016`, `apixaban/Wang2014`, `apixaban/Wang2016`, `edoxaban/Lenard2024`, `edoxaban/Lenard2025`, `edoxaban/Metze2021`, `edoxaban/Mikus2019`, `edoxaban/Rohr2024`

### Analysis

#### Models

- `apixaban_body.xml`: added 5 parameters; removed 3 parameters; changed values `EC50_api_INR` 0.000194072 → 0.00198645, `EC50_api_PT` 0.00018436 → 0.000172288, `EC50_api_aPTT` 0.000152897 → 0.00057679, `EC50_api_mPT` 5.59339e-05 → 0.00169467, `Emax_INR` 1.03956 → 1.20702, `Emax_PT` 1.65872 → 0.299362, `Emax_aPTT` 0.583198 → 0.308174, `Emax_mPT` 2.02192 → 5.30233, `Kp_api` 1.8291 → 1.39939, `ftissue_api` 0.196113 → 4.89532
- `apixaban_body_flat.xml`: added 4 species, 8 reactions, 21 parameters; removed 3 species, 5 reactions, 20 parameters; changed values `EC50_api_INR` 0.000194072 → 0.00198645, `EC50_api_PT` 0.00018436 → 0.000172288, `EC50_api_aPTT` 0.000152897 → 0.00057679, `EC50_api_mPT` 5.59339e-05 → 0.00169467, `Emax_INR` 1.03956 → 1.20702, `Emax_PT` 1.65872 → 0.299362, `Emax_aPTT` 0.583198 → 0.308174, `Emax_mPT` 2.02192 → 5.30233, `GU__Ka_dis_api` 0.190479 → 1.6299, `Kp_api` 1.8291 → 1.39939, `LI__MXEXBI_k` 0.0106847 → 0.002451, `ftissue_api` 0.196113 → 4.89532
- `apixaban_coagulation.xml`: added 2 parameters; removed 4 parameters; changed values `EC50_api_INR` 0.000194072 → 0.00198645, `EC50_api_PT` 0.00018436 → 0.000172288, `EC50_api_aPTT` 0.000152897 → 0.00057679, `EC50_api_mPT` 5.59339e-05 → 0.00169467, `Emax_INR` 1.03956 → 1.20702, `Emax_PT` 1.65872 → 0.299362, `Emax_aPTT` 0.583198 → 0.308174, `Emax_mPT` 2.02192 → 5.30233
- `apixaban_intestine.xml`: added 4 species, 8 reactions, 8 parameters; removed 2 reactions, 6 parameters; changed values `Ka_dis_api` 0.190479 → 1.6299
- `apixaban_kidney.xml`: added 5 parameters; removed 7 parameters
- `apixaban_liver.xml`: added 4 parameters; removed 3 species, 3 reactions, 4 parameters; changed values `MXEXBI_k` 0.0106847 → 0.002451

#### Experiments

- Added: `Abdollahizad2025`, `ApixabanParameterScan`, `Bashir2018`, `Chang2016`, `Cui2013`, `DoseDependencyExperiment`, `Frost2013`, `Frost2013a`, `Frost2014`, `Frost2014a`, `Frost2015`, `Frost2015a`, `Frost2015b`, `Frost2017`, `Frost2018`, `Frost2021`, `Frost2021a`, `Garonzik2019`, `Jeong2019`, `Kreutz2017`, `Lenard2024`, `Lenard2025`, `Leong2024`, `Metze2021`, `Mikus2019`, `Raghavan2009`, `Rohr2024`, `Shaikh2021`, `Song2015`, `Song2016`, `Tirona2018`, `Upreti2013`, `Upreti2013a`, `Vakkalagadda2016`, `VandenBosch2021`, `Wang2014`, `Wang2016`

#### Fits

- `PD`: `PD_20261017_121913__2536d`, no fit record in the previous release
- `PK`: `PK_20261017_103232__85dfa`, no fit record in the previous release

## Release notes for apixaban-model v0.6.0

We are pleased to release a new version of the apixaban-model including the 
following changes:

- changes for preprint

Your apixaban-model team

## Release notes for apixaban-model v0.5.1

We are pleased to release a new version of the apixaban-model including the 
following changes:

- zenodo integration

Your apixaban-model team

## Release notes for apixaban-model v0.5.0

We are pleased to release a new version of the apixaban-model including the 
following changes:

- initial model release

Your apixaban-model team

