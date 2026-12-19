---
article_id: dfe7e0c6ff3981408b54
source_content_hash: cc8d32d69dcf24bb5c42033a2eac18159a0c6dd25191f90c7ab3ae0b047c2a78
generated_at: '2026-12-19T06:31:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cc8d32d69dcf24bb5c42
source_anchor: GPT‑5.5 matches GPT‑5.4 per-token latency in real-world serving
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:44+00:00'
  source_content_hash: cc8d32d69dcf24bb5c42033a2eac18159a0c6dd25191f90c7ab3ae0b047c2a78
  reading_scope: full_text
---

# GPT-5.5 发布：OpenAI 介绍智能体编码、知识工作与科研能力

OpenAI 发布 GPT-5.5 与 GPT-5.5 Pro，称其在智能体编码、计算机操作、知识工作和早期科研方面较 GPT-5.4 有提升，且在真实服务中保持与 GPT-5.4 相同的每 token 延迟并消耗更少 token。博客给出多项评测：Terminal-Bench 2.0 82.7%、SWE-Bench Pro 58.6%、GDPval 84.9%、OSWorld-Verified 78.7%、GeneBench 25.0%、BixBench 80.5%，并举例内部版本在 Lean 验证下发现关于非对角 Ramsey 数的渐近证明。网络安全与生物/化学能力按 Preparedness Framework 被定为 High（未达 Critical），通过更严格的分类器、红队测试及约 200 家早期合作伙伴反馈部署。

**阅读价值：**了解 GPT-5.5 的能力范围、基准成绩与定价（API 早期定价为每百万输入 token 5 美元、输出 30 美元，1M 上下文；Codex 中为 400K 上下文），以及可用的订阅版本和安全限制，便于评估是否采用该模型或申请 Trusted Access for Cyber。

**证据与限制：**评测由 OpenAI 自行开展，部分结果来自内部评测（如 Expert-SWE、投行建模任务）；SWE-Bench Pro 被标注存在记忆证据； Tau2-bench 电信结果未调 prompt 且用户模型为 GPT-4.1；科研与数学案例属早期测试与单一示例，Graphwalks 1M token 长上下文成绩仍明显低于短上下文。

[原文](https://openai.com/index/introducing-gpt-5-5)
