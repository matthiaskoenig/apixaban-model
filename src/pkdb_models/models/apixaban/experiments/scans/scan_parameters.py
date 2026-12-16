"""Parameter scans of the apixaban model.

The oral dose, the renal function, the Child-Pugh severity of cirrhosis and
the body weight are scanned after a single oral dose of apixaban. The
figures show the timecourses of the scans and the pharmacokinetic and
pharmacodynamic parameters of `apixaban_pk` together with the data of the
studies, charts of sbmlsim drawn by the renderer of sbmlsim-core. The
colour bar of a scan is above the panels of the timecourses: a colormap of
matplotlib without its lightest colors, the colors of the impairment classes
at the values of the classes, or a diverging colormap without its light
center, centered at the default.
"""

from functools import cached_property
from pathlib import Path
from typing import Any, ClassVar, Literal, NamedTuple, NotRequired, TypedDict, override

import numpy as np
import pandas as pd
from pint import DimensionalityError
from sbmlsim import Q
from sbmlsim.data import rename_units
from sbmlsim.engine import import_core
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, ColorMap
from sbmlsim.result import ScanResult
from sbmlsim.result.scan import (
    point_band,
    point_timecourse,
    scan_dimensions,
    start_values,
)
from sbmlsim.simulation import Dimension, Scan, Simulation
from sbmlsim.units import short_unit
from sbmlutils.console import console

from pkdb_models.models.apixaban import MODEL
from pkdb_models.models.apixaban.apixaban_pk import summarize
from pkdb_models.models.apixaban.experiments.base_experiment import (
    ApixabanSimulationExperiment,
)

#: pharmacokinetic and pharmacodynamic parameters of the studies, one file per scan
STUDY_DATA_PATH = Path(__file__).parent / "study_data"


class ScanSpec(TypedDict):
    """Definition of a single parameter scan."""

    parameter: str
    #: value of the reference simulation
    default: float
    range: np.ndarray
    scale: Literal["linear", "log"]
    #: the colormap, a matplotlib colormap or the colors at positions from 0
    #: to 1 along the range
    colormap: str | list[tuple[float, str]]
    units: str
    label: str
    #: the labels of the ticks of the colorbar, the minimum, the default and
    #: the maximum of the range without
    ticks: NotRequired[dict[float, str]]


class Panel(NamedTuple):
    """A panel of the timecourses of a scan."""

    sid: str
    #: the end of the time axis [hr]
    tend: float
    #: the distance of the ticks of the time axis [hr]
    tick: float


class Marker(NamedTuple):
    """The marker of a study, a shape filled completely or on one half."""

    shape: str
    fillstyle: Literal["full", "left", "bottom"]


class StudyPoint(NamedTuple):
    """A data point of a study in a panel of the parameters of a scan."""

    #: the value of the scanned parameter
    x: float
    y: float
    #: the standard deviations of x and y, `None` without
    x_err: float | None
    y_err: float | None
    #: the range of the data, `None` without
    low: float | None
    high: float | None
    marker: Marker
    color: str


def _position(value: float, vmin: float, vmax: float) -> float:
    """Get the position of a value on a logarithmic axis from vmin to vmax."""
    return float((np.log10(value) - np.log10(vmin)) / (np.log10(vmax) - np.log10(vmin)))


def _with(values: np.ndarray, *extra: float) -> np.ndarray:
    """Get the sorted values of a scan with the values `extra` added."""
    return np.unique(np.concatenate([values, np.asarray(extra, dtype=float)]))


def _unit(unit: str) -> str:
    """Get a unit as written on an axis, `-` for a dimensionless quantity.

    The short form of pint, as sbmlsim writes the axes of the figures of the
    studies (`h`, `µmol`).
    """
    return short_unit(unit) or "-"


#: the diverging colormaps, whose light center is left out and centered at the
#: default of the scan
_DIVERGING = {"RdBu_r"}
#: the stops of every half of a diverging colormap without its light center
_DIVERGING_STOPS = 9
#: the shapes of the markers of the studies, shapes which are told apart at the
#: size of a marker (matplotlib's s ^ D v o * X P < >), filled, on the left half
#: and on the bottom half
_SHAPES = (
    "square",
    "triangle",
    "diamond",
    "triangle_down",
    "circle",
    "star",
    "x_filled",
    "plus_filled",
    "triangle_left",
    "triangle_right",
)
_FILLSTYLES: tuple[Literal["full", "left", "bottom"], ...] = ("full", "left", "bottom")


class ApixabanParameterScan(ApixabanSimulationExperiment):
    """Scan the effect of parameters on the pharmacokinetics and pharmacodynamics.

    A single oral dose of 5 mg apixaban, simulated for 96 hr, the end of the
    longest partial AUC of the studies (`apixaban_pk.AUC_END_TIMES`). The
    figures show the timecourses of apixaban, its metabolites and the
    coagulation in the first 48 hr and the excreted amounts in the 96 hr,
    and the pharmacokinetic and pharmacodynamic parameters over the scanned
    parameter with the data of the studies.

    In a run over the draws of the fitted parameters (`run_simulation
    pkdb_models.models.apixaban --uncertainty`) every point of a scan is
    simulated for every draw; the figures draw the median of the draws with
    the band of their quantiles.
    """

    #: the end of the simulations [hr]
    tend = 96
    #: the output times of a run over the draws [hr]: every 0.05 hr in the
    #: first day (absorption and maximum, tmax about 2 hr), every 0.5 hr after
    #: it. The grid of `steps` for every draw of every point would need about
    #: 3.5 GB, this grid 0.5 GB.
    times_uncertainty: ClassVar[tuple[float, ...]] = tuple(
        np.unique(
            np.concatenate([np.linspace(0, 24, 481), np.linspace(24, tend, 145)])
        ).tolist()
    )
    #: the oral dose of the scans [mg]
    dose_api = 5
    #: the opacity of the bands of the draws of the fitted parameters
    band_alpha = 0.15

    #: the variables of the figures and of the parameters of `apixaban_pk`
    selections = (
        "time",
        "PODOSE_api",
        "f_renal_function",
        "CP_severity",
        "BW",
        "Carm_api",
        "Carm_api_m1",
        "Carm_api_m7",
        "Aurine_api",
        "Aurine_api_m1",
        "Aurine_api_m7",
        "Afeces_api",
        "Afeces_api_m1",
        "Afeces_api_m7",
        "COAG__INR",
        "COAG__PT",
        "COAG__mPT",
        "COAG__aPTT",
        "COAG__antiXa_activity",
        "COAG__INR_ratio",
        "COAG__PT_ratio",
        "COAG__mPT_ratio",
        "COAG__aPTT_ratio",
    )

    #: the substance of the data of the studies
    data_substance = "apixaban"
    # parameters of the studies which scale with the dose
    scalable_params: ClassVar[list[str]] = [
        "cmax",
        "auc_inf_obs",
        "aucend_12",
        "aucend_24",
        "aucend_48",
        "aucend_72",
        "aucend_96",
        "inrmax",
        "ptmax",
        "apttmax",
        "antixa_activitymax",
        "inr_ratiomax",
        "pt_ratiomax",
        "aptt_ratiomax",
    ]
    #: the pharmacodynamic outputs of the pharmacodynamic parameters
    #: (`<output>max`, the maximum of the output)
    pd_outputs: ClassVar[dict[str, str]] = {
        "inrmax": "COAG__INR",
        "ptmax": "COAG__PT",
        "apttmax": "COAG__aPTT",
        "inr_ratiomax": "COAG__INR_ratio",
        "pt_ratiomax": "COAG__PT_ratio",
        "aptt_ratiomax": "COAG__aPTT_ratio",
        "antixa_activitymax": "COAG__antiXa_activity",
    }

    study_data_files: ClassVar[dict[str, Path]] = {
        "renal_scan": STUDY_DATA_PATH / "parameters_renal.tsv",
        "hepatic_scan": STUDY_DATA_PATH / "parameters_hepatic.tsv",
        "dose_scan": STUDY_DATA_PATH / "parameters_dose.tsv",
        "bodyweight_scan": STUDY_DATA_PATH / "parameters_bodyweight.tsv",
    }

    font: ClassVar[dict[str, str | int]] = {"weight": "bold", "size": 20}
    tick_font_size = 17

    #: the style of the markers of the data of the studies
    study_style: ClassVar[dict[str, Any]] = {
        "marker_edge": "black",
        "marker_edge_width": 0.8,
        "size": 8.0,
        "marker_fill_alt": "white",
        "opacity": 0.9,
        "line": "none",
    }

    @cached_property
    def scan_map(self) -> dict[str, ScanSpec]:
        """Get the scans by their keys.

        The renal scan has the renal functions of the classes of renal
        impairment, which are relative to the healthy GFR of the model
        (`renal_map`): it is built on the first access, so importing the scans
        loads no model.
        """
        renal = self.renal_map
        renal_colors = self.renal_colors
        cirrhosis = self.cirrhosis_map
        cirrhosis_colors = self.cirrhosis_colors
        #: the smallest renal function of the scan, the end stage renal disease
        rf_min = renal["End stage renal disease"]
        #: the largest severity of the scan, Child-Pugh C
        cp_max = cirrhosis["Severe cirrhosis"]
        return {
            "dose_scan": {
                "parameter": "PODOSE_api",
                "default": self.dose_api,
                # the doses of the studies, 2.5 to 50 mg
                "range": np.array([0.5, 1, 2.5, 5, 7.5, 10, 15, 20, 25, 35, 50]),
                "scale": "linear",
                "colormap": "Oranges",
                "units": "mg",
                "label": "apixaban dose [mg]",
                "ticks": {0.5: "0.5", 5: "5", 25: "25", 50: "50"},
            },
            "renal_scan": {
                "parameter": "f_renal_function",
                "default": 1.0,
                # the end stage renal disease to 2, with the default and the
                # classes of the GFR
                "range": _with(
                    np.array([0.1, 0.14, 0.27, 0.7, 1.4, 2.0]), 1.0, *renal.values()
                ),
                "scale": "log",
                # the colors of the classes at their renal function (of the end
                # stage renal disease to 2), light greens for a normal and an
                # increased renal function
                "colormap": [
                    (0.0, renal_colors["End stage renal disease"]),
                    *(
                        (_position(renal[key], rf_min, 2), renal_colors[key])
                        for key in (
                            "Severe renal impairment",
                            "Moderate renal impairment",
                            "Mild renal impairment",
                        )
                    ),
                    (_position(1.0, rf_min, 2), "#a1d99b"),
                    (1.0, "#c7e9c0"),
                ],
                "units": "dimensionless",
                "label": "renal function [-]",
                "ticks": {0.1: "0.1", 1.0: "1", 2.0: "2"},
            },
            "hepatic_scan": {
                "parameter": "CP_severity",
                "default": 0.0,
                # healthy (0) to Child-Pugh C (3) every 0.25, with the classes
                "range": np.linspace(0, cp_max, 13),
                "scale": "linear",
                # the colors of the classes at their severities
                "colormap": [
                    (0.0, "#d0e1f2"),
                    *(
                        (cirrhosis[key] / cp_max, cirrhosis_colors[key])
                        for key in (
                            "Mild cirrhosis",
                            "Moderate cirrhosis",
                            "Severe cirrhosis",
                        )
                    ),
                ],
                "units": "dimensionless",
                "label": "Child-Pugh severity [-]",
                "ticks": {
                    0.0: "0",
                    cirrhosis["Mild cirrhosis"]: "CPT A",
                    cirrhosis["Moderate cirrhosis"]: "CPT B",
                    cirrhosis["Severe cirrhosis"]: "CPT C",
                },
            },
            "bodyweight_scan": {
                "parameter": "BW",
                "default": 75.0,
                # the body weights of the studies, 38 to 170 kg
                "range": np.array([38, 45, 55, 65, 75, 90, 105, 120, 140, 170, 200]),
                "scale": "linear",
                "colormap": "RdBu_r",
                "units": "kg",
                "label": "body weight [kg]",
            },
        }

    #: the timecourses of the figures of the scans
    scan_sids: ClassVar[dict[str, list[str]]] = {
        "dose_scan": [
            "Carm_api",
            "Carm_api_m1",
            "Carm_api_m7",
            "Aurine_api",
            "Afeces_api",
        ],
        "renal_scan": [
            "Carm_api",
            "Aurine_api",
            "Aurine_api_m1",
            "Aurine_api_m7",
            "Afeces_api_m1",
        ],
        "hepatic_scan": [
            "Carm_api",
            "Carm_api_m1",
            "Carm_api_m7",
            "Afeces_api_m1",
            "Afeces_api_m7",
        ],
        "bodyweight_scan": [
            "Carm_api",
            "Carm_api_m1",
            "Carm_api_m7",
            "Aurine_api",
            "Afeces_api",
        ],
    }
    #: the pharmacodynamic timecourses of every scan, the second row
    pd_sids: ClassVar[list[str]] = [
        "COAG__INR",
        "COAG__PT",
        "COAG__mPT",
        "COAG__aPTT",
        "COAG__antiXa_activity",
    ]

    @override
    def simulations(self) -> dict[str, Scan]:
        scans = {}
        grid: dict[str, Any] = (
            {} if self.uncertainty is None else {"times": self.times_uncertainty}
        )
        for scan_key, scan_data in self.scan_map.items():
            # the simulation does not set what the dimension scans (the dose
            # of the dose scan), the dimension would replace it
            preinit_changes = {
                **self.default_changes(),
                "PODOSE_api": Q(self.dose_api, "mg"),
            }
            preinit_changes.pop(scan_data["parameter"], None)
            scans[f"scan_po_{scan_key}"] = Scan(
                simulation=Simulation(
                    time_unit="hr",
                    end=self.tend,
                    preinit_changes=preinit_changes,
                    **grid,
                ),
                dimensions=[
                    Dimension(
                        "dim_scan",
                        values={
                            scan_data["parameter"]: Q(
                                scan_data["range"], scan_data["units"]
                            )
                        },
                    ),
                ],
            )
        return scans

    def _scanned(self, res: ScanResult, scan: ScanSpec) -> np.ndarray:
        """Get the values of the scanned parameter at the points of the scan."""
        parameter_id = scan["parameter"]
        values = start_values(res, parameter_id)
        across = self.across()
        if across is not None:
            values = values.isel({across: 0})
        return Q(values.values, res.units[parameter_id]).to(scan["units"]).magnitude

    def _scale(self, scan: ScanSpec) -> tuple[ColorMap, float, float | None]:
        """Get the colormap of a scan, the part of it the range starts at and its center.

        The scans of the cirrhosis and of the renal function have the colors
        of the classes of the impairments (`pkpdsim.impairment`) at the values
        of the classes. The colormaps of matplotlib leave out their lightest
        colors, so that every curve is visible on white: the start of a
        sequential colormap (from 0.3), the center of a diverging one (its
        parts 0 to 0.4 and 0.6 to 1 as stops), which is centered at the
        default of the scan.

        Returns:
            The colormap (a name of matplotlib or stops), the part of the
            colormap the lower end of the range takes and the value at the
            center of a diverging colormap, `None` for the others.
        """
        colormap = scan["colormap"]
        if not isinstance(colormap, str):
            return colormap, 0.0, None
        if colormap not in _DIVERGING:
            return colormap.lower(), 0.3, None
        core = import_core()
        stops: list[tuple[float, str]] = []
        # the halves of the colormap end next to the middle, as the 256 colors
        # of matplotlib's `LinearSegmentedColormap.from_list` of them
        for parts, positions in (
            (
                np.linspace(0.0, 0.4, _DIVERGING_STOPS),
                np.linspace(0.0, 127 / 255, _DIVERGING_STOPS),
            ),
            (
                np.linspace(0.6, 1.0, _DIVERGING_STOPS),
                np.linspace(128 / 255, 1.0, _DIVERGING_STOPS),
            ),
        ):
            colors = core.color_scale(
                colormap.lower(), 0.0, 1.0, [float(v) for v in parts]
            )
            stops.extend((float(x), c) for x, c in zip(positions, colors, strict=True))
        return stops, 0.0, float(scan["default"])

    def _colors(self, scan: ScanSpec, values: np.ndarray) -> list[str]:
        """Get the colors of values of the scanned parameter, the default black.

        A diverging colormap maps the lower end of the range to the default
        on its first half and the default to the upper end on its second.

        Raises:
            ValueError: if a value is out of the scanned range.
        """
        rmin, rmax = float(scan["range"][0]), float(scan["range"][-1])
        x = np.asarray(values, dtype=float)
        for value in x:
            if not rmin <= value <= rmax:
                raise ValueError(f"Value {value} is out of range ({rmin}, {rmax}).")
        colormap, start, center = self._scale(scan)
        low, high, log = rmin, rmax, scan["scale"] == "log"
        if center is not None:
            x = np.where(
                x <= center,
                0.5 * (x - rmin) / (center - rmin),
                0.5 + 0.5 * (x - center) / (rmax - center),
            )
            low, high, log = 0.0, 1.0, False
        colors = import_core().color_scale(
            colormap, low, high, [float(v) for v in x], log=log, start=start
        )
        return [
            "black" if np.isclose(value, scan["default"]) else color
            for value, color in zip(values, colors, strict=True)
        ]

    def _color(self, scan: ScanSpec, value: float) -> str:
        """Get the color of a value of the scanned parameter, the default black.

        Raises:
            ValueError: if the value is out of the scanned range.
        """
        return self._colors(scan, np.array([value]))[0]

    def _ticks(self, scan: ScanSpec) -> dict[float, str]:
        """Get the ticks of the color bar of a scan, the ends and the default without."""
        rmin, rmax = float(scan["range"][0]), float(scan["range"][-1])
        return scan.get(
            "ticks",
            {value: f"{value:g}" for value in sorted({rmin, rmax, scan["default"]})},
        )

    def _colorbar(self, plot: ChartPlot, scan: ScanSpec) -> None:
        """Draw the color bar of a scan above the panels of the row, the default marked."""
        rmin, rmax = float(scan["range"][0]), float(scan["range"][-1])
        colormap, start, center = self._scale(scan)
        ticks = self._ticks(scan)
        plot.colorbar(
            colormap,
            rmin,
            rmax,
            label=scan["label"],
            center=center,
            log=scan["scale"] == "log",
            start=start,
            ticks=list(ticks),
            tick_labels=list(ticks.values()),
            marks=[scan["default"]],
            placement="top",
            length=0.4,
        )

    @override
    def charts(self) -> dict[str, Chart]:
        """Get the figures of the scans, charts of sbmlsim."""
        return {
            **self.charts_timecourses(),
            **self.charts_pk_pd(self._parameters()),
        }

    def _parameters(self) -> dict[str, pd.DataFrame]:
        """Get the parameters of apixaban of every scan, per draw with draws.

        The pharmacokinetic parameters of apixaban with the pharmacodynamic
        parameters (`<output>max`, `<output>max_unit`), one row per point of
        the scan (and draw), by simulation key. Only the scans are evaluated,
        so an experiment with further simulations (a figure of the manuscript
        with the simulations of its studies) computes no parameters of them.
        """
        scans = [f"scan_po_{key}" for key in self.scan_map]
        pk_dfs = self.calculate_apixaban_pk(scans)
        pd_dfs = self.calculate_apixaban_pd(scans)
        position = ["point"] if self.uncertainty is None else ["point", "draw"]
        tables = {}
        for key, pk_df in pk_dfs.items():
            table = pk_df[pk_df.substance == "api"]
            for par_id, output in self.pd_outputs.items():
                df = pd_dfs[key][output]
                table = table.merge(
                    pd.DataFrame(
                        {
                            **{column: df[column] for column in position},
                            par_id: df["max"].astype(float),
                            f"{par_id}_unit": df["unit"].map(str),
                        }
                    ),
                    on=position,
                    validate="one_to_one",
                )
            tables[key] = table
        return tables

    def _timecourse(
        self,
        res: ScanResult,
        panel: Panel,
        point: dict[str, int],
        band: bool,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, np.ndarray | None]:
        """Get the timecourse of a point of a scan, with the band of its draws.

        Args:
            res: the result of the scan.
            panel: the variable and the time axis of the panel.
            point: the position of the point along the dimension of the scan.
            band: whether the band of the draws is drawn in a run over them.

        Returns:
            The time and the values (the median of the draws in a run over
            them) until the end of the panel, and the lower and the upper end
            of the band, `None` without a band.
        """
        sid = panel.sid
        run = self.uncertainty
        if run is None:
            time, values = point_timecourse(res, sid, **point)
            lower = upper = values
        else:
            time, lower, values, upper = point_band(
                res, sid, across=run.id, quantiles=run.quantiles, **point
            )
        t = Q(time, res.units["time"]).to(self.units["time"]).magnitude
        shown = t <= panel.tend

        def convert(v: np.ndarray) -> np.ndarray:
            """Get the values until the end of the panel in the unit of the figure."""
            return Q(v[shown], res.units[sid]).to(self.units[sid]).magnitude

        if run is None or not band:
            return t[shown], convert(values), None, None
        return t[shown], convert(values), convert(lower), convert(upper)

    def _panels(self, scan_key: str) -> list[Panel]:
        """Get the panels of the timecourses of a scan.

        The concentrations and the coagulation in the first 48 hr, the
        excreted amounts until the end of the simulation.
        """
        return [
            Panel(sid, self.tend, 24)
            if sid.startswith(("Aurine", "Afeces"))
            else Panel(sid, 48, 12)
            for sid in [*self.scan_sids[scan_key], *self.pd_sids]
        ]

    def _y_range(self, panel: Panel, bottom: float, top: float) -> tuple[float, float]:
        """Get the range of the y axis of a panel of the timecourses.

        The concentrations and amounts start at zero, the coagulation at its
        lowest value.
        """
        if panel.sid in self.pd_sids:
            margin = 0.05 * (top - bottom)
            return bottom - margin, top + margin
        return 0.0, 1.05 * top if top > 0 else 1.0

    def charts_timecourses(self) -> dict[str, Chart]:
        """Timecourses of the scans, a chart per scan.

        The default of the scanned parameter is black and drawn on top. In a
        run over the draws the default and the ends of the range have the
        band of their draws (the bands of every point cover each other); the
        axes include the bands. The concentrations and amounts start at zero,
        the coagulation at its lowest value.
        """
        return {
            f"timecourse__pk__{scan_key}": self._chart_timecourses(scan_key, scan_data)
            for scan_key, scan_data in self.scan_map.items()
        }

    def _chart_timecourses(self, scan_key: str, scan_data: ScanSpec) -> Chart:
        """Get the timecourses of a scan, the color bar above the panels."""
        panels = self._panels(scan_key)
        ncols = 5
        nrows = len(panels) // ncols
        res = self.results[f"task_scan_po_{scan_key}"]
        (scandim,) = scan_dimensions(res, self.across())
        par_vec = self._scanned(res, scan_data)
        colors = self._colors(scan_data, par_vec)

        chart = Chart(
            6 * 72 * ncols,
            (5 * nrows + 1) * 72,
            rows=nrows,
            columns=ncols,
            fonts={
                "label": self.font["size"],
                "label_weight": self.font["weight"],
                "tick": self.tick_font_size,
            },
        )
        for k, panel in enumerate(panels):
            curves = []
            bottom, top = np.inf, -np.inf
            for k_par, color in enumerate(colors):
                band = color == "black" or k_par in (0, len(par_vec) - 1)
                t, c, lower, upper = self._timecourse(
                    res, panel, {scandim: k_par}, band
                )
                curves.append((t, c, lower, upper, color))
                bottom = min(bottom, float(np.nanmin(c if lower is None else lower)))
                top = max(top, float(np.nanmax(c if upper is None else upper)))
            ymin, ymax = self._y_range(panel, bottom, top)
            plot = chart.plot(
                k // ncols,
                k % ncols,
                x=ChartAxis(
                    label=f"{self.label_time} [{_unit(self.units['time'])}]",
                    min=0.0,
                    max=float(panel.tend),
                    ticks=list(np.arange(0, panel.tend + 1, panel.tick)),
                ),
                y=ChartAxis(
                    label=f"{self.labels[panel.sid]} [{_unit(self.units[panel.sid])}]",
                    min=ymin,
                    max=ymax,
                ),
                legend=False,
            )
            for t, c, lower, upper, color in curves:
                if lower is not None and upper is not None:
                    plot.band(
                        t,
                        lower,
                        upper,
                        color=color,
                        fill_opacity=self.band_alpha,
                        line="none",
                    )
                plot.curve(t, c, color=color)
            # the default on top
            for t, c, _, _, color in curves:
                if color == "black":
                    plot.curve(t, c, color="black")
            if k == 0:
                self._colorbar(plot, scan_data)
        return chart

    def _summary(
        self, df: pd.DataFrame, key: str, target: str
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Get a parameter at the points of a scan, the median and the band of the draws.

        Returns:
            The values (the median of the draws in a run over them), and the
            lower and the upper quantile, the values without draws, in the
            unit `target`.
        """
        unit = str(df[f"{key}_unit"].iloc[0])
        run = self.uncertainty
        if run is None:
            values = Q(df[key].to_numpy(dtype=float), unit).to(target).magnitude
            return values, values, values
        summary = summarize(df, key, run.quantiles)
        median, lower, upper = (
            Q(summary[column].to_numpy(), unit).to(target).magnitude
            for column in ["median", "lower", "upper"]
        )
        return median, lower, upper

    def charts_pk_pd(self, tables: dict[str, pd.DataFrame]) -> dict[str, Chart]:
        """Pharmacokinetic and pharmacodynamic parameters of the scans, a figure per scan."""
        figures = {}
        for scan_id, scan_info in self.scan_map.items():
            # parameters of the studies, the international units of the
            # anti-factor Xa activity read as the units of the data (`data_units`)
            df_exp = rename_units(
                pd.read_csv(self.study_data_files[scan_id], sep="\t", comment="#"),
                self.data_unit_names(),
            )
            res: ScanResult = self.results[f"task_scan_po_{scan_id}"]
            figures[f"fig_can_po__{scan_id}"] = self._plot_scan_combined(
                df_exp=df_exp[df_exp["substance"] == self.data_substance],
                par_values=self._scanned(res, scan_info),
                df_sim=tables[f"scan_po_{scan_id}"],
                scan_id=scan_id,
                scan_info=scan_info,
            )

        return figures

    def _plot_scan_combined(
        self,
        df_exp: pd.DataFrame,
        par_values: np.ndarray,
        df_sim: pd.DataFrame,
        scan_id: str,
        scan_info: ScanSpec,
    ) -> Chart:
        """Create the figure of the parameters of a scan with the data of the studies.

        A panel per pharmacokinetic parameter of the studies and per
        pharmacodynamic parameter; the studies have one legend right of the
        panels of the first row, a study one marker in every panel.
        """
        present = set(df_exp["parameter"].astype(str))
        parameters = [p for p in self.pk_labels if p in present] + list(self.pd_labels)
        studies = sorted(df_exp["study"].astype(str).unique())
        markers = {
            study: Marker(
                _SHAPES[k % len(_SHAPES)],
                _FILLSTYLES[(k // len(_SHAPES)) % len(_FILLSTYLES)],
            )
            for k, study in enumerate(studies)
        }

        ncols = 4
        nrows = (len(parameters) + ncols - 1) // ncols
        chart = Chart(
            6.5 * 72 * ncols,
            6 * 72 * nrows,
            rows=nrows,
            columns=ncols,
            fonts={
                "label": self.font["size"],
                "label_weight": self.font["weight"],
                "tick": self.tick_font_size,
                "legend": self.tick_font_size - 2,
            },
            legend_position="outside",
            legend_loc="upper left",
        )
        colors = self._colors(scan_info, par_values)
        # the legend of the studies right of the last panel of the first row
        legend_panel = min(ncols, len(parameters)) - 1

        for k, par_id in enumerate(parameters):
            y, y_lower, y_upper = self._summary(
                df_sim, par_id, self._parameter_unit(par_id)
            )
            points = self._study_points(
                df_exp[df_exp["parameter"] == par_id],
                par_id,
                markers,
                scan_id,
                scan_info,
            )
            ymax = max(
                [float(np.nanmax(y_upper)), *(self._point_top(p) for p in points)]
            )
            plot = chart.plot(
                k // ncols,
                k % ncols,
                x=self._scan_axis(scan_info),
                y=ChartAxis(
                    label=self._parameter_label(par_id),
                    min=0.0,
                    max=1.1 * ymax if ymax > 0 else 1.0,
                ),
                legend=k == legend_panel and bool(markers),
                legend_title="Studies",
            )
            plot.rule(
                scan_info["default"],
                orientation="vertical",
                color="grey",
                line="dashed",
                width=1.5,
            )
            if self.uncertainty is not None:
                plot.band(
                    par_values,
                    y_lower,
                    y_upper,
                    color="black",
                    fill_opacity=self.band_alpha,
                    line="none",
                )
            plot.curve(par_values, y, color="black", width=2.5)
            for xk, yk, color in zip(par_values, y, colors, strict=True):
                plot.curve(
                    [xk],
                    [yk],
                    line="none",
                    marker="circle",
                    size=float(np.sqrt(60)),
                    color=color,
                    marker_edge="black",
                    marker_edge_width=1.2,
                )
            for point in points:
                self._add_data_point_to_plot(plot, point)
            if k == legend_panel:
                # the entries of the studies: their markers in grey, outside
                # of the axes
                for study, marker in markers.items():
                    plot.curve(
                        [np.nan],
                        [np.nan],
                        line="none",
                        marker=marker.shape,
                        marker_fill_style=marker.fillstyle,
                        marker_fill="grey",
                        marker_fill_alt="white",
                        marker_edge="black",
                        size=10.0,
                        color="black",
                        label=study,
                    )

        return chart

    def _scan_axis(self, scan_info: ScanSpec) -> ChartAxis:
        """Get the axis of the scanned parameter, a logarithmic one with the ticks of the colorbar."""
        ticks = scan_info.get("ticks") if scan_info["scale"] == "log" else None
        return ChartAxis(
            label=scan_info["label"],
            scale=scan_info["scale"],
            ticks=None if ticks is None else list(ticks),
            tick_labels=None if ticks is None else list(ticks.values()),
        )

    def _parameter_unit(self, parameter: str) -> str:
        """Unit of a pharmacokinetic or pharmacodynamic parameter in the figures."""
        if parameter in self.pd_units:
            return self.pd_units[parameter]
        return self.pk_units[parameter]

    def _parameter_label(self, parameter: str) -> str:
        """Axis label of a pharmacokinetic or pharmacodynamic parameter."""
        label = (
            self.pk_labels[parameter]
            if parameter in self.pk_labels
            else self.pd_labels[parameter]
        )
        return f"{label} [{_unit(self._parameter_unit(parameter))}]"

    def _study_points(
        self,
        df_exp_par: pd.DataFrame,
        par_id: str,
        markers: dict[str, Marker],
        scan_id: str,
        scan_info: ScanSpec,
    ) -> list[StudyPoint]:
        """Get the data points of the studies of a parameter.

        The data of other doses are scaled to the dose of the scans, but in
        the dose scan.
        """
        # values of the scanned parameter of the conditions of the studies
        condition_map = self.get_class_data(scan_id=scan_id)
        colors = self.get_color_map(scan_id) or {}

        points: list[StudyPoint] = []
        for _, row in df_exp_par.iterrows():
            x_err = None
            dose_ratio = 1.0
            # x position (value of the scanned parameter) by scan
            if scan_id == "dose_scan":
                spar_value = (
                    Q(row["dose"], row["dose_unit"]).to(scan_info["units"]).magnitude
                )
                study_color = self._color(scan_info, spar_value)
            else:
                if scan_id == "bodyweight_scan":
                    spar_value = (
                        Q(row["weight"], row["weight_unit"])
                        .to(scan_info["units"])
                        .magnitude
                    )
                    study_color = self._color(scan_info, spar_value)
                    if "weight_sd" in row and pd.notna(row["weight_sd"]):
                        x_err = (
                            Q(row["weight_sd"], row["weight_unit"])
                            .to(scan_info["units"])
                            .magnitude
                        )
                else:
                    # renal and hepatic scans: the condition is the x position
                    condition = (
                        str(row["condition"]).lower().strip()
                        if pd.notna(row["condition"])
                        else None
                    )
                    if condition is None or condition not in condition_map:
                        continue
                    spar_value = condition_map[condition]
                    study_color = colors.get(condition, "grey")

                if row["dose"] > 0:
                    dose_ratio = self.dose_api / row["dose"]

            # column of the data; the table of the doses names the geometric
            # mean `geometric_mean`, the others `geom_mean`
            data_column = None
            for col in ["mean", "value", "median", "geom_mean", "geometric_mean"]:
                if col in row and not pd.isna(row[col]):
                    data_column = col
                    break
            if data_column is None:
                continue

            y_value = self._row_value(row, data_column, par_id, dose_ratio)
            if y_value is None or not np.isfinite(y_value):
                continue
            points.append(
                StudyPoint(
                    x=float(spar_value),
                    y=y_value,
                    x_err=x_err,
                    y_err=self._row_value(row, "sd", par_id, dose_ratio),
                    low=self._row_value(row, "min", par_id, dose_ratio),
                    high=self._row_value(row, "max", par_id, dose_ratio),
                    marker=markers[str(row["study"])],
                    color=study_color,
                )
            )

        return points

    def _row_value(
        self, row: pd.Series, column: str, parameter: str, dose_ratio: float
    ) -> float | None:
        """Get a value of a row of the data in the unit of the parameter, `None` if missing."""
        if column not in row or pd.isna(row[column]):
            return None
        return self._extract_data_point(row[column], row["unit"], parameter, dose_ratio)

    def _extract_data_point(
        self, data_point: float, units: str, parameter: str, dose_ratio: float
    ) -> float:
        """Convert a value of the data to the unit of the parameter, scaled to the dose."""
        st_units = self._parameter_unit(parameter)
        try:
            value = Q(float(data_point), units).to(st_units).magnitude
        except DimensionalityError:
            # a mass concentration of apixaban
            quantity = Q(float(data_point), units) / self.Mr["api"]
            try:
                value = quantity.to(st_units).magnitude
            except DimensionalityError as err:
                console.print(
                    f"An error occurred while transforming units: {err}. "
                    "Check whether the units of the data can be transformed "
                    "to the units of the pk parameter in the base experiment."
                )
                value = np.nan

        if parameter in self.scalable_params and dose_ratio != 1.0:
            return value * dose_ratio

        return value

    @staticmethod
    def _point_top(point: StudyPoint) -> float:
        """Get the upper end of a data point with its error and range, for the axis."""
        top = point.y + (point.y_err or 0.0)
        if point.low is not None and point.high is not None:
            top = max(top, point.high)
        return top

    def _add_data_point_to_plot(self, plot: ChartPlot, point: StudyPoint) -> None:
        """Plot a data point of a study with its errors and its range (dashed)."""
        errors = point.y_err is not None or point.x_err is not None
        plot.curve(
            [point.x],
            [point.y],
            xerr=None if point.x_err is None else [point.x_err],
            yerr=None if point.y_err is None else [point.y_err],
            error_cap=6.0 if errors else 0.0,
            error_width=1.5,
            marker=point.marker.shape,
            marker_fill_style=point.marker.fillstyle,
            marker_fill=point.color,
            color="black",
            **self.study_style,
        )
        if point.low is not None and point.high is not None:
            plot.curve(
                [point.x, point.x],
                [point.low, point.high],
                color="black",
                width=2.0,
                line="dashed",
            )
            plot.curve(
                [point.x, point.x],
                [point.low, point.high],
                color="black",
                line="none",
                marker="circle",
                size=float(np.sqrt(15)),
            )

    def get_class_data(self, scan_id: str) -> dict[str, float]:
        """Get the values of the scanned parameter of the conditions of the studies.

        Args:
            scan_id: the scan, a key of `scan_map`.

        Returns:
            The value of the scanned parameter by condition, empty for the dose
            and body weight scans.
        """
        if scan_id == "renal_scan":
            return {
                "normal": self.renal_map["Normal renal function"],
                "mild": self.renal_map["Mild renal impairment"],
                "moderate": self.renal_map["Moderate renal impairment"],
                "severe": self.renal_map["Severe renal impairment"],
                "end_stage": self.renal_map["End stage renal disease"],
            }
        if scan_id == "hepatic_scan":
            return {
                "normal": self.cirrhosis_map["Control"],
                "mild": self.cirrhosis_map["Mild cirrhosis"],
                "moderate": self.cirrhosis_map["Moderate cirrhosis"],
                "severe": self.cirrhosis_map["Severe cirrhosis"],
            }
        return {}

    def get_color_map(self, scan_key: str) -> dict[str, str] | None:
        """Get the colors of the conditions of the renal and hepatic scans.

        Args:
            scan_key: the scan, a key of `scan_map`.

        Returns:
            The colors by condition, None for the other scans.
        """
        predefined_maps = {
            "renal_scan": {
                "normal": self.renal_colors["Normal renal function"],
                "mild": self.renal_colors["Mild renal impairment"],
                "moderate": self.renal_colors["Moderate renal impairment"],
                "severe": self.renal_colors["Severe renal impairment"],
                "end_stage": self.renal_colors["End stage renal disease"],
            },
            "hepatic_scan": {
                "normal": self.cirrhosis_colors["Control"],
                "mild": self.cirrhosis_colors["Mild cirrhosis"],
                "moderate": self.cirrhosis_colors["Moderate cirrhosis"],
                "severe": self.cirrhosis_colors["Severe cirrhosis"],
            },
        }
        return predefined_maps.get(scan_key)


if __name__ == "__main__":
    MODEL.run_experiments(
        ApixabanParameterScan, output_dir=ApixabanParameterScan.__name__
    )
