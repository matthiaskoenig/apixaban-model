"""Figure 2: the dose dependency of the pharmacokinetics of apixaban.

B: the AUC, Cmax, tmax and half-life of apixaban after a single oral dose (a
tablet, fasted) of 0.5 to 50 mg (5 mg the default), with the means of the
studies at their doses (error bars the SD, a dashed line the range of a
median). C: the timecourses of the studies of the dose dependency, the
simulations (lines) with their data (markers, the SD as error bars):
Frost2015b, 10 and 50 mg once daily for 3 days, apixaban and M1 in plasma on
day 3; Frost2013, single oral doses of 0.5 to 2.5 mg (solution) and 5 to 50 mg
(tablet); Frost2021, intravenous doses of 0.5 to 5 mg and 5 mg intravenous
against oral, plasma and urine; Song2016, 10 mg as a whole tablet, crushed in
water and in applesauce; Frost2013a, 10 and 25 mg once daily and 2.5 to 25 mg
twice daily for 7 days; Frost2018, 2.5 to 50 mg in Japanese and Caucasian men,
plasma and urine.

Panel A of the preprint, a drawing, is not reproduced. Differences to the
preprint: the model is the current one (the library of pkpdsim, the refits of
2026-12-09, the regional absorption of Byon2018); the dose is scanned up to 50
mg, the largest dose of the studies (the preprint scanned up to 100 mg); the
plasma of Frost2013 is drawn on a logarithmic axis as in its experiment; the
panel of Song2016 shows the forms of the 10 mg tablet of its first study (the
preprint showed 5 and 10 mg, the 5 mg fasted and fed arms are in figure 6).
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
    Frost2015b,
    Frost2018,
    Frost2021,
    Song2016,
)


class Fig2DoseDependency(ManuscriptFigure):
    """Figure 2: the scan of the dose and the studies of the dose dependency."""

    figure_id = "Fig2"
    scan_key = "dose_scan"
    parameters = ("auc_inf_obs", "cmax", "tmax", "thalf")
    study_panels: ClassVar[tuple[StudyPanel, ...]] = (
        StudyPanel(Frost2015b, "Fig3", (0,)),
        StudyPanel(Frost2015b, "Fig3", (1,), legend=False),
        StudyPanel(Frost2013, "Fig1A", (0,), legend_loc="lower right"),
        StudyPanel(Frost2021, "FigPK", (0, 1)),
        StudyPanel(Frost2021, "FigPK", (2,), legend=False),
        StudyPanel(Song2016, "PK", (0,)),
        StudyPanel(Frost2013a, "Fig1", (0, 1), legend_loc="upper center"),
        StudyPanel(Frost2018, "Fig1", (0,)),
        StudyPanel(Frost2018, "Fig1", (1,), legend=False),
        StudyPanel(Frost2018, "Fig1", (2,)),
        StudyPanel(Frost2018, "Fig1", (3,), legend=False),
    )


if __name__ == "__main__":
    MODEL.run_experiments(Fig2DoseDependency, output_dir=Fig2DoseDependency.__name__)
