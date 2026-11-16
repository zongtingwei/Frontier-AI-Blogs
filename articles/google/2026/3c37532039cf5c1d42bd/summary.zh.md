---
article_id: 3c37532039cf5c1d42bd
source_content_hash: cc404aafba4fe16560bae078ac77ada82495a8529967514ec16d24e82382e07c
generated_at: '2026-11-16T11:22:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: cc404aafba4fe16560ba
source_anchor: Gemma 4 can perform a wide range of vision-language tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:24+00:00'
  source_content_hash: cc404aafba4fe16560bae078ac77ada82495a8529967514ec16d24e82382e07c
  reading_scope: full_text
---

# Gemma 4 开发案例：离线英语辅导、视觉问答与现实游戏化

博客展示三个 Gemma 4 应用：HubX 的 BetterSpeak 使用4位量化 E2B 模型进行离线英语辅导，借助原生音频输入支持语音互动，并在设备上处理语音和文本；一名开发者让模型以中世纪吟游诗人角色进行视觉问答。另一案例将现实环境转为冒险游戏，利用较大模型最高256K的上下文保留近期事件；文章介绍该模型系列当时采用 Apache 2.0 许可，可用于微调及本地部署。

**阅读价值：**为端侧语音教学、带角色设定的视觉交互和需要保留事件历史的应用提供实现方向，可据此明确模型尺寸、量化与上下文需求。

**证据与限制：**这些是官方选取的应用案例和演示，未提供可复现的延迟、功耗、识别准确率或教学效果评测；隐私与成本收益属于案例描述，不能推广到所有部署。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4-builders)
