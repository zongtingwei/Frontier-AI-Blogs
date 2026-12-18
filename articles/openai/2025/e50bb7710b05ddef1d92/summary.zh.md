---
article_id: e50bb7710b05ddef1d92
source_content_hash: 9e6f7ec7f925f041cae1371f5a35937facded123eea725a6c1e7b61a2b4c99be
generated_at: '2026-12-18T01:56:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9e6f7ec7f925f041cae1
source_anchor: the platform orchestrates nine specialized large language models and
  more than 80 integrated tools
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:14+00:00'
  source_content_hash: 9e6f7ec7f925f041cae1371f5a35937facded123eea725a6c1e7b61a2b4c99be
  reading_scope: full_text
---

# Genspark 基于 GPT-4.1 与 OpenAI Realtime API 推出无代码个人代理 Super Agent

博客介绍 Genspark 于 2025 年 4 月从 AI 搜索转型推出 Super Agent，一个无需编程的自主代理，可打电话、做幻灯片、生成视频等。系统编排九个大语言模型与超过 80 个集成工具：GPT-4.1 负责研究和结构化输出（1M token 上下文窗口、严格 JSON 输出、自动提示缓存），GPT-image-1 用于图像生成；Call For Me 功能通过 OpenAI Realtime API 与语音对语音能力进行实时通话，并由影子模型通过消息队列监控和引导对话。官方报告称 45 天内达到 3600 万美元 ARR，70 天内发布八个主要代理功能，团队 20 人且无付费广告。

**阅读价值：**了解基于 OpenAI 多模态 API 构建无代码代理产品的技术架构案例，包括多模型调度、Realtime API 双层通话系统设计、提示缓存降低多步工作流延迟与成本等实践，可作为代理产品开发的参考。

**证据与限制：**ARR、发布速度等增长数据为 Genspark 自报或 OpenAI 博客转述的企业数据，未附独立审计；产品功能描述基于博客发布时的情况，不代表当前仍可用；案例效果为个例，不保证同类产品可复制。

[原文](https://openai.com/index/genspark)
