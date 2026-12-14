# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""
Build the industrial production per country with configured countries scaled.

Replaces ``scripts/build_industrial_production_per_country.py`` and reuses its
functions. Without scaling factors the outputs are identical.
"""

import pandas as pd
from snakemake.script import Snakemake

from infra_ensure import scale_industrial_production
from scripts._helpers import configure_logging, mock_snakemake, set_scenario_config
from scripts.build_industrial_production_per_country import (
    eu27,
    industry_production,
    separate_basic_chemicals,
)


def main(snakemake: Snakemake) -> None:
    """
    Build, scale and write the industrial production tables.

    Parameters
    ----------
    snakemake
        The Snakemake workflow object providing inputs, outputs and params.

    Returns
    -------
    :
        Exports the results.
    """
    params = snakemake.params.industry
    year = params["reference_year"]
    countries = snakemake.params.countries
    # EU27 countries in the run, or all EU27 countries if the run has none
    reference = [c for c in countries if c in eu27] or list(eu27)

    production = industry_production(
        list(dict.fromkeys(countries + reference)),
        year,
        pd.read_csv(snakemake.input.eurostat),
        snakemake.input.jrc,
        snakemake.input.ch_industrial_production,
        snakemake.threads,
        snakemake.params.disable_progressbar,
    )
    production = scale_industrial_production(
        production, snakemake.params.industrial_production_scaling
    )
    separate_basic_chemicals(
        production, year, snakemake.input.ammonia_production, params
    )
    production = production.fillna(0.0)

    production.loc[countries].to_csv(
        snakemake.output.industrial_production_per_country, float_format="%.2f"
    )
    production.loc[reference].to_csv(
        snakemake.output.industrial_production_reference, float_format="%.2f"
    )


if __name__ == "__main__":
    if "snakemake" not in globals():
        snakemake = mock_snakemake("scale_industrial_production", run="AT_KN2040")
    configure_logging(snakemake)
    set_scenario_config(snakemake)
    main(snakemake)
