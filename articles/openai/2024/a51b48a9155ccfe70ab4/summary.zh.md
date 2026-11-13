---
article_id: a51b48a9155ccfe70ab4
source_content_hash: d2795ca835b6c1caf9bdeaa20aca9df06acfc02ffdc712649485fd1599bbac20
generated_at: '2026-11-13T07:33:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 99a0bf82df65f2
source_anchor: This system card outlines the resulting mitigation stack, external
  red teaming efforts, evaluations, and ongoing research
validation: schema, Chinese text, exact source anchor, source version
---

# Sora 系统卡：视频生成能力与安全措施

系统卡介绍当时 Sora 接收文本、图像和视频输入，生成最高 1080p、最长 20 秒视频的能力，并说明扩散模型、Transformer 与时空图块表示。文章重点披露训练数据过滤、输入输出审核、人物肖像限制，以及 C2PA 元数据、水印和内部反向搜索等安全与溯源措施。官方报告外部红队测试超过一万五千次生成，并据此改进针对未成年人、色情内容、深度伪造与选举误导内容的防护。

**阅读价值：**可作为视频生成产品风险评审的参考，帮助检查上传素材、编辑工具组合、输出审核与内容溯源是否形成多层防护，并理解红队发现如何转化为具体措施。

**证据与限制：**评测针对特定样本和攻击场景，选举过滤器测试使用合成提示，不能等同于真实环境的总体安全率。年龄分类表部分准确率与所列计数不一致；文中也承认误报、潜在偏差和依赖传播语境的风险，溯源措施并不保证杜绝误导。

[原文](https://openai.com/index/sora-system-card)
