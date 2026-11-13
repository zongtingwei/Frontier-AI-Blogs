---
article_id: ea06822be0be4cff0ca4
source_content_hash: 7ce18db3f865ad7c97b24ea33b1cf2fa8917e9ade3787e9ad0ef06998654bbed
generated_at: '2026-11-13T08:31:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ecbbfb1370fad1
source_anchor: We’ve also added the ability to compare the outputs of two or more
  prompts side by side.
validation: schema, Chinese text, exact source anchor, source version
---

# 在开发者控制台中评估提示词

文章介绍 Anthropic Console 当时新增的提示词生成、测试与评估流程，可由 Claude 3.5 Sonnet 根据任务描述起草提示词，并自动生成输入测试用例。开发者可手动添加或从 CSV 导入用例，调整变量生成要求并批量运行，再通过多个提示词版本的输出并排比较及领域专家五分制评分，判断修改是否改善响应质量。

**阅读价值：**提供可借鉴的提示词迭代流程：固定测试集、比较版本输出，并引入领域专家评分，减少仅凭个别示例判断质量的局限。

**证据与限制：**文章是功能介绍，没有量化开发效率或质量提升；自动生成用例的代表性及专家评分的一致性仍需结合具体应用检验。

[原文](https://claude.com/resources/articles/evaluate-prompts)
