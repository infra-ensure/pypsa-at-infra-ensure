# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""
Infra-Ensure sector build rules.
"""


# Replaces build_industrial_production_per_country to scale the production of the
# countries in infra_ensure.industrial_production_scaling.factors.
rule scale_industrial_production:
    input:
        **rules.build_industrial_production_per_country.input,
    output:
        **rules.build_industrial_production_per_country.output,
    log:
        logs("scale_industrial_production.log"),
    benchmark:
        benchmarks("scale_industrial_production")
    threads: 8
    resources:
        mem_mb=16000,
    params:
        **rules.build_industrial_production_per_country.params,
        industrial_production_scaling=config_provider(
            "infra_ensure", "industrial_production_scaling"
        ),
    message:
        "Building the industrial production per country, scaled for configured countries"
    script:
        scripts("infra-ensure/scale_industrial_production.py")


ruleorder: scale_industrial_production > build_industrial_production_per_country
