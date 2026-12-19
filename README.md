9.1% of 18 to 24 year olds in the EU had left school early in 2025, meaning they finished at most lower secondary school and were not in any education or training. That is just over half the 16.9% of 2002, and just above the EU's target of under 9% by 2030. This dataset gives the share of early leavers from education and training for everyone, young men and young women, in EU, EFTA and candidate countries, each year since 1992 where Eurostat has figures.

## What stands out

- **Portugal and Spain have transformed their rates**: Portugal's fell from 38% in 2005 to 6% in 2025, and Spain's from 31% to 13% (across breaks in Spain's series).
- **Romania (16%) and Germany (13%) now have the highest rates in the EU.** Germany's has risen from 10% in 2015, though breaks in its series in 2020, 2021 and 2024 may account for part of that.
- **Young men leave school early more often than young women**: 10.6% against 7.5% across the EU in 2025. 17 of the 27 EU countries are already below the 9% target.

## Data

- `data/early-school-leavers.csv`: one row per country (or EU and euro-area total) and year: the share of 18 to 24 year olds who left education early, for everyone, men and women, with Eurostat's flags for breaks in series, definitions that differ and figures of low reliability.

The figures come from the EU Labour Force Survey, so figures based on few survey responses (for example Croatia's 2.1% and Ireland's 3.6% in 2025, where few young people leave school early) are flagged as of low reliability, and changes to the survey cause breaks in some series. The EU-27 total starts in 2002.

## Source and licence

Eurostat, [Early leavers from education and training by labour status](https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_14/default/table) (edat_lfse_14), population aged 18 to 24, data updated 10 December 2026. Eurostat data are licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Source: Eurostat.

## Upkeep

Updated annually. Eurostat adds each year's Labour Force Survey results in the spring; a GitHub Actions job checks monthly, rebuilds the file from Eurostat's API with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are for 2025.
