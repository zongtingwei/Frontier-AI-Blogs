# Addendum to the GPT-5 System Card: Safety Report for the GPT-5-Codex Agentic Coding Model

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0ad81e8b6fd3bd5c32868fd80312d64780cc5b08298af7fc60187bc4b1489c20.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-15

GPT-5-Codex is a GPT-5 variant optimized for agentic coding in Codex, following codex-1's approach of reinforcement learning on real-world coding tasks to match human coding styles and pull-request preferences, follow instructions precisely and iterate on tests until they pass; it is available through the Codex CLI, IDE extension, Codex web, GitHub and the ChatGPT mobile app. On production disallowed-content benchmarks it scores slightly below gpt-5-thinking in most categories, which the report attributes to evaluation noise, but above OpenAI o3 on all baseline safety evaluations, with scores above 0.992 in all four StrongReject jailbreak categories; model-level protections include malware-specific safety training using a synthetic-data pipeline and an internal expert gold-standard test set, producing a Malware Refusals score of 1 versus codex-1's 0.98, and Instruction Hierarchy-based prompt-injection defenses that successfully ignore attacks in coding tasks at a rate of 0.98, matching codex-1. Product protections include isolated cloud containers with networking disabled by default, local sandboxing through Seatbelt on macOS and seccomp and Landlock on Linux with networking disabled and file edits confined to the current workspace by default, and project-level network allowlists and denylists; Preparedness assessments treat biological and chemical capabilities as High risk and retain existing protections, while cybersecurity performance improves substantially on CTF and cyber-range evaluations without reaching the High capability threshold.

## Practical use

The report provides security researchers and engineering teams with a reference for agentic coding risk assessment and layered defenses, combining model-level refusal training and prompt-injection robustness with product-level sandboxing and network controls. Its specific evaluation scores can inform safety-policy design for AI coding agents.

## Evidence and limitations

OpenAI authored the report and self-reported the results, including scores such as 1 and 0.98 from its own evaluations and internal gold-standard sets without independent third-party verification; benchmark and jailbreak refusal rates apply to particular test conditions, and the claim that cybersecurity capabilities remain below High is a company assessment. Biological and chemical assessments and safeguards are inherited from the GPT-5 system card without clarification of whether GPT-5-Codex underwent new standalone testing, while the report warns that enabling network access introduces risks including prompt injection, credential leakage and license-restricted code, requiring users to review outputs.

[Source](https://cdn.openai.com/pdf/97cc5669-7a25-4e63-b15f-5fd5bdc4d149/gpt-5-codex-system-card.pdf)
