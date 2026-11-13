---
article_id: 66c1793d494899ed43e9
source_content_hash: 4310155a79797f9eb208eebfcbd648121b49155a5757c5b92c1796c60bb77627
generated_at: '2026-11-13T06:40:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 20789a1cd6db7f
source_anchor: We also keep leaderboards for best quality, best cost per task, and
  fastest model.
validation: schema, Chinese text, exact source anchor, source version
---

# JetBrains 如何评估与部署 Claude Fable 5

访谈介绍 JetBrains 使用私有代码库评测模型，并分别比较质量、每任务成本和速度，以检验公开基准能否转化为真实开发能力。其内部测试报告 Claude Fable 5 的 Python 通过率为44.3%，Opus 4.8 为28.2%，求解步骤约减少22%；团队将其用于复杂推理、长时间编码实验及自有产品安全测试。部署思路侧重模型外围的运行基础设施和防护，并讨论严重风险审查与零数据保留偏好的权衡。

**阅读价值：**为研发团队提供模型选型参考：采用私有任务集，衡量可运行代码的正确性、每任务成本和步骤数，并同步设计部署防护。

**证据与限制：**数据来自 JetBrains 内部评测，未给出完整任务规模和可复现协议；个别开发成功案例、安全判断及数据保留态度均不能外推为普遍保证。

[原文](https://claude.com/resources/articles/how-jetbrains-evaluates-and-deploys-claude-fable-5)
