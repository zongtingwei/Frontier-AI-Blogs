---
article_id: c530ccf1893932c2fbed
source_content_hash: abc5ce9450c2fa40d5cfeb20674710d37e8cf45afc9ea353cf5fd5286887c49e
source_summary_hash: f4df2993b146b93a7e3f85f5b0599e4227488bd026249ecdf228b4e80343d4fb
generated_at: '2026-12-12T02:42:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth
  of Fable’s cost
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:34+00:00'
  input_hash: c99ed1e32b09be0e2a396ed1999e8d07735ee9912da45a0a4ac78769961c18b8
---

# GPT-6.3 Astra Launch: Native Audio-Video Understanding and Persistent Mode

The blog introduces OpenAI's flagship model GPT-6.3 Astra, the first to process audio and video directly as tokens, perceiving tone, background sound, and subtle movements, with a persistent mode that can work independently for hours or even over a day. Official benchmarks report 67.3% on Terminal-Bench 4.1 and 89.6% on Vals Code Migration v1.1, with the company claiming lower cost than some competitors; API pricing matches GPT-6.2 Astra ($8 per million input tokens, $40 per million output tokens). On internal math research problems, persistent mode raised scores from 67.3% to 78.5%, and KernelGen 1P from 60.8% to 76.5%.

## Practical use

Useful for official benchmark data and pricing on agentic coding, audio-video analysis, legal and financial tasks; developers can reference persistent mode and Responses API audio-video integration, and security researchers can look into the Daybreak Blue alpha application channel.

## Evidence and limitations

Scores and cost comparisons are OpenAI self-reported, with benchmark sets and task configurations chosen by the company; outputs are for reference and actual results need user verification. Some internal evaluations (math research problems, KernelGen, data science) lack externally reproducible details.

[Source](https://openai.com/index/introducing-gpt-6-3-astra)
