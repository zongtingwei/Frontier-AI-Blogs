# How Third Moment Research runs 10,000 agents for 36+ hours

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The post describes how AI lab Third Moment Research built a self-improving agent system using Codex, GPT-6 Astra, GPT-6 Sol, GPT-6.1 Sol, and Daybreak, running 10,000 agents concurrently on autonomous research sessions lasting 36–48 hours. In one example, Codex with GPT-5.6 analyzed thousands of simulated trajectories, and through caching optimizations and memory packing cut backtest time from about 3 hours to about 3–5 minutes while reducing token waste and context pollution. The team uses an outer harness to retry unfinished tasks or escalate them to human review, and uses Daybreak to automate penetration testing of the agent environment's security before simulations launch.

## Practical use

Shows engineering practices for long-running autonomous agent systems: using recorded simulation trajectories to locate bottlenecks, managing unfinished tasks with an outer harness, selecting models by reasoning strength per task, and designing automated security testing before large-scale agent runs.

## Evidence and limitations

The backtest speedup figures, token usage, and agent effectiveness are company-reported, based on its quantitative finance use case, with no third-party verification. The models cited reflect those used at publication time, and scaling to hundreds of thousands of collaborating agents is only a stated plan.

[Source](https://openai.com/index/third-moment-research)
