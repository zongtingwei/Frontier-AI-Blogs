---
article_id: fbaa86a829ad59fd10c5
source_content_hash: c62364777c86246e26c03605561330bd5975cc6930b2363cc0b41919b778e984
source_summary_hash: c8c254120257061122e03bf55484ab1499eb66aa21d40f8c942f008368b2ac07
generated_at: '2026-11-13T10:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A candidate finding is not the same as a validated vulnerability.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 8de91e178cfbe2690c17462741d1981327c7845c78b9e70e2a57685c9e633d2c
---

# A thousand fewer paths to root

The article describes a pipeline for Linux kernel vulnerability discovery, dynamic validation, exploit assessment, and patch generation, with human researchers reviewing and reporting the final results. The company reports that one run analyzed 2,308 candidate findings, reproduced 1,724 vulnerabilities, and deduplicated across different patches to yield 948 local privilege escalation vulnerabilities, at an API cost of about $1.21 million. It emphasizes validating actual exploit paths, re-checking against the latest code, and iterating on patch generation rather than treating gaining root or blocking a single PoC as task completion.

## Practical use

Provides a full methodology from candidate findings to reproducible evidence, severity ranking, and human review, and discloses stage-by-stage costs, useful for defense teams planning automated auditing and validation resources.

## Evidence and limitations

The results are limited to the models, kernel versions, and test configurations used, and candidate patches are not the same as full upstream merges. The bounty valuations are hypothetical calculations rather than actual earnings, and the adapted kernelCTF environment removed one incompatible mitigation.

[Source](https://openai.com/index/a-thousand-fewer-paths-to-root)
