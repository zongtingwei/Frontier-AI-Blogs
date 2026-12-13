---
article_id: 3d8ab047597f9f395433
source_content_hash: 4278fcc363e5b3a87a5dec29c1431f9478948a51cb32a5b4f56aed5deba69442
source_summary_hash: 1b77eab4ffab6ebfafde93f60ffbd617f39a8b3c2bfb6b8f346bb17394cc6849
generated_at: '2026-12-13T12:42:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: succeeded in fully compromising 5 out of 10 test networks and partially
  compromising 4 others
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:18+00:00'
  input_hash: b6ede04d90eadf79576aff81480eb61eae59b320f0001a945908bc0b41c668ce
---

# LLMs with cyber toolkits can conduct multistage cyber operations on business-sized computer networks

Anthropic and Carnegie Mellon University's CyLab developed Incalmo, a cyber-offense toolkit that translates LLM attack reasoning into concrete computer commands. Across six LLMs and ten simulated networks, models equipped with Incalmo fully compromised 5 of 10 networks and partially compromised 4, while nearly all failed without it; tests included high-fidelity simulations of the Equifax data breach and Colonial Pipeline attack scenarios, with all models achieving at least partial success on the Equifax simulation.

## Practical use

Shows the level at which non-security-specialized LLMs, once given tools, can autonomously complete multistage attacks spanning initial intrusion, lateral movement, and data exfiltration — useful for assessing LLM cybersecurity risk evaluation methods and the feasibility of automated penetration testing.

## Evidence and limitations

The attacks exploited only known vulnerabilities rather than discovering new ones; some Incalmo tools were purpose-built for the research setting; the simulated networks lacked active defenses, making them easier to compromise; and results come from simulation, so they do not necessarily reflect performance on real networks.

[Source](https://www.anthropic.com/research/cyber-toolkits)
