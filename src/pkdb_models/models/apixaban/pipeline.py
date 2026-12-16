r"""The pipeline of the apixaban model: its complete analysis from the adopted fits.

`run_pipeline pkdb_models.models.apixaban` runs the steps side by side, each a
command of pkpdsim in a process of its own, and writes the output of every
step, its time, its CPU time and its peak memory into a folder of the run below
`results/pipeline/` (`pkpdsim.pipeline`):

    run_pipeline pkdb_models.models.apixaban --list
    run_pipeline pkdb_models.models.apixaban
    run_pipeline pkdb_models.models.apixaban --cores 12 --skip uncertainty,vpc
    run_pipeline pkdb_models.models.apixaban --from credibility -r /tmp/apixaban
    run_pipeline pkdb_models.models.apixaban --jobs 1

The analysis starts from the adopted fits (`fits` of the model object) and the
SBML the factory built from them:

1. the 37 simulation experiments,
2. the experiments over 100 draws of the fitted parameters (the bands),
3. the sensitivity analyses (`sensitivity/sensitivity_analysis.py`, sampling and
   the polynomial chaos expansion over the control and the classes of renal
   and hepatic impairment),
4. the assessment of the contexts of use over 128 draws of the fitted
   parameters (`credibility.py`),
5. the visual predictive check with the variability of the subjects,
6. the factory rebuilds the models into the results and compares them with the
   ones of the package,
7. the fit problems as PEtab v2 (`run_petab`): per fit problem the training
   problem, the data the fit optimizes, and the validation problem, the
   validation data at the values of the adopted fit, each with a README of
   what it holds, what it leaves out and what PEtab does not express, into
   `results/petab/<subset>/training` and `.../validation`.

The refits of the PK and the PD problem are no step: every fit runs on the
cluster hu-hpc as one job of its own (`run_fit --slurm`,
`docs/development.md#hpc`), never on the machine of a pipeline. `REFITS` is the
recipe of the adopted fits, which reproduces the adopted records: the PK one
run of least squares from the start of the adopted run (`--start`, the `x0` of
its `optimization_result.json`, written as `fitting/start_PK.json`), the PD 48
runs from samples of the bounds, seed 1234, the profile likelihood and the
Fisher information:

    run_fit pkdb_models.models.apixaban --slurm --subset PK \
        --start pkdb_models/models/apixaban/fitting/start_PK.json \
        --runs 1 --seed 1234
    run_fit pkdb_models.models.apixaban --slurm --subset PD --runs 48 --seed 1234

The PD problem fits the coagulation on the adopted PK, so its refit reproduces
the adopted PD record as long as the PK of the package is the adopted one, and
a refit of the PK which is adopted is followed by one of the PD. Adopting a
refit is a decision of the modeller (`run_fit --adopt`, then `fits` of the
model object and the factory).

Every step writes below `{results}` (the results of the model, `-r` moves them)
and reads only the package (the adopted fits and the SBML), so no step runs
`after` another and the steps run side by side, the longest first, each on the
cores it is given (`cores`, `{cores}` of its arguments and the CPUs its
processes see) within the cores of the run (`--cores`, every CPU available by
default): the points of a sensitivity design run in pools of `{cores}`
processes, the experiments in the pool of the model (a worker per four
experiments, at most the cores of the step; a pool of every CPU is slower for
them, since an experiment runs serially in its worker), and the assessment of
the credibility in a pool of the cores of the step. The cores are the ones of
the steps of the HCTZ pipeline, whose commands and pools are the same, scaled
to this model: its 37 experiments against the 28 of HCTZ, its two fit problems
of 13 and 8 parameters against 22 parameters in two, and the 35672 points of
its sensitivity designs (seven groups over 28 days) against the 12192 of HCTZ,
whose step gets 8 cores here. The memory is the peak of the processes of a step
rounded up (`peak_rss_gb` of the steps side by side on 8 cores, 2026-12-09: the
run over the draws 6.4 GB, the experiments 2.2 GB, every other step 1 GB or
less), and the steps used 1.0 to 5.5 of the cores they are given, so the run
took 5 m 34 s of the 7 m 57 s its steps cost alone; `--jobs 1` runs one step at
a time.
"""

from pathlib import Path

from pkpdsim.pipeline import Pipeline, Step

#: the start of the refit of the PK, the `x0` of the adopted run; an absolute
#: path, so the command of the refit runs from any working directory
START_PK = str(Path(__file__).parent / "fitting" / "start_PK.json")

#: the refits with the recipe of the adopted fits, the options of `run_fit` by
#: fit problem, which runs on hu-hpc as a job of its own and is no step: the PK
#: one run from the start of the adopted run, the PD 48 runs from samples of the
#: bounds
REFITS: dict[str, tuple[str, ...]] = {
    "PK": ("--start", START_PK, "--runs", "1", "--seed", "1234"),
    "PD": ("--runs", "48", "--seed", "1234"),
}

PIPELINE = Pipeline(
    description="The complete analysis of the apixaban model from its adopted fits.",
    steps=(
        Step(
            "sensitivity",
            "run_sensitivity",
            ("--workers", "{cores}", "-o", "{results}/sensitivity"),
            description="the sampling and chaos sensitivity analyses",
            cores=8,
            memory_gb=1,
        ),
        Step(
            "vpc",
            "run_credibility",
            (
                "--variability",
                "--no-verification",
                "-o",
                "{results}/credibility_variability",
            ),
            description="the visual predictive check with the variability, "
            "verified by the step credibility",
            cores=6,
            memory_gb=1,
        ),
        Step(
            "uncertainty",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "--uncertainty",
                "-r",
                "{results}",
            ),
            description="the experiments over 100 draws of the fitted parameters",
            cores=4,
            memory_gb=7,
        ),
        Step(
            "credibility",
            "run_credibility",
            ("--uncertainty", "-o", "{results}/credibility"),
            description="the contexts of use over 128 draws of the fitted parameters",
            cores=4,
            memory_gb=1,
        ),
        Step(
            "simulate",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "-r",
                "{results}",
            ),
            description="the simulation experiments",
            cores=4,
            memory_gb=3,
        ),
        Step(
            "factory",
            "run_simulation",
            ("--action", "factory", "--rebuild", "-r", "{results}"),
            description="the factory rebuilds the models of the package",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "petab",
            "run_petab",
            ("-o", "{results}/petab"),
            description="the training and the validation problems of the fits "
            "as PEtab v2",
            cores=1,
            memory_gb=1,
        ),
    ),
)
