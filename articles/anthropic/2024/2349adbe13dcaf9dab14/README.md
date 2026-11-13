# 选举相关风险的测试与缓解

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-06

文章介绍 Anthropic 将外部专家的政策漏洞测试与大规模自动评测结合，用于检查选举信息准确性、政治公平性及有害请求拒答情况。针对过时投票信息等问题，团队调整系统提示、微调奖励、使用政策和查询引导界面，再以重复评测检查效果；官方报告知识截止日期提示与权威来源推荐行为有所改善，并公开部分评测集。

### 用途

为时效敏感领域提供“专家发现问题—扩展测试—实施干预—复测”的工作流程，适合参考其评测集构建与多层防护思路。

### 证据与限制

自动生成题目存在噪声，欧盟选举题抽样中89%被判为相关扩展；行为指标改善不等于事实准确率同幅提高，跨模型比较也不能完全分离单项干预效果。

[原文](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
