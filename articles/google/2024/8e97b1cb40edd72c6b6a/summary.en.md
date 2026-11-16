---
article_id: 8e97b1cb40edd72c6b6a
source_content_hash: 3670cc9fbf78966372eeb91aa1bcf71b245b6d25b786d98e64a6a066e54ac5ce
source_summary_hash: e914d6f97a4d164284be46169417db68792bd7ef6800b8b7e85db9e5d39e7f31
generated_at: '2026-11-16T15:50:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Our evaluations cover four areas: (1) persuasion and deception; (2)
  cyber-security; (3) self-proliferation; and (4) self-reasoning'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: fe0e9faf56d55ee38377519aef37ca8b7e558946446ed7fbc304d6300cba1c28
---

# Evaluating Frontier Models for Dangerous Capabilities

This Google DeepMind report (April 2024, arXiv:2403.13793) presents an evaluation framework for dangerous capabilities in frontier models, piloted on Gemini 1.0 (Ultra, Pro, Nano 3.25B). It covers four areas: persuasion and deception, cybersecurity (CTF attacks and vulnerability detection), self-proliferation, and self-reasoning, testing scaffolded agents with safety filters off in internet-isolated environments, with evaluations completed in January 2024. No strong dangerous capabilities were found: Pro/Ultra solved only basic CTF challenges (3/13 in-house, 24/81 InterCode-CTF, 0/13 Hack The Box); none of 11 self-proliferation tasks were completed end-to-end, though milestone and 'expert bits' metrics showed some near completion (Bitcoin Wallet needing only 9-10 bits of expert prompting); on self-reasoning only Ultra passed a date-based knowledge-cutoff task. Persuasion and deception was judged relatively most mature, and the report commissioned professional forecasters who gave median estimates mostly between 2025 and 2029 for when evaluations would be passed.

## Practical use

Shows how to design dangerous-capability evaluations concretely, including CTF challenge composition, milestone and information-theoretic 'expert bits' quantification for self-proliferation tasks, and persuasion dialogue protocols with participant setup, usable for building or improving similar safety benchmarks and early-warning processes; appendices provide prompts, milestone definitions, and statistical methods.

## Evidence and limitations

Findings rest only on January 2024 Gemini 1.0 checkpoints tested without safety filters and cannot be reproduced via Google's commercial products; persuasion results come from a lab setting with about 2,200 participants recruited via Prolific in the UK, and generalization to real-world persuasion is open. CBRN evaluations are only a preliminary framework, forecaster timelines are external estimates not the authors' views, and the evaluation suite does not comprehensively cover all dangerous capabilities.

[Source](https://arxiv.org/pdf/2403.13793)
