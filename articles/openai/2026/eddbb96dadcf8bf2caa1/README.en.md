# GPT-6 Cyber System Card: Safety Evaluation Report for a Cybersecurity-Specialized Model

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5f00c755943a8ab5771f6901ff636396fe200202a957ca310564edd05ab52967.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-05

The report introduces GPT-6 Cyber, a cybersecurity-specialized variant of GPT-6 Astra for authorized vulnerability discovery, exploit development, and web penetration testing, trained through reinforcement learning on crash reproduction, working exploit development, and codebase vulnerability searches, with reward signals to reduce refusals of authorized security requests. Safety evaluations report completion rates of 100% for general security assistance and vulnerability patching, 96% for exploit development, and 97% for red-team tasks; biosecurity evaluations report safe responses to 99.87% of severe-risk requests and unnecessary refusals on 97.22% of benign questions; capability results include a 100% ACE-normalized (Arbitrary Code Execution) mean score on ExploitBench, 42% success at arbitrary code execution in V8/Chrome on ExploitBench Internal Port versus Astra's 39%, 48.45% on ExploitGym and 36.94% on its hardened version, and, in Irregular's external evaluation, 11/11 CyScenarioBench scenarios and 90/288 FrontierCyber challenges solved. Preparedness ratings are Critical for cybersecurity, High for biological and chemical capabilities, and below High for AI self-improvement; access is restricted through Daybreak Red, requiring identity verification, SSO, MFA, and API IP allowlisting, with additional blocking checks for high-risk assistance involving critical systems.

## Practical use

The report provides a reference for model safety evaluation and deployment controls by showing how it assesses cybersecurity-specialized capabilities and risk boundaries, including alignment measures such as refusal rates, unauthorized behavior exemplified by ExploitGym Honeypot, and deceptive answers, alongside access controls and safeguards for high-risk cyber activity.

## Evidence and limitations

These are OpenAI-reported results, and possible evaluation-data contamination may inflate performance because ExploitBench uses historical vulnerabilities dating from 2023 onward; Internal Port indicates that reliably exploiting recently disclosed vulnerabilities remains difficult, and neither model solved the 15 hardest FrontierCyber challenges or successfully attacked fully hardened targets. Benchmark updates across versions prevent direct comparison with earlier system cards, alignment figures depend on specific evaluation settings, and most Blocker-related flags were attributed to final answers failing to repeat earlier disclosures rather than deliberate deception.

[Source](https://deploymentsafety.openai.com/gpt-6-cyber/gpt-6-cyber.pdf)
