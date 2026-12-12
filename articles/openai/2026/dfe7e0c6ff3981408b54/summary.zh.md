---
article_id: dfe7e0c6ff3981408b54
source_content_hash: 85ed4834e30003afb8b7ec7f5ee825f1f2371d3d494ab8f60198db1db639fa00
generated_at: '2026-12-12T02:42:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 85ed4834e30003afb8b7
source_anchor: it achieves a state-of-the-art accuracy of 82.7%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:19+00:00'
  source_content_hash: 85ed4834e30003afb8b7ec7f5ee825f1f2371d3d494ab8f60198db1db639fa00
  reading_scope: full_text
---

# OpenAI 发布 GPT-5.5：官方博客介绍模型能力、评测与安全措施

博客介绍 OpenAI 发布 GPT-5.5 与 GPT-5.5 Pro，主打代理式编码、计算机操作、知识工作和科研工作流。官方报告 Terminal-Bench 2.0 得 82.7%、SWE-Bench Pro 58.6%、GDPval 84.9%、OSWorld-Verified 78.7%，并在 GeneBench、BixBench、FrontierMath 等评测上超过 GPT-5.4，同时以 GPT-5.4 的每 token 延迟提供服务、完成相同 Codex 任务用 token 更少。安全方面将网络与生物化学能力评级为 High，部署了更严格的网络风险分类器，并通过 Trusted Access for Cyber 向经核验的防御者开放。

**阅读价值：**了解 GPT-5.5 在编码、长上下文、工具使用、网络安全等基准上的官方评测数据、API 定价（每百万输入 token 5 美元、输出 30 美元）与可用范围，以及 OpenAI 针对高网络能力的部署与信任访问策略，可用于评估是否在工程与科研工作流中采用该模型。

**证据与限制：**内容为官方自报评测结果与早期测试者反馈，评测在研究环境中以 xhigh 推理强度运行，可能与生产环境输出不同；SWE-Bench Pro 有实验室指出存在记忆化证据；科学案例（如 Ramsey 数证明、基因表达分析）为个例，不构成普遍疗效或因果结论。

[原文](https://openai.com/index/introducing-gpt-5-5)
