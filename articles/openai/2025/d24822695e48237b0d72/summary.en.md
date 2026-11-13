---
article_id: d24822695e48237b0d72
source_content_hash: bbcd2e01ff1cad3ce70d368ae465dcfd9fca49e7253eadc3ea800bb1f2585fe0
source_summary_hash: 50c2a415e224bf51cd2d08262ebf22b0b6002984e7dd1b38e08a88d9cc3d2644
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve optimized this model for behavior on real-world conversational
  settings, such as short user utterances
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: 540c2b904f4587ff88c559d6c02bc68f98640096dc44172cefde6ab2e87329b8
---

# Updates for developers building with voice

The article introduces four audio model snapshots released December 15, 2025, covering transcription, speech synthesis, and real-time and non-real-time voice interaction, with improvements in noise, silence, tool calling, and voice consistency. Official internal evaluations report Realtime mini improving instruction following by 18.6 points and tool calling accuracy by 12.9 points, and the transcription models reducing hallucinations by roughly 90% versus Whisper v2 on noise tests. Prices at the time were unchanged, and OpenAI advised rerunning key business tests after migration.

## Practical use

Helps voice developers understand each model's purpose by real-time requirements and input/output type, and flags noise, silence, long conversations, and tool execution as priorities for upgrade validation.

## Evidence and limitations

The improvement figures depend on specific benchmarks, comparison models, and internal test conditions, and cannot be equated with gains across all production scenarios. At the time Custom Voices was available only to eligible customers, and pricing and access terms are historical statements.

[Source](https://developers.openai.com/blog/updates-audio-models)
