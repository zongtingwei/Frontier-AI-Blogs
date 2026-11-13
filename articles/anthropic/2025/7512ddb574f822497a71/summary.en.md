---
article_id: 7512ddb574f822497a71
source_content_hash: ba0d68dd60d32baac7319d6962e9e6e4d5d8de1f4510b53e1ac0ccf62f6f784c
source_summary_hash: 528d530708c42fc4af51c9772a0066de97555fa8ce4eb230c4a763d969371906
generated_at: '2026-11-13T10:55:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We have not yet determined whether Claude Opus 4 capabilities actually
  require the protections
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 3b1d50f68b2491e49e782151d5fdec4a5ec700dba52b5003bcc3033e11d5b159
---

# Activating AI Safety Level 3 protections

Anthropic activated ASL-3 protections for Claude Opus 4 without first determining whether the model's capabilities actually require them, deploying the safeguards proactively ahead of a possible capability threshold. The measures target end-to-end misuse related to chemical, biological, radiological and nuclear weapons plus generic jailbreaks, combining Constitutional Classifiers, monitoring, and continuous patching. For weight security, over 100 controls are used, including two-person authorization and initial outbound bandwidth limits, aimed mainly at capable non-state attackers.

## Practical use

Provides an engineering reference for tiered deployment of frontier models, real-time input/output protection, and model weight protection, clarifying which threat ranges different measures address.

## Evidence and limitations

Activating ASL-3 does not confirm the model has crossed the capability threshold, and it does not cover all misuse or jailbreaks. Evidence of effectiveness comes mainly from official test descriptions, and false-positive rates and the maturity of security controls still require ongoing improvement.

[Source](https://www.anthropic.com/news/activating-asl3-protections)
