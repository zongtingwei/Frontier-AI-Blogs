# Activating AI Safety Level 3 protections

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-22

Anthropic announced that it deployed Claude Opus 4 under the ASL-3 standard. Without confirming the model actually requires ASL-3 protections, it proactively adopted the higher tier out of caution under its Responsible Scaling Policy. The deployment focuses on preventing CBRN-related misuse via a three-part approach: Constitutional Classifiers real-time classifiers, jailbreak detection monitoring, and a bug bounty program. Security measures include over 100 controls with an emphasis on protecting model weights, including initial outbound bandwidth limits to prevent weight exfiltration. Anthropic reports that pre-production testing shows substantially reduced jailbreak success rates at moderate compute overhead.

## Practical use

The post explains the logic behind escalating safety standards when deploying frontier models, the concrete technical measures for CBRN protection (classifiers, detection, iterative defenses), and practical controls against model weight theft, offering a reference for designing similar safety frameworks.

## Evidence and limitations

This is Anthropic's self-reported description of its own safety measures. The ASL-3 deployment measures do not target non-CBRN harms, non-universal jailbreaks, or preventing extraction of common individual pieces of public information (though they may incidentally block these); this scoping does not apply to weight-protection controls. Classifier effectiveness is based on pre-production testing, measures may produce false positives and require ongoing iteration, and Anthropic states it may remove or adjust ASL-3 protections after future evaluations.

[Source](https://www.anthropic.com/news/activating-asl3-protections)
