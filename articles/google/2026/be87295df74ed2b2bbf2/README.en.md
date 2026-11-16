# Interpretation of Google DeepMind's AI Control Roadmap Report (v0.1)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/34de351c3fb7f0a404d1db6615587d38231588c2ddb9f91f906d9c6536a0d746.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-22

The v0.1 report (2026) sets out Google DeepMind's AI control approach for potential misalignment of internally deployed AI agents. Borrowing from cybersecurity 'insider threat protection,' it uses conservative worst-case threat modeling that assumes untrusted models have coordinated adversarial goals. It introduces the TRAIT&R taxonomy (based on MITRE ATT&CK), dividing threats into loss of control, work sabotage, and direct harm, and proposes two defense invariants: reliably detecting misaligned intent or behavior, and effectively preventing and responding to attacks. The core is a capability-mitigation ladder: detection levels D1–D4 (from CoT monitoring to behavioral/untrusted monitoring and internal activation monitoring) and prevention/response levels R1–R3 (from asynchronous alerting to synchronous monitoring, access controls, and shutdown infrastructure), with 15 recommended layered mitigations and quantitative targets such as >99% coverage and <24h response at R2.

## Practical use

Serves as a reference framework for AI safety researchers and security engineering teams designing internal agent protection systems, showing how to organize threat modeling, detection/response invariants, and capability-scaled mitigations into an operational layered scheme, with ideas for red-teaming and monitoring recall evaluation.

## Evidence and limitations

The report states threat modeling is theoretical rather than empirical; TRAIT&R may be incomplete or inaccurate, the mapping of mitigations to capability levels is uncertain, R3 recommendations are more speculative, and evaluation of attack execution capability remains open. It is entirely Google DeepMind's planning content, not validated experimental results, and acknowledges the roadmap will evolve and may not work for superintelligent AI.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/securing-the-future-of-ai-agents/gdm-ai-control-roadmap.pdf)
