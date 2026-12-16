---
article_id: d78a27ea5811605b88b5
source_content_hash: d03b87e56afc01ce9772d745e38b3ed5d7b0d2ff5d6e08d371a9442dee59a990
source_summary_hash: fcc697636ebb4d69ea728d54bea4369d9f19f1e6e614642766cb75cbe213d198
generated_at: '2026-12-16T03:47:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: downloaded and executed a malicious version of Axios (version 1.14.1)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:14+00:00'
  input_hash: 96fbef271448da3f99702c980cb170b11a670201c4d143637c079d3bc699384d
---

# OpenAI's response to the Axios developer tool compromise

On March 31, 2026, the third-party developer library Axios was compromised in a software supply chain attack, and a GitHub Actions workflow OpenAI uses for macOS app signing downloaded and executed the malicious version (1.14.1). Analysis suggests the signing certificate was likely not stolen, but OpenAI treated it as compromised and rotated it; it confirmed no misuse of the signing material and found no evidence that products or user data were affected. macOS users are asked to update ChatGPT Desktop, Codex App, Codex CLI, and Atlas to versions signed with the new certificate by May 8, 2026.

## Practical use

Helps macOS users decide whether to update OpenAI desktop apps, covering affected versions, the update deadline, the conclusion that passwords and API keys were unaffected, and how to avoid fake installers from email or third-party sites. For developers, the root cause was workflow misconfiguration (floating tags instead of pinned commit hashes, no minimumReleaseAge), a useful CI/CD security lesson.

## Evidence and limitations

This is OpenAI's official statement and self-assessment of the incident at the time; timelines, version numbers, and follow-up actions should be verified against the official page. The attack was a third-party-reported supply chain compromise, so the actual impact depends on official forensic analysis, and 'no evidence of impact' does not fully rule out risk.

[Source](https://openai.com/index/axios-developer-tool-compromise)
