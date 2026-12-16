---
article_id: fbaa86a829ad59fd10c5
source_content_hash: d06c82a5cd4d8764a71d73cc446279f09d5526d72b3c847d1747c5f798026809
source_summary_hash: 21b35b2582e63911a0c01319cb65638501f1ea942db95fae26f38b8e28f3efec
generated_at: '2026-12-16T03:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it validated and generated patches for 948 local privilege escalation
  vulnerabilities in Linux at an API cost of $1.2 million.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:12+00:00'
  input_hash: 5bcaad43449a9bcde630e13b71db5a05b34430034095858a0d30109e106fd7a1
---

# A Thousand Fewer Paths to Root

OpenAI's cyber team built a five-stage automated pipeline covering vulnerability discovery, dynamic validation, exploitability assessment, patch generation, and human review. In one run in mid-October 2026, it reproduced 1,724 vulnerabilities in the Linux kernel, producing 291 information-leak PoCs and 948 local privilege escalation (LPE) exploits at an API cost of about $1.21 million; under the kernelCTF environment it obtained 21 LPEs at a cost of about $33,000. The agents used at least 10 reportedly novel kernel exploitation techniques in the samples, and the vulnerability reports and patches have been submitted per Linux community guidance.

## Practical use

Details the pipeline's design, per-stage cost breakdowns (e.g., $316,000 for analyst stage, $776,000 for exploit development), and lessons learned, including reducing orchestration scaffolding as model capability improves, independently verifying exploits use the designated vulnerability, and rescanning previously audited code with each model generation.

## Evidence and limitations

All figures are OpenAI's self-reported experimental results on virtual machines in controlled research environments, with costs officially stated as upper bounds rather than optimized values; the hypothetical bounty valuation ($18.9M–$66.3M) is extrapolated from historical competition bounties, not actual income; patches still require maintainer review, and the pipeline produced false positives where agents obtained root via unintended vulnerabilities.

[Source](https://openai.com/index/a-thousand-fewer-paths-to-root)
