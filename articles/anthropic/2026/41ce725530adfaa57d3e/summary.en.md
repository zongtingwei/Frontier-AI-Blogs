---
article_id: 41ce725530adfaa57d3e
source_content_hash: 44274210aa92b5abc8b4bf7b8b3bf22a2f6391c09c9bb7da67e8aee4cb41331a
source_summary_hash: 264b14d544639d60ad35f26f018dbc607735faa47451b3981bcdcb7441233877
generated_at: '2026-11-13T10:56:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a linear probe screens all traffic, escalating flagged exchanges to
  a probe-classifier ensemble for final judgment.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:21+00:00'
  input_hash: f88f78c620a34a5b8a570d8ef948cfc8debb7285a76d90900fdf829e9c2308a4
---

# Next-generation Constitutional Classifiers: More efficient protection against universal jailbreaks

Anthropic introduces Constitutional Classifiers++: a low-cost internal activation probe first screens all traffic, then suspicious conversations are escalated to a probe-classifier ensemble that judges risk using both inputs and outputs. Per Anthropic's report, over one month of deployment on Claude Sonnet 4.5 the false refusal rate for benign requests was 0.05%, and the estimated compute overhead when applied to Opus 4.0 traffic was around 1%. Over 1,700 hours and 198,000 red-team attempts found one high-severity vulnerability; at that time no universal jailbreak had been found.

## Practical use

Offers a cost-optimized architecture for safety systems: using internal signals for initial screening, joint contextual judgment, and tiered escalation, while tracking both attack success rate and false refusals of benign requests.

## Evidence and limitations

Results come from Anthropic's own tests and specific deployment traffic; the refusal rate and compute overhead correspond to different models and statistical conditions. The absence of a found universal jailbreak does not mean no vulnerabilities exist, nor does it guarantee protection against future attacks.

[Source](https://www.anthropic.com/research/next-generation-constitutional-classifiers)
