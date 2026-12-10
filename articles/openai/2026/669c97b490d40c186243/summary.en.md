---
article_id: 669c97b490d40c186243
source_content_hash: 4ac0836a7731f0d5099ba171ff03d644585a17eec759e55cec0a1e0ee88609cc
source_summary_hash: 966cb88b8797ac95aeaedbbb4c699e2d8ebdb3708e605e718bf77140bf059e5f
generated_at: '2026-12-10T07:53:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: median electricity use was 0.33 watt-hours per query, and median onsite
  water consumption
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:54:26+00:00'
  input_hash: 65fbd37c9ad6f3674d74304926d47e778433722290c84f014a93b93357c4008c
---

# Inference Water and Energy Use

An OpenAI technical report estimates per-query electricity, water, and carbon emissions for ChatGPT and Codex as of July 2026. It sampled 0.1% of queries (text, image, audio), traced them to inference servers across three cloud providers (Google Cloud, Azure, CoreWeave) covering over 27% of inference capacity, allocated site-level IT energy monthly by active-token share, converted to total energy and onsite water use via PUE and WUE, and used hourly grid water and emission factors for indirect water and emissions. Key results: median total energy per query is 0.33 Wh (0.25 Wh IT energy), onsite water 0.002 mL, US indirect water 0.91 mL (0.55 mL excluding hydropower), and 0.15 g CO2e emissions; means are 2.9 Wh energy (90th percentile 2.7 Wh). From March to July 2026, mean per-query total energy fell 27% and mean onsite water fell 49%. Pretraining energy amortized per query is 2.43 Wh for one flagship model through October 2026, declining over time, and the report recommends not adding it directly to inference figures.

## Practical use

This is the first industry-level AI inference footprint estimate that separates onsite and offsite water use, and its method (token-share energy allocation, PUE/WUE conversion, hourly grid factors) is reusable for similar assessments. Results can be compared with Google (0.24 Wh, 0.26 mL) and Microsoft (0.31 Wh) estimates, helping users and policymakers gauge the true resource scale of a single query.

## Evidence and limitations

Coverage is about 27% of inference capacity with underrepresented Codex queries requiring weighting; 76% of water data uses cloud-region average WUE rather than site measurements, possibly overstating water use, and some sites cannot confirm whether water is consumptive or withdrawn. The estimate excludes onsite generation emissions, post-training/fine-tuning energy, hardware manufacturing and construction, and other lifecycle impacts; indirect emissions and water are US-only; hydropower evaporation accounting sits between total evaporation and zero allocation, so true values lie in between; external review covered only methodology without access to raw data, so there is no independent verification.

[Source](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
