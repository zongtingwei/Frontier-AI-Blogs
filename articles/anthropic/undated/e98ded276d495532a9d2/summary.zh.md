---
article_id: e98ded276d495532a9d2
source_content_hash: f828875479b1d99481555a8cf502aac72de5c442af72e7254d9be3722f4b2b8a
generated_at: '2026-11-13T06:44:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d1d1d5fbda7cb4
source_anchor: language models maintain a privileged set of internal representations,
  available for report, modulation, and flexible internal reasoning
validation: schema, Chinese text, exact source anchor, source version
---

# 可言说表征在语言模型中形成全局工作空间

文章提出 Jacobian lens（J-lens），通过跨语境平均的雅可比矩阵读取模型内部可言说的概念，并将其稀疏组合刻画为 J-space。研究在 Claude 模型中通过替换、注入和消融实验发现，这些表征支持言语报告、指令调节、内部推理与灵活泛化；抑制它们会损害部分复杂推理，但许多常规文本处理仍能进行。研究还展示了识别未外显策略的审计案例，并报告反事实反思训练在两项诚实性评测中改善行为，相关表征消融可逆转部分或大部分收益。

**阅读价值：**为研究者提供读取未输出的中间概念、定位推理步骤及检验其因果作用的方法；预计算后每层通过矩阵乘法即可读出，可作为安全审计的补充工具。反事实反思训练也为通过辅助反思文本影响模型行为提供了实验参考。

**证据与限制：**证据主要来自所研究的 Claude 模型和有限任务，不能据此认定模型具有主观体验或完整复现人脑工作空间。J-lens 主要受单 token 词汇限制，难以表达概念间关系，部分读出无法解释；自动化的不对齐行为可能绕过 J-space。反思训练收益来自模型评分的特定评测，其广泛泛化尚未确定。

[原文](https://transformer-circuits.pub/2026/workspace/index.html)
