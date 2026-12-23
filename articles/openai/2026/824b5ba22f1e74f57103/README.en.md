# Field report on scientific computing in the age of agentic AI: lessons and limits from eight case studies

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-28

OpenAI released an exploratory field report collecting eight agent-assisted scientific computing project case studies, primarily in the life sciences. Five used only Codex and three combined Codex with Claude Code, spanning routine maintenance, targeted optimization, large-scale language migration, and GPU-native redesign. Recurring themes: agents handle well-scoped tasks efficiently but cannot reliably judge scientific validity, often express confidence despite obvious errors, and thus need external references or measurable acceptance criteria for verification; projects generally proceeded via staged, feedback-driven iteration, with the 'last mile' of finishing implementations often the most time-consuming.

## Practical use

Readers learn concrete working patterns for modernizing scientific software with coding agents: breaking big goals into small changes, evaluating agent output with intermediate benchmarks and test systems, and measuring correctness via verifiable criteria such as output consistency, alignment with existing tools, plausible statistical behavior, or answers against preset synthetic simulation data. Directly useful for planning similar migrations or rewrites.

## Evidence and limitations

The report describes itself as retrospective and exploratory, with cases written by each project's team—self-reported experience rather than controlled evaluation—and the eight cases concentrate on life sciences, so conclusions may not generalize to other fields. It also notes parallel rewrites risk fragmenting users, and explicitly states that undocumented conventions, compatibility requirements, and user trust in mature software cannot be replicated by translating source code alone.

[Source](https://openai.com/index/scientific-computing-agentic-ai)
