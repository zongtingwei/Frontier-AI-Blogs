---
article_id: b531a6249412cc4f4209
source_content_hash: 61b2f2221771ef4c0ef6cc619107e83c36568b20530e95ba0c4eb9c95cd7aa42
source_summary_hash: 44ce3cdf268644dabe5e5f811d9b3a758f0fbd9eeca20548876015b5057853ff
generated_at: '2026-11-13T10:56:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We found evidence consistent with AI being used to help increase the
  threat level of attackers.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:16+00:00'
  input_hash: 83489252d1e4a073f478315791d30b023216aab48b9f484236b7b9aa5ea38cba
---

# What we learned mapping a year's worth of AI-enabled cyber threats

Anthropic mapped 832 accounts banned for malicious cyber activity between March 2025 and March 2026, and detailed enough for analysis, to MITRE ATT&CK, finding that AI use is extending toward complex post-compromise operations. By its internal scoring, the share of medium-or-higher risk accounts rose from 33% in the first half to 56% in the second. The article stresses that the number of techniques and access interfaces are insufficient to distinguish risk; architectures around the model that support autonomously chaining attack steps deserve attention, and existing frameworks do not yet adequately cover these behaviors.

## Practical use

Offers defenders a reference for adjusting threat assessment: beyond counting attack techniques, they should watch post-compromise operations, autonomous decision-making, and cross-stage orchestration.

## Evidence and limitations

The sample is only the analyzable subset of banned accounts, and risk levels come from the company's internal methodology. Temporal changes alone do not prove AI caused improved attack capability, nor do they represent industry-wide attack distribution.

[Source](https://www.anthropic.com/news/AI-enabled-cyber-threats-mitre-attack)
