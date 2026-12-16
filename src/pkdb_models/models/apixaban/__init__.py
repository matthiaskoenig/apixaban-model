"""Apixaban: PBPK/PD model of apixaban and its anticoagulant effect.

The paths of the model and its model object `MODEL`, which the commands
`run_simulation`, `run_fit`, `run_report` and `run_identifiability` of pkpdsim
run by its package `pkdb_models.models.apixaban`.
"""

from pathlib import Path

from pkpdsim.model import ExtraAction, FigureSettings, PKPDModel, PKPDReleaseSettings
from sbmlsim.panel import App, AppVariant
from sbmlsim.project import SimulatorSettings
from sbmlsim.release.settings import Author, FigurePage

from pkdb_models.models.apixaban.panels import FIGURE, PAGES, SCENARIOS
from pkdb_models.models.apixaban.tolerances import ABSOLUTE_TOLERANCE

APIXABAN_PATH = Path(__file__).parent

MODEL_BASE_PATH = APIXABAN_PATH / "models" / "output" / "models"
MODEL_PATH = MODEL_BASE_PATH / "apixaban_body_flat.xml"
# the female build, on which the studies and groups of mostly women run
FEMALE_MODEL_PATH = MODEL_BASE_PATH / "apixaban_body_female_flat.xml"

DATA_PATH_BASE = APIXABAN_PATH / "data"
DATA_PATH_APIXABAN = DATA_PATH_BASE / "apixaban"
DATA_PATH_EDOXABAN = DATA_PATH_BASE / "edoxaban"
DATA_PATHS = [
    DATA_PATH_APIXABAN,
    DATA_PATH_EDOXABAN,
]

RELEASE = PKPDReleaseSettings(
    title=(
        "Physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model"
        " of apixaban"
    ),
    repository="matthiaskoenig/apixaban-model",
    doi="10.5281/zenodo.18877904",
    authors=(
        Author(
            "Myshkina, Mariia",
            "0009-0000-7769-2154",
            "Humboldt-Universität zu Berlin, Faculty of Life Sciences, Department of Biology, Institute of Theoretical Biology, Systems Medicine of the Liver",
        ),
        Author(
            "Chang, Linh",
            "0009-0004-8004-3314",
            "Humboldt-Universität zu Berlin, Faculty of Life Sciences, Department of Biology",
        ),
        Author(
            "Metternich, Johannes",
            "0009-0004-1700-892X",
            "Technische Universität Berlin",
        ),
        Author("Badon, Shelee", "0009-0005-9147-0028", "Freie Universität Berlin"),
        Author("Babaeva, Mariia", "0009-0007-6659-7638", "Charité Berlin"),
        Author(
            "Elias, Michelle",
            "0009-0005-7959-3164",
            "Humboldt-University Berlin, Institute for Theoretical Biology, Berlin",
        ),
        Author(
            "König, Matthias",
            "0000-0003-1725-179X",
            (
                "University of Lübeck, Lübeck, Germany; "
                "University Hospital Schleswig-Holstein, Campus Lübeck, "
                "First Department of Medicine, Lübeck, Germany; "
                "Humboldt-Universität zu Berlin, Faculty of Life Sciences, "
                "Department of Biology, Institute of Theoretical Biology, Berlin, Germany"
            ),
        ),
    ),
    keywords=(
        "model",
        "apixaban",
        "factor Xa inhibitor",
        "anticoagulation",
        "pharmacokinetics",
        "pharmacodynamics",
        "PBPK/PD",
        "physiologically based pharmacokinetic/ pharmacodynamic model",
        "SBML",
    ),
    docker_image="matthiaskoenig/apixaban",
    funding=(
        "Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B)."
    ),
    description=(
        "This repository provides the apixaban physiologically based"
        " pharmacokinetic/pharmacodynamic (PBPK/PD) model: the absorption,"
        " the hepatic metabolism by CYP3A4, the renal excretion and the"
        " intestinal secretion of apixaban, its metabolites and the"
        " anticoagulant effects (anti-factor Xa activity, INR, PT, aPTT)."
    ),
    first_year=2025,
    data_license=None,
    # the figures of the manuscript (the action `manuscript`) as a page of the
    # site of the release
    figure_pages=(
        FigurePage(
            action="manuscript", folder="manuscript", title="Manuscript figures"
        ),
    ),
)
"""The release of the model repository, whose title, authors and DOI the app
cites."""

#: the year of the latest release of the model repository, which the app cites;
#: it is given and not the current year, so the citation of the app does not
#: change on New Year, and it is raised with a release of another year
RELEASE_YEAR = 2026

# the app which places the interactive panels. The panels are declared per build
# (`panels.py`) and live in the SBML of each build, which the factory writes them
# into, so the model passes no `panels`: they would win over the annotation of
# every build
APP = App(
    title="Apixaban",
    subtitle="PBPK/PD model of apixaban and its anticoagulant effect",
    pages=PAGES,
    # the builds of the model, the male one first as the project has them, each
    # with the scenarios of its own study data: a condition of one build is no
    # state of the other, whose renal function and body weight offer other stops
    variants=(
        AppVariant(id="male", label="male", scenarios=SCENARIOS["male"]),
        AppVariant(id="female", label="female", scenarios=SCENARIOS["female"]),
    ),
    # the drawing of the whole-body model, whose places pick the panels of the
    # page of the body figure, alike in both builds (`panels.FIGURE`)
    figure=FIGURE,
    citation=RELEASE.citation(RELEASE_YEAR, markdown=False),
    doi=RELEASE.doi,
    # the licenses of the parts of the release (`Project.default_app_licenses`),
    # which the factory checks against the data license of the release
    licenses=RELEASE.app_licenses,
)

MODEL = PKPDModel(
    name="apixaban",
    package=__name__,
    title="Apixaban PBPK/PD model",
    path=APIXABAN_PATH,
    model_path=MODEL_PATH,
    female_model_path=FEMALE_MODEL_PATH,
    data_paths=tuple(DATA_PATHS),
    archive_path=MODEL_BASE_PATH.parent / "apixaban_model.omex",
    factory=".models.factory:create_apixaban_models",
    experiments=".simulations:EXPERIMENTS",
    fit_definitions=".fitting.fitting:FIT_DEFINITIONS",
    sensitivities={"sensitivity": ".sensitivity.sensitivity_analysis:SENSITIVITY"},
    # the complete analysis from the adopted fits, `run_pipeline`
    pipeline=".pipeline:PIPELINE",
    # the contexts of use of the model and their evidence
    credibility=".credibility:CREDIBILITY",
    simulator=SimulatorSettings(
        absolute_tolerance=ABSOLUTE_TOLERANCE, relative_tolerance=1e-10
    ),
    figures=FigureSettings(formats=("svg",), fig_dpi=300, legend_fontsize=9.5),
    # the figures of the manuscript and their interactive pages into
    # `results/manuscript`
    extra_actions=(
        ExtraAction(
            name="manuscript",
            help="draw the figures of the manuscript into results/manuscript",
            function=".experiments.manuscript.figures:create_figures",
        ),
    ),
    fit_identifiability=True,
    # the adopted fits, whose values the factory takes (`models/fits.py`)
    fits=("PK_20261209_022217__2152a", "PD_20261209_023047__ed100"),
    app=APP,
    release=RELEASE,
)
"""The apixaban model: its commands, see `pkpdsim.model`."""
