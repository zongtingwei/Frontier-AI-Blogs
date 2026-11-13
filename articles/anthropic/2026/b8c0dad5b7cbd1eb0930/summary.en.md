---
article_id: b8c0dad5b7cbd1eb0930
source_content_hash: 605ee576bd5212e8249867d00e7daabf0372664bbd1a24aa62ff27f3e4cfd1d4
source_summary_hash: edec9f9befe5062cd69774c444d7700e6ba89bfefb6755c4907b17cb675d9c31
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a realism classifier that helps keep auditor behavior within realistic
  bounds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: a7c985b17f4bb62f44f43774cb75e7b936970cc21dca1104dfb581bb45421b0f
---

# Petri 2.0: New Scenarios, New Model Comparisons, and Improved Eval-Awareness Mitigations

The article introduces Petri 2.0, an automated alignment auditing tool adding 70 scenario seeds and combining a realism classifier with human-edited scenarios to reduce cues that models are being tested. In experiments covering 10 target models, the two measures produced a median relative reduction of 47.3% in Claude models explicitly expressing eval awareness; in the updated behavior evaluation, Claude Opus 4.5 and GPT-5.2 performed comparably and were the strongest.

## Practical use

Provides scenario construction, realism checking, and multi-model judge processes for designing multi-turn safety audits, and reminds researchers to distinguish task-inherent anomalies from avoidable environmental flaws.

## Evidence and limitations

The improvement is based mainly on models explicitly expressing eval awareness, with no evidence of effects on unexpressed awareness, and subtler risk opportunities may be missed. Results come from simulated scenarios, and Anthropic and OpenAI models ran with thinking disabled by default.

[Source](https://alignment.anthropic.com/2026/petri-v2)
