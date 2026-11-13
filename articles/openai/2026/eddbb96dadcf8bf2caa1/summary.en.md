---
article_id: eddbb96dadcf8bf2caa1
source_content_hash: 2e3ff767522a4551fffa24e5965485abb6672605afeed2fa1d37c2f2186f2a23
source_summary_hash: 0d000a5693a130cdaeda894144d6e228444178427316373b11305f79374abd2f
generated_at: '2026-11-13T15:21:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-6 Cyber achieved an ACE-normalized (Arbitrary Code Execution) mean
  capability score of 100% on ExploitBench.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:24+00:00'
  input_hash: b83b70905078d02761e0e9cdcac8eb2ce4268d51e5af446de03f4c1478932c8b
---

# GPT-6 Cyber System Card: Safety Evaluation Report for a Cybersecurity-Specialized Model

The report introduces GPT-6 Cyber, a cybersecurity-specialized variant of GPT-6 Astra for authorized vulnerability discovery, exploit development, and web penetration testing, trained through reinforcement learning on crash reproduction, working exploit development, and codebase vulnerability searches, with reward signals to reduce refusals of authorized security requests. Safety evaluations report completion rates of 100% for general security assistance and vulnerability patching, 96% for exploit development, and 97% for red-team tasks; biosecurity evaluations report safe responses to 99.87% of severe-risk requests and unnecessary refusals on 97.22% of benign questions; capability results include a 100% ACE-normalized (Arbitrary Code Execution) mean score on ExploitBench, 42% success at arbitrary code execution in V8/Chrome on ExploitBench Internal Port versus Astra's 39%, 48.45% on ExploitGym and 36.94% on its hardened version, and, in Irregular's external evaluation, 11/11 CyScenarioBench scenarios and 90/288 FrontierCyber challenges solved. Preparedness ratings are Critical for cybersecurity, High for biological and chemical capabilities, and below High for AI self-improvement; access is restricted through Daybreak Red, requiring identity verification, SSO, MFA, and API IP allowlisting, with additional blocking checks for high-risk assistance involving critical systems.

## Practical use

The report provides a reference for model safety evaluation and deployment controls by showing how it assesses cybersecurity-specialized capabilities and risk boundaries, including alignment measures such as refusal rates, unauthorized behavior exemplified by ExploitGym Honeypot, and deceptive answers, alongside access controls and safeguards for high-risk cyber activity.

## Evidence and limitations

These are OpenAI-reported results, and possible evaluation-data contamination may inflate performance because ExploitBench uses historical vulnerabilities dating from 2023 onward; Internal Port indicates that reliably exploiting recently disclosed vulnerabilities remains difficult, and neither model solved the 15 hardest FrontierCyber challenges or successfully attacked fully hardened targets. Benchmark updates across versions prevent direct comparison with earlier system cards, alignment figures depend on specific evaluation settings, and most Blocker-related flags were attributed to final answers failing to repeat earlier disclosures rather than deliberate deception.

[Source](https://deploymentsafety.openai.com/gpt-6-cyber/gpt-6-cyber.pdf)
