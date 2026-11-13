---
article_id: c45dc34214aef677936b
source_content_hash: bbf0035013d7fd44d0ac18722b2c1cd63e42dbbb0676b0636b0086025fe1cd67
generated_at: '2026-11-13T07:30:30+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a9e15ea3aff9fd
source_anchor: We insert beliefs into LLMs by finetuning them on synthetic documents.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过合成文档微调修改大语言模型的信念

研究提出合成文档微调（SDF）：生成围绕指定命题的文档，再通过微调使模型在多种情境中表现得像是相信该命题，并用行为测试和内部表征探针评估效果。实验能够植入多种错误信息，但最不可信的命题较难稳定生效；作者还展示了以错误危险知识覆盖原有回答，以及诱导恶意行为留下可检测线索的简化概念验证。

**阅读价值：**为研究模型知识修改、遗忘与失配行为检测提供方法和开源复现入口，也展示了如何用不同情境测试区分表面附和与较稳定的行为变化。

**证据与限制：**信念是行为性定义，不代表证实主观相信；应用尚非部署方案，推理或外部信息可能恢复真知识。附录报告部分安全指标变差，后续更正也将文档修订步骤的收益下调为较温和。

[原文](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf)
