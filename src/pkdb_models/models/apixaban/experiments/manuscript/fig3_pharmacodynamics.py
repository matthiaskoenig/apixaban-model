"""Figure 3: the dose dependency of the pharmacodynamics of apixaban.

A: the maximal INR, PT, mPT and aPTT relative to their baselines and the
maximal anti-factor Xa activity after a single oral dose (a tablet, fasted) of
0.5 to 50 mg (5 mg the default), with the means of the studies at their doses
(Frost2013a, Frost2014 and Wang2016, error bars the SD). B: the pharmacodynamics of the studies, the simulations
(lines) with their data (markers): Frost2013, INR, aPTT and mPT after single
oral doses of 0.5 to 50 mg; Frost2018, the relative changes of mPT, aPTT and
INR after 2.5 to 50 mg in Japanese and Caucasian men; Frost2013a, INR, aPTT
and mPT during 10 and 25 mg once daily and 2.5 to 25 mg twice daily for 7
days; Frost2021, mPT after intravenous doses of 0.5 to 5 mg and after 5 mg
intravenous against oral, and the anti-factor Xa activity in IU/ml and in
ng/ml.

Differences to the preprint: the model is the current one (the coagulation
model with the INR and the PT linear in the concentration and the mPT and the
aPTT Emax models, the PD fit of 2026-12-09 on the PK fit of the same day); the
dose is scanned up to 50 mg (the preprint scanned up to 100 mg); panel A shows
the maximal mPT ratio as well; the relative changes of INR, mPT and aPTT
against the plasma concentration of Frost2013 are not shown, the individual
data of that figure are not part of the curated data of the model.
"""

from typing import ClassVar

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.experiments.manuscript.base import (
    ManuscriptFigure,
    StudyPanel,
)
from pkdb_models.models.apixaban.experiments.studies import (
    Frost2013,
    Frost2013a,
    Frost2018,
    Frost2021,
)


class Fig3Pharmacodynamics(ManuscriptFigure):
    """Figure 3: the pharmacodynamics over the scan of the dose and the studies."""

    figure_id = "Fig3"
    scan_key = "dose_scan"
    # the figure of the preprint has no drawing, its parts are A and B
    letters = ("A", "B")
    # the six panels of the pharmacodynamics of a study in a row
    columns = 6
    parameters = (
        "inr_ratiomax",
        "pt_ratiomax",
        "mpt_ratiomax",
        "aptt_ratiomax",
        "antixa_activitymax",
    )
    study_panels: ClassVar[tuple[StudyPanel, ...]] = (
        StudyPanel(Frost2013, "Fig3", (0,)),
        StudyPanel(Frost2013, "Fig3", (1, 2), legend=False),
        StudyPanel(Frost2018, "Fig2", (0,)),
        StudyPanel(Frost2018, "Fig2", (1, 2), legend=False),
        StudyPanel(Frost2018, "Fig2", (3,)),
        StudyPanel(Frost2018, "Fig2", (4, 5), legend=False),
        StudyPanel(Frost2013a, "Fig2", (0,), legend_loc="upper center"),
        StudyPanel(Frost2013a, "Fig2", (1, 2), legend=False),
        StudyPanel(Frost2013a, "Fig2", (3,), legend_loc="upper center"),
        StudyPanel(Frost2013a, "Fig2", (4, 5), legend=False),
        StudyPanel(Frost2021, "FigPD", (0, 1)),
        StudyPanel(Frost2021, "FigPD", (2, 3), legend=False),
    )


if __name__ == "__main__":
    MODEL.run_experiments(
        Fig3Pharmacodynamics, output_dir=Fig3Pharmacodynamics.__name__
    )
