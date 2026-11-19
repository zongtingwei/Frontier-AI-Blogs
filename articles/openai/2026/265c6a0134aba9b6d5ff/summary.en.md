---
article_id: 265c6a0134aba9b6d5ff
source_content_hash: d1f9b75444988703b3cfd58d48ed1c829fff8952171639d7391e789732827702
source_summary_hash: 6304770f05d245e07143e0ac5671c048f4c6838e1d6a5c5c5d89ff77b880af47
generated_at: '2026-11-19T03:46:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: tripled scores and cut output tokens by 6x on the public task set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:01+00:00'
  input_hash: 6fe1cf03bbf6dff60b56b9339dd2ba02586b54c474e8f39b2f747d8a95b10017
---

# How enabling two settings tripled our scores on the ARC-AGI-3 benchmark

OpenAI found GPT-5.6 Sol scored low (13.3% on the public set under the official harness) on ARC-AGI-3, a 2D puzzle-game benchmark, and traced the problem to the test harness: it discarded private reasoning after each action and used rolling truncation that dropped early history. Switching to the Responses API to retain reasoning and using compaction instead of truncation raised the score to 38.3% while cutting output tokens roughly 6x. OpenAI reports that combining the two settings improved scores about 3x.

## Practical use

Helps API developers understand how retained reasoning and compaction affect long-horizon interactive tasks, and that benchmark scores can reflect harness design rather than model capability. It gives practical recommendations: use the Responses API, retain reasoning, and enable compaction.

## Evidence and limitations

The data is OpenAI self-reported, based on its own harness and a human baseline (~48%) estimated from official play logs. Results apply to the ARC-AGI-3 public task set and GPT-5.6 Sol and may not generalize to other benchmarks or models; this is company-reported efficiency, not an independent third-party replication.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
