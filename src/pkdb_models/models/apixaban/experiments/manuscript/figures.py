"""The figures of the results of the manuscript, with an interactive version.

`run_simulation pkdb_models.models.apixaban --action manuscript` runs the
experiments of the figures (`EXPERIMENTS["manuscript"]` of `simulations.py`)
into `manuscript_run/` of the results of the model (`-r` moves them) and
writes every figure into `manuscript/` under the name of its module, e.g.
`Fig2_dose_dependency`: the SVG, the PNG and the spec of its chart (JSON),
and the page `Fig2_dose_dependency.html`, which draws the figure from its
spec as an interactive SVG (a click on a legend entry hides its group, a
click on a curve selects it, the point under the pointer is read out; the
script of the figures of sbmlsim's reports, `sbmlsim.report.figures`).
`index.html` shows all figures with their captions, the docstrings of their
modules, and every page names the manuscript (`PREPRINT`, its DOI). Figure 1
is the model itself (`fig1_model`): the interactive figures of the whole body
and of the schematic of the model, which the factory writes beside the models
(`models/output/models`), embedded in its page and in the index. The figures
are results, regenerated and not tracked; a release of the model draws them
with its experiments (they are in `EXPERIMENTS["all"]`).
"""

import argparse
import importlib
import shutil
from pathlib import Path

from pkpdsim.model import PKPDModel
from sbmlsim.report.figures import FIGURE_SCRIPT, page_figure, write_figure_script
from sbmlsim.report.render import escape_html

#: the manuscript whose figures these are, named on every page
PREPRINT = (
    "Myshkina M, Babaeva M, Nguyen LC, Bedón S, Metternich J, Elias M, König M. "
    "An Open and Reproducible Digital Twin for Personalised Anticoagulant "
    "Therapy: Modelling Apixaban Pharmacokinetics and Pharmacodynamics. "
    "Preprints.org 2026, 202605.0249 v1"
)
#: the DOI of the manuscript
PREPRINT_DOI = "10.20944/preprints202605.0249.v1"
#: the page of the manuscript
PREPRINT_URL = "https://www.preprints.org/manuscript/202605.0249/v1"

#: the formats of the figures: the vector figure and a raster image; the spec
#: of the chart (JSON) is written beside them
FORMATS = ("svg", "png")

#: the style of the pages, the figures in the width of the window
STYLE = """\
body { font-family: sans-serif; max-width: 1500px; margin: 2em auto; padding: 0 1em;
  line-height: 1.5; color: #1f2328; }
nav a { margin-right: 1em; }
figure { margin: 1em 0 3em; }
figure img, figure svg { width: 100%; height: auto; background: #fff; }
/* the script of the figures draws an interactive SVG in place of the image */
figure[data-hydrated] > img { display: none !important; }
figcaption { color: #59636e; font-size: 0.95em; margin-top: 0.5em; }
figcaption p { margin: 0.4em 0; }
.source { color: #59636e; }
"""


def _caption(doc: str) -> tuple[str, str]:
    """Get the title and the caption of a figure from the docstring of its module."""
    title, _, body = doc.strip().partition("\n")
    paragraphs = [" ".join(p.split()) for p in body.strip().split("\n\n") if p.strip()]
    caption = "".join(f"<p>{escape_html(p)}</p>" for p in paragraphs)
    return title.strip().rstrip("."), caption


def _citation() -> str:
    """Get the paragraph which names the manuscript of the figures."""
    return (
        f'<p class="source">The figures of the results of {escape_html(PREPRINT)}, '
        f'<a href="{PREPRINT_URL}">doi:{PREPRINT_DOI}</a>, drawn with the current '
        "model.</p>"
    )


def _page(title: str, body: str) -> str:
    """Get a page of figures, which loads the script that makes them interactive."""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f"<title>{escape_html(title)}</title>\n"
        f"<style>\n{STYLE}</style>\n"
        f'<script src="{FIGURE_SCRIPT}" defer></script>\n'
        f"</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


def create_figures(
    model: PKPDModel, options: argparse.Namespace, results_dir: Path
) -> None:
    """Run the experiments of the figures and write the figures and their pages."""
    # imported here: the registry imports the model object, which references
    # this function
    from pkdb_models.models.apixaban.experiments.manuscript.base import (
        ManuscriptFigure,
    )
    from pkdb_models.models.apixaban.simulations import EXPERIMENTS

    # the output of a run of the run layer is relative to the working directory
    # (`--out results/...`), while `run_experiments` places a relative folder
    # below the simulations of the model: both are taken absolute
    results_dir = Path(results_dir).resolve()
    output_dir = results_dir / "manuscript"
    # the runs of the experiments beside the figures, so the folder of the
    # figures holds only what its pages show (a release copies it into its site)
    run_dir = results_dir / "manuscript_run"
    # the folders are written by this action alone: the figures of an earlier
    # run (a figure renamed or renumbered since) go
    for folder in (output_dir, run_dir):
        if folder.exists():
            shutil.rmtree(folder)
    model.run_experiments(
        EXPERIMENTS["manuscript"],
        output_dir=run_dir,
        figure_formats=FORMATS,
        simulator=options.simulator,
        n_workers=options.n_workers,
        uncertainty=options.uncertainty,
    )
    output_dir.mkdir(parents=True)
    write_figure_script(output_dir)
    sections: list[str] = []
    links: list[str] = []
    # Figure 1: the interactive figures of the model, written by the factory
    from pkdb_models.models.apixaban.experiments.manuscript import fig1_model

    title, caption = _caption(fig1_model.__doc__ or "Figure 1")
    snippets = "\n".join(
        (model.factory_dir / name).read_text(encoding="utf-8")
        for name in fig1_model.SNIPPETS
    )
    figure = f"<figure>{snippets}<figcaption>{caption}</figcaption></figure>"
    (output_dir / "Fig1_model.html").write_text(
        _page(
            title,
            f'<nav><a href="index.html">all figures</a></nav>\n'
            f"<h1>{escape_html(title)}</h1>\n{_citation()}\n{figure}",
        ),
        encoding="utf-8",
    )
    links.append('<a href="#Fig1_model">Fig1</a>')
    sections.append(
        f'<section id="Fig1_model">\n<h2><a href="Fig1_model.html">'
        f"{escape_html(title)}</a></h2>\n{figure}\n</section>"
    )
    for experiment in EXPERIMENTS["manuscript"]:
        if not issubclass(experiment, ManuscriptFigure):
            raise TypeError(f"'{experiment.__name__}' is no figure of the manuscript.")
        # the name of the module of the figure, e.g. Fig2_dose_dependency
        module = experiment.__module__.rsplit(".", 1)[-1]
        stem = module.capitalize()
        drawn_name = f"{experiment.__name__}_{experiment.figure_id}"
        for suffix in (*FORMATS, "json"):
            drawn = sorted(run_dir.rglob(f"{drawn_name}.{suffix}"))
            if not drawn:
                raise FileNotFoundError(
                    f"The figure '{drawn_name}.{suffix}' was not drawn."
                )
            shutil.copyfile(drawn[0], output_dir / f"{stem}.{suffix}")
        doc = importlib.import_module(experiment.__module__).__doc__ or stem
        title, caption = _caption(doc)
        fields = page_figure(output_dir / f"{stem}.svg")
        size = (
            f' width="{fields["width"]}" height="{fields["height"]}"'
            if "width" in fields and "height" in fields
            else ""
        )
        spec = (
            f' data-figure="{escape_html(stem)}"'
            f' data-figure-spec-src="{escape_html(fields["spec_src"])}"'
            if "spec_src" in fields
            else ""
        )
        figure = (
            f"<figure{spec}>"
            f'<img src="{stem}.svg" alt="{escape_html(title)}"{size}>'
            f"<figcaption>{caption}</figcaption></figure>"
        )
        files = " ".join(
            f'<a href="{stem}.{suffix}">{suffix.upper()}</a>'
            for suffix in (*FORMATS, "json")
        )
        (output_dir / f"{stem}.html").write_text(
            _page(
                title,
                f'<nav><a href="index.html">all figures</a> {files}</nav>\n'
                f"<h1>{escape_html(title)}</h1>\n{_citation()}\n{figure}",
            ),
            encoding="utf-8",
        )
        links.append(f'<a href="#{stem}">{escape_html(experiment.figure_id)}</a>')
        sections.append(
            f'<section id="{stem}">\n<h2><a href="{stem}.html">'
            f"{escape_html(title)}</a></h2>\n<nav>{files}</nav>\n{figure}\n</section>"
        )
    (output_dir / "index.html").write_text(
        _page(
            "The figures of the apixaban manuscript",
            "<h1>The figures of the apixaban manuscript</h1>\n"
            f"{_citation()}\n<nav>{' '.join(links)}</nav>\n" + "\n".join(sections),
        ),
        encoding="utf-8",
    )
