# Scale Industrial Production

`infra_ensure.industrial_production_scaling` multiplies the historical industrial
production (JRC-IDEES/Eurostat) of selected countries by a factor:

```yaml
infra_ensure:
  industrial_production_scaling:
    enable: true
    factors:
      AT: 1.2
```

The defaults in `config/infra-ensure/config.infra-ensure.yaml` contain no factors, so
the model is unchanged. The rule `scale_industrial_production` replaces
`build_industrial_production_per_country`. Ammonia comes from a separate dataset and is
not scaled.

## Run the sensitivity

One run per factor from 0.6 to 1.6 for Austria, at NUTS 2 and 24h resolution:

```bash
pixi run snakemake all_at -call --configfile=config/infra-ensure/config.industry-sensitivities.yaml
```

## Effect on the energy demand

!!! warning "Energy demand does not follow production before 2050"
    The factor changes the production, but only part of it reaches the energy demand.

Austrian industrial energy demand relative to factor 1.0, before the NEA step:

| Horizon | Factor 0.6 | Factor 1.6 |
|---------|------------|------------|
| 2025    | 0.99       | 1.01       |
| 2030    | 0.93       | 1.11       |
| 2040    | 0.72       | 1.42       |
| 2050    | 0.60       | 1.60       |

There are two reasons:

1. **Energy intensity.** Today's intensity of EU27 countries is the energy demand from
   JRC-IDEES, which is not scaled, divided by the scaled production. Multiplied by the
   scaled production again, the factor cancels. Only the share of future intensities
   (`industry.sector_ratios_fraction_future`: 1 % in 2025, 100 % in 2050) responds.
2. **NEA data.** In the years of `industry.annual_demand_overrides.target_years` (2025),
   most Austrian industry loads are then replaced by the Nutzenergieanalyse values, which
   do not depend on the factor.

The scaled production also enters the EU27 average intensities used for non-EU27
countries, which changes their demand slightly (about -2 % at factor 1.6).
