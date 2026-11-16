---
article_id: b573f45ca570b143fb68
source_content_hash: 61cde62a718e9f93a894430b98c6cbc61184579bdbda6d8f82bb14e641a43311
source_summary_hash: 3a43b6b8611ed463a2959ab03d4c704d9694966eac162ac08cb1b049d6d0f004
generated_at: '2026-11-16T15:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "protect the daily symptom search activity of every user with ε-differential\
  \ privacy\n                                             for ε = 1.68"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: aa4881ebb160156b50cb7ceb0fdc49eae6ebcee5178e33e55e7ba2fb47dbbc7a
---

# Google COVID-19 Search Trends Symptoms Dataset: Anonymization Process Description (version 1.0)

This technical report describes the aggregation and anonymization of Google's public COVID-19 Search Trends symptoms dataset, which releases relative search volumes for roughly 400 symptoms (e.g., cough, fever, breathing difficulty) at daily or weekly granularity across country, first-level, and second-level administrative geographies. Anonymization uses Laplace noise for differential privacy with a total epsilon of 1.68, allocating 97.5% (1.638) to symptom search counts and 2.5% (0.042) to normalization counts; user contributions are capped at one count per symptom and three counts per day, with excess discarded, and the report states about 75% of users search no more than three symptoms per day. Metrics scaled to 0-100 via normalized counts are dropped when unreliable (retained only if more than 50% likely within 25% of the original value), and daily/weekly granularity decisions are made on anonymized data so only one privacy budget is spent per symptom-region pair.

## Practical use

Helps dataset users understand the privacy mechanism, noise parameters, contribution limits, unreliable-data filtering, and granularity rules when analyzing symptom search trends, enabling correct interpretation of data quality and coverage. The anonymization design (split privacy budgets, contribution constraints, no-budget filtering based on post-processing properties) also serves as an engineering reference for differential-privacy data release.

## Evidence and limitations

The report covers the initial dataset version released in September 2020 and its anonymization process at that time. The data reflect search volumes rather than actual disease incidence; noise and small-sample regions cause bias or missing data, and differential privacy guarantees privacy strength, not epidemiological validity.

[Source](https://arxiv.org/pdf/2009.01265)
