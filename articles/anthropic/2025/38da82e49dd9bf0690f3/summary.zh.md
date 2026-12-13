---
article_id: 38da82e49dd9bf0690f3
source_content_hash: bb97b6e48c8c423a7cf5e60f7a3f053820ab285b395838ef92a66fabd4664fb7
generated_at: '2026-12-13T12:36:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb97b6e48c8c423a7cf5
source_anchor: Claude Sonnet 4.5's reference designs were preferred by Diode's electrical
  engineers 8 out of 10 times
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:30+00:00'
  source_content_hash: bb97b6e48c8c423a7cf5e60f7a3f053820ab285b395838ef92a66fabd4664fb7
  reading_scope: full_text
---

# 与 Diode 合作提升 Claude 自动生成电路板参考设计的能力

博客介绍 Anthropic 与电路板制造商 Diode Computers 的合作：让 Claude 根据芯片文档，用 Diode 基于 Starlark 的领域专用语言 Zener 自动生成 PCB 参考设计。训练改进针对常见失败模式，如遗漏数据手册中的配置细节、误读参考原理图和误用 Zener。评测采用编码高层次要求的自定义 testbench 评分，盲测中 Diode 的电气工程师在 10 次对比中 8 次更偏好 Claude Sonnet 4.5 的参考设计。

**阅读价值：**了解如何用明确的成功标准和专家评分（testbench）来定义和改进模型在领域专用 agentic 任务上的表现，可作为企业与 Anthropic 合作改进 Claude 的流程范例，也对用 Claude Code 生成硬件设计文档的工程师有参考意义。

**证据与限制：**评测样本来自 Diode 的测试集，偏好判断由 Diode 工程师作出，属企业自报结果，未公开样本量与统计细节；改进体现在 Sonnet 4.5 及后续模型的训练中，结论限于该参考设计任务，不代表其他电气工程任务的泛化表现。

[原文](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
