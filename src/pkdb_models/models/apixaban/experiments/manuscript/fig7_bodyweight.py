"""Figure 7: the effect of body weight on apixaban.

B: the pharmacokinetic parameters (AUC, Cmax, tmax, half-life) and the
pharmacodynamic maxima (INR, PT and aPTT relative to their baselines, the
anti-factor Xa activity) after a single oral dose of 5 mg over the body weight
of the reference individual of the model (38 to 200 kg, the organs and the
blood flows of the library at the weight, 75 kg the default), with the means of
the studies at the body weight of their subjects (horizontal error bars its
SD), scaled to 5 mg. C: Upreti2013, 10 mg in subjects of low (mean 47 kg),
reference (75 kg) and high body weight (137 kg): apixaban in
plasma, in urine and the anti-factor Xa activity against the plasma
concentration.

Panel A of the preprint, a drawing, is not reproduced. Differences to the
preprint: the model is the current one (the library of pkpdsim, the refits of
2026-12-09), the groups of low and of reference weight of Upreti2013 (mostly
women) run on the female build, and the study means are those of the curated
table of the scan (`parameters_bodyweight.tsv`).
"""

from typing import ClassVar

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.experiments.manuscript.base import (
    ManuscriptFigure,
    StudyPanel,
)
from pkdb_models.models.apixaban.experiments.studies import Upreti2013


class Fig7BodyWeight(ManuscriptFigure):
    """Figure 7: the scan of the body weight and Upreti2013."""

    figure_id = "Fig7"
    scan_key = "bodyweight_scan"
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
        StudyPanel(Upreti2013, "Fig1", (0,)),
        StudyPanel(Upreti2013, "Fig1", (1,), legend=False),
        StudyPanel(Upreti2013, "FigScatter", (0,), legend_loc="upper left"),
    )


if __name__ == "__main__":
    MODEL.run_experiments(Fig7BodyWeight, output_dir=Fig7BodyWeight.__name__)
