# Evidence from scaling agents at Anthropic

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

Anthropic's blog reports on internal agent-team usage: in October 2026 about 43,000 agents ran concurrently on its internal platform, roughly 8x the employee count, with ~72% of agents collaborating in teams of 10 or more. It introduces a 'team scaling factor' measuring speedup from team size: across 14 internal benchmarks the factor ranged from 0.38 to 0.91, and a 100-agent team reached a 95% target score about 10x faster than a 10-agent team while using only ~14% more output tokens. Early tests also showed a 100-agent team matching a 10-agent team's predicted antibody-design scores in about half the time, and agents controlling physical devices like microscopes could speed up observations.

## Practical use

Provides quantitative evidence on large-scale multi-agent collaboration in enterprise R&D and the definition and measurement of the team scaling factor (fitting T(N)=W/N^λ), useful for judging whether one's own tasks suit larger agent teams; the failure cases around excessive approvals and coordination overhead directly inform multi-agent system design.

## Evidence and limitations

The data are Anthropic's self-reported internal statistics and controlled test results; task-time estimates came from Claude models and are estimates rather than objective measurements. The antibody-design scores come from structure-prediction models without wet-lab validation, the causal link between agent workload and R&D speedup is hard to isolate from real-world data, and the science-domain findings are only early small-scale tests.

[Source](https://www.anthropic.com/institute/scaling-agents)
