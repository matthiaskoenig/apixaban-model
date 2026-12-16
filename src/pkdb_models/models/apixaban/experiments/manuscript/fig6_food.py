"""Figure 6: the effect of food on apixaban.

B: the AUC, Cmax, tmax and half-life of apixaban and the maximal INR, PT and
aPTT relative to their baselines and the maximal anti-factor Xa activity after
a single oral dose of 5 mg (a tablet) from fasted (0, the default) to fed (1):
the fed state of the library (`FED`) slows the gastric emptying. The markers
are the fasted and fed arms of Frost2013 (10 mg, scaled to 5 mg) and Song2016
(5 mg), the geometric means of the AUC and Cmax and the means of the
half-life (error bars the SD) and the medians of tmax (dashed lines the
range). C: the studies of food, the simulations (lines) with their data
(markers): Song2016 and Frost2013, 5 and 10 mg fasted and after a high-fat
breakfast; Kreutz2017, 5 mg twice daily with breakfast and dinner, day 7 of
plasma, the PT and aPTT ratios and the anti-factor Xa activity in ng/ml.

Panel A of the preprint, a drawing, is not reproduced. Differences to the
preprint: the preprint scanned the absorbed fraction of the dose (0.1 to 1.5)
as the effect of food, the current model has the slower gastric emptying of
the fed state of the library, which the fed arms of the studies set, so the
scan is the fed state; its effect on the extent of the absorption is small (the
AUC about +6 % fed against fasted; Frost2013 +4 %, Song2016 -20 %). The study means are those of
the curated tables of the studies (Frost2013 Table 2A, Song2016 Table 3).
"""

from typing import ClassVar, override

import pandas as pd
from sbmlsim.data import rename_units

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.experiments.manuscript.base import (
    ManuscriptFigure,
    StudyPanel,
)
from pkdb_models.models.apixaban.experiments.studies import (
    Frost2013,
    Kreutz2017,
    Song2016,
)

#: the tables of the parameters of the fasted and fed arms: the study, its
#: table and the fasted and the fed group of the table
FOOD_TABLES: tuple[tuple[str, str, dict[str, str]], ...] = (
    ("Frost2013", "Tab2A", {"fasted": "fasted", "fed": "fed"}),
    ("Song2016", "Tab3", {"food_fasted": "fasted", "food_fed": "fed"}),
)
#: the parameters of the tables by their measurement type
FOOD_PARAMETERS: dict[str, str] = {
    "auc_inf": "auc_inf_obs",
    "cmax": "cmax",
    "tmax": "tmax",
    "thalf": "thalf",
}


class Fig6Food(ManuscriptFigure):
    """Figure 6: the scan of the fed state and the studies of food."""

    figure_id = "Fig6"
    scan_key = "food_scan"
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
        StudyPanel(Song2016, "PK", (1,)),
        StudyPanel(Frost2013, "Fig1B", (0,)),
        StudyPanel(Kreutz2017, "PK", (0,)),
        StudyPanel(Kreutz2017, "PD", (0, 1, 2), legend=False),
    )

    @override
    def study_data(self) -> pd.DataFrame:
        """Get the parameters of the fasted and the fed arms of Frost2013 and Song2016.

        The rows of the curated tables of the studies, in the columns of the
        tables of the scans (`study_data/`), the condition `fasted` or `fed`.
        """
        rows = []
        for study, table, groups in FOOD_TABLES:
            df = self.load_dataframe(table, study)
            df = df[
                df["group"].isin(groups)
                & df["measurement_type"].isin(FOOD_PARAMETERS)
                & (df["substance"] == self.data_substance)
            ]
            doses = self.load_dataframe("TabInterventions", study).set_index("name")
            for _, row in df.iterrows():
                dose = doses.loc[row["intervention"]]
                rows.append(
                    {
                        "study": study,
                        "condition": groups[row["group"]],
                        "parameter": FOOD_PARAMETERS[row["measurement_type"]],
                        "dose": float(dose["value"]),
                        "dose_unit": dose["unit"],
                        "substance": row["substance"],
                        "n": row["count"],
                        "mean": row["mean"],
                        "sd": row["sd"],
                        "geom_mean": row["gmean"],
                        "median": row["median"],
                        "min": row["min"],
                        "max": row["max"],
                        "unit": row["unit"],
                    }
                )
        return rename_units(pd.DataFrame(rows), self.data_unit_names())


if __name__ == "__main__":
    MODEL.run_experiments(Fig6Food, output_dir=Fig6Food.__name__)
