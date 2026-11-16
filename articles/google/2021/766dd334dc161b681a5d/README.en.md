# DGMR generates 90-minute precipitation nowcasts from radar

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-09-29

The Deep Generative Model of Rain uses the previous 20 minutes of radar observations to produce probabilistic forecasts for the next 90 minutes and ensemble scenarios representing uncertainty, using UK and US data. It showed statistically significant improvements for medium-to-heavy rain over competing methods, and more than 50 Met Office experts selected it as their first choice in 89% of comparisons with widely used methods. In reported examples, DGMR better preserved circulation, intensity, and structure than PySTEPS and UNet while avoiding deterministic blurring.

## Practical use

The method, released data, verification approach, and UK pretrained model support precipitation-nowcasting research and scenario assessment for water management, agriculture, aviation, emergency planning, and outdoor events.

## Evidence and limitations

The authors state that longer-range accuracy and performance on rare, intense events need improvement. Expert preference came from a cognitive assessment, not measured disaster-prevention or economic outcomes, and selected radar examples do not establish performance in all weather or regions.

[Source](https://deepmind.google/blog/nowcasting-the-next-hour-of-rain)
