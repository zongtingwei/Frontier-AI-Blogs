# CryptanalysisBench: A report on evaluating large language models’ cryptanalysis capabilities

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/94666fda1ea9464d88b3dfa8566f2a3b1ad40373d31ce8d859d6ce0e93394137.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-07-29

The report introduces 191 tasks spanning six categories of cryptographic primitives, mainly drawn from four NIST standardization competitions, comprising 49 Tier 1 tasks with existing practical attacks, 142 Tier 2 tasks without known efficient attacks, and an additional challenge set; agents read source code, participate in formal security games inside isolated containers, and submit scripts validated on fresh random instances, with statistical distinguishing games requiring at least 17 successes in 20 trials. Across five models, with exploration and attack validation each limited to two hours and success in either of two independent runs counted, Tier 1 success rates range from 65.3% to 85.7%, while Tier 2 coverage ranges from 24 to 61 algorithms when success against any version counts; collectively, the models break 14 full-strength schemes, but only SpoC and KINDI involve design flaws—key recovery and a security-proof error, respectively—which the authors say had not previously been publicly reported, while the remaining cases comprise two specification omissions and ten implementation errors. With an extended budget, Mythos 5 increases its Tier 1 successes from 42 to 47, mainly by completing implementation and computation; in the AIMer case, no model reproduces the reference study’s core elimination framework, indicating a continuing gap between identifying weaknesses, implementing attacks, and reconstructing frontier methods.

## Practical use

The benchmark provides a reference for automated stress testing of candidate cryptographic schemes before deployment and for ongoing evaluation of model cryptanalysis capabilities. Formal verification, trajectory audits, and classification into design flaws, specification omissions, implementation errors, and reduced-parameter artifacts help clarify what successes establish and how time budgets and execution ability affect results.

## Evidence and limitations

This preprint primarily evaluates attacks executable within the allotted budgets and does not establish that models can broadly break production cryptographic standards; reduced parameters may introduce artificial weaknesses whose results generally do not transfer to full-strength schemes. Reference implementations retain their original errors, Tier 1 results may be confounded by training-data memorization, trajectory audits cannot prove independent discovery, and outcomes depend on hardware, runtime budgets, API throughput, and randomness, with failure providing no proof of security.

[Source](https://arxiv.org/pdf/2607.18538)
