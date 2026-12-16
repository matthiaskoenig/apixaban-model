"""The interactive panels of the apixaban model, the pages of the apixaban app.

The model has a male and a female build, the two variants of its app, and each
build carries its own panels: the factory writes the panels of a build into the
SBML of that build (`pkpdsim.pbpk.create_archive(..., panels=)`,
`models/factory.py`), and the service reads the panels of the variant it runs
from its SBML (`Project.panels_of`). Both builds declare the same pages,
panels, knobs and curves, and differ where the builds differ: the renal
function of the clinical classes, the body weight of the reference
individual, the subtitles, the study data and the scenarios of the pages
(`AppVariant.scenarios`). The module imports `sbmlsim.panel` and the helper of
the body figure of pkpdsim, no model and no simulator, so the package imports
it at once; the values it takes from the experiments (the activities of the
comedications, the creatinine clearances of the groups, the Child-Pugh
classes) are written here and compared with the experiments by
`tests/models/test_panels.py`.

The panels run the reference individual of a build, a man of 73 kg or a woman
of 60 kg, from its initial state. The numbers below are of the male build; the
female build is the smaller individual, so the same tablet is more drug (10 mg
peak 16 % higher). The pages answer the questions of the model:

- **Dose and food** (`dose`): what does a single oral dose give, and what do a
  meal and the body weight change? The knobs are the dose (the tablets of 2.5,
  5 and 10 mg and the doses of the studies 20, 25 and 50 mg, marked as such,
  starting at 5 mg, 2.5 mg in the female build), the food (fasted or fed,
  `FED`) and the body weight (40 to 140 kg, with the reference individual and
  the groups of Upreti2013 among its choices). The dissolution of the tablet saturates
  with the dose (`DoseDependentDissolution`, `D50_dis_api`), so the exposure
  is less than dose proportional: the AUC over 96 hr per mg falls from 0.390
  μM*hr/mg at 2.5 mg to 0.230 μM*hr/mg at 50 mg, a factor of 1.7, while the
  peak rises from 0.118 to 0.988 μM. A meal raises the AUC of 10 mg by 7 % and
  delays the peak from 2.5 to 3.2 hr; a heavier body dilutes the dose, the
  peak of 10 mg is 0.690 μM at 40 kg, 0.410 μM at 73 kg and 0.251 μM at 137
  kg. The data are the tablets of the single ascending dose study Frost2013
  (5, 10, 25 and 50 mg) and its food study (10 mg, fasted and fed), Song2016
  (5 mg, fasted and fed), Abdollahizad2025 and Shaikh2021 (5 mg, the
  reference tablets of bioequivalence studies), Cui2013 (10 mg, the single
  dose of day 1) and Wang2014 (20 mg) in men, the high body weight group of
  Upreti2013 (10 mg, 137 kg) in men and its low and reference groups (47 and
  75 kg) in women, the controls of Tirona2018 (2.5 mg, mostly women, with
  rosuvastatin, which does not interact with apixaban and which its
  experiment simulates without a factor), and the anti-factor Xa activity of
  Frost2021 (5 mg). The 0.5 to 2.5 mg arms of Frost2013 took an oral solution
  (`SOLDOSE_api`, not the dose of the knob) and are left out.
- **Kidney and liver** (`impairment`): how do renal and hepatic impairment
  change the exposure? The knobs are the renal function (below), the
  cirrhosis (healthy and the Child-Pugh classes A, B and C, the severity
  `CP_severity` 0 to 3 of the library) and the dose (as above). At 10 mg the AUC
  rises by 62 % and the peak by 21 % from the reference individual to the end
  stage, and the amount in the urine over 96 hr falls from 3.53 to 0.48 μmol;
  Child-Pugh A, B and C raise the AUC by 11, 22 and 30 % and the peak by 3 %.
  The data are the moderate and the severe group of the renal impairment
  study Chang2016 (10 mg, mostly men), the healthy, Child-Pugh A and B groups
  of the hepatic impairment study Frost2021a (5 mg) at their cirrhosis and
  the renal function of their creatinine clearances, the dose groups of
  Frost2013 at the reference, and the age groups of Frost2015 (20 mg): the
  anti-factor Xa activity and the urine of the young and the elderly men and
  of all women, and the plasma of the young and the elderly women.
- **Drug interactions** (`drugs`): how do inhibitors and inducers of CYP3A4
  and P-gp change the exposure? The knobs are the comedication and the dose
  (as above, starting at 10 mg, the dose of the interaction studies, 2.5 mg in
  the female build). The drug sets the activity of CYP3A4 of the liver
  (`LI__f_cyp3a4`) and of P-gp of the gut wall (`GU__f_abcb1`), derived targets
  of the panels, to the factors of the experiment of its study
  (`COMEDICATIONS`), which are set, not fitted, from the reported ratios. At 10
  mg ketoconazole raises the AUC 2.0 fold, clarithromycin 1.56 fold,
  diltiazem 1.35 fold, naproxen 1.35 fold, lapatinib 1.30 fold, cyclosporine
  1.17 fold, and rifampin lowers it to 0.58. The data are the arms with and
  without the drug of Frost2015a (ketoconazole and diltiazem, two crossover
  studies of their own controls), Jeong2019 (lapatinib), Frost2014a (naproxen)
  and Vakkalagadda2016 (rifampin), validation data, and the controls of
  Tirona2018 in the female build. Left out are Garonzik2019 (clarithromycin,
  mostly women, see below) and Bashir2018 (cyclosporine), whose samples of 48
  and 72 hr were not quantified and are zeros of its data; their drugs are
  choices of the knob all the same, at the factors of their experiments.
- **Anticoagulation** (`coagulation`): what does the drug do to the clotting?
  The knob is the dose. The anti-factor Xa activity and the change of the
  INR, the prothrombin time (PT), the modified prothrombin time (mPT) and the
  activated partial thromboplastin time (aPTT) from their baseline, in percent
  (`COAG__*_relchange`), over two days; at 5 mg they peak at 96.5 ng/ml, 11 %,
  22 %, 63 % and 9 %. The changes are relative to the baseline of a subject,
  which the experiments set per group (`COAG__INR_ref`, ...), so one curve
  stands for every group, which the absolute INR, PT and aPTT do not. The data
  are the INR, the mPT and the aPTT of the Japanese and the Caucasian men of
  Frost2018 (2.5, 10, 25 and 50 mg), the anti-factor Xa activity of Frost2021;
  no study of the model reports the PT as a change. The female build draws no
  data on this page.
- **Repeated doses** (`regimen`): how do the dose and the interval reach the
  steady state? The knobs are the dose (2.5, 5, 10 and 25 mg, the doses of
  the studies), the dosing (once or twice daily), the days of dosing (1 to 9,
  starting at the 7 days of the studies) and the food. The doses are a
  protocol of the panels (`PanelDosing`), a dose at every interval of the
  days, and the panels show the ten days of the doses and their wash out. At
  5 mg twice daily the trough before the last dose is 0.065 μM, 6 times the
  0.011 μM of once daily, and the peak rises from 0.226 μM after the first
  dose to 0.272 μM; the anti-factor Xa activity peaks at 117 ng/ml (100 ng/ml
  once daily). The data are the dose groups of the multiple ascending dose
  study Frost2013a (2.5 and 5 mg twice daily, 10 and 25 mg once and twice
  daily, seven days) and the healthy volunteers of Kreutz2017 (5 mg twice
  daily, fed, the geometric means); the female build draws no data on this
  page. Left out are the repeated doses whose data are timed from the last
  dose (Frost2014, Frost2015b), which a series of a panel cannot shift, and
  the repeated doses of Cui2013, which start three days after its single
  dose.
- **Whole-body model** (`body`): the body figure of the model, whose places
  open the time courses of the organs, the samples and the processes at the
  dose, the food, the body weight, the renal function, the cirrhosis and the
  comedication of the pages (`pkpdsim.webapp.body_figure`). The drawing and
  its places are those of both builds, so the app declares the figure of the
  male build and each build answers its places with its own panels.

The renal function is a fraction of the GFR of the build,
`GFR = GFR_base * f_renal_function`, and `GFR_base` is 125 ml/min in the male
build and 109 ml/min in the female one, so one fraction is two kidneys. The
choices of each build are therefore its own: the clinical classes are the GFR
of the classes of renal impairment of the experiments (101, 50, 35, 20 and 10.5
ml/min, the limits of `pkpdsim.impairment.RENAL_FUNCTION_GFR`), each at the
fraction of the `GFR_base` of the build (`renal_map` of the experiments and its
`of_sex`), and every choice is labelled by its class and the GFR it runs at,
e.g. `mild, 50 ml/min` at 0.4 in the male build and at 0.459 in the female one.
The reference individual of the build is a choice too, where the knob starts.
The classes are the ones of pkpdsim, which name no guideline of their own and
which the experiments of the model use. The GFR categories of KDIGO 2012
(`pkpdsim.impairment.KDIGO_GFR_CLASSES`) grade the same rates otherwise: 50
ml/min is G3a there (mildly to moderately decreased), 35 ml/min G3b, 20 ml/min
G4 and 10.5 ml/min G5, so a `mild` choice is no KDIGO stage of a mild
decrease (G2, 60 to 89). A study group which runs at the renal function of a
measured creatinine clearance (`renal_function(crcl, bw=)` of the
experiments, relative to the healthy GFR of the build at the body weight of
the group) is a choice of its own, labelled by the study, the group and the
GFR the panel runs at: the panel runs the reference individual of the build,
whose body is not the one of the group, so this GFR is not the measured
clearance. A number and its unit in a label or a subtitle are joined by a
no-break space, so a line never breaks between them.

The study data is data of the fits of the model, drawn in the unit of the curve
it is under, under the build its own experiment runs it on and only at the
state of the knobs its experiment runs (`PanelData.at`): the dose, the food,
the body weight where a knob moves it, the renal function, the cirrhosis, the
comedication and the doses of a regimen, which `tests/models/test_panels.py`
recomputes from that experiment. Every page offers these states of its build
as its scenarios, named by the dose and what differs from the start of the
page. Each build starts where its own study data is: the male build at 5 mg
(10 mg on the page of the drugs), the female build at 2.5 mg, Tirona2018, the
licensed doses at the reference which draw data. The label of a series names
the study and the group as far as the knobs do not: the condition a knob sets
lives in `at`, so the four dose groups of Frost2013 are all `Frost 2013`.

The panels have no pre-initialization, so a series is drawn against the
reference individual of its build and not against the body of its group,
which its experiment sets (the body weight, for some the height), except on
the page of the dose, whose knob gives the groups of Upreti2013 their body
weight. A series is drawn only where the body of its group moves the peak by
less than 15 %: the peak of the curve of the panel at the state of the series
is within 15 % of the peak of the simulation of the group in its own
experiment, which `tests/models/test_panels.py` checks for every series. The
rule admits differences up to 14.3 % today (the elderly women of Frost2015,
70.2 kg, and the Child-Pugh A group of Frost2021a, 86.1 kg, 12.9 % the
severe group of Chang2016, 84.1 kg, and -13.5 % the lighter men of Cui2013,
63.1 kg), which the test pins. Left out by this
rule are the groups of women of Chang2016, although their experiment runs
them on the female build: they weighed 83.3 kg (normal) and 79.3 kg (mild),
and the curve of the 60 kg reference individual at their renal function
peaks 32 % and 27 % above the simulation of the groups; so are the tablets of
10 mg of Garonzik2019 (72.4 kg and 168 cm, 18 %, mostly women), the men of
Leong2024 (60.7 kg, 17 %) and the healthy and the end stage groups of
Wang2016 (87 to 93 kg, 15 % and 23 %); the test pins the differences of the
women as well, so the reason to leave them out stays true.

Left out as well: the plasma concentrations of the men of Frost2015 by age
(Fig1), whose clearances the anti-factor Xa activity of the page draws
already; the end stage renal disease on hemodialysis of VandenBosch2021, whose
experiment drops the samples after the next dialysis, which the model does
not have; the patients with a fatty liver of Tirona2018 (99.9 kg), a
condition the knobs do not carry; the oral solutions and the microdoses of
the cocktail studies (Raghavan2009, Lenard2024, Lenard2025, Mikus2019,
Rohr2024), which are `SOLDOSE_api` and not a dose of the knob; the
individual patients of Metze2021; the tablets of 10 mg in healthy men of
Song2015, Frost2017 and Upreti2013a, a condition the page of the dose draws
already; and the anti-factor Xa activity in international units, see below.

`Carm_api` is the concentration of apixaban in an arm vein, which the studies
sample and which the coagulation model reads: it is a parameter of an
assignment rule in `mM` (`w_arm_sk * Cout_sk_api + w_arm_mu * Cout_mu_api`) and
not a species, so the bare id is the concentration and the curve is drawn in
`μM`, the unit of the experiments; the amount in the urine, `Aurine_api`, is
drawn in `μmol`. `COAG__antiXa_activity_gram` is a parameter of an assignment
rule in `ng/ml`, the anti-factor Xa activity of the plasma calibrated against
apixaban (`COAG__antiXa_gram_slope * Carm_api`); it is a pharmacodynamic output
without a subject specific baseline. The anti-factor Xa activity in
international units, `COAG__antiXa_activity`, is the same quantity in the
other calibration and is not drawn: an international unit is specific to a
substance, so the unit registry of sbmlsim has no `IU` and the `IU/ml` of the
study data cannot be delivered on an axis. The changes of the clotting times
are dimensionless and drawn in percent (`LinearConversion`), as the studies
report them. The error bars are the spread which the study reports; a study
which reports none is drawn without.
"""

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import NamedTuple

from pkpdsim.webapp import body_figure
from sbmlsim.panel import (
    AppFigure,
    AppPage,
    Choice,
    Knob,
    LinearConversion,
    PageScan,
    Panel,
    PanelCurve,
    PanelData,
    PanelDosing,
    PanelSimulation,
    Scenario,
)

#: the variants of the project, the builds of the model
MALE = "male"
FEMALE = "female"

#: the no-break space which joins a number and its unit in a label or a
#: subtitle, so that a line never breaks between them
NBSP = " "

#: the minutes of an hour, the time unit of the model is the minute
HOUR = 60.0

#: the molecular weight of apixaban as the model has it (`Mr_api`), with which
#: the mass of a study is the substance the model carries, as the experiments
#: of the model convert it
MR_API = "1/(459.5 g/mole)"


def mg(value: float) -> str:
    """Get the text of a dose in mg, joined to its unit by a no-break space."""
    return f"{value:g}{NBSP}mg"


def gfr_text(gfr: float) -> str:
    """Get the text of a GFR in ml/min: whole, but below 15 to a tenth."""
    return f"{gfr:.0f}" if gfr >= 15.0 else f"{gfr:.1f}"


def renal_choice(name: str, value: float, gfr_base: float) -> Choice:
    """Get the choice of a renal function, labelled by its name and its GFR.

    Args:
        name: the clinical class or the study group of the renal function.
        value: the renal function, `f_renal_function`.
        gfr_base: the healthy GFR of the build [ml/min], `GFR_base`.

    Returns:
        The choice, whose label is the name and the GFR the build runs at.
    """
    gfr = gfr_text(gfr_base * value)
    return Choice(label=f"{name}, {gfr}{NBSP}ml/min", value=value)


# ---------------------------------------------------------------------------
# the values of the experiments
# ---------------------------------------------------------------------------

#: the reference individual of either build, the model as it is, which the
#: healthy studies run at and the renal knob starts at
REFERENCE = 1.0

#: the renal function of the male build, `f_renal_function`, rounded to three
#: digits: the clinical classes are `renal_map` of the experiments (the GFR of a
#: class of `pkpdsim.impairment.RENAL_FUNCTION_GFR` over the healthy 125 ml/min
#: of the male build), the study groups `renal_function(crcl, bw=)` of their
#: experiments. `tests/models/test_panels.py` recomputes every value
MALE_GFR = 125.0
MALE_FROST2015_YOUNG = 0.967
MALE_FROST2021A_CP_A = 0.924
MALE_FROST2021A_NORMAL = 0.923
MALE_FROST2021A_CP_B = 0.858
MALE_NORMAL = 0.808
MALE_FROST2015_ELDERLY = 0.626
MALE_MILD = 0.4
MALE_CHANG2016_MODERATE = 0.301
MALE_MODERATE = 0.28
MALE_CHANG2016_SEVERE = 0.185
MALE_SEVERE = 0.16
MALE_END_STAGE = 0.084

#: the renal function of the female build, the same classes over its healthy
#: 109 ml/min (`renal_map.of_sex`), and its study groups
FEMALE_GFR = 109.0
FEMALE_FROST2015_YOUNG = 1.024
FEMALE_NORMAL = 0.927
FEMALE_FROST2015 = 0.836
FEMALE_FROST2015_ELDERLY = 0.645
FEMALE_MILD = 0.459
FEMALE_MODERATE = 0.321
FEMALE_SEVERE = 0.183
FEMALE_END_STAGE = 0.096

#: the body weight of the reference individual of the builds [kg]
MALE_BW = 73.0
FEMALE_BW = 60.0
#: the body weight of the groups of the body weight study Upreti2013 [kg], the
#: low and the normal group of mostly women and the high one of mostly men
UPRETI2013_LOW = 47.0
UPRETI2013_NORMAL = 75.0
UPRETI2013_HIGH = 137.0

#: the Child-Pugh severity of the classes of cirrhosis, `CP_severity`
#: (`cirrhosis_map` of the experiments), linear in between
CIRRHOSIS = {
    "healthy": 0.0,
    "Child-Pugh A": 1.0,
    "Child-Pugh B": 2.0,
    "Child-Pugh C": 3.0,
}


class Comedication(NamedTuple):
    """A coadministered drug of the studies and its activities.

    The activities are the ones its experiment sets (`interactions` of the
    study), which `tests/models/test_panels.py` compares: the CYP3A4 activity
    of the liver (`LI__f_cyp3a4`) and the P-gp/BCRP activity of the intestine
    (`GU__f_abcb1`), 1 without an effect.
    """

    name: str
    label: str
    cyp3a4: float
    abcb1: float


#: the coadministered drugs by the value of the knob: none, the inhibitors of
#: CYP3A4 and P-gp from the strongest to the weakest and the inducer rifampin,
#: each with the activities of its study (in the comment)
COMEDICATIONS: dict[int, Comedication] = {
    0: Comedication("none", "none", 1.0, 1.0),
    # Frost2015a, study 1
    1: Comedication("ketoconazole", f"ketoconazole 400{NBSP}mg daily", 0.3, 0.3),
    # Garonzik2019
    2: Comedication("clarithromycin", f"clarithromycin 500{NBSP}mg bid", 0.5, 0.5),
    # Frost2015a, study 2
    3: Comedication("diltiazem", f"diltiazem 360{NBSP}mg daily", 0.6, 0.7),
    # Jeong2019
    4: Comedication("lapatinib", f"lapatinib 250{NBSP}mg", 0.8, 0.5),
    # Bashir2018
    5: Comedication("cyclosporine", f"cyclosporine 100{NBSP}mg daily", 1.0, 0.5),
    # Frost2014a
    6: Comedication("naproxen", f"naproxen 500{NBSP}mg", 1.0, 0.1),
    # Vakkalagadda2016
    7: Comedication("rifampin", f"rifampin 600{NBSP}mg daily", 2.0, 2.0),
}
(
    NONE,
    KETOCONAZOLE,
    CLARITHROMYCIN,
    DILTIAZEM,
    LAPATINIB,
    CYCLOSPORINE,
    NAPROXEN,
    RIFAMPIN,
) = range(8)

# ---------------------------------------------------------------------------
# the knobs
# ---------------------------------------------------------------------------

#: the single oral doses of apixaban [mg], the same in both builds: 2.5, 5 and
#: 10 mg are licensed doses (the tablets of 2.5 and 5 mg, and 10 mg the dose of
#: the first week of the treatment of a venous thromboembolism). 20, 25 and 50
#: mg are choices because the panels draw study data at them, of Frost2015 at 20
#: mg in both builds and of the dose studies Frost2013 and Frost2018 at 25 and
#: 50 mg in the male one. Nobody is given 20, 25 or 50 mg outside of a study,
#: which their labels say
LICENSED = (2.5, 5.0, 10.0)
SINGLE_DOSES = (2.5, 5.0, 10.0, 20.0, 25.0, 50.0)
#: the doses of every administration of repeated dosing [mg]: the licensed
#: doses and 25 mg, a dose of the multiple dose study Frost2013a
REPEATED_DOSES = (2.5, 5.0, 10.0, 25.0)


def dose_choice(dose: float) -> Choice:
    """Get the choice of a dose, which names a dose only a study gave."""
    mark = "" if dose in LICENSED else " (study)"
    return Choice(label=f"{mg(dose)}{mark}", value=dose)


def dose_knob(default: float, doses: tuple[float, ...] = SINGLE_DOSES) -> Knob:
    """Get the knob of the oral dose, which starts at `default` [mg]."""
    return Knob(
        id="dose",
        label="dose",
        icon="pill",
        target="PODOSE_api",
        unit="mg",
        kind="choice",
        choices=tuple(dose_choice(dose) for dose in doses),
        default=default,
    )


#: the fed state of the library, `FED`: the fasted state and a meal, which
#: slows the gastric emptying, the fed arms of Frost2013, Song2016 and
#: Kreutz2017
FOOD = Knob(
    id="food",
    label="food",
    icon="food",
    target="FED",
    kind="choice",
    choices=(Choice(label="fasted", value=0.0), Choice(label="fed", value=1.0)),
    default=0.0,
)

#: the body weight of a range knob [kg]: from the 47 kg of the low group to
#: the 137 kg of the high group of Upreti2013, every 5 kg of the grid
#: the body weights of the knob of the body weight, beside the reference
#: individual and the study groups of a build [kg]
BODYWEIGHTS = (40.0, 50.0, 60.0, 70.0, 80.0, 90.0, 100.0, 120.0, 140.0)


def bw_knob(reference: float, stops: Mapping[str, float]) -> Knob:
    """Get the knob of the body weight of a build.

    A choice and not a range: the groups of a build lie close together (47, 60
    and 75 kg in the female build), whose names a slider cannot show side by
    side, and a choice scans every body weight of the knob.

    Args:
        reference: the body weight of the reference individual of the build,
            where the knob starts [kg].
        stops: the body weight of the study groups of the build by their name.

    Returns:
        The body weight from 40 to 140 kg with the reference individual and
        the groups among its choices, named.
    """
    named = {value: f"{name}, " for name, value in stops.items()}
    named[reference] = "reference, "
    values = sorted({*BODYWEIGHTS, *named})
    return Knob(
        id="bw",
        label="body weight",
        icon="body-weight",
        target="BW",
        unit="kg",
        kind="choice",
        choices=tuple(
            Choice(label=f"{named.get(value, '')}{value:g}{NBSP}kg", value=value)
            for value in values
        ),
        default=reference,
    )


def renal_knob(choices: tuple[Choice, ...]) -> Knob:
    """Get the knob of the renal function of a build, at the reference individual."""
    return Knob(
        id="renal",
        label="renal function (GFR)",
        icon="kidney",
        target="f_renal_function",
        unit="dimensionless",
        kind="choice",
        choices=choices,
        default=REFERENCE,
    )


#: the cirrhosis, a choice of the classes: the severity between two classes is
#: no class of a study
CIRRHOSIS_KNOB = Knob(
    id="cirrhosis",
    label="cirrhosis",
    icon="liver",
    target="CP_severity",
    kind="choice",
    choices=tuple(
        Choice(label=label, value=value) for label, value in CIRRHOSIS.items()
    ),
    default=0.0,
)

#: the coadministered drug, without a target: the activities are derived from
#: it (`DRUG_DERIVED`)
COMEDICATION_KNOB = Knob(
    id="comedication",
    label="comedication",
    icon="drug-interaction",
    kind="choice",
    choices=tuple(
        Choice(label=drug.label, value=float(value))
        for value, drug in COMEDICATIONS.items()
    ),
    default=float(NONE),
)


def activity_formula(field_name: str) -> str:
    """Get the formula of an activity of the comedication knob.

    Args:
        field_name: the activity, `cyp3a4` or `abcb1` of `Comedication`.

    Returns:
        A formula of the math of PEtab over the knob `comedication`: the
        activity of the drug the knob is at, 1 without a drug.
    """
    pieces = [
        f"{getattr(drug, field_name)!r}, comedication == {value}"
        for value, drug in COMEDICATIONS.items()
        if getattr(drug, field_name) != 1.0
    ]
    return f"piecewise({', '.join(pieces)}, 1)"


#: the activities of the comedication, as the experiments set them
DRUG_DERIVED = {
    "LI__f_cyp3a4": activity_formula("cyp3a4"),
    "GU__f_abcb1": activity_formula("abcb1"),
}

#: the dosing intervals [hr]
INTERVALS = {"once daily": 24.0, "twice daily": 12.0}
INTERVAL_KNOB = Knob(
    id="interval",
    label="dosing",
    icon="clock",
    unit="hr",
    kind="choice",
    choices=tuple(
        Choice(label=label, value=value) for label, value in INTERVALS.items()
    ),
    default=INTERVALS["twice daily"],
)
#: the days of the doses of the multiple dose studies Frost2013a and
#: Kreutz2017, seven: the doses at the times `k * interval` before the end of
#: the days (`PanelDosing`), 7 once daily and 14 twice daily
STUDY_DAYS = 7.0
DAYS_KNOB = Knob(
    id="days",
    label="days of dosing",
    icon="clock",
    unit="day",
    kind="range",
    min=1.0,
    max=9.0,
    steps=9,
    choices=(Choice(label=f"{STUDY_DAYS:g} days, the studies", value=STUDY_DAYS),),
    default=STUDY_DAYS,
)

# ---------------------------------------------------------------------------
# the curves
# ---------------------------------------------------------------------------

#: the concentration of apixaban in the plasma of an arm vein, the observable
#: of the plasma data of the fits
PLASMA_CURVE = PanelCurve(id="Carm_api", label="plasma", unit="μM", scale="linear")

#: the anti-factor Xa activity of the plasma, calibrated against apixaban, the
#: observable of the anti-Xa data of the PD fit in `ng/ml`
ANTIXA_CURVE = PanelCurve(
    id="COAG__antiXa_activity_gram", label="anti-Xa", unit="ng/ml", scale="linear"
)

#: the cumulative amount of apixaban in the urine
URINE_CURVE = PanelCurve(id="Aurine_api", label="urine", unit="μmol", scale="linear")

#: the relative change of a clotting time from its baseline, in percent: the
#: model has it as a fraction (`COAG__<marker>_relchange`), which the curve
#: delivers times 100
PERCENT = LinearConversion(factor=100.0, unit="dimensionless")
CLOTTING_CURVES = {
    marker: PanelCurve(
        id=f"COAG__{marker}_relchange",
        label=label,
        unit="%",
        scale="linear",
        conversion=PERCENT,
    )
    for marker, label in (
        ("INR", "INR"),
        ("PT", "PT"),
        ("mPT", "mPT"),
        ("aPTT", "aPTT"),
    )
}

#: the title of the panel of a clotting time and its name in the subtitle
CLOTTING_TITLES = {
    "INR": ("International normalized ratio", "INR"),
    "PT": ("Prothrombin time", "prothrombin time"),
    "mPT": ("Modified prothrombin time", "modified prothrombin time"),
    "aPTT": ("Activated partial thromboplastin time", "aPTT"),
}

# ---------------------------------------------------------------------------
# the study data
# ---------------------------------------------------------------------------


def series(
    series_id: str,
    label: str,
    curve: PanelCurve,
    dataset: str,
    sel: str,
    at: Mapping[str, float],
    y: str = "mean",
    yerr: str | None = "mean_sd",
) -> PanelData:
    """Get a series of the means of a study group under a curve.

    Args:
        series_id: the id of the series.
        label: the study and the group as far as the knobs do not name it.
        curve: the curve the series is drawn under.
        dataset: the figure or table of the study.
        sel: the label of the rows of the series in the dataset.
        at: the state of the knobs its experiment runs.
        y: the column of the values, the means or the geometric means.
        yerr: the column of the error the study reports, none without.

    Returns:
        The series, a mass of a study converted into the substance the model
        carries (`MR_API`) under the plasma and the urine, the anti-Xa activity
        in its unit and a relative change in percent as the study reports it.
    """
    conversion = MR_API if curve in (PLASMA_CURVE, URINE_CURVE) else None
    unit = "%" if curve.unit == "%" else None
    return PanelData(
        id=series_id,
        label=label,
        curve=curve.id,
        dataset=dataset,
        x="time",
        y=y,
        yerr=yerr,
        sel={"label": sel},
        at=dict(at),
        conversion=conversion,
        unit=unit,
    )


@dataclass(frozen=True)
class Build:
    """What the panels of a build of the model declare of their own.

    Attributes:
        variant: the variant of the project, the build.
        bodyweight: the body weight of its reference individual [kg].
        gfr: the healthy GFR of the build [ml/min], `GFR_base`.
        renal: the choices of the renal function, from the best to the worst.
        bodyweights: the body weight of the groups of Upreti2013 the build
            runs, by their name [kg].
        doses: the dose every page of the build starts at, by the id of the
            page [mg], the one of a series of its study data, so a reader of
            the build sees data at once.
        data: the study data of the panels, by the id of the panel.
    """

    variant: str
    bodyweight: float
    gfr: float
    renal: tuple[Choice, ...]
    bodyweights: Mapping[str, float]
    doses: Mapping[str, float]
    data: Mapping[str, tuple[PanelData, ...]] = field(default_factory=dict)


#: the ids of the pages
DOSE_PAGE = "dose"
IMPAIRMENT_PAGE = "impairment"
DRUGS_PAGE = "drugs"
COAGULATION_PAGE = "coagulation"
REGIMEN_PAGE = "regimen"
BODY_PAGE = "body"

#: the ids of the panels of the questions of the model
DOSE_PLASMA = "dose_plasma"
DOSE_ANTIXA = "dose_antixa"
IMPAIRMENT_PLASMA = "impairment_plasma"
IMPAIRMENT_ANTIXA = "impairment_antixa"
IMPAIRMENT_URINE = "impairment_urine"
DRUGS_PLASMA = "drugs_plasma"
DRUGS_ANTIXA = "drugs_antixa"
COAGULATION_ANTIXA = "coagulation_antixa"
COAGULATION_PANELS = {
    marker: f"coagulation_{marker.lower()}" for marker in CLOTTING_CURVES
}
REGIMEN_PLASMA = "regimen_plasma"
REGIMEN_ANTIXA = "regimen_antixa"


def dose_at(dose: float, bw: float, food: float = 0.0) -> dict[str, float]:
    """Get the state of the knobs of the page of the dose."""
    return {"dose": dose, "food": food, "bw": bw}


def impairment_at(
    dose: float, renal: float = REFERENCE, cirrhosis: float = 0.0
) -> dict[str, float]:
    """Get the state of the knobs of the page of the impairment."""
    return {"renal": renal, "cirrhosis": cirrhosis, "dose": dose}


def drug_at(dose: float, comedication: int = NONE) -> dict[str, float]:
    """Get the state of the knobs of the page of the drugs."""
    return {"comedication": float(comedication), "dose": dose}


def regimen_at(
    dose: float, interval: str, days: float, food: float = 0.0
) -> dict[str, float]:
    """Get the state of the knobs of the page of repeated doses."""
    return {"dose": dose, "interval": INTERVALS[interval], "days": days, "food": food}


#: the plasma concentrations of the tablets of the single ascending dose study
#: Frost2013 (Fig1), the means of six to seven healthy fasted men without a
#: spread, by their group and dose
FROST2013_DOSES = {"D5": 5.0, "D10": 10.0, "D25": 25.0, "D50": 50.0}


def frost2013(at: Callable[[float], dict[str, float]]) -> tuple[PanelData, ...]:
    """Get the plasma of the tablets of Frost2013 at the states of a page."""
    return tuple(
        series(
            f"frost2013_{group.lower()}",
            "Frost 2013",
            PLASMA_CURVE,
            "Frost2013_Fig1",
            f"apixaban_{group}",
            at(dose),
            yerr=None,
        )
        for group, dose in FROST2013_DOSES.items()
    )


#: the anti-factor Xa activity after 5 mg of Frost2021 (Fig2), healthy fasted men
FROST2021 = PanelData(
    id="frost2021_po5",
    label="Frost 2021",
    curve=ANTIXA_CURVE.id,
    dataset="Frost2021_Fig2",
    x="time",
    y="mean",
    yerr="mean_sd",
    sel={"label": "PO5_Anti-factor Xa activity_ng"},
)


def frost2021(at: Mapping[str, float]) -> PanelData:
    """Get the anti-Xa activity of Frost2021 at a state of a page."""
    return FROST2021.model_copy(update={"at": dict(at)})


#: the coadministrations of the male build by their experiment: the series id,
#: the label, the dataset, the rows and the drug; the cyclosporine of
#: Bashir2018 is left out, whose samples of 48 and 72 hours were not quantified
#: and are zeros of its data
DRUG_SERIES: tuple[tuple[str, str, str, str, int], ...] = (
    (
        "frost2015a_control_1",
        "Frost 2015a, study 1",
        "Frost2015a_Fig2",
        "apixaban_API10_D1_A",
        NONE,
    ),
    (
        "frost2015a_ketoconazole",
        "Frost 2015a, study 1",
        "Frost2015a_Fig2",
        "apixaban_API10_D7_KET400",
        KETOCONAZOLE,
    ),
    (
        "frost2015a_control_2",
        "Frost 2015a, study 2",
        "Frost2015a_Fig2",
        "apixaban_API10_D1_B",
        NONE,
    ),
    (
        "frost2015a_diltiazem",
        "Frost 2015a, study 2",
        "Frost2015a_Fig2",
        "apixaban_API10_D11_DIL360",
        DILTIAZEM,
    ),
    (
        "jeong2019_control",
        "Jeong 2019",
        "Jeong2019_Fig4",
        "apixaban_API10",
        NONE,
    ),
    (
        "jeong2019_lapatinib",
        "Jeong 2019",
        "Jeong2019_Fig4",
        "apixaban_API10_LAP250",
        LAPATINIB,
    ),
    (
        "frost2014a_control",
        "Frost 2014a",
        "Frost2014a_Fig2",
        "API10_all_apixaban",
        NONE,
    ),
    (
        "frost2014a_naproxen",
        "Frost 2014a",
        "Frost2014a_Fig2",
        "API10_NAPR500_all_apixaban",
        NAPROXEN,
    ),
    (
        "vakkalagadda2016_control",
        "Vakkalagadda 2016",
        "Vakkalagadda2016_Fig2",
        "API10PO_all_apixaban",
        NONE,
    ),
    (
        "vakkalagadda2016_rifampin",
        "Vakkalagadda 2016",
        "Vakkalagadda2016_Fig2",
        "API10PO_after_RIF600_all_apixaban",
        RIFAMPIN,
    ),
)
#: the datasets of the coadministrations which report no spread
WITHOUT_SPREAD = {"Frost2014a_Fig2"}

#: the plasma concentration of Tirona2018 (Fig2, 2.5 mg, mostly women), the
#: controls, with rosuvastatin, which does not interact with apixaban and which
#: its experiment simulates without a factor
TIRONA2018 = (
    "tirona2018_control",
    "Tirona 2018",
    "Tirona2018_Fig2",
    "control_apixaban",
)


def tirona2018(at: Mapping[str, float]) -> PanelData:
    """Get the plasma of the controls of Tirona2018 at a state of a page."""
    series_id, label, dataset, sel = TIRONA2018
    return series(series_id, label, PLASMA_CURVE, dataset, sel, at)


#: the relative changes of the clotting times of Frost2018 (Fig3), healthy
#: Japanese and Caucasian men, by the dose of the label of its rows
FROST2018_DOSES = {"2.5": 2.5, "10": 10.0, "25": 25.0, "50": 50.0}
FROST2018_GROUPS = {"japanese": "Japanese", "caucasian": "Caucasian"}


def frost2018(marker: str) -> tuple[PanelData, ...]:
    """Get the relative change of a clotting time of Frost2018 by dose and group."""
    return tuple(
        series(
            f"frost2018_{group}_{to_id(dose)}",
            f"Frost 2018, {name}",
            CLOTTING_CURVES[marker],
            "Frost2018_Fig3",
            f"{group}_{marker if marker != 'INR' else 'inr'}_API{dose}",
            {"dose": value},
            yerr=None,
        )
        for dose, value in FROST2018_DOSES.items()
        for group, name in FROST2018_GROUPS.items()
    )


def to_id(text: str) -> str:
    """Get the part of an id of a text of a number, `2.5` as `2p5`."""
    return text.replace(".", "p")


#: the plasma of the multiple dose study Frost2013a (Fig1), healthy fasted men,
#: by the group and its dose and interval
FROST2013A_GROUPS = {
    "API2x2": (2.5, "twice daily"),
    "API5x2": (5.0, "twice daily"),
    "API10": (10.0, "once daily"),
    "API10x2": (10.0, "twice daily"),
    "API25": (25.0, "once daily"),
    "API25x2": (25.0, "twice daily"),
}

#: the male build
MALE_BUILD = Build(
    variant=MALE,
    bodyweight=MALE_BW,
    gfr=MALE_GFR,
    renal=tuple(
        renal_choice(name, value, MALE_GFR)
        for name, value in (
            ("reference", REFERENCE),
            ("Frost 2015 young", MALE_FROST2015_YOUNG),
            ("Frost 2021a CP-A", MALE_FROST2021A_CP_A),
            ("Frost 2021a normal", MALE_FROST2021A_NORMAL),
            ("Frost 2021a CP-B", MALE_FROST2021A_CP_B),
            ("normal", MALE_NORMAL),
            ("Frost 2015 elderly", MALE_FROST2015_ELDERLY),
            ("mild", MALE_MILD),
            ("Chang 2016 moderate", MALE_CHANG2016_MODERATE),
            ("moderate", MALE_MODERATE),
            ("Chang 2016 severe", MALE_CHANG2016_SEVERE),
            ("severe", MALE_SEVERE),
            ("end stage", MALE_END_STAGE),
        )
    ),
    bodyweights={"Upreti 2013 high": UPRETI2013_HIGH},
    # Frost2013, Frost2021 and Frost2013a, the interaction studies at 10 mg
    doses={
        DOSE_PAGE: 5.0,
        IMPAIRMENT_PAGE: 5.0,
        DRUGS_PAGE: 10.0,
        COAGULATION_PAGE: 5.0,
        REGIMEN_PAGE: 5.0,
        BODY_PAGE: 5.0,
    },
    data={
        DOSE_PLASMA: (
            *frost2013(lambda dose: dose_at(dose, MALE_BW)),
            series(
                "frost2013_fasted",
                "Frost 2013, food study",
                PLASMA_CURVE,
                "Frost2013_Fig1",
                "apixaban_fasted",
                dose_at(10.0, MALE_BW),
            ),
            series(
                "frost2013_fed",
                "Frost 2013, food study",
                PLASMA_CURVE,
                "Frost2013_Fig1",
                "apixaban_fed",
                dose_at(10.0, MALE_BW, food=1.0),
            ),
            series(
                "song2016_fasted",
                "Song 2016",
                PLASMA_CURVE,
                "Song2016_Fig2",
                "API5_food_fasted_apixaban",
                dose_at(5.0, MALE_BW),
            ),
            series(
                "song2016_fed",
                "Song 2016",
                PLASMA_CURVE,
                "Song2016_Fig2",
                "API5_food_fed_apixaban",
                dose_at(5.0, MALE_BW, food=1.0),
            ),
            series(
                "abdollahizad2025",
                "Abdollahizad 2025",
                PLASMA_CURVE,
                "Abdollahizad2025_Fig3",
                "apixaban_REF5",
                dose_at(5.0, MALE_BW),
            ),
            series(
                "shaikh2021",
                "Shaikh 2021",
                PLASMA_CURVE,
                "Shaikh2021_Fig5",
                "apixaban_API5_R",
                dose_at(5.0, MALE_BW),
                yerr=None,
            ),
            series(
                "wang2014",
                "Wang 2014",
                PLASMA_CURVE,
                "Wang2014_Fig1",
                "API20_all_apixaban",
                dose_at(20.0, MALE_BW),
            ),
            series(
                "cui2013",
                "Cui 2013",
                PLASMA_CURVE,
                "Cui2013_Fig1",
                "apixaban_API10",
                dose_at(10.0, MALE_BW),
                yerr=None,
            ),
            series(
                "upreti2013_high",
                "Upreti 2013",
                PLASMA_CURVE,
                "Upreti2013_Fig1",
                "apixaban_high",
                dose_at(10.0, UPRETI2013_HIGH),
            ),
        ),
        DOSE_ANTIXA: (frost2021(dose_at(5.0, MALE_BW)),),
        IMPAIRMENT_PLASMA: (
            *frost2013(impairment_at),
            *(
                series(
                    f"chang2016_{group}",
                    "Chang 2016",
                    PLASMA_CURVE,
                    "Chang2016_Fig1",
                    f"apixaban_{group}",
                    impairment_at(10.0, renal),
                )
                for group, renal in (
                    ("moderate", MALE_CHANG2016_MODERATE),
                    ("severe", MALE_CHANG2016_SEVERE),
                )
            ),
            *(
                series(
                    f"frost2021a_{group}",
                    "Frost 2021a",
                    PLASMA_CURVE,
                    "Frost2021a_Fig1",
                    f"apixaban_{group}",
                    impairment_at(5.0, renal, cirrhosis),
                )
                for group, renal, cirrhosis in (
                    ("healthy", MALE_FROST2021A_NORMAL, 0.0),
                    ("mild", MALE_FROST2021A_CP_A, 1.0),
                    ("moderate", MALE_FROST2021A_CP_B, 2.0),
                )
            ),
        ),
        IMPAIRMENT_ANTIXA: (
            frost2021(impairment_at(5.0)),
            *(
                series(
                    f"frost2015_{group}",
                    f"Frost 2015, {group}",
                    ANTIXA_CURVE,
                    "Frost2015_Fig3",
                    f"anti_Xa_{group}1_API_20",
                    impairment_at(20.0, renal),
                )
                for group, renal in (
                    ("young", MALE_FROST2015_YOUNG),
                    ("elderly", MALE_FROST2015_ELDERLY),
                )
            ),
        ),
        IMPAIRMENT_URINE: tuple(
            series(
                f"frost2015_{group}_urine",
                f"Frost 2015, {group}",
                URINE_CURVE,
                "Frost2015_Tab2",
                f"cumulative_amount_apixaban_urine_API_20_{group}",
                impairment_at(20.0, renal),
                yerr=None,
            )
            for group, renal in (
                ("young", MALE_FROST2015_YOUNG),
                ("elderly", MALE_FROST2015_ELDERLY),
            )
        ),
        DRUGS_PLASMA: tuple(
            series(
                series_id,
                label,
                PLASMA_CURVE,
                dataset,
                sel,
                drug_at(10.0, drug),
                yerr=None if dataset in WITHOUT_SPREAD else "mean_sd",
            )
            for series_id, label, dataset, sel, drug in DRUG_SERIES
        ),
        COAGULATION_ANTIXA: (frost2021({"dose": 5.0}),),
        **{
            panel_id: frost2018(marker)
            for marker, panel_id in COAGULATION_PANELS.items()
            if marker != "PT"
        },
        REGIMEN_PLASMA: (
            *(
                series(
                    f"frost2013a_{group.lower()}",
                    "Frost 2013a",
                    PLASMA_CURVE,
                    "Frost2013a_Fig1",
                    f"apixaban_{group}",
                    regimen_at(dose, interval, STUDY_DAYS),
                )
                for group, (dose, interval) in FROST2013A_GROUPS.items()
            ),
            series(
                "kreutz2017",
                "Kreutz 2017",
                PLASMA_CURVE,
                "Kreutz2017_Fig2",
                "api_apixaban",
                regimen_at(5.0, "twice daily", STUDY_DAYS, food=1.0),
                y="gmean",
                yerr=None,
            ),
        ),
    },
)

#: the female build, the groups of women and of mostly women which are drawn
FEMALE_BUILD = Build(
    variant=FEMALE,
    bodyweight=FEMALE_BW,
    gfr=FEMALE_GFR,
    renal=tuple(
        renal_choice(name, value, FEMALE_GFR)
        for name, value in (
            ("Frost 2015 young", FEMALE_FROST2015_YOUNG),
            ("reference", REFERENCE),
            ("normal", FEMALE_NORMAL),
            ("Frost 2015 women", FEMALE_FROST2015),
            ("Frost 2015 elderly", FEMALE_FROST2015_ELDERLY),
            ("mild", FEMALE_MILD),
            ("moderate", FEMALE_MODERATE),
            ("severe", FEMALE_SEVERE),
            ("end stage", FEMALE_END_STAGE),
        )
    ),
    bodyweights={
        "Upreti 2013 low": UPRETI2013_LOW,
        "Upreti 2013 normal": UPRETI2013_NORMAL,
    },
    # Tirona2018, at 2.5 mg and the reference individual
    doses={
        DOSE_PAGE: 2.5,
        IMPAIRMENT_PAGE: 2.5,
        DRUGS_PAGE: 2.5,
        COAGULATION_PAGE: 2.5,
        REGIMEN_PAGE: 2.5,
        BODY_PAGE: 2.5,
    },
    data={
        DOSE_PLASMA: (
            tirona2018(dose_at(2.5, FEMALE_BW)),
            *(
                series(
                    f"upreti2013_{group}",
                    "Upreti 2013",
                    PLASMA_CURVE,
                    "Upreti2013_Fig1",
                    f"apixaban_{key}",
                    dose_at(10.0, bw),
                )
                for group, key, bw in (
                    ("low", "low", UPRETI2013_LOW),
                    ("normal", "reference", UPRETI2013_NORMAL),
                )
            ),
        ),
        IMPAIRMENT_PLASMA: (
            *(
                series(
                    f"frost2015_{group}_female",
                    f"Frost 2015, {group} women",
                    PLASMA_CURVE,
                    "Frost2015_Fig1",
                    f"apixaban_{group}_female",
                    impairment_at(20.0, renal),
                )
                for group, renal in (
                    ("young", FEMALE_FROST2015_YOUNG),
                    ("elderly", FEMALE_FROST2015_ELDERLY),
                )
            ),
            tirona2018(impairment_at(2.5)),
        ),
        IMPAIRMENT_ANTIXA: (
            series(
                "frost2015_female",
                "Frost 2015, women",
                ANTIXA_CURVE,
                "Frost2015_Fig3",
                "anti_Xa_female1_API_20",
                impairment_at(20.0, FEMALE_FROST2015),
            ),
        ),
        IMPAIRMENT_URINE: (
            series(
                "frost2015_female_urine",
                "Frost 2015, women",
                URINE_CURVE,
                "Frost2015_Tab3",
                "cumulative_amount_apixaban_urine_API_20_female",
                impairment_at(20.0, FEMALE_FROST2015),
                yerr=None,
            ),
        ),
        DRUGS_PLASMA: (tirona2018(drug_at(2.5)),),
    },
)

# ---------------------------------------------------------------------------
# the simulations
# ---------------------------------------------------------------------------

#: the end of a single dose [min]: four days, the last sample of Frost2013,
#: Frost2015 and Chang2016, the longest series of the single doses; an earlier
#: end would cut measured points of the terminal phase off the axis
SINGLE_END = 96 * HOUR
#: the simulation of a single dose, one output every ten minutes
SINGLE_SIMULATION = PanelSimulation(end=SINGLE_END, points=576, x_unit="hr")
#: the simulation of a single dose with a comedication
DRUG_SIMULATION = SINGLE_SIMULATION.model_copy(update={"derived": DRUG_DERIVED})
#: the simulation of the clotting times: two days, the last sample of the
#: relative changes of Frost2018 is at 24 hr, of the anti-Xa activity of
#: Frost2021 at 18 hr, one output every five minutes
COAGULATION_SIMULATION = PanelSimulation(end=48 * HOUR, points=576, x_unit="hr")
#: the simulation of repeated doses: ten days, the last sample of Frost2013a is
#: on day 9 (206 hr), one output every ten minutes, with the dose of the knob
#: repeated at its interval during the days of dosing
REGIMEN_SIMULATION = PanelSimulation(
    end=240 * HOUR,
    points=1440,
    x_unit="day",
    dosing=(
        PanelDosing(
            target="PODOSE_api", dose="dose", interval="interval", duration="days"
        ),
    ),
)


def build_panels(build: Build) -> dict[str, Panel]:
    """Get the panels of the questions of a build of the model.

    Args:
        build: the build.

    Returns:
        The panels of the build by their ids.
    """
    # the subtitles name the body weight of the build, which no knob moves but
    # on the page of the dose, and no value of a knob: the renal function is a
    # knob, whose choice shows the GFR it runs at, so a GFR of the subtitle
    # would stay at the reference individual after the knob left it
    individual = f"the {build.variant} reference individual"
    reference = f"{individual}, {build.bodyweight:g}{NBSP}kg"
    bw = bw_knob(build.bodyweight, build.bodyweights)
    renal = renal_knob(build.renal)

    def panel(
        panel_id: str,
        title: str,
        subtitle: str,
        y_label: str,
        knobs: tuple[Knob, ...],
        curve: PanelCurve,
        simulation: PanelSimulation,
        pk: bool = False,
    ) -> Panel:
        """Get a panel of one curve and the study data of the build."""
        return Panel(
            id=panel_id,
            title=title,
            subtitle=subtitle,
            y_label=y_label,
            knobs=knobs,
            curves=(curve,),
            data=build.data.get(panel_id, ()),
            simulation=simulation,
            pk=pk,
        )

    def plasma(
        panel_id: str,
        what: str,
        whom: str,
        knobs: tuple[Knob, ...],
        simulation: PanelSimulation,
    ) -> Panel:
        """Get a panel of the plasma concentration with its parameters."""
        return panel(
            panel_id,
            "Apixaban plasma concentration",
            f"apixaban in an arm vein after {what} to {whom}",
            "plasma conc.",
            knobs,
            PLASMA_CURVE,
            simulation,
            pk=True,
        )

    def antixa(
        panel_id: str,
        what: str,
        whom: str,
        knobs: tuple[Knob, ...],
        simulation: PanelSimulation,
    ) -> Panel:
        """Get a panel of the anti-factor Xa activity.

        The value axis is `anti-Xa`, the clinical name of the activity:
        `anti-Xa activity [ng/ml]` is cut short on the axis of a phone.
        """
        return panel(
            panel_id,
            "Apixaban anti-Xa activity",
            f"anti-factor Xa activity, calibrated against apixaban, after {what} "
            f"to {whom}",
            "anti-Xa",
            knobs,
            ANTIXA_CURVE,
            simulation,
        )

    single = "a single oral dose"
    dose_knobs = (dose_knob(build.doses[DOSE_PAGE]), FOOD, bw)
    impairment_knobs = (renal, CIRRHOSIS_KNOB, dose_knob(build.doses[IMPAIRMENT_PAGE]))
    drug_knobs = (COMEDICATION_KNOB, dose_knob(build.doses[DRUGS_PAGE]))
    coagulation_knobs = (dose_knob(build.doses[COAGULATION_PAGE]),)
    regimen_knobs = (
        dose_knob(build.doses[REGIMEN_PAGE], REPEATED_DOSES),
        INTERVAL_KNOB,
        DAYS_KNOB,
        FOOD,
    )
    repeated = "repeated oral doses"
    panels = [
        plasma(DOSE_PLASMA, single, individual, dose_knobs, SINGLE_SIMULATION),
        antixa(DOSE_ANTIXA, single, individual, dose_knobs, SINGLE_SIMULATION),
        plasma(
            IMPAIRMENT_PLASMA, single, reference, impairment_knobs, SINGLE_SIMULATION
        ),
        antixa(
            IMPAIRMENT_ANTIXA, single, reference, impairment_knobs, SINGLE_SIMULATION
        ),
        panel(
            IMPAIRMENT_URINE,
            "Apixaban in urine",
            f"the apixaban excreted into the urine after {single} to {reference}",
            "urine",
            impairment_knobs,
            URINE_CURVE,
            SINGLE_SIMULATION,
        ),
        plasma(DRUGS_PLASMA, single, reference, drug_knobs, DRUG_SIMULATION),
        antixa(DRUGS_ANTIXA, single, reference, drug_knobs, DRUG_SIMULATION),
        antixa(
            COAGULATION_ANTIXA,
            single,
            reference,
            coagulation_knobs,
            COAGULATION_SIMULATION,
        ),
        *(
            panel(
                COAGULATION_PANELS[marker],
                title,
                f"the {name} relative to its baseline after {single} to {reference}",
                f"{curve.label} change",
                coagulation_knobs,
                curve,
                COAGULATION_SIMULATION,
            )
            for marker, curve in CLOTTING_CURVES.items()
            for title, name in (CLOTTING_TITLES[marker],)
        ),
        plasma(REGIMEN_PLASMA, repeated, reference, regimen_knobs, REGIMEN_SIMULATION),
        antixa(REGIMEN_ANTIXA, repeated, reference, regimen_knobs, REGIMEN_SIMULATION),
    ]
    return {panel.id: panel for panel in panels}


# ---------------------------------------------------------------------------
# the body figure
# ---------------------------------------------------------------------------

#: the committed outputs of the factory, which hold the drawing of the body,
#: the readouts of its keys and the flat builds the app simulates
FIGURE_DIR = Path(__file__).parent / "models" / "output" / "models"
#: the flat build of each variant
FIGURE_BUILDS = {
    MALE: FIGURE_DIR / "apixaban_body_flat.xml",
    FEMALE: FIGURE_DIR / "apixaban_body_female_flat.xml",
}
#: the short names of the metabolites in the curves of a place of several
FIGURE_SUBSTANCES = {
    "O-demethyl apixaban sulfate (M1)": "M1",
    "O-demethyl apixaban (M2)": "M2",
    "hydroxy apixaban (M7)": "M7",
}


def figure_panels(build: Build) -> tuple[dict[str, Panel], AppFigure, tuple[str, ...]]:
    """Get the panels of the body figure of a build, one per place of its drawing.

    The drawing is the one of the model, its places are the organs, the
    samples and the processes of both builds alike; the panels run the build
    with the controls of the explorer: the dose, the food, the body weight,
    the renal function, the cirrhosis and the comedication.

    Args:
        build: the build.

    Returns:
        The panels by their key, the figure, and the ids of the sidecar which
        the build has not (`pkpdsim.webapp.body_figure`), none.
    """
    return body_figure(
        FIGURE_DIR / "apixaban_body_body.svg",
        FIGURE_BUILDS[build.variant],
        simulation=DRUG_SIMULATION,
        title="Apixaban PBPK/PD model",
        credit="pkpdsim, the whole-body model of the release",
        substances=FIGURE_SUBSTANCES,
        knobs=(
            dose_knob(build.doses[BODY_PAGE]),
            FOOD,
            bw_knob(build.bodyweight, build.bodyweights),
            renal_knob(build.renal),
            CIRRHOSIS_KNOB,
            COMEDICATION_KNOB,
        ),
    )


#: the panels of the body figure of every build, its figure and the ids it
#: drops, by the variant
BODY_FIGURES = {
    build.variant: figure_panels(build) for build in (MALE_BUILD, FEMALE_BUILD)
}
#: the panels of the body figure of the male build, the figure of the app and
#: the ids the male build has not: the drawing and its places are those of
#: both builds, and so are the ids of the panels (`tests/models/test_panels.py`)
FIGURE_PANELS, FIGURE, FIGURE_DROPPED = BODY_FIGURES[MALE]

#: the panels of every build of the model, by the variant of the project and
#: the ids of the panels: the panels of the questions and of the body figure
BUILD_PANELS: dict[str, dict[str, Panel]] = {
    build.variant: {**build_panels(build), **BODY_FIGURES[build.variant][0]}
    for build in (MALE_BUILD, FEMALE_BUILD)
}

# ---------------------------------------------------------------------------
# the pages and their scenarios
# ---------------------------------------------------------------------------

#: the panels of every page but the one of the body figure
PAGE_PANELS: dict[str, tuple[str, ...]] = {
    DOSE_PAGE: (DOSE_PLASMA, DOSE_ANTIXA),
    IMPAIRMENT_PAGE: (IMPAIRMENT_PLASMA, IMPAIRMENT_ANTIXA, IMPAIRMENT_URINE),
    DRUGS_PAGE: (DRUGS_PLASMA, DRUGS_ANTIXA),
    COAGULATION_PAGE: (COAGULATION_ANTIXA, *COAGULATION_PANELS.values()),
    REGIMEN_PAGE: (REGIMEN_PLASMA, REGIMEN_ANTIXA),
}


def choice_name(knob: Knob, value: float) -> str:
    """Get the name of the choice or the stop of a knob, its label before a comma."""
    (label,) = (choice.label for choice in knob.choices if choice.value == value)
    return label.split(", ")[0]


def condition_label(page: str, at: Mapping[str, float], panel: Panel) -> str:
    """Get the label of a condition of a page: the dose and what differs.

    Args:
        page: the id of the page.
        at: the state of the knobs of a series.
        panel: a panel of the page, whose knobs name the values.

    Returns:
        The dose, then the food where it is not fasted, the body weight, the
        renal function and the drug where they are not the reference, and
        the interval of repeated doses.
    """
    knobs = {knob.id: knob for knob in panel.knobs}
    parts = [mg(at["dose"])]
    if page == REGIMEN_PAGE:
        parts[0] += f" {choice_name(INTERVAL_KNOB, at['interval'])}"
        if at["days"] != knobs["days"].default:
            parts.append(f"{at['days']:g} days")
    if at.get("food", 0.0) != 0.0:
        parts.append(choice_name(FOOD, at["food"]))
    if "bw" in at and at["bw"] != knobs["bw"].default:
        parts.append(f"{at['bw']:g}{NBSP}kg")
    if at.get("renal", REFERENCE) != REFERENCE:
        parts.append(choice_name(knobs["renal"], at["renal"]))
    if at.get("comedication", float(NONE)) != float(NONE):
        parts.append(COMEDICATIONS[int(at["comedication"])].name)
    return ", ".join(parts)


def scenarios(build: Build, page: str) -> tuple[Scenario, ...]:
    """Get the scenarios of a page of a build, one per condition of its data.

    Args:
        build: the build.
        page: the id of the page.

    Returns:
        A scenario per condition of a series of a panel of the page, which
        sets the knobs of the condition, by the dose.
    """
    panels = BUILD_PANELS[build.variant]
    seen: list[dict[str, float]] = []
    for panel_id in PAGE_PANELS[page]:
        for data in panels[panel_id].data:
            at = dict(data.at or {})
            if at not in seen:
                seen.append(at)
    first = panels[PAGE_PANELS[page][0]]
    # by the dose, a condition of one dose in the order of its first series
    ordered = sorted(seen, key=lambda at: at["dose"])
    return tuple(
        Scenario(id=f"condition_{k}", label=condition_label(page, at, first), values=at)
        for k, at in enumerate(ordered)
    )


#: the scenarios of every page of every build, by the variant and the page: a
#: condition of the study data of one build is no state of the other, whose
#: renal function and body weight offer other stops (`AppVariant.scenarios`)
SCENARIOS: dict[str, dict[str, tuple[Scenario, ...]]] = {
    build.variant: {
        page: found for page in PAGE_PANELS if (found := scenarios(build, page))
    }
    for build in (MALE_BUILD, FEMALE_BUILD)
}

#: the pages of the app of the model
PAGES: tuple[AppPage, ...] = (
    AppPage(
        id=DOSE_PAGE,
        title="Dose and food",
        panels=PAGE_PANELS[DOSE_PAGE],
        scan=(PageScan(knob="dose"), PageScan(knob="food"), PageScan(knob="bw")),
    ),
    AppPage(
        id=IMPAIRMENT_PAGE,
        title="Kidney and liver",
        panels=PAGE_PANELS[IMPAIRMENT_PAGE],
        scan=(PageScan(knob="renal"), PageScan(knob="cirrhosis")),
    ),
    AppPage(
        id=DRUGS_PAGE,
        title="Drug interactions",
        panels=PAGE_PANELS[DRUGS_PAGE],
        scan=(PageScan(knob="comedication"),),
    ),
    AppPage(
        id=COAGULATION_PAGE,
        title="Anticoagulation",
        panels=PAGE_PANELS[COAGULATION_PAGE],
        scan=(PageScan(knob="dose"),),
    ),
    AppPage(
        id=REGIMEN_PAGE,
        title="Repeated doses",
        panels=PAGE_PANELS[REGIMEN_PAGE],
        scan=(PageScan(knob="interval"), PageScan(knob="dose")),
    ),
    AppPage(
        id=BODY_PAGE,
        title="Whole-body model",
        panels=tuple(FIGURE_PANELS),
        figure=True,
        size="small",
    ),
)
