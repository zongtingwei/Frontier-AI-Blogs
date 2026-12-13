# Anthropic 介绍选举相关风险的测试与缓解流程

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-06

博客介绍了Anthropic在2024年多国选举前测试模型选举风险的流程：先由外部专家进行Policy Vulnerability Testing（PVT）深度定性测试，再用自动生成的大规模评估扩展覆盖面，随后实施系统提示更新、模型微调、使用政策修订、平台审计与查询重定向等缓解措施，并用相同测试协议复测效果。两个案例显示系统提示中加入知识截止日期带来一项优先缓解指标47.2%的改进，微调使模型在合适场景下引用权威来源的频率提升10.4%。

### 用途

展示了AI安全团队可复用的"专家测试—自动评估—缓解—复测"迭代框架，包括如何用few-shot提示扩展测试问题集、如何抽样人工验证自动评估质量（700余道EU选举题中抽样64题，89%相关），以及发布在Hugging Face的选举问题评估数据集可直接用于类似测试。

### 证据与限制

改进百分比来自Anthropic自建的自动评估和自报数据，题集中含模型生成问题（约11%抽样不相关），部分结果有噪声；测试以EU选举管理为主题，不代表所有地区或所有风险场景；博客介绍的是当时的措施，未声称完全消除风险。

[原文](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
