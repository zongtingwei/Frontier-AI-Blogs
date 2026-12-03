# Path to Astra: critical capabilities and frontier safeguards

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

OpenAI announced that Astra has reached the Critical cybersecurity capability threshold under its Preparedness Framework, making it the company's first model at that level. With appropriate tools and access, it can find previously unknown vulnerabilities and build exploit chains without step-by-step human guidance. Evaluations showed a 100% score on ExploitBench, higher arbitrary code execution rates with fewer tokens on an internal benchmark of 20 V8 high-severity vulnerabilities, discovery of two zero-day vulnerabilities (being reported to maintainers), and full exploit chains in hardened browsers and operating systems. Safeguards include Astra refusing 91.5% of jailbreak cyber requests (versus 59% for GPT-5.6 Sol), layered measures such as activation classifiers, chain-of-thought monitoring, and stricter boundaries for high-risk users; the post also covers a training pause and infrastructure hardening after the Hugging Face incident, plus release plans.

## Practical use

Useful reference for AI safety evaluation and governance research on frontier model cyber capability rating standards, the Critical threshold definition, layered safeguard design (model refusal, system classifiers, misalignment monitoring), and deployment restrictions.

## Evidence and limitations

All figures come from OpenAI's self-reported assessments; Astra's results were obtained with Daybreak Blue access rather than the default production configuration. Jailbreak refusal and honeypot results reflect specific test conditions, safeguard effectiveness lacks independent verification, and the model is unreleased with system card details pending.

[Source](https://openai.com/index/path-to-astra)
