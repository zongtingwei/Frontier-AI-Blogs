# Details on Claude Fable 5's cybersecurity safeguards and a draft jailbreak severity framework

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-02

Anthropic describes the cybersecurity safeguards for the redeployed Claude Fable 5: safety classifiers sort requests into four categories (prohibited, high-risk dual-use, low-risk dual-use, benign), with prohibited uses including ransomware, malware development, and defense evasion; high-risk vulnerability discovery is handled under an uplift principle. Together with Glasswing, Anthropic proposes a draft Cyber Jailbreak Severity (CJS) framework that scores jailbreaks on four dimensions—capability uplift, breadth of uplift, ease of weaponization, and discoverability—yielding levels CJS-0 through CJS-4, illustrated with a hypothetical Log4Shell example showing how severity shifts over time baselines.

## Practical use

Readers can understand the tiered blocking logic for dual-use cyber requests and the uplift standard for vulnerability discovery, and use the CJS framework to describe jailbreak risk severity. Feedback is invited via email or through HackerOne.

## Evidence and limitations

The classifier behavior and framework are drafts or current settings as of publication and may change with feedback; CJS levels rely on hypothetical examples and are not independently verified. The post is a company self-description with no measured data on actual blocking effectiveness.

[Source](https://www.anthropic.com/news/fable-safeguards-jailbreak-framework)
