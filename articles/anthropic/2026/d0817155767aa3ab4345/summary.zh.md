---
article_id: d0817155767aa3ab4345
source_content_hash: 79a742ccb5b64816416ca2c3eb05c361e7f1239d011567c6624bc49cfc158ad0
generated_at: '2026-11-13T06:14:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 90122f69468f53
source_anchor: Together, these optimizations reduced the number of gates in the decoder
  by a factor of 12
validation: schema, Chinese text, exact source anchor, source version
---

# 用 Claude 设计更高效的量子电路

研究让 Claude Mythos 5 在电路生成、正确性检查和资源评分构成的反馈循环中优化八类量子计算基础模块。模型推导出无需保存分支历史的可逆 divsteps 方法，并用数值测试及 Lean 验证关键结论，形成不同量子比特与门数权衡的设计。它还改用 Berlekamp–Massey 解码、重建临时信息并按允许错误率配置存储，将 DQI 解码器门数降至此前方案的约十二分之一。

**阅读价值：**展示适用于可编码、可验证且成本明确的科研优化流程，并为可逆计算中的中间状态重建和时空资源权衡提供算法参考。

**证据与限制：**结果主要是电路设计与资源估算，不是实际量子硬件上的运行加速；部分设计允许约万分之一失败率。研究包含初始任务设计和偶尔的人工拓展提示，联合优化整机仍属设想。

[原文](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
