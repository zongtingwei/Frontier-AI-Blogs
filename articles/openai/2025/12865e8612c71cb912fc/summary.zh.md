---
article_id: 12865e8612c71cb912fc
source_content_hash: 091f42b69c23b0c833256635b0e5e25743cfe46b6e2aa578a94e9bc9faa86890
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: The weights for both gpt-oss-120b and gpt-oss-20b are freely available
  for download on Hugging Face
validation: schema, Chinese text, exact source anchor, source version
---

# gpt-oss 发布：可本地部署的开放权重推理模型

文章介绍以 Apache 2.0 许可证发布的 gpt-oss-120b 与 gpt-oss-20b，两者采用混合专家架构，支持128k上下文、可调推理强度、工具调用及结构化输出。官方称原生 MXFP4 量化权重分别可在80GB和16GB内存中运行，并公布多项推理基准及对抗微调安全测试。文章还介绍本地推理实现、部署生态和完整思维链开放，为定制与安全研究提供基础。

**阅读价值：**可用于初步比较自主部署所需资源、模型规模与功能，并为专用微调、工具接入和思维链监测研究选择起点。

**证据与限制：**模型主要使用英文纯文本训练，硬件容量描述不保证特定吞吐或延迟；基准成绩不是临床验证，思维链可能含有害或虚构内容，局部安全测试也不覆盖所有部署风险。

[原文](https://openai.com/index/introducing-gpt-oss)
