---
article_id: 24d6782bb608a7d95d92
source_content_hash: 8283f6325db29421d7daf0b3b422d8061df10da04796f0c4a3b1f565e71e3200
source_summary_hash: 9c7edfeabc9565733315c087107fb8f6f52d2290d9669d0a18d13ba400cb90ab
generated_at: '2026-12-14T12:42:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: combines theoretical LLM capability and real-world usage data, weighting
  automated
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:19+00:00'
  input_hash: a3f4e434dd43dec3a80fdd4749be33cdbf7ba403992c326125b6aaa57066c158
---

# Labor market impacts of AI: A new measure and early evidence

Anthropic proposes an "observed exposure" measure combining O*NET task data, Claude usage data from the Anthropic Economic Index, and theoretical capability scores from Eloundou et al. (2023) to estimate how much of each occupation's tasks AI actually automates rather than could in theory. Actual AI coverage is far below theoretical exposure (e.g., Computer & Math occupations: 94% theoretical exposure vs. 33% actual coverage), with the highest-exposure occupations including computer programmers (75%), customer service representatives, and data entry keyers. Analysis of the US Current Population Survey finds no systematic rise in unemployment in high-exposure occupations since late 2022, but finds that job-seeking by 22–25 year old workers into high-exposure occupations has fallen about 14% relative to 2022 (only marginally statistically significant).

## Practical use

Shows how to build an AI occupational exposure metric from real usage data rather than purely theoretical assessments, provides specific coverage figures per occupation, and demonstrates interpretation of early employment data; useful as a reference for labor economists building a regularly updatable monitoring framework.

## Evidence and limitations

Unemployment differences are statistically indistinguishable from zero and can only detect changes on the order of 1 percentage point; the decline in young workers' job-seeking is suggestive and only marginally significant, with alternative explanations such as employed workers staying put, switching fields, or returning to school, and job transitions are easily mis-measured in surveys. Usage data comes only from the Claude platform and may not represent all AI use; the weak association with BLS growth projections (predicted growth falls only 0.6 percentage points per 10-point rise in coverage) is a predictive correlation, not causal evidence.

[Source](https://www.anthropic.com/research/labor-market-impacts)
