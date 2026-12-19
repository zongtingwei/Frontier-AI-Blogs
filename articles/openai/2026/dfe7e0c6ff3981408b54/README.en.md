# Introducing GPT-5.5

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

OpenAI released GPT-5.5 and GPT-5.5 Pro, claiming improvements over GPT-5.4 in agentic coding, computer use, knowledge work, and early-stage research, while matching GPT-5.4's per-token latency in real-world serving and consuming fewer tokens. Reported benchmarks include Terminal-Bench 2.0 at 82.7%, SWE-Bench Pro at 58.6%, GDPval at 84.9%, OSWorld-Verified at 78.7%, GeneBench at 25.0%, and BixBench at 80.5%, plus an internal example of an asymptotic proof about off-diagonal Ramsey numbers found under Lean verification. Cybersecurity and bio/chemical capabilities were rated High (not Critical) under the Preparedness Framework and deployed with stricter classifiers, red-teaming, and feedback from roughly 200 early partners.

## Practical use

Readers can assess GPT-5.5's capabilities, benchmark scores, pricing (early API pricing of $5 per million input tokens and $30 per million output tokens with 1M context; 400K context in Codex), subscription tiers, and security restrictions, and decide whether to adopt the model or apply for Trusted Access for Cyber.

## Evidence and limitations

Evaluations were run by OpenAI itself, with some results from internal evals (e.g., Expert-SWE, investment banking modeling tasks); SWE-Bench Pro is flagged for memorization evidence, and the Tau2-bench telecom result used an untuned prompt with GPT-4.1 as the user model. The research and math examples are early tests and single instances, and Graphwalks 1M-token long-context scores remain clearly below short-context performance.

[Source](https://openai.com/index/introducing-gpt-5-5)
