# Google COVID-19 Search Trends Symptoms Dataset: Anonymization Process Description (version 1.0)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/359dce512fccb885f1c73d7a10d14b8b815fd98b974fc75864abe7dbd95f32c6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2020-09-04

This technical report describes the aggregation and anonymization of Google's public COVID-19 Search Trends symptoms dataset, which releases relative search volumes for roughly 400 symptoms (e.g., cough, fever, breathing difficulty) at daily or weekly granularity across country, first-level, and second-level administrative geographies. Anonymization uses Laplace noise for differential privacy with a total epsilon of 1.68, allocating 97.5% (1.638) to symptom search counts and 2.5% (0.042) to normalization counts; user contributions are capped at one count per symptom and three counts per day, with excess discarded, and the report states about 75% of users search no more than three symptoms per day. Metrics scaled to 0-100 via normalized counts are dropped when unreliable (retained only if more than 50% likely within 25% of the original value), and daily/weekly granularity decisions are made on anonymized data so only one privacy budget is spent per symptom-region pair.

## Practical use

Helps dataset users understand the privacy mechanism, noise parameters, contribution limits, unreliable-data filtering, and granularity rules when analyzing symptom search trends, enabling correct interpretation of data quality and coverage. The anonymization design (split privacy budgets, contribution constraints, no-budget filtering based on post-processing properties) also serves as an engineering reference for differential-privacy data release.

## Evidence and limitations

The report covers the initial dataset version released in September 2020 and its anonymization process at that time. The data reflect search volumes rather than actual disease incidence; noise and small-sample regions cause bias or missing data, and differential privacy guarantees privacy strength, not epidemiological validity.

[Source](https://arxiv.org/pdf/2009.01265)
