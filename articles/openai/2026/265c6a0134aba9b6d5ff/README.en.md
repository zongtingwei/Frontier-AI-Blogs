# How enabling two settings tripled our scores on the ARC-AGI-3 benchmark

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-29

OpenAI found GPT-5.6 Sol scored low (13.3% on the public set under the official harness) on ARC-AGI-3, a 2D puzzle-game benchmark, and traced the problem to the test harness: it discarded private reasoning after each action and used rolling truncation that dropped early history. Switching to the Responses API to retain reasoning and using compaction instead of truncation raised the score to 38.3% while cutting output tokens roughly 6x. OpenAI reports that combining the two settings improved scores about 3x.

## Practical use

Helps API developers understand how retained reasoning and compaction affect long-horizon interactive tasks, and that benchmark scores can reflect harness design rather than model capability. It gives practical recommendations: use the Responses API, retain reasoning, and enable compaction.

## Evidence and limitations

The data is OpenAI self-reported, based on its own harness and a human baseline (~48%) estimated from official play logs. Results apply to the ARC-AGI-3 public task set and GPT-5.6 Sol and may not generalize to other benchmarks or models; this is company-reported efficiency, not an independent third-party replication.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
