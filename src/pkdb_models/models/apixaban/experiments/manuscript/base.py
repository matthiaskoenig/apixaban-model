"""The base of the figures of the manuscript: a scan and studies in one experiment.

A figure of the manuscript (Myshkina2026, see `figures.PREPRINT`) has a part
of a scan of the model, the pharmacokinetic and pharmacodynamic parameters
over the scanned factor with the means of the studies, and a part of the
timecourses of the studies, the simulations with their data. Its experiment
is a composite: it creates the experiments of its studies (`study_panels`)
and takes their datasets and simulations under the name of the study
(`<study>__<key>`, e.g. the simulation `Frost2013__D5` and its task
`task_Frost2013__D5`), so the protocols of a study are written once, in its
experiment, and every simulation runs on the build of the sex of its study
(`sex_of`). The figures of the studies are taken as well, their data renamed
alike (`figures`), so a run over the draws of the fitted parameters
(`run_simulation ... --uncertainty`) draws their curves as bands, as it does
in the experiment of the study. The chart of the figure (`charts`) draws the
scan with the methods of `ApixabanParameterScan` and places the panels of the
studies, resolved by sbmlsim (`sbmlsim.plot.resolve.figure_chart`), below
it, each titled with its study. The composite has no fit mappings, so the
fits and the assessment of the credibility see every study once.

The panels of the scan show the parameter over the scanned factor (black
line, the points of the scan in the colours of the scan, the default marked
by the dashed line) with the means of the studies (markers per study, the
legend `Studies` right of the figure, the error bars the SD, a dashed line
the range of a median); the data of a dose other than the dose of the scan
(5 mg) are scaled to it, but in the scan of the dose.
"""

import copy
from collections.abc import Mapping
from functools import cached_property
from pathlib import Path
from typing import Any, ClassVar, NamedTuple, override

import numpy as np
import pandas as pd
from pkpdsim.sex import Sex
from sbmlsim.data import Data, DataSet, rename_units
from sbmlsim.model import AbstractModel
from sbmlsim.plot import Figure
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, legend_loc_spec
from sbmlsim.plot.resolve import figure_chart
from sbmlsim.simulation import Scan, Simulation

from pkdb_models.models.apixaban.experiments.base_experiment import (
    ApixabanSimulationExperiment,
)
from pkdb_models.models.apixaban.experiments.scans.scan_parameters import (
    _FILLSTYLES,
    _SHAPES,
    ApixabanParameterScan,
    Marker,
    ScanSpec,
)

#: the separator of the name of a study and the key of its simulation, data or
#: figure
SEPARATOR = "__"
#: the size of a panel [inch] and the pixels of an inch of a chart
PANEL_WIDTH = 7.0
PANEL_HEIGHT = 5.0
PX_PER_INCH = 72
#: the fonts of the figures [pt]
FONTS: dict[str, float | str] = {
    "label": 15,
    "label_weight": "bold",
    "tick": 13,
    "legend": 10,
    "plot_title": 15,
    "plot_title_weight": "bold",
    "colorbar_label": 13,
}
#: the size of the legends of the panels of the studies [pt]
STUDY_LEGEND_SIZE = 9
#: the size of the letters of the parts of a figure [pt]
LETTER_SIZE = 28
#: the position of a letter in the axes of its panel, above its upper left corner
LETTER_POSITION = (-0.16, 1.06)

#: the scan of the fed state: from fasted (0, the default) to fed (1), the
#: slower gastric emptying of the fed state of the library (`FED`)
FOOD_SCAN: ScanSpec = {
    "parameter": "FED",
    "default": 0.0,
    "range": np.linspace(0.0, 1.0, 11),
    "scale": "linear",
    "colormap": "Purples",
    "units": "dimensionless",
    "label": "fed state [-]",
    "ticks": {0.0: "fasted", 0.5: "0.5", 1.0: "fed"},
}


class StudyPanel(NamedTuple):
    """Panels of a figure of a study which a figure of the manuscript shows."""

    #: the experiment of the study
    study: type[ApixabanSimulationExperiment]
    #: the key of the figure in the experiment of the study
    figure: str
    #: the subplots of the figure, by their position in it
    plots: tuple[int, ...]
    #: the location of their legends in their panels (`LEGEND_LOCS` of the charts), a fixed
    #: one: at `best` a legend which covers data goes right of its panel and
    #: shifts the columns of the grid
    legend_loc: str = "upper right"
    #: whether they show their legends; a panel whose curves are those of the
    #: panel before it (the urine beside the plasma of the same groups) shows
    #: none
    legend: bool = True


class ManuscriptFigure(ApixabanParameterScan):
    """A figure of the manuscript: a scan with the data of studies and the studies.

    Subclasses set the key of the figure (`figure_id`), the scan
    (`scan_key`), its parameters (`parameters`) and the panels of the studies
    (`study_panels`).
    """

    #: the key of the chart, the name of its file
    figure_id: ClassVar[str] = "Fig"
    #: the scan of the figure, a key of `ApixabanParameterScan.scan_map` or
    #: `food_scan`
    scan_key: ClassVar[str] = "dose_scan"
    #: the parameters of the panels of the scan, keys of `pk_labels` and
    #: `pd_labels`
    parameters: ClassVar[tuple[str, ...]] = ()
    #: the panels of the studies, in the order of the figure
    study_panels: ClassVar[tuple[StudyPanel, ...]] = ()
    #: the letters of the part of the scan and of the part of the studies, the
    #: letters of the preprint (its panel A is a drawing in most figures)
    letters: ClassVar[tuple[str, str]] = ("B", "C")
    #: the columns of the grid of the panels
    columns: ClassVar[int] = 4

    #: the variables of the simulations, those of every study and the fed
    #: state of the scan of the food
    selections = (*ApixabanSimulationExperiment.selections, "FED")
    #: the pharmacodynamic parameters, with the maximal ratio of the mPT
    pd_outputs: ClassVar[dict[str, str]] = {
        **ApixabanParameterScan.pd_outputs,
        "mpt_ratiomax": "COAG__mPT_ratio",
    }
    pd_labels: ClassVar[dict[str, str]] = {
        **ApixabanSimulationExperiment.pd_labels,
        "mpt_ratiomax": "mPTmax ratio",
    }
    pd_units: ClassVar[dict[str, str]] = {
        **ApixabanSimulationExperiment.pd_units,
        "mpt_ratiomax": "dimensionless",
    }

    # --- the composite -------------------------------------------------------
    @classmethod
    def studies(cls) -> tuple[type[ApixabanSimulationExperiment], ...]:
        """Get the studies of the figure, in the order of their panels."""
        return tuple(dict.fromkeys(panel.study for panel in cls.study_panels))

    @cached_property
    def parts(self) -> dict[str, ApixabanSimulationExperiment]:
        """Get the experiments of the studies by their name, created once.

        They share the models, the data paths, the unit registry and the
        settings of this experiment, so the doses of a study after the first
        (`add_doses`) are added in the units of the loaded models.
        """
        parts: dict[str, ApixabanSimulationExperiment] = {}
        for study in self.studies():
            part = study(
                sid=study.__name__,
                base_path=self.base_path,
                data_path=self.data_path,
                ureg=self.ureg,
                **self.settings,
            )
            part._models = self._models
            parts[study.__name__] = part
        return parts

    @classmethod
    def sex_of(cls, simulation: str) -> Sex:
        """Get the sex of a simulation: the one of its study, else the one of the figure."""
        name, separator, key = simulation.partition(SEPARATOR)
        studies = {study.__name__: study for study in cls.studies()}
        if separator and name in studies:
            return studies[name].sex_of(key)
        return super().sex_of(simulation)

    @override
    def models(self) -> dict[str, AbstractModel | Path]:
        """Get the builds of every sex the studies simulate, see `PKPDSimulationExperiment.models`."""
        sexes = dict.fromkeys(
            [
                Sex(self.sex),
                *(Sex(study.sex) for study in self.studies()),
                *(
                    Sex(sex)
                    for study in self.studies()
                    for sex in study.simulation_sexes.values()
                ),
            ]
        )
        return {
            self.model_id(sex): AbstractModel(
                source=self.pkpd_model.model_path_of(sex),
                language_type=AbstractModel.LanguageType.SBML,
                changes={},
            )
            for sex in sexes
        }

    @cached_property
    def scan_map(self) -> dict[str, ScanSpec]:
        """Get the scan of the figure, of the scans of the model and the fed state."""
        scans = {
            **ApixabanParameterScan.scan_map.func(self),
            "food_scan": FOOD_SCAN,
        }
        return {self.scan_key: scans[self.scan_key]}

    @override
    def datasets(self) -> dict[str, DataSet]:
        datasets: dict[str, DataSet] = {}
        for name, part in self.parts.items():
            # the figures of a study may read its datasets (`figures`)
            part._datasets.update(part.datasets())
            for key, dataset in part._datasets.items():
                datasets[f"{name}{SEPARATOR}{key}"] = dataset
        return datasets

    @override
    def simulations(self) -> dict[str, Scan | Simulation]:  # ty: ignore[incompatible-method-override]
        simulations: dict[str, Scan | Simulation] = dict(super().simulations())
        for name, part in self.parts.items():
            part._simulations.update(part.simulations())
            for key, simulation in part._simulations.items():
                simulations[f"{name}{SEPARATOR}{key}"] = simulation
        return simulations

    @override
    def figures(self) -> dict[str, Figure]:
        """Get the figures of the studies which the figure shows, their data renamed.

        The task and the dataset of every data of a figure of a study get the
        name of the study (`<study>__<key>`), so the figure reads the results
        and the datasets of this experiment.
        """
        own: dict[str, dict[str, Figure]] = {}
        figures: dict[str, Figure] = {}
        for panel in self.study_panels:
            name = panel.study.__name__
            key = f"{name}{SEPARATOR}{panel.figure}"
            if key in figures:
                continue
            if name not in own:
                own[name] = self.parts[name].figures()
            figure = own[name][panel.figure]
            renamed: dict[int, Data] = {}
            for plot in figure.get_plots():
                for item in [*plot.curves, *plot.areas, *plot.bands]:
                    for attribute, value in list(vars(item).items()):
                        if isinstance(value, Data):
                            setattr(item, attribute, _renamed(value, name, renamed))
            figure.experiment = self
            figure.sid = key
            figures[key] = figure
        return figures

    # --- the chart -----------------------------------------------------------
    @override
    def charts(self) -> dict[str, Chart]:
        """Get the figure: the panels of the scan, then the panels of the studies."""
        columns = self.columns
        scan_rows = -(-len(self.parameters) // columns)
        panels = self.study_positions()
        study_rows = 1 + max((row for _, _, row, _ in panels), default=-1)
        markers, df_exp = self.study_markers()
        chart = Chart(
            columns * PANEL_WIDTH * PX_PER_INCH,
            (scan_rows + study_rows) * PANEL_HEIGHT * PX_PER_INCH,
            rows=scan_rows + study_rows,
            columns=columns,
            wspace=0.35,
            hspace=0.45,
            fonts=FONTS,
            legends=[
                {
                    "groups": [f"study_{k}" for k in range(len(markers))],
                    "position": "right",
                    "title": "Studies",
                }
            ]
            if markers
            else None,
        )
        table = self._parameters()[f"scan_po_{self.scan_key}"]
        for k, parameter in enumerate(self.parameters):
            plot = self.scan_panel(
                chart, k // columns, k % columns, parameter, table, df_exp, markers
            )
            if k % columns == 0:
                self._colorbar(plot, self.scan_map[self.scan_key])
            if k == 0:
                _draw_letter(plot, self.letters[0])
                # the entries of the legend of the studies: their markers in grey
                for j, (study, marker) in enumerate(markers.items()):
                    plot.curve(
                        [np.nan],
                        [np.nan],
                        line="none",
                        marker=marker.shape,
                        marker_fill_style=marker.fillstyle,
                        marker_fill="grey",
                        marker_fill_alt="white",
                        marker_edge="black",
                        size=9.0,
                        color="black",
                        label=study,
                        legend=f"study_{j}",
                    )
        spec = chart.spec()
        resolved: dict[str, dict[str, Any]] = {}
        for j, (panel, k, row, column) in enumerate(panels):
            name = panel.study.__name__
            key = f"{name}{SEPARATOR}{panel.figure}"
            if key not in resolved:
                resolved[key] = figure_chart(self, self._figures[key]).spec()
            plot = _imported(resolved[key]["plots"][k], f"s{j}_")
            plot["id"] = f"p{len(spec['plots'])}"
            plot["row"] = scan_rows + row
            plot["column"] = column
            plot["row_span"] = plot["column_span"] = 1
            plot["title"] = name
            plot["legend"] = panel.legend
            plot["legend_loc"] = legend_loc_spec(panel.legend_loc)
            plot["legend_size"] = float(STUDY_LEGEND_SIZE)
            if j == 0:
                plot["elements"].append(_letter_spec(self.letters[1]))
            spec["plots"].append(plot)
        return {self.figure_id: Chart.from_spec(spec)}

    def study_positions(self) -> list[tuple[StudyPanel, int, int, int]]:
        """Get the panels of the studies with their row and column below the scan.

        The panels of a study follow each other; a study starts a new row
        unless all its panels fit into the rest of the row.

        Returns:
            The panels of the study, the position of the subplot in its
            figure and the row and the column of the panel, from 0.
        """
        groups: dict[str, list[tuple[StudyPanel, int]]] = {}
        for panel in self.study_panels:
            groups.setdefault(panel.study.__name__, []).extend(
                (panel, k) for k in panel.plots
            )
        positions: list[tuple[StudyPanel, int, int, int]] = []
        row, column = 0, 0
        for subplots in groups.values():
            if column and column + len(subplots) > self.columns:
                row, column = row + 1, 0
            for panel, k in subplots:
                positions.append((panel, k, row, column))
                column += 1
                if column == self.columns:
                    row, column = row + 1, 0
        return positions

    # --- the panels of the scan ----------------------------------------------
    def study_data(self) -> pd.DataFrame:
        """Get the parameters of the studies of the scan, of apixaban.

        The table of the scan in `study_data/` of the scans, whose
        international units of the anti-factor Xa activity read as the units
        of the data (`data_units`).
        """
        df = rename_units(
            pd.read_csv(self.study_data_files[self.scan_key], sep="\t", comment="#"),
            self.data_unit_names(),
        )
        return df[df["substance"] == self.data_substance]

    def study_markers(self) -> tuple[dict[str, Marker], pd.DataFrame]:
        """Get the markers of the studies with data of the parameters of the figure.

        Returns:
            The marker of every study by its name, alphabetically, and the
            data of the parameters of the figure.
        """
        df = self.study_data()
        df = df[df["parameter"].isin(self.parameters)]
        studies = sorted(df["study"].astype(str).unique())
        markers = {
            study: Marker(
                _SHAPES[k % len(_SHAPES)],
                _FILLSTYLES[(k // len(_SHAPES)) % len(_FILLSTYLES)],
            )
            for k, study in enumerate(studies)
        }
        return markers, df

    def scan_panel(
        self,
        chart: Chart,
        row: int,
        column: int,
        parameter: str,
        table: pd.DataFrame,
        df_exp: pd.DataFrame,
        markers: Mapping[str, Marker],
    ) -> ChartPlot:
        """Draw a parameter over the scanned factor with the data of the studies.

        Args:
            chart: the chart.
            row: the row of the panel.
            column: the column of the panel.
            parameter: the parameter, a key of `pk_labels` or `pd_labels`.
            table: the parameters of the points of the scan (`_parameters`).
            df_exp: the parameters of the studies.
            markers: the markers of the studies.

        Returns:
            The panel.
        """
        scan = self.scan_map[self.scan_key]
        res = self.results[f"task_scan_po_{self.scan_key}"]
        x = self._scanned(res, scan)
        y, lower, upper = self._summary(
            table, parameter, self._parameter_unit(parameter)
        )
        points = self._study_points(
            df_exp[df_exp["parameter"] == parameter],
            parameter,
            dict(markers),
            self.scan_key,
            scan,
        )
        top = max(
            [float(np.nanmax(upper)), *(self._point_top(point) for point in points)]
        )
        plot = chart.plot(
            row,
            column,
            x=self._scan_axis(scan),
            y=ChartAxis(
                label=self._parameter_label(parameter),
                min=0.0,
                max=1.1 * top if top > 0 else 1.0,
            ),
            # the legend of the studies of the figure takes the entries of the
            # first panel, a figure legend takes only groups of plots with one
            legend=row == 0 and column == 0,
        )
        plot.rule(
            scan["default"],
            orientation="vertical",
            color="grey",
            line="dashed",
            width=1.5,
        )
        if self.uncertainty is not None:
            plot.band(
                x,
                lower,
                upper,
                color="black",
                fill_opacity=self.band_alpha,
                line="none",
            )
        plot.curve(x, y, color="black", width=2.5)
        for xk, yk, color in zip(x, y, self._colors(scan, x), strict=True):
            plot.curve(
                [xk],
                [yk],
                line="none",
                marker="circle",
                size=7.0,
                color=color,
                marker_edge="black",
                marker_edge_width=1.0,
            )
        for point in points:
            self._add_data_point_to_plot(plot, point)
        return plot

    @override
    def get_class_data(self, scan_id: str) -> dict[str, float]:
        """Get the values of the scanned parameter of the conditions, fasted and fed of the food."""
        if scan_id == "food_scan":
            return {"fasted": 0.0, "fed": 1.0}
        return super().get_class_data(scan_id)

    @override
    def get_color_map(self, scan_key: str) -> dict[str, str] | None:
        """Get the colors of the conditions, of fasted and fed those of the scan of the food."""
        if scan_key == "food_scan":
            scan = self.scan_map[scan_key]
            return {"fasted": self._color(scan, 0.0), "fed": self._color(scan, 1.0)}
        return super().get_color_map(scan_key)

    @override
    def _scan_axis(self, scan_info: ScanSpec) -> ChartAxis:
        """Get the axis of the scanned factor, with the named values of the colour bar."""
        ticks = scan_info.get("ticks")
        named = ticks is not None and (
            scan_info["scale"] == "log"
            or any(not _is_number(text) for text in ticks.values())
        )
        return ChartAxis(
            label=scan_info["label"],
            scale=scan_info["scale"],
            ticks=list(ticks) if named and ticks else None,
            tick_labels=list(ticks.values()) if named and ticks else None,
        )


def _is_number(text: str) -> bool:
    """Get whether a label of a tick is a number."""
    try:
        float(text)
    except ValueError:
        return False
    return True


def _renamed(data: Data, study: str, renamed: dict[int, Data]) -> Data:
    """Get data of a study which read the tasks and datasets of the composite.

    Args:
        data: the data of a figure of the study.
        study: the name of the study.
        renamed: the data renamed so far by the id of the object, which every
            curve of a figure reading the same data shares.

    Returns:
        A copy whose task and dataset (and those of the variables of a
        function) are prefixed with the name of the study.
    """
    if id(data) in renamed:
        return renamed[id(data)]
    copied = copy.copy(data)
    if data.task_id is not None:
        copied.task_id = (
            f"task_{study}{SEPARATOR}{data.task_id.removeprefix('task_')}"
            if data.task_id.startswith("task_")
            else f"{study}{SEPARATOR}{data.task_id}"
        )
    if data.dset_id is not None:
        copied.dset_id = f"{study}{SEPARATOR}{data.dset_id}"
    if data._sid:
        copied._sid = f"{study}{SEPARATOR}{data._sid}"
    copied.variables = {
        key: _renamed(value, study, renamed) for key, value in data.variables.items()
    }
    renamed[id(data)] = copied
    return copied


def _imported(plot: Mapping[str, Any], prefix: str) -> dict[str, Any]:
    """Get the spec of a plot of another chart with its ids and groups prefixed.

    The ids of the elements and the legend groups are those of the chart the
    plot was drawn in; prefixed they are unique in the figure.
    """
    imported = copy.deepcopy(dict(plot))
    for element in imported.get("elements", []):
        if "id" in element:
            element["id"] = f"{prefix}{element['id']}"
        if element.get("legend"):
            element["legend"] = f"{prefix}{element['legend']}"
    for key in ("legend_order", "legend_tuples"):
        if imported.get(key):
            imported[key] = [f"{prefix}{group}" for group in imported[key]]
    if imported.get("legend_swatches"):
        imported["legend_swatches"] = {
            f"{prefix}{group}": swatch
            for group, swatch in imported["legend_swatches"].items()
        }
    for legend in imported.get("legends") or []:
        legend["groups"] = [f"{prefix}{group}" for group in legend["groups"]]
    return imported


def _draw_letter(plot: ChartPlot, text: str) -> None:
    """Draw the letter of a part of the figure above the upper left corner of a panel."""
    x, y = LETTER_POSITION
    plot.text(
        x,
        y,
        text,
        coordinates="axes",
        size=LETTER_SIZE,
        weight="bold",
        baseline="bottom",
        clip=False,
    )


def _letter_spec(text: str) -> dict[str, Any]:
    """Get the spec of the letter of a part of the figure, see `_draw_letter`."""
    chart = Chart()
    _draw_letter(chart.plot(), text)
    (element,) = chart.spec()["plots"][0]["elements"]
    element["id"] = f"letter_{text}"
    return element
