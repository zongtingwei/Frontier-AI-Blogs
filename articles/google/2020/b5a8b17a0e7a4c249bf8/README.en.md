# Google COVID-19 Community Mobility Reports: Anonymization Process Description (version 1.1)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/cf9bf65fe4403908c98af606610d02cf191cd1eee3ab6a4a556f6334fc468b84.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2020-11-04

This technical report describes the aggregation and anonymization pipeline behind the Google COVID-19 Community Mobility Reports released April 2, 2020, based on Google users who opted in to Location History (off by default). For each day and geographic level (country, first-level region, county), unique visitors to six place categories (retail and recreation, groceries and pharmacies, transit, parks, residential, workplaces) are counted, with Laplace noise added via an open-source differential privacy library and each user contributing at most 4 (category, location) pairs per day; the residential metric uses a differentially private bounded mean, and the workplace metric counts users staying over one hour. Published values are daily percentage changes from a fixed 5-week baseline (Jan 3–Feb 6, 2020, median of same weekdays); metrics for areas under 3 km² or with fewer than 100 contributing users after noise are dropped, and changes with more than a 5% risk of error exceeding ±10 percentage points are withheld, with group scaling factors used to smooth numeric shifts from algorithm updates without recomputing the baseline.

## Practical use

Provides a concrete engineering example of differential privacy in large-scale mobility trend publishing, including noise parameters, per-user contribution caps, confidence interval filtering rules, and privacy budget allocation (ε-differential privacy with δ=0, roughly ε=0.44 per category), useful as a reference for privacy-preserving aggregated statistics.

## Evidence and limitations

Metrics reflect only Google users with Location History enabled and do not represent the whole population; the published relative percentage trends do not support inferences about individual behavior or causal effects, and later algorithm updates introduce numeric shifts since baseline-period data were not recomputed with the new logic.

[Source](https://arxiv.org/pdf/2004.04145)
