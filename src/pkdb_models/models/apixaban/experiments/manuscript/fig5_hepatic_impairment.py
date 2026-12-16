"""Figure 5: the effect of hepatic impairment on apixaban.

B: the AUC, Cmax, tmax and half-life of apixaban and the maximal INR, PT and
aPTT relative to their baselines and the maximal anti-factor Xa activity after
a single oral dose of 5 mg over the Child-Pugh severity of cirrhosis of the
model (`CP_severity`, 0 healthy to Child-Pugh C, the colours of the classes of
pkpdsim at their severities), with the means of Frost2021a at the severity of
its classes. C: Frost2021a, 5 mg in healthy subjects and in mild (Child-Pugh
A) and moderate (Child-Pugh B) hepatic impairment, the simulations (lines)
with their data (markers): plasma, urine, the relative changes of the INR and
the aPTT, the anti-factor Xa activity over time and against the plasma
concentration.

Panel A of the preprint, a drawing, is not reproduced. Differences to the
preprint: the model is the current one (the library of pkpdsim, the refits of
2026-12-09); cirrhosis is the Child-Pugh severity of the library (the
preprint scanned a cirrhosis degree of 0 to 0.7), the classes Child-Pugh A and
B are the severities 1 and 2.
"""

from typing import ClassVar

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.experiments.manuscript.base import (
    ManuscriptFigure,
    StudyPanel,
)
from pkdb_models.models.apixaban.experiments.studies import Frost2021a


class Fig5HepaticImpairment(ManuscriptFigure):
    """Figure 5: the scan of the Child-Pugh severity and Frost2021a."""

    figure_id = "Fig5"
    scan_key = "hepatic_scan"
    parameters = (
        "auc_inf_obs",
        "cmax",
        "tmax",
        "thalf",
        "inr_ratiomax",
        "pt_ratiomax",
        "aptt_ratiomax",
        "antixa_activitymax",
    )
    study_panels: ClassVar[tuple[StudyPanel, ...]] = (
        StudyPanel(Frost2021a, "PK", (0,)),
        StudyPanel(Frost2021a, "PK", (1,), legend=False),
        StudyPanel(Frost2021a, "PD", (0, 1, 2), legend=False),
        StudyPanel(Frost2021a, "PD_scatter", (0,), legend_loc="upper left"),
    )


if __name__ == "__main__":
    MODEL.run_experiments(
        Fig5HepaticImpairment, output_dir=Fig5HepaticImpairment.__name__
    )
