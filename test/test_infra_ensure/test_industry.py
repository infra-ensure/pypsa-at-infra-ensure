# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""Unit tests for infra_ensure/industry.py."""

import pandas as pd
import pytest

from infra_ensure import scale_industrial_production


@pytest.fixture
def production() -> pd.DataFrame:
    return pd.DataFrame(
        {"Cement": [100.0, 200.0], "Electric arc": [10.0, 20.0]}, index=["AT", "DE"]
    )


def test_scales_configured_country_only(production):
    result = scale_industrial_production(
        production, {"enable": True, "factors": {"AT": 0.95}}
    )

    assert result.loc["AT"].tolist() == [95.0, 9.5]
    assert result.loc["DE"].tolist() == [200.0, 20.0]


@pytest.mark.parametrize(
    "params",
    [
        {"enable": False, "factors": {"AT": 0.5}},
        {"enable": True, "factors": {}},
    ],
)
def test_passes_through(production, params):
    assert scale_industrial_production(production, params).compare(production).empty


def test_unknown_country_warns_and_is_skipped(production, caplog):
    result = scale_industrial_production(
        production, {"enable": True, "factors": {"FR": 0.5}}
    )

    assert result.compare(production).empty
    assert "FR" in caplog.text


def test_input_is_not_modified(production):
    original = production.copy()

    scale_industrial_production(production, {"enable": True, "factors": {"AT": 2.0}})

    assert production.compare(original).empty
