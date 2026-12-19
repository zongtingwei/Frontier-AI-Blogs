# Introducing Aardvark: OpenAI's agentic security researcher

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-30

OpenAI introduces Aardvark, a GPT-5-powered autonomous security research agent that finds and fixes vulnerabilities in code repositories. It builds threat models from full-repo analysis, scans commit-level changes, verifies exploitability in a sandbox, and uses Codex to generate patches for human review. It had run for months on OpenAI's internal codebase and with external beta partners, identified 92% of known and synthetically injected vulnerabilities in a 'golden' repository benchmark, and ten responsibly disclosed vulnerabilities in open-source projects received CVE numbers.

## Practical use

Readers can learn the agent's four-stage workflow (analysis, commit scanning, sandbox verification, patch generation) and how it differs from traditional fuzzing and software composition analysis; security teams can see how sandbox verification reduces false positives and how Codex patches fit into existing GitHub workflows.

## Evidence and limitations

The 92% detection rate comes from a 'golden' repository benchmark and does not equal real production performance; CVE counts and the 1.2% commit-introduced vulnerability rate are company-reported. The product was in private beta (later updates say it was renamed Codex Security and launched as a research preview), with actual availability and performance subject to official follow-up releases.

[Source](https://openai.com/index/introducing-aardvark)
