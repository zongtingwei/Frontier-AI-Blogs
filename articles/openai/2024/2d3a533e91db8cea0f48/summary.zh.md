---
article_id: 2d3a533e91db8cea0f48
source_content_hash: db75ad4272c0a4458f911d2c9048f42d55a803972f36f9bc1488171003d35918
generated_at: '2026-12-12T02:42:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: db75ad4272c0a4458f91
source_anchor: accepts as input any combination of text, audio, image, and video and
  generates any combination of text, audio, and image outputs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:20+00:00'
  source_content_hash: db75ad4272c0a4458f911d2c9048f42d55a803972f36f9bc1488171003d35918
  reading_scope: full_text
---

# GPT-4o 发布介绍：端到端跨文本、音频与视觉的旗舰模型

官方介绍 GPT-4o，一个端到端训练的单一模型，可接受文本、音频、图像和视频组合输入，并输出文本、音频和图像组合。其音频响应平均 320 毫秒、最快 232 毫秒；文本和代码能力与 GPT-4 Turbo 相当，非英语文本有显著提升，API 上速度快 2 倍、价格低一半、速率限制高 5 倍。当时先开放文本和图像输入、文本输出，音频和视频能力随后逐步推出。

**阅读价值：**了解 GPT-4o 与此前三模型串联 Voice Mode 的架构区别、新 tokenizer 在多语言上的压缩效果（如印地语 token 减少 2.9 倍）、当时的安全评估流程与外部红队测试情况，以及发布时的 API 定价与限流变化。

**证据与限制：**该文为 2024 年 5 月的产品发布公告，描述的能力、定价与发布节奏均为当时状态；音频响应延迟、基准表现等数据为官方自报，音频与视频模态发布时未全面开放，安全评级为 OpenAI 内部评估结果。

[原文](https://openai.com/index/hello-gpt-4o)
