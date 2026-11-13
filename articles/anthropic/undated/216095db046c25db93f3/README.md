# NRI 借助 Amazon Bedrock 中的 Claude 将文档审核时间减半

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍野村综合研究所（NRI）当时使用 Amazon Bedrock 中的 Claude 审核含专业术语的日文商业文档，并通过真实业务自建测试选择模型。系统将文档、检查清单和历史审核示例组合输入，识别问题、建议修改，并过滤缺乏实质意义的改动。官方案例报告审核时间缩短50%、问题识别准确性达到人工审核水平，客户计划将应用扩展至更多部门。

### 用途

提供专业文档审核的具体实现思路：业务定制评测、检查清单、少样本历史案例与输出过滤，可供类似语言和行业场景参考。

### 证据与限制

审核效率与准确性为企业自报，未披露测试集、样本量或统计方法；文中另述测试和开发流程的生产率提升，不能全部归因于此 Claude 文档审核系统。

[原文](https://claude.com/customers/nri)
