---
article_id: fed198f10f4df35b5cc4
source_content_hash: 161d975cfc2082c41d16bcb16316ed08db78387dcf9fb9e4905aa8029c0fe608
source_summary_hash: c034ed2b8935f1adbb0735ef232d561ac8b59af2b948efaf907ee7d2befdc5c0
generated_at: '2026-12-19T06:35:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an autonomous agent that can help developers and security teams discover
  and fix security vulnerabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:08+00:00'
  input_hash: 31c7124d8c22ccc643b50a9f41bf1e79f8a1ac2db31258ab23114fa031d38f58
---

# Introducing Aardvark: OpenAI's agentic security researcher

OpenAI introduces Aardvark, a GPT-5-powered autonomous security research agent that finds and fixes vulnerabilities in code repositories. It builds threat models from full-repo analysis, scans commit-level changes, verifies exploitability in a sandbox, and uses Codex to generate patches for human review. It had run for months on OpenAI's internal codebase and with external beta partners, identified 92% of known and synthetically injected vulnerabilities in a 'golden' repository benchmark, and ten responsibly disclosed vulnerabilities in open-source projects received CVE numbers.

## Practical use

Readers can learn the agent's four-stage workflow (analysis, commit scanning, sandbox verification, patch generation) and how it differs from traditional fuzzing and software composition analysis; security teams can see how sandbox verification reduces false positives and how Codex patches fit into existing GitHub workflows.

## Evidence and limitations

The 92% detection rate comes from a 'golden' repository benchmark and does not equal real production performance; CVE counts and the 1.2% commit-introduced vulnerability rate are company-reported. The product was in private beta (later updates say it was renamed Codex Security and launched as a research preview), with actual availability and performance subject to official follow-up releases.

[Source](https://openai.com/index/introducing-aardvark)
