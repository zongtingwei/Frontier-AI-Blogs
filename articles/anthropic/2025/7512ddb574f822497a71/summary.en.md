---
article_id: 7512ddb574f822497a71
source_content_hash: 78a9e6ed65f519bdff7e9e2c36fc05e0b2b68f1b6bf3c1d17647be8355331b78
source_summary_hash: ff577de4f9c37e4f2bdf4ef01f83993bd86f49077af8b0afc7d1a8c45d02142f
generated_at: '2026-11-16T06:36:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we proactively decided to launch it under the ASL-3 Standard
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:37:43+00:00'
  input_hash: 91fb136aa7d71db0e788de19285bd42f9ccbc6414c99707e52e099d388580105
---

# Activating AI Safety Level 3 protections

Anthropic announced that it deployed Claude Opus 4 under the ASL-3 standard. Without confirming the model actually requires ASL-3 protections, it proactively adopted the higher tier out of caution under its Responsible Scaling Policy. The deployment focuses on preventing CBRN-related misuse via a three-part approach: Constitutional Classifiers real-time classifiers, jailbreak detection monitoring, and a bug bounty program. Security measures include over 100 controls with an emphasis on protecting model weights, including initial outbound bandwidth limits to prevent weight exfiltration. Anthropic reports that pre-production testing shows substantially reduced jailbreak success rates at moderate compute overhead.

## Practical use

The post explains the logic behind escalating safety standards when deploying frontier models, the concrete technical measures for CBRN protection (classifiers, detection, iterative defenses), and practical controls against model weight theft, offering a reference for designing similar safety frameworks.

## Evidence and limitations

This is Anthropic's self-reported description of its own safety measures. The ASL-3 deployment measures do not target non-CBRN harms, non-universal jailbreaks, or preventing extraction of common individual pieces of public information (though they may incidentally block these); this scoping does not apply to weight-protection controls. Classifier effectiveness is based on pre-production testing, measures may produce false positives and require ongoing iteration, and Anthropic states it may remove or adjust ASL-3 protections after future evaluations.

[Source](https://www.anthropic.com/news/activating-asl3-protections)
