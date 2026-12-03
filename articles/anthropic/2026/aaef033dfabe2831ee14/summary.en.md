---
article_id: aaef033dfabe2831ee14
source_content_hash: 87399196a6adbaa9160fceec5ba2450faef07782d550e00e3770ef8e6879bea1
source_summary_hash: fc3d523fbb68fdb5fef26c35fec268d5c8c4ce8d360a1a10a7962959c7ff3506
generated_at: '2026-12-03T01:54:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we provide more information on the cybersecurity safeguards—specifically,
  the safety classifiers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:47+00:00'
  input_hash: 907c526edf5e32dceb168b78c3ac2ca9fb67590c1e1e253b8bb6e58af17d3a95
---

# Details on Claude Fable 5's cybersecurity safeguards and a draft jailbreak severity framework

Anthropic describes the cybersecurity safeguards for the redeployed Claude Fable 5: safety classifiers sort requests into four categories (prohibited, high-risk dual-use, low-risk dual-use, benign), with prohibited uses including ransomware, malware development, and defense evasion; high-risk vulnerability discovery is handled under an uplift principle. Together with Glasswing, Anthropic proposes a draft Cyber Jailbreak Severity (CJS) framework that scores jailbreaks on four dimensions—capability uplift, breadth of uplift, ease of weaponization, and discoverability—yielding levels CJS-0 through CJS-4, illustrated with a hypothetical Log4Shell example showing how severity shifts over time baselines.

## Practical use

Readers can understand the tiered blocking logic for dual-use cyber requests and the uplift standard for vulnerability discovery, and use the CJS framework to describe jailbreak risk severity. Feedback is invited via email or through HackerOne.

## Evidence and limitations

The classifier behavior and framework are drafts or current settings as of publication and may change with feedback; CJS levels rely on hypothetical examples and are not independently verified. The post is a company self-description with no measured data on actual blocking effectiveness.

[Source](https://www.anthropic.com/news/fable-safeguards-jailbreak-framework)
