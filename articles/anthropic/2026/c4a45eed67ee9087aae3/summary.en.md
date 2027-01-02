---
article_id: c4a45eed67ee9087aae3
source_content_hash: aff73f4351ae279e05744f6a4290cd475a840f358782c2933e801ecb02f06657
source_summary_hash: 9b98f04d7301f076fbd40376d85cb275e48e9a62bf418a8362302870b8275fff
generated_at: '2027-01-02T14:28:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Sonnet 4.6 is our most capable Sonnet model yet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:38+00:00'
  input_hash: 21de5100d894e951416e84831c12d37901704d487eaac0333b971ed948836a49
---

# Introducing Claude Sonnet 4.6

Anthropic has released Claude Sonnet 4.6, which the company says improves across coding, computer use, long-context reasoning, agentic planning, knowledge work, and design, and offers a beta 1M-token context window. In early Claude Code testing, users preferred Sonnet 4.6 over Sonnet 4.5 in roughly 70% of cases and over Opus 4.5 in roughly 59%, with reported improvements including less over-engineering, fewer false claims of success, and fewer hallucinations. The model shows steady gains over its predecessor on the OSWorld computer-use benchmark, significantly improved prompt-injection resistance compared to Sonnet 4.5, and pricing unchanged from Sonnet 4.5 ($3/$15 per million tokens starting).

## Practical use

Developers can use the official benchmarks and user preference data to decide whether to migrate applications from Sonnet 4.5 to Sonnet 4.6; teams handling very long context such as entire codebases or lengthy contracts can look at the 1M context window and compaction feature; users automating older software without APIs can evaluate its computer-use capability; free and Pro users can access it directly on claude.ai and other platforms.

## Evidence and limitations

Performance figures come mainly from Anthropic's self-reported benchmarks, early user preference tests, and third-party benchmarks like OSWorld, and the model still trails the most skilled humans at computer use. Vending-Bench Arena is a simulated business environment evaluation and does not reflect real operating results; the 1M context and compaction are beta features.

[Source](https://www.anthropic.com/news/claude-sonnet-4-6)
