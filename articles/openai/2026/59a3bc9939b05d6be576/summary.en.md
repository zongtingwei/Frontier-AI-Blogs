---
article_id: 59a3bc9939b05d6be576
source_content_hash: bd31299072655a95c78913c42a0a92348cd6ed8e55188b81d83b2d0cb0037563
source_summary_hash: dce6ad44a3dfe69f900a80a24bb0d4c66a70eca2c4f9ba605fae9f8dc1a831ec
generated_at: '2026-12-19T06:34:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: with native support for full-duplex video
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:30+00:00'
  input_hash: f761d29b805e08ac29cca64e5c606159aee881c2c55e2d5ca20dde6b39412e34
---

# Introducing GPT-Live-1.2 with full-duplex video

GPT-Live-1.2 extends its full-duplex audio architecture to video, letting the model listen, speak, and process camera footage or a shared screen during voice conversations, and delegate complex reasoning tasks to frontier models. It becomes the default voice model for Plus, Pro, Business, and Enterprise users, with real-time video and screen sharing on iOS and Android; GPT-Live-1.2 Quip is the default for Free and Go users. The company reports it scores at or above the other evaluated models on 4 of 5 video benchmarks and 4 of 5 speech benchmarks, and adds multilingual speech, bringing ChatGPT to 41 voices across 11 languages.

## Practical use

Readers can learn how full-duplex video works in practice (step-by-step guidance, text translation, screen sharing) and how to integrate via API, including the speech_eagerness parameter for tuning response timing; developers can build voice agents that simultaneously listen, speak, and see.

## Evidence and limitations

Benchmark scores and competitor comparisons are company-reported, with some competitor scores taken from their blogs or papers and adapted evaluation protocols. The company acknowledges real-time video may miss fast motions, misread small text, or misjudge step completion; safety evaluations were self-conducted, and accessibility use cases reflect third-party trial feedback rather than general results.

[Source](https://openai.com/index/introducing-gpt-live-1-2)
