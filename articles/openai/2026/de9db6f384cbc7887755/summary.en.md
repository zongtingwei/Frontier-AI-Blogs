---
article_id: de9db6f384cbc7887755
source_content_hash: ca6103d9cfb25cb0df89178baee57fcf417c756f6f2e5ed861fd98ff096ab03f
source_summary_hash: 1d030a2a82835df1aa8a4a5fa5f45783a45210c35fc99dced1351c481df7fb08
generated_at: '2026-12-19T06:34:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Calif identified a critical flaw using GPT‑5.6 Sol as part of our
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:10+00:00'
  input_hash: dad1996be04802038229a535c30920c210a558123a581ff49c09eb07973afc5d
---

# Patch the Planet: Global Response Coordination as Agents Uncover Critical Vulnerabilities

The post describes OpenAI's Patch the Planet initiative, in which its Calif agent using GPT-5.6 Sol found a critical vulnerability in PHP; Wiz independently discovered and reported it, PHP maintainers led the fix and release, and Wiz, Cloudflare, and others provided research and coordination support. The authors propose a five-stage vulnerability response framework: upstream validation and patching, giving affected organizations preparation time, coordinating with government agencies to protect critical systems, preparing updates across products, and providing deployment guidance after patch release. Operators are offered a Codex skill for checking PHP versions and interim mitigation advice.

## Practical use

PHP users can check versions and apply fixes following the official patch and upgrade guidance. Maintainers and response teams can reference the five-stage disclosure coordination framework and provide feedback on open questions such as disclosure windows and emergency patching, while open-source projects can apply for Patch the Planet hands-on support.

## Evidence and limitations

The content is OpenAI's own account of its discovery and coordination process; vulnerability details, impact scope, and fix effectiveness should be confirmed against official announcements from PHP maintainers. The claim that frontier AI found the vulnerability before attackers is the organization's own statement and is not independently verified, and the $1 billion Daybreak subsidy and classifier balancing are described as official program plans whose actual availability and restrictions are not elaborated.

[Source](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities)
