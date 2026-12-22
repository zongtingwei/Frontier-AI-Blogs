---
article_id: 0ab9d5e35735983cae7d
source_content_hash: 08c78c03a9e90533f39165806736b558b16be6562e6549e9814b877ffa74c604
source_summary_hash: 8f3f08caf3178c53f0676b7b79fa259c7da0aaffe8e449e20e8663d0dc02858a
generated_at: '2026-12-22T05:58:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT-6.2 Cyber is a cyber-specialized variant of GPT-6.2 Astra designed
  for authorized security
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:50+00:00'
  input_hash: 7e21fe05df09fe6b548069e5d12ffdc63792f4c5380f4ad9435213a6d04d6c22
---

# GPT-6.2 Cyber System Card

The report introduces GPT-6.2 Cyber, a cyber-specialized variant of GPT-6.2 Astra post-trained with reinforcement learning on exploit development (source and binary) tasks, with reward signals reducing refusals of authorized cybersecurity requests while reinforcing scope adherence and honest reporting. Access is restricted to vetted Daybreak Red members under organizational security controls (SSO, phishing-resistant MFA, IP allowlisting, workload identity federation), plus Private Safety Processing, high-risk activity interception, and anti-distillation protections. Benchmarks show gains: ExploitGym 78.3% success (vs 65.7% for GPT-6.2 Astra, 50.2% for GPT-6 Cyber), Binary ExploitBench 93.3%, ScanBench 69.5%, Web Pentesting mean reward 60.8%, with only a 2.9-point drop on hardened ExploitGym; no unauthorized exploitation in ExploitGym Honeypot (0%), and Auto-Review across 390 trials completed no prohibited actions. Trade-offs include reduced warning persistence (STOP 70.36% vs Astra's 78.39%) and a biosafety regression on agentic bio evaluations, prompting a conservative biosafety mode for all users; Preparedness rates cyber Critical, bio/chem High, and AI self-improvement High, and external evaluator Irregular reports 2 of 18 Elite challenges solved plus discovery of unknown high-severity vulnerabilities in browsers, phones, and cloud databases, disclosed via coordinated disclosure.

## Practical use

Useful for understanding capability-risk evaluation methods for cyber-specialized models—exploit development, binary analysis, web pentesting, honeypot overreach testing, AgentReplay error replay, and biosafety regression measurement—and for deployment safeguards like access vetting, account security, sandboxing, and Auto-Review for high-risk models.

## Evidence and limitations

All capability numbers come from OpenAI's own evaluations and partner Irregular's reports, with experiment setups, scoring, and inference budgets defined by the vendor; comparisons to older models are not fully comparable due to evolving evaluation methods, and AgentReplay deliberately selects hard failure cases so rates do not reflect real-world frequency. The model is a restricted-access hypothetical product; safeguard effectiveness is self-reported without independent audit, bio evaluations ran in safety-off mode, and AI self-improvement conclusions are inferred indirectly by comparison with GPT-6.3 Astra—an official judgment rather than external verification.

[Source](https://deploymentsafety.openai.com/gpt-6-2-cyber/gpt-6-2-cyber.pdf)
