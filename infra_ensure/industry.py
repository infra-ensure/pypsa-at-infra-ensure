# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""Modifications of the industry sector."""

from logging import getLogger

import pandas as pd

logger = getLogger(__name__)


def scale_industrial_production(production: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Scale the historical industrial production of selected countries.

    Applied after the production per country is assembled and before "Basic
    chemicals" is split into ammonia, HVC, chlorine and methanol. Ammonia comes
    from a separate dataset and is therefore not scaled.

    Parameters
    ----------
    production
        Industrial production in kt/a per subsector, indexed by country code.
    params
        The ``infra_ensure.industrial_production_scaling`` config section with
        the keys ``enable`` and ``factors`` (country code to multiplier).

    Returns
    -------
    :
        A scaled copy of ``production``. The input is not modified.
    """
    result = production.copy()
    if not params["enable"]:
        return result

    for country, factor in params["factors"].items():
        if country not in result.index:
            logger.warning(
                f"Country {country} in industrial_production_scaling.factors "
                "not found in the industrial production data; skipping."
            )
            continue
        result.loc[country] *= factor
        logger.info(f"Scaled industrial production of {country} by factor {factor}.")

    return result
