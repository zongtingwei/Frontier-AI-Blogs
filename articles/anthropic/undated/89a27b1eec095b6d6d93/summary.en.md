---
article_id: 89a27b1eec095b6d6d93
source_content_hash: 793b760b952c28ac05e91e9d7a311b66299076cee860dafaa4ade4cb2c7cdd9c
source_summary_hash: 338894d70a8c84bb3a33a3d53aaa3033a0ee207aee13e99a151f625f16d20268
generated_at: '2026-11-13T15:31:13+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The upgraded Claude 3.5 Sonnet achieves a state-of-the-art average
  success rate of 14.9% on OSWorld tasks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 4c0338e689df1a0e4cb76c3ce668068028b7b760428312620b51af67b02da13d
---

# Claude 3.5 Haiku and Upgraded Claude 3.5 Sonnet: System Card Addendum

The report introduces upgraded Claude 3.5 Sonnet and new Claude 3.5 Haiku, with knowledge cutoffs of April and July 2024, respectively; Sonnet adds computer use through interpreting GUI screenshots and generating action instructions, achieving 14.9% success on screenshot-only OSWorld with 15 steps and 22% with 50 steps, well below the human score of 72.36%. On SWE-bench Verified, Sonnet scored 49.0% pass@1 and Haiku 40.6%; Sonnet scored 69.2% and 46.0% on TAU-bench retail and airline tasks and achieved leading results among comparable models on MMMU (70.4%), MathVista (70.7%), and ChartQA (90.8%). RSP evaluations of CBRN, cybersecurity, and autonomy risks concluded that ASL-3 safeguards were not yet required, while Trust & Safety red teaming across six languages and fourteen policy areas found both models still struggled with nuanced requests framed as fiction or role-play; the report also covers refusal rates, human-feedback win rates, and prompt-injection defenses for computer use.

## Practical use

The report documents the models' capabilities and benchmark results at release, particularly for computer use, agentic coding, and tool calling. Its recommendations, including dedicated virtual machines, restricted access to sensitive data, and human oversight, provide deployment references, while RSP classification and red-teaming methods can inform safety-evaluation design.

## Evidence and limitations

Results are self-reported by Anthropic, and comparison tables exclude OpenAI's o1 series because its substantial computation before responding was considered difficult to compare directly; computer use was still early-stage and far below human performance, and fiction- and role-play-based requests exposed safety weaknesses. Claude 3.5 Haiku initially launched as text-only with no multimodal results reported, and the report neither describes training details nor represents the models' current state.

[Source](https://www-cdn.anthropic.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf)
