# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""
Infra-Ensure sector build rules.
"""


# Scales the production after the energy intensities are computed. Scaling the
# historical production instead would cancel out, because the intensities are
# energy demand (not scaled) per production (scaled).
rule scale_industrial_production:
    input:
        production=resources(
            "industrial_production_per_country_tomorrow_{horizon}-modified.csv"
        ),
    output:
        production=resources(
            "industrial_production_per_country_tomorrow_{horizon}-scaled.csv"
        ),
    log:
        logs("scale_industrial_production_{horizon}.log"),
    benchmark:
        benchmarks("scale_industrial_production_{horizon}")
    threads: 1
    resources:
        mem_mb=1000,
    params:
        industrial_production_scaling=config_provider(
            "mods", "infra_ensure", "industrial_production_scaling"
        ),
    message:
        "Scaling the industrial production for {wildcards.horizon} planning horizon"
    script:
        scripts("infra-ensure/scale_industrial_production.py")


# build_industrial_production_per_node: distribute the scaled production.
use rule build_industrial_production_per_node_de as build_industrial_production_per_node_infra_ensure with:
    input:
        **{
            **rules.build_industrial_production_per_node_de.input,
            "industrial_production_per_country_tomorrow": rules.scale_industrial_production.output[
                "production"
            ],
        },


ruleorder:
    build_industrial_production_per_node_infra_ensure
    > build_industrial_production_per_node_de
    > build_industrial_production_per_node
