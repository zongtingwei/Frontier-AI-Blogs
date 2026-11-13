---
article_id: 7754f144a9ff3e4c8260
source_content_hash: 609c034504a9157c48cb98dc5426205840ac2e24a92c65071612ad30e5444020
source_summary_hash: e4db4b9d1d7187800fc943a5689b3329e166c631193287d1c6496f48ae3ed411
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Across the five models, 14 distinct schemes were broken at full strength,
  but
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:01+00:00'
  input_hash: 91e5d0c3dbc3a83e62945b83f606b1e2db26ab3e3f1b274df191524d21fc0089
---

# CryptanalysisBench: A report on evaluating large language models’ cryptanalysis capabilities

The report introduces 191 tasks spanning six categories of cryptographic primitives, mainly drawn from four NIST standardization competitions, comprising 49 Tier 1 tasks with existing practical attacks, 142 Tier 2 tasks without known efficient attacks, and an additional challenge set; agents read source code, participate in formal security games inside isolated containers, and submit scripts validated on fresh random instances, with statistical distinguishing games requiring at least 17 successes in 20 trials. Across five models, with exploration and attack validation each limited to two hours and success in either of two independent runs counted, Tier 1 success rates range from 65.3% to 85.7%, while Tier 2 coverage ranges from 24 to 61 algorithms when success against any version counts; collectively, the models break 14 full-strength schemes, but only SpoC and KINDI involve design flaws—key recovery and a security-proof error, respectively—which the authors say had not previously been publicly reported, while the remaining cases comprise two specification omissions and ten implementation errors. With an extended budget, Mythos 5 increases its Tier 1 successes from 42 to 47, mainly by completing implementation and computation; in the AIMer case, no model reproduces the reference study’s core elimination framework, indicating a continuing gap between identifying weaknesses, implementing attacks, and reconstructing frontier methods.

## Practical use

The benchmark provides a reference for automated stress testing of candidate cryptographic schemes before deployment and for ongoing evaluation of model cryptanalysis capabilities. Formal verification, trajectory audits, and classification into design flaws, specification omissions, implementation errors, and reduced-parameter artifacts help clarify what successes establish and how time budgets and execution ability affect results.

## Evidence and limitations

This preprint primarily evaluates attacks executable within the allotted budgets and does not establish that models can broadly break production cryptographic standards; reduced parameters may introduce artificial weaknesses whose results generally do not transfer to full-strength schemes. Reference implementations retain their original errors, Tier 1 results may be confounded by training-data memorization, trajectory audits cannot prove independent discovery, and outcomes depend on hardware, runtime budgets, API throughput, and randomness, with failure providing no proof of security.

[Source](https://arxiv.org/pdf/2607.18538)
