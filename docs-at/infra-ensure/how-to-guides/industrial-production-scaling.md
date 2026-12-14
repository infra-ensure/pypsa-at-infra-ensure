# Scale Industrial Production

`infra_ensure.industrial_production_scaling` multiplies the industrial production of
selected countries by a factor. Energy demand and process emissions of industry change by
the same factor.

```yaml
infra_ensure:
  industrial_production_scaling:
    enable: true
    start_year: 2030
    factors:
      AT: 1.2
```

The defaults in `config/infra-ensure/config.infra-ensure.yaml` contain no factors, so
the model is unchanged.

## Run the sensitivity

One run per factor from 0.6 to 1.6 for Austria, at NUTS 2 and 24h resolution:

```bash
pixi run snakemake all_at -call --configfile=config/infra-ensure/config.industry-sensitivities.yaml
```

## Where the factor is applied

The rule `scale_industrial_production` scales the production per country and planning
horizon, just before it is distributed to the model regions:

```
industrial_production_per_country_tomorrow_{horizon}-modified.csv
  -> scale_industrial_production
industrial_production_per_country_tomorrow_{horizon}-scaled.csv
  -> build_industrial_production_per_node_infra_ensure
```

Scaling the historical production instead does not work: today's energy intensity is the
energy demand from JRC-IDEES, which is not scaled, divided by the production. A scaled
production lowers the intensity, and the factor cancels in the energy demand. Only the
share of future intensities (`industry.sector_ratios_fraction_future`) would respond.

## Why scaling starts in 2030

In 2025, PyPSA-AT replaces most Austrian industry loads with values of the
Nutzenergieanalyse (`industry.annual_demand_overrides`), which do not depend on the
factor. Ammonia, methanol and process emissions are not replaced. Scaling 2025 would
therefore change only these and make the calibration year inconsistent.
