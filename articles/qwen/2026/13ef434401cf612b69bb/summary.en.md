---
article_id: 13ef434401cf612b69bb
source_content_hash: b407af5993cb321d65e569a0cb8a60eec03979db6e5f3a91a30784b2ac5caef4
source_summary_hash: 7a4099e054e941eb16f96fc7ef5c0cca4601d48b83f6fb2633a4fbc270643644
generated_at: '2026-11-16T07:19:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Without processing every frame, it can focus limited compute and token
  budgets on the relevant segments
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:21+00:00'
  input_hash: b19a0ff1b6d25fb191de367ec0b9ff9e9d51c44c604fc1805f94d513520bb5cc
---

# Qwen3.8-Omni-Flash: Omni Senses. Agentic Delivery.

The blog introduces Qwen3.8-Omni-Flash, which supports million-token context and text, image, audio, and video inputs. By locating evidence step by step per question, planning tasks, and calling tools, it handles workflows such as meeting organization, video translation, and editing. Official results report that agent mode raises OmniVideoBench accuracy from 63.4 to 67.8 while reducing token consumption by about 45.7%. The post also covers a plugin that turns videos into illustrated notes and reusable skills, plus a Realtime model and open-source runtime framework for continuous audio-video interaction.

## Practical use

Readers can borrow its on-demand retrieval of video segments to design long-video QA pipelines, and use the timestamp, speaker-alignment, and JSON Schema examples to organize searchable materials; the plugin docs provide integration paths for meeting notes, tutorial notes, and video production.

## Evidence and limitations

Results come from official benchmarks and demos; some benchmarks are internally built and different tasks use different agent frameworks, so real-world performance across scenarios cannot be inferred. The Sichuan dialect recognition improvement was iterated on the same evaluation set with no independent external testing reported; product and open-source component descriptions reflect the state at publication.

[Source](https://qwen.ai/blog?id=qwen3.8-omni-flash)
