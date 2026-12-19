---
article_id: 2d3a533e91db8cea0f48
source_content_hash: 0bf6f7e5c4db36b00e3aea90c23bd45dc81b1825f41514810832e9c124d71ab6
generated_at: '2026-12-19T06:32:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0bf6f7e5c4db36b00e3a
source_anchor: can reason across audio, vision, and text in real time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:55+00:00'
  source_content_hash: 0bf6f7e5c4db36b00e3aea90c23bd45dc81b1825f41514810832e9c124d71ab6
  reading_scope: full_text
---

# Hello GPT-4o：OpenAI 发布跨文本、音频与视觉的实时旗舰模型

博客介绍 2024 年发布的 GPT-4o（"o"为 omni），是一个端到端训练的单一模型，可接受文本、音频、图像和视频的任意组合输入，生成文本、音频和图像输出。音频响应最快 232 毫秒、平均 320 毫秒，接近人类对话反应时间；文本与代码能力与 GPT-4 Turbo 相当，非英语文本显著提升，API 上速度快 2 倍、价格减半、速率限制高 5 倍。当时仅公开文本与图像输入和文本输出，音频输出限定预设声音，其他模态待后续基础设施和安全工作完成后发布。

**阅读价值：**了解 GPT-4o 当时的模态架构（替代此前三模型串联的 Voice Mode）、新分词器在 20 种语言上的压缩效果（如古吉拉特语 token 数从 145 降至 33）、发布范围与 API 定价，以及 Preparedness Framework 下的风险评估结果（网络安全、CBRN、说服、模型自主各项目最高为中等风险，70+ 外部专家参与红队测试）。

**证据与限制：**为 2024 年发布时的官方介绍，能力和可用性描述不代表当前状态；音频、视频模态当时尚未完全开放；各语言 token 压缩比基于特定示例句测算，不代表所有文本；风险评分为 OpenAI 自报结果。

[原文](https://openai.com/index/hello-gpt-4o)
