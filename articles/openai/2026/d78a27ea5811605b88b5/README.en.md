# OpenAI's response to the Axios developer tool compromise

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

On March 31, 2026, the third-party developer library Axios was compromised in a software supply chain attack, and a GitHub Actions workflow OpenAI uses for macOS app signing downloaded and executed the malicious version (1.14.1). Analysis suggests the signing certificate was likely not stolen, but OpenAI treated it as compromised and rotated it; it confirmed no misuse of the signing material and found no evidence that products or user data were affected. macOS users are asked to update ChatGPT Desktop, Codex App, Codex CLI, and Atlas to versions signed with the new certificate by May 8, 2026.

## Practical use

Helps macOS users decide whether to update OpenAI desktop apps, covering affected versions, the update deadline, the conclusion that passwords and API keys were unaffected, and how to avoid fake installers from email or third-party sites. For developers, the root cause was workflow misconfiguration (floating tags instead of pinned commit hashes, no minimumReleaseAge), a useful CI/CD security lesson.

## Evidence and limitations

This is OpenAI's official statement and self-assessment of the incident at the time; timelines, version numbers, and follow-up actions should be verified against the official page. The attack was a third-party-reported supply chain compromise, so the actual impact depends on official forensic analysis, and 'no evidence of impact' does not fully rule out risk.

[Source](https://openai.com/index/axios-developer-tool-compromise)
