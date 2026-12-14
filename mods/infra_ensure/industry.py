# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""Modifications of the industry sector."""

from logging import getLogger

import pandas as pd

logger = getLogger(__name__)


def scale_industrial_production(
    production: pd.DataFrame, params: dict, year: int
) -> pd.DataFrame:
    """
    Scale the industrial production of selected countries in one planning horizon.

    Applied to the production per country and horizon, after the energy
    intensities are computed from the unscaled production. Energy demand and
    process emissions therefore change by the same factor as the production.

    Parameters
    ----------
    production
        Industrial production in kt/a per subsector, indexed by country code.
    params
        The ``mods.infra_ensure.industrial_production_scaling`` config section with
        the keys ``enable``, ``start_year`` and ``factors`` (country code to
        multiplier).
    year
        The planning horizon. Horizons before ``start_year`` are not scaled.

    Returns
    -------
    :
        A scaled copy of ``production``. The input is not modified.
    """
    result = production.copy()
    if not params["enable"] or year < params["start_year"]:
        return result

    for country, factor in params["factors"].items():
        if country not in result.index:
            logger.warning(
                f"Country {country} in industrial_production_scaling.factors "
                "not found in the industrial production data; skipping."
            )
            continue
        result.loc[country] *= factor
        logger.info(
            f"Scaled industrial production of {country} in {year} by factor {factor}."
        )

    return result
