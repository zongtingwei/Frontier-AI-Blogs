---
article_id: 43862ef771dfba655e31
source_content_hash: 8c00ff2050a11820224c212aba75162950ca07f3024a55d8ac14a10d2b31be9e
generated_at: '2026-11-13T06:15:59+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a0bb827ef9d01f
source_anchor: We prove an exact integer version of the published weights
validation: schema, Chinese text, exact source anchor, source version
---

# 大语言模型可证明推理的研究进展

文章发布 FlashProve 研究原型，利用 zkSNARK 在隐藏模型权重的同时，验证输出是否对应预先承诺的模型，并提供代码、协议及 Lean 形式化证明。在四位量化的 Llama 4 Maverick 测试中，官方报告单张 H100 的证明吞吐约为每秒 110 token，每个 1,024 token 请求的证明约 19 MB。该方案采用事后证明，GPU 时间开销约为文中 vLLM 对照的 70 至 95 倍。

**阅读价值：**为模型身份核验、推理流量审计和第三方服务完整性提供可研究的开源方案，也展示形式化协议与高性能实现之间需要分别审计的边界。

**证据与限制：**仅证明整数模型的贪心解码，当前上下文上限为 1,024 token；快速 C++ 代码无形式化保证，不隐藏架构且不覆盖侧信道。对照使用 FP8 推理，证明来源也不保证回答正确或不存在其他训练活动。

[原文](https://www.anthropic.com/research/provable-inference)
