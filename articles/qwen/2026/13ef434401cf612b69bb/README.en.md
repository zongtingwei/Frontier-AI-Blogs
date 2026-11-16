# Qwen3.8-Omni-Flash: Omni Senses. Agentic Delivery.

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-18

The blog introduces Qwen3.8-Omni-Flash, which supports million-token context and text, image, audio, and video inputs. By locating evidence step by step per question, planning tasks, and calling tools, it handles workflows such as meeting organization, video translation, and editing. Official results report that agent mode raises OmniVideoBench accuracy from 63.4 to 67.8 while reducing token consumption by about 45.7%. The post also covers a plugin that turns videos into illustrated notes and reusable skills, plus a Realtime model and open-source runtime framework for continuous audio-video interaction.

## Practical use

Readers can borrow its on-demand retrieval of video segments to design long-video QA pipelines, and use the timestamp, speaker-alignment, and JSON Schema examples to organize searchable materials; the plugin docs provide integration paths for meeting notes, tutorial notes, and video production.

## Evidence and limitations

Results come from official benchmarks and demos; some benchmarks are internally built and different tasks use different agent frameworks, so real-world performance across scenarios cannot be inferred. The Sichuan dialect recognition improvement was iterated on the same evaluation set with no independent external testing reported; product and open-source component descriptions reflect the state at publication.

[Source](https://qwen.ai/blog?id=qwen3.8-omni-flash)
