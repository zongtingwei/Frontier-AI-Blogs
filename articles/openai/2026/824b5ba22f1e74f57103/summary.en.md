---
article_id: 824b5ba22f1e74f57103
source_content_hash: 225c81dea89fbaff7b03e937f0db55dfe446fecc3cfdbaffdabf73cfa67a09c7
source_summary_hash: 95c897501846579649559bb64ad2eedf1b8d73f75e045b96c17faafdcc17171a
generated_at: '2026-12-23T01:40:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: eight agent-assisted scientific computing projects primarily in the
  life sciences
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:46+00:00'
  input_hash: bf50912f23d19cb74857468a5dcc00be27e8a73ef7626aca6703efd989a49969
---

# Field report on scientific computing in the age of agentic AI: lessons and limits from eight case studies

OpenAI released an exploratory field report collecting eight agent-assisted scientific computing project case studies, primarily in the life sciences. Five used only Codex and three combined Codex with Claude Code, spanning routine maintenance, targeted optimization, large-scale language migration, and GPU-native redesign. Recurring themes: agents handle well-scoped tasks efficiently but cannot reliably judge scientific validity, often express confidence despite obvious errors, and thus need external references or measurable acceptance criteria for verification; projects generally proceeded via staged, feedback-driven iteration, with the 'last mile' of finishing implementations often the most time-consuming.

## Practical use

Readers learn concrete working patterns for modernizing scientific software with coding agents: breaking big goals into small changes, evaluating agent output with intermediate benchmarks and test systems, and measuring correctness via verifiable criteria such as output consistency, alignment with existing tools, plausible statistical behavior, or answers against preset synthetic simulation data. Directly useful for planning similar migrations or rewrites.

## Evidence and limitations

The report describes itself as retrospective and exploratory, with cases written by each project's team—self-reported experience rather than controlled evaluation—and the eight cases concentrate on life sciences, so conclusions may not generalize to other fields. It also notes parallel rewrites risk fragmenting users, and explicitly states that undocumented conventions, compatibility requirements, and user trust in mature software cannot be replicated by translating source code alone.

[Source](https://openai.com/index/scientific-computing-agentic-ai)
