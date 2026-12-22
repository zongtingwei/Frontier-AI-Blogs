# Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

OpenAI released GPT-6.2 Cyber, a model for finding exploits, patching vulnerabilities, and red-teaming its own patches, while expanding general models (GPT-6.3 Astra, GPT-6 Astra, GPT-6.1 Sol) access to cybersecurity tasks via Daybreak Red/Blue. Reported benchmarks include 82.7% arbitrary code execution on ExploitBench Plus (vs. 63.5% for Gemini Titanium and 36.5% for Mythos 5.2) and 75.4% success on ExploitGym Hardened (ASLR, stack canaries), only 2.9 points below standard. Qualitative cases include patching router firmware without source code, testing patches in an internal emulator, and finding an authentication bypass on an internet-facing firewall in about two hours.

## Practical use

Security engineers can use this to understand the 'scan what you ship' workflow: analyze final builds (including third-party libraries and firmware) before release, and evaluate patches against three questions—does it block the original attack, can attackers bypass it, and what information does the update expose about unpatched systems. It can also generate hotfixes for unmaintained legacy systems; enterprises can follow the Daybreak application and binary-scanning design partner program for access.

## Evidence and limitations

All performance numbers and vulnerability-finding cases are OpenAI's self-reported benchmarks and internal qualitative tests, with some sensitive details redacted; high-severity findings were privately disclosed to vendors via coordinated disclosure. Restrictions remain on general models for offensive tasks (RemoteExploitBench: GPT-6.2 Cyber completed 100% of tasks at max reasoning effort vs. 0% for GPT-6.3 Astra); access is gated by Daybreak approval, account security, and abuse monitoring, and full capability and alignment results are in the official system card.

[Source](https://openai.com/index/introducing-gpt-6-2-cyber)
