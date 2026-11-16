---
article_id: 766dd334dc161b681a5d
source_content_hash: 5fb2c2886a07d89d2bc4b9bc6bb5d1c38df9b5c96be69a58c8d8ecad94a40389
source_summary_hash: e385e99d4ca224c6747cbe85303b3616b3b1f1d3a8fd501ecfca198141dcac8a
generated_at: '2026-11-16T11:12:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Past 20 mins of observed radar are used to provide probabilistic predictions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:02+00:00'
  input_hash: e6e0496ba8b2351d3992e646a401ba7c38a0b63357aba3c04c84bbd3aa74814b
---

# DGMR generates 90-minute precipitation nowcasts from radar

The Deep Generative Model of Rain uses the previous 20 minutes of radar observations to produce probabilistic forecasts for the next 90 minutes and ensemble scenarios representing uncertainty, using UK and US data. It showed statistically significant improvements for medium-to-heavy rain over competing methods, and more than 50 Met Office experts selected it as their first choice in 89% of comparisons with widely used methods. In reported examples, DGMR better preserved circulation, intensity, and structure than PySTEPS and UNet while avoiding deterministic blurring.

## Practical use

The method, released data, verification approach, and UK pretrained model support precipitation-nowcasting research and scenario assessment for water management, agriculture, aviation, emergency planning, and outdoor events.

## Evidence and limitations

The authors state that longer-range accuracy and performance on rare, intense events need improvement. Expert preference came from a cognitive assessment, not measured disaster-prevention or economic outcomes, and selected radar examples do not establish performance in all weather or regions.

[Source](https://deepmind.google/blog/nowcasting-the-next-hour-of-rain)
