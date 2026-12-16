"""Figure 4: the effect of renal impairment on apixaban.

B: the AUC, Cmax, tmax, half-life and renal clearance of apixaban and the
maximal INR, PT and aPTT relative to their baselines after a single oral dose
of 5 mg over the renal function of the model (`f_renal_function`, the GFR
relative to the healthy GFR, 0.1 to 2; the colours of the classes of renal
impairment of pkpdsim at their renal functions, 1 the default), with the means
of the studies at the renal function of their class, scaled to 5 mg. C: the
studies in renal impairment, the simulations (lines) with their data
(markers): Metze2021, the first dose of 5 mg twice daily in patients with a
creatinine clearance of 66 ml/min (the individuals and their mean);
VandenBosch2021, 2.5 and 5 mg in patients with end stage renal disease dosed
after a dialysis; Chang2016, 10 mg in normal renal function and mild,
moderate and severe renal impairment, plasma and urine; Wang2016, 5 mg in
healthy subjects and in patients with end stage renal disease on
hemodialysis: plasma, urine, INR, PT, aPTT and the anti-factor Xa activity
over time and against the plasma concentration.

Panel A of the preprint, a drawing, is not reproduced. Differences to the
preprint: the model is the current one (the library of pkpdsim, the refits of
2026-12-09); the renal function of a class is that of the classes of renal
impairment of pkpdsim (the limits of the GFR relative to the healthy GFR of the
build), the groups of mostly women (Chang2016 normal and mild,
VandenBosch2021 2.5 mg) run on the female build; the scan ends at a renal
function of 2 (the preprint scanned up to 10); the model has no dialysis, the
patients of Wang2016 are simulated with the GFR of end stage renal disease,
which overestimates their urinary excretion (3 of 8 patients anuric); the
INR and the anti-factor Xa activity against the plasma concentration of
Chang2016 are not shown, its individual values are not part of the curated
data of the model.
"""

from typing import ClassVar

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.experiments.manuscript.base import (
    ManuscriptFigure,
    StudyPanel,
)
from pkdb_models.models.apixaban.experiments.studies import (
    Chang2016,
    Metze2021,
    VandenBosch2021,
    Wang2016,
)


class Fig4RenalImpairment(ManuscriptFigure):
    """Figure 4: the scan of the renal function and the studies of renal impairment."""

    figure_id = "Fig4"
    scan_key = "renal_scan"
    parameters = (
        "auc_inf_obs",
        "cmax",
        "tmax",
        "thalf",
        "cl_renal",
        "inr_ratiomax",
        "pt_ratiomax",
        "aptt_ratiomax",
    )
    study_panels: ClassVar[tuple[StudyPanel, ...]] = (
        StudyPanel(Metze2021, "Fig1", (0,)),
        StudyPanel(VandenBosch2021, "Fig1", (0, 1)),
        StudyPanel(Chang2016, "PK", (0,)),
        StudyPanel(Chang2016, "PK", (1,), legend=False),
        StudyPanel(Wang2016, "PK", (0,)),
        StudyPanel(Wang2016, "PK", (1,), legend=False),
        StudyPanel(Wang2016, "PD", (0, 1, 2, 3), legend=False),
        StudyPanel(Wang2016, "PD_scatter", (0,), legend_loc="upper left"),
    )


if __name__ == "__main__":
    MODEL.run_experiments(Fig4RenalImpairment, output_dir=Fig4RenalImpairment.__name__)
