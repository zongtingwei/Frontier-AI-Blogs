# Building multi-agent systems: When and how to use them

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-23

The article advises starting with a single agent and adopting multi-agent systems only when context contamination, independently parallelizable tasks or specialization needs are clear bottlenecks, focusing on the orchestrator-and-subagent pattern. Task splitting should follow context boundaries rather than mechanically separating planning, implementation and testing of the same feature, while independent verification subagents suit black-box checks against explicit criteria. Official tests found multi-agent implementations of the same tasks typically consume 3–10x the tokens of a single-agent approach, and parallel exploration does not guarantee overall speed gains.

## Practical use

Provides concrete decision criteria for architecture choices, usable to assess whether context isolation, tool grouping and independent verification outweigh coordination costs.

## Evidence and limitations

Conclusions come mainly from the authors' practice observations without full benchmarks or statistical detail; thresholds such as tool counts are rules of thumb that will shift with model and context-management capabilities.

[Source](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
