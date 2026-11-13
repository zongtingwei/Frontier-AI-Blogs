---
article_id: c86f2f6f839859c239c3
source_content_hash: 337c2c82a0cf412d99bb6b0b5071dbab709b2966c5561daba339cf99cc2ba507
generated_at: '2026-11-13T07:21:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ae36eea47ebf98
source_anchor: 'Responses can also emit multiple output items: not just what the model'
validation: schema, Chinese text, exact source anchor, source version
---

# 为什么构建 Responses API

文章解释 Responses API 如何把对话接口扩展为推理与行动循环，通过保留推理状态、按顺序输出多种事件及提供托管工具，支持多轮智能体任务。官方报告，GPT-5 经该接口接入时 TAUBench 得分比 Chat Completions 高5%，内部测试的缓存利用率改善40%至80%。推理状态以隐藏、加密方式延续，客户端可取得工具调用等输出，但不直接获得原始思维链。

**阅读价值：**适合开发者理解状态延续、工具编排和结构化输出的设计取舍，为智能体接口选型及调试日志设计提供参考。

**证据与限制：**性能数字来自官方测试，文中未完整交代评测配置，不能直接推算任意应用的成本或延迟收益；当时仍支持继续使用 Chat Completions。

[原文](https://developers.openai.com/blog/responses-api)
