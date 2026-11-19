---
article_id: 68ddb817fe4001c0fc7b
source_content_hash: b538b12c0248249668ace163735301eef1270737c69ff4b4c22bc9e6c25bbf85
generated_at: '2026-11-19T03:45:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b538b12c0248249668ac
source_anchor: reduced standard-cell area by about 13% in the vector unit and 10%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:06+00:00'
  source_content_hash: b538b12c0248249668ace163735301eef1270737c69ff4b4c22bc9e6c25bbf85
  reading_scope: full_text
---

# OpenAI 模型在芯片设计中的应用：Jalapeño 与 AMD 合作及 RISC-V 评测

博客介绍 OpenAI 用前沿模型改进芯片设计：从 2025 年初的 GPT-o3 mini 起协助设计自研推理芯片 Jalapeño，模型提出的改动估计使向量单元标准单元面积减少约 13%、矩阵单元减少约 10%，并在硅片调试中验证。与 AMD 合作在旗舰 GPU IP 上相对高度优化的基线取得最高 14% 的 PPA 提升，AMD 还在其下一代旗舰 CPU 关键模块验证了个位数百分比的 PPA 提升。此外，官方在两个开源 32 位 RISC-V 核（PicoRV32 与 Ibex）上对多代模型做 RTL 优化和从规格设计两个任务的评测，GPT-6.2 Astra 在约 112,000 token 预算下平均得分最高，全部评测共 9,881 次计分运行。

**阅读价值：**了解大模型在 RTL 重写、PPA 优化和处理器架构探索上的具体能力与评测方法，包括吞吐量计分方式和与 Synopsys 合作训练 GPT-Synopsys 使用 EDA 工具的方向，可用于评估 AI 辅助芯片设计的实际进展和基准设计。

**证据与限制：**面积与 PPA 提升数据为 OpenAI 团队自报或与 AMD 联合报告，Jalapeño 优化经硅片验证，AMD GPU/CPU 数据来自厂商报告；RISC-V 评测未要求实现全部原有特性、面积限制较宽松且未做物理综合后时序检查，官方自己也指出测试对生产级芯片设计的代表性有限，结果属参考价值。

[原文](https://openai.com/index/advancing-chip-design-with-our-models)
