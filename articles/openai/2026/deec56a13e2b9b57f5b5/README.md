# 六个月构建低延迟实时语音 AI 系统的工程实践

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-03

文章介绍 GPT‑Live 的实时架构：全双工语音模型同时收听与发声，将深度推理和工具调用放到异步路径，以维持连续音频流。团队通过有状态推理、模型实例预热切换和后台上下文压缩支持长会话，并结合 WARP 与 Instant Connect 减少连接启动开销。官方还报告，真实流量影子测试暴露了并发容量、地域路由、长会话状态和可观测性问题，推动了上线控制与运维改进。

### 用途

为实时语音系统提供端到端设计参考，尤其适合研究媒体与业务逻辑隔离、上下文压缩不中断会话，以及真实流量下的容量评估。

### 证据与限制

属于官方工程经验报告，未提供完整独立基准或可复现测试条件；当时 GPT‑Live API 仍被描述为即将推出，不能据此判断当前可用性。

[原文](https://openai.com/index/continuous-voice-interaction-with-gpt-live)
