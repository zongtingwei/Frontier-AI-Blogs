# 在开发者控制台中评估提示词

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-07-09

文章介绍 Anthropic Console 当时新增的提示词生成、测试与评估流程，可由 Claude 3.5 Sonnet 根据任务描述起草提示词，并自动生成输入测试用例。开发者可手动添加或从 CSV 导入用例，调整变量生成要求并批量运行，再通过多个提示词版本的输出并排比较及领域专家五分制评分，判断修改是否改善响应质量。

### 用途

提供可借鉴的提示词迭代流程：固定测试集、比较版本输出，并引入领域专家评分，减少仅凭个别示例判断质量的局限。

### 证据与限制

文章是功能介绍，没有量化开发效率或质量提升；自动生成用例的代表性及专家评分的一致性仍需结合具体应用检验。

[原文](https://claude.com/resources/articles/evaluate-prompts)
