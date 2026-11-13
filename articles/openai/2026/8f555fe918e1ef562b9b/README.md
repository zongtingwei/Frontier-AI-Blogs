# 通过 Responses API 的 WebSocket 模式加速代理工作流

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-22

文章说明模型推理加速后，多轮代理调用中的 API 开销成为更明显的瓶颈。OpenAI 通过缓存、减少网络跳转及 WebSocket 持久连接复用会话状态，让后续请求只处理新增信息，并保持熟悉的请求结构；官方及早期客户报告部分工作流改善最高约40%，同时介绍 GPT‑5.3‑Codex‑Spark 达到每秒1,000令牌目标的生产表现。

### 用途

适合需要频繁工具调用的代理开发者理解延迟来源，并参考连接级缓存、增量处理和异步后处理的优化思路。

### 证据与限制

文中的首令牌时间、推理吞吐和端到端耗时属于不同指标；收益来自多项优化及特定客户工作负载，不能将最高改善幅度或峰值吞吐视为普遍保证。

[原文](https://openai.com/index/speeding-up-agentic-workflows-with-websockets)
