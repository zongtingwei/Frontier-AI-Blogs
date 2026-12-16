---
article_id: 68ddb817fe4001c0fc7b
source_content_hash: f744144473dc9bd44c4f000cce85efaecd5f8bbc8cea910db6929451dbc68e09
generated_at: '2026-12-16T03:45:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f744144473dc9bd44c4f
source_anchor: the team estimates that model proposed changes reduced standard-cell
  area by about 13%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:38+00:00'
  source_content_hash: f744144473dc9bd44c4f000cce85efaecd5f8bbc8cea910db6929451dbc68e09
  reading_scope: full_text
---

# OpenAI 模型辅助芯片设计：Jalapeño 优化与 AMD 合作结果

博客介绍 OpenAI 用其模型改进芯片的功耗、性能与面积（PPA）。在自研推理芯片 Jalapeño 中，模型提出的改动使向量单元标准单元面积约减少 13%、矩阵单元约减少 10%，并经流片验证；与 AMD 合作中，官方报告称在旗舰 GPU IP 上相对深度优化基线最多提升 14%，部分改动已进入 AMD 送厂设计和生产文件。评测还测试了两个开源 RISC-V 核（PicoRV32、Ibex），博客称从规范从头设计核心的得分高于优化现有设计，GPT-6.2 Astra 得分最高。

**阅读价值：**了解大模型在 RTL 重写、流水线划分和处理器架构探索上的具体能力证据，以及官方评测方法（隐藏负载、面积上限、每秒指令数评分）和与 Synopsys 合作训练 GPT-Synopsys 的方向，可用于评估 AI 辅助 EDA 的实际水平。

**证据与限制：**所有数据为 OpenAI 与 AMD 的自报结果，Jalapeño 数字经流片验证，AMD 收益为官方报告但未经独立验证；RISC-V 评测允许模型省略性能计数器等特性、面积限制较宽松且未做物理综合后时序检查，作者承认测试不能完全代表生产级芯片设计。

[原文](https://openai.com/index/advancing-chip-design-with-our-models)
