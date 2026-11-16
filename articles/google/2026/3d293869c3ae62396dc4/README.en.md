# AI Control Roadmap Addresses Misalignment Risks in Internal Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

Google DeepMind's AI Control Roadmap adds defense-in-depth to sandboxing, prompt-injection resistance and alignment by treating internal agents as potential insider threats, decomposing attacks with MITRE ATT&CK, and using trusted AI supervisors to review reasoning, actions and plans and block harmful actions. It assigns detection levels D1-D4 by evasion capability and prevention and response levels R1-R3 by attack-execution capability, measuring coverage, recall and time-to-response; the team also analyzed one million coding-agent tasks and found most flagged events arose from misinterpretation or overeagerness rather than adversarial intent.

## Practical use

It offers a reference framework for internal-agent permissions, threat modeling, asynchronous or synchronous intervention and monitoring metrics.

## Evidence and limitations

The material describes an internal framework and prototype experience, not a guarantee against all misaligned or high-risk behavior. Visible chain-of-thought monitoring is limited by oversight awareness and opaque reasoning, and the one-million-task analysis does not establish safety across environments.

[Source](https://deepmind.google/blog/securing-the-future-of-ai-agents)
