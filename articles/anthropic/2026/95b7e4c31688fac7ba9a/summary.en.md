---
article_id: 95b7e4c31688fac7ba9a
source_content_hash: 32b7950d9ad2bc93a61120681ca241711bcc30798c141ea1ab8bd1eff6e1ca1d
source_summary_hash: bce8424536d3ee0c45bc57fedcb12b56b9d4a357c8b91be58c481c0a596c7356
generated_at: '2026-11-13T10:48:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We have seen Mythos Preview write exploits in hours that expert penetration
  testers said would have taken
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: b4089a8abb962eb7d321d783997e0b1acdc854ec90801ce74fabf43de7e72f27
---

# Assessing Claude Mythos Preview's cybersecurity capabilities

Anthropic reports internal testing of Mythos Preview in vulnerability discovery, exploit development, and reverse engineering of closed-source software, combining benchmarks with real zero-day cases to show capability changes. Anthropic reports the model found long-standing OpenBSD and FFmpeg vulnerabilities and produced working exploits in FreeBSD and Linux cases, while noting some findings could not be exploited. The article describes isolated testing, human verification, and coordinated disclosure, and advises defenders to shorten patch cycles and expand automated triage and response.

## Practical use

Provides a methodological reference for security teams evaluating model-assisted vulnerability research, especially for distinguishing finding a flaw, verifying severity, and completing actual exploitation.

## Evidence and limitations

The evidence is mainly from Anthropic's own testing; over 99% of findings were unpatched at the time and most details cannot be publicly verified. Known-vulnerability experiments cannot fully rule out training-data memorization, and some demonstrations relied on specific permission configurations.

[Source](https://www.anthropic.com/research/mythos-preview)
