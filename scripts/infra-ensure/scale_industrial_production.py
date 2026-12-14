# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""Scale the industrial production per country of one planning horizon."""

import pandas as pd
from snakemake.script import Snakemake

from mods.infra_ensure import scale_industrial_production
from scripts._helpers import configure_logging, mock_snakemake, set_scenario_config


def main(snakemake: Snakemake) -> None:
    """
    Read, scale and write the industrial production.

    Parameters
    ----------
    snakemake
        The Snakemake workflow object providing inputs, outputs and params.

    Returns
    -------
    :
        Exports the result.
    """
    production = pd.read_csv(snakemake.input.production, index_col=0)
    result = scale_industrial_production(
        production,
        snakemake.params.industrial_production_scaling,
        int(snakemake.wildcards.horizon),
    )
    result.to_csv(snakemake.output.production)


if __name__ == "__main__":
    if "snakemake" not in globals():
        snakemake = mock_snakemake(
            "scale_industrial_production", horizon="2030", run="AT_KN2040"
        )
    configure_logging(snakemake)
    set_scenario_config(snakemake)
    main(snakemake)
