---
article_id: 7bcfd617ed679f324479
source_content_hash: 55739a74b00fad7e1a757cbab38a4953e112ec385625ff79058981b66c8cc1f7
source_summary_hash: 6757aa495dd3c371f955a602bfa2bb245d4b37eed06df9ed677c65937a1f2a8e
generated_at: '2026-12-22T05:58:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑6.2 Cyber achieved arbitrary code execution in 82.7% of cases,
  compared with 63.5% for
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:46+00:00'
  input_hash: c7c87fea3e7ce5695c46ea92c530ea631b67a6490ee0bd152cffa0cbc27fbf56
---

# Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak

OpenAI released GPT-6.2 Cyber, a model for finding exploits, patching vulnerabilities, and red-teaming its own patches, while expanding general models (GPT-6.3 Astra, GPT-6 Astra, GPT-6.1 Sol) access to cybersecurity tasks via Daybreak Red/Blue. Reported benchmarks include 82.7% arbitrary code execution on ExploitBench Plus (vs. 63.5% for Gemini Titanium and 36.5% for Mythos 5.2) and 75.4% success on ExploitGym Hardened (ASLR, stack canaries), only 2.9 points below standard. Qualitative cases include patching router firmware without source code, testing patches in an internal emulator, and finding an authentication bypass on an internet-facing firewall in about two hours.

## Practical use

Security engineers can use this to understand the 'scan what you ship' workflow: analyze final builds (including third-party libraries and firmware) before release, and evaluate patches against three questions—does it block the original attack, can attackers bypass it, and what information does the update expose about unpatched systems. It can also generate hotfixes for unmaintained legacy systems; enterprises can follow the Daybreak application and binary-scanning design partner program for access.

## Evidence and limitations

All performance numbers and vulnerability-finding cases are OpenAI's self-reported benchmarks and internal qualitative tests, with some sensitive details redacted; high-severity findings were privately disclosed to vendors via coordinated disclosure. Restrictions remain on general models for offensive tasks (RemoteExploitBench: GPT-6.2 Cyber completed 100% of tasks at max reasoning effort vs. 0% for GPT-6.3 Astra); access is gated by Daybreak approval, account security, and abuse monitoring, and full capability and alignment results are in the official system card.

[Source](https://openai.com/index/introducing-gpt-6-2-cyber)
