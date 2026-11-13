---
article_id: 38da82e49dd9bf0690f3
source_content_hash: 1c301e0a6e50b38cee6cb76f02c71ba187b9a5169e1735fbd2c3e843160d046d
generated_at: '2026-11-13T07:09:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ad7426779888
source_anchor: 'each reference design is graded using a custom testbench: instead
  of absolute assertions'
validation: schema, Chinese text, exact source anchor, source version
---

# 通过领域专家协作提升 Claude 的电路工程能力

文章介绍 Anthropic 与 Diode 合作，改进 Claude 根据芯片文档生成 Zener 参考电路设计的能力，重点解决数据手册细节遗漏、原理图误读及语言使用错误。团队以表达电气需求的定制测试台提供训练反馈，并将改进纳入 Sonnet 4.5 等模型；在与 Opus 4.1、Sonnet 4 的盲测比较中，Diode 工程师有八成时候偏好 Sonnet 4.5 的设计。

**阅读价值：**展示如何把专业任务转化为可评估的训练目标，尤其适合借鉴其以电气约束而非固定元件清单判定设计的方法。

**证据与限制：**结果是特定工具链和参考设计任务上的专家偏好，原文未交代测试集规模，也未报告电路制造、实测性能或可靠性验证。

[原文](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
