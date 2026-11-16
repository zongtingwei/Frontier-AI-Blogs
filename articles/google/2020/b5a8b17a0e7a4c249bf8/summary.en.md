---
article_id: b5a8b17a0e7a4c249bf8
source_content_hash: ac4d25b5acb9360601f0ae3076b703f9f2a5ad397faafeada02f5a1715ffd06f
source_summary_hash: ed1ae5124421fc92fbc7c78ffbf8a6dc45545363a8767feedb5dc7dede9409b6
generated_at: '2026-11-16T15:50:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we first generate a set of anonymized metrics from the data of Google
  users who opted in to Location History
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 9712ebe052c6a3528e3a291cafed430a3a7bdf110936c34ad4ea817c7e1d99e4
---

# Google COVID-19 Community Mobility Reports: Anonymization Process Description (version 1.1)

This technical report describes the aggregation and anonymization pipeline behind the Google COVID-19 Community Mobility Reports released April 2, 2020, based on Google users who opted in to Location History (off by default). For each day and geographic level (country, first-level region, county), unique visitors to six place categories (retail and recreation, groceries and pharmacies, transit, parks, residential, workplaces) are counted, with Laplace noise added via an open-source differential privacy library and each user contributing at most 4 (category, location) pairs per day; the residential metric uses a differentially private bounded mean, and the workplace metric counts users staying over one hour. Published values are daily percentage changes from a fixed 5-week baseline (Jan 3–Feb 6, 2020, median of same weekdays); metrics for areas under 3 km² or with fewer than 100 contributing users after noise are dropped, and changes with more than a 5% risk of error exceeding ±10 percentage points are withheld, with group scaling factors used to smooth numeric shifts from algorithm updates without recomputing the baseline.

## Practical use

Provides a concrete engineering example of differential privacy in large-scale mobility trend publishing, including noise parameters, per-user contribution caps, confidence interval filtering rules, and privacy budget allocation (ε-differential privacy with δ=0, roughly ε=0.44 per category), useful as a reference for privacy-preserving aggregated statistics.

## Evidence and limitations

Metrics reflect only Google users with Location History enabled and do not represent the whole population; the published relative percentage trends do not support inferences about individual behavior or causal effects, and later algorithm updates introduce numeric shifts since baseline-period data were not recomputed with the new logic.

[Source](https://arxiv.org/pdf/2004.04145)
