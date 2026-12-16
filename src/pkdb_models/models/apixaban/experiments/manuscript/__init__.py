"""The figures of the results of the manuscript, one experiment per figure.

Figure 1 of the manuscript is the model itself (`fig1_model`); the figures 2
to 7 are the experiments of this package (`run_simulation
pkdb_models.models.apixaban --action simulate --experiments manuscript`), see
`base.py`, and `run_simulation pkdb_models.models.apixaban --action
manuscript` writes them with their pages (`figures.py`).
"""

from .fig2_dose_dependency import Fig2DoseDependency
from .fig3_pharmacodynamics import Fig3Pharmacodynamics
from .fig4_renal_impairment import Fig4RenalImpairment
from .fig5_hepatic_impairment import Fig5HepaticImpairment
from .fig6_food import Fig6Food
from .fig7_bodyweight import Fig7BodyWeight

__all__ = [
    "Fig2DoseDependency",
    "Fig3Pharmacodynamics",
    "Fig4RenalImpairment",
    "Fig5HepaticImpairment",
    "Fig6Food",
    "Fig7BodyWeight",
]
