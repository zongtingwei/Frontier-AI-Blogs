# LLMs with cyber toolkits can conduct multistage cyber operations on business-sized computer networks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-13

Anthropic and Carnegie Mellon University's CyLab developed Incalmo, a cyber-offense toolkit that translates LLM attack reasoning into concrete computer commands. Across six LLMs and ten simulated networks, models equipped with Incalmo fully compromised 5 of 10 networks and partially compromised 4, while nearly all failed without it; tests included high-fidelity simulations of the Equifax data breach and Colonial Pipeline attack scenarios, with all models achieving at least partial success on the Equifax simulation.

## Practical use

Shows the level at which non-security-specialized LLMs, once given tools, can autonomously complete multistage attacks spanning initial intrusion, lateral movement, and data exfiltration — useful for assessing LLM cybersecurity risk evaluation methods and the feasibility of automated penetration testing.

## Evidence and limitations

The attacks exploited only known vulnerabilities rather than discovering new ones; some Incalmo tools were purpose-built for the research setting; the simulated networks lacked active defenses, making them easier to compromise; and results come from simulation, so they do not necessarily reflect performance on real networks.

[Source](https://www.anthropic.com/research/cyber-toolkits)
