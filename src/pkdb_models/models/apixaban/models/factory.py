"""Apixaban model factory.

Builds the model of the definition with the PBPK library and writes its files
and the COMBINE archive (`pkpdsim.pbpk.create_archive`): the comp model, the
flattened model which is simulated, the ODEs and the antimony of the flat
model of the male and of the female build (`SEXES`), the figure of the model
and the license texts. The flat model of each build carries the annotation of
the interactive panels of that build (`panels.BUILD_PANELS`), so the model and
its panels are rebuilt together and the archive holds the builds with their
panels.
"""

from pathlib import Path
from typing import Any

from pkpdsim.pbpk import create_archive

from pkdb_models.models.apixaban import MODEL_BASE_PATH
from pkdb_models.models.apixaban.models.definition import DEFINITION, SEXES
from pkdb_models.models.apixaban.panels import BUILD_PANELS

#: the copyright of the MIT license of the model
COPYRIGHT = "2025-2026 Matthias König"


def create_apixaban_models(model_output_dir: Path) -> dict[str, dict[str, Any]]:
    """Build the apixaban model.

    Args:
        model_output_dir: directory of the models, the COMBINE archive and the
            license texts are written into its parent.

    Returns:
        The files of the model with their entries in the COMBINE archive.
    """
    return create_archive(
        DEFINITION,
        model_output_dir,
        model="apixaban",
        copyright=COPYRIGHT,
        readme=MODEL_BASE_PATH.parent / "README.md",
        sexes=SEXES,
        # the build of a sex is the variant of its name (`MODEL.variants`), a
        # build without panels carries none
        panels={
            variant: list(panels.values()) for variant, panels in BUILD_PANELS.items()
        },
    )


if __name__ == "__main__":
    create_apixaban_models(MODEL_BASE_PATH)
