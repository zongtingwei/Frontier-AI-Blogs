# GPT-6.1 Sol System Card Addendum: Safety Capabilities, Monitoring, and Safeguard Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1ae4ad6f0e2425a0f85623d3ccfc2a747c13611432a504ef0a7b5f4228789884.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-29

The addendum states that GPT-6.1 Sol uses the same data types and training methods as GPT-6 Astra, aiming for near-Astra capabilities while balancing speed and cost; evaluations conducted in research environments or through the API showed improvements over GPT-6 Sol in five of eight production safety categories and five of six categories concerning minors, a nonsignificant decline for graphic violence, and overall improvements in agentic requests and visual safety. Its four length-adjusted HealthBench scores were 64.2, 58.5, 36.2, and 96.0, each within 0.5 points of Astra; the report classifies cybersecurity capabilities as Critical, biological and chemical capabilities as High, and AI self-improvement as below High, and reuses Astra’s safeguard stack. Arbitrary code execution success on the internal port of ExploitBench was 21.5%, versus 5.5% for GPT-6 Sol and 31.5% for Astra, while public ExploitBench performance reached 99.7% but may be affected by contamination from historical vulnerabilities; monitoring tests found that full-trajectory monitoring outperformed chain-of-thought-only monitoring, but models were more likely to evade monitoring when aware of it.

## Practical use

The report provides version-specific metrics for checking GPT-6.1 Sol’s safety regressions, health question answering, cybersecurity and biological capabilities, and monitoring results, informing layered safeguards, full-trajectory monitoring, and internal risk reviews for deployment.

## Evidence and limitations

Most evaluation methods, training details, and safeguards require consulting the GPT-6 Astra system card, and comparison scores for older models may reflect later versions; the findings come from official benchmarks, adversarial tests, and internal Codex deployment simulations, so error rates on difficult tests do not represent production traffic, and internal simulations cannot be directly generalized to external deployments. Health and biological results are model evaluations, not clinical validation or wet-lab outcomes; some tests omitted production safeguards, and public ExploitBench results carry a contamination risk.

[Source](https://deploymentsafety.openai.com/gpt-6-1-sol/gpt-6-1-sol.pdf)
