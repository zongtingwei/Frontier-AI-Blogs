# Constitutional Classifiers++：更高效的通用越狱防护

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-09

博客介绍 Anthropic 的新一代 Constitutional Classifiers++，采用级联架构：低成本线性探针筛查模型内部激活，可疑对话升级至同时检查输入与输出的交换分类器集合。在 Claude Sonnet 4.5 流量一个月部署中，无害查询拒答率降至 0.05%，较第一代下降 87%；在约 198,000 次累计 1,700 余小时的红队测试中仅发现一个高风险漏洞，且尚无通用越狱被发现。应用于 Claude Opus 4.0 流量约增加 1% 计算开销。

### 用途

了解用内部激活探针加级联分类器降低越狱防护成本与误拒率的具体工程方案，可用于设计对话安全过滤系统或评估类似防护的取舍。

### 证据与限制

数据来自 Anthropic 自报的红队测试与部署统计，针对 CBRN 类有害内容；博客指出模型在部分越狱下 GPQA Diamond 成绩可从 74% 降至 32%，且未发现通用越狱不等于不存在，防护效果随攻击演化可能变化。

[原文](https://www.anthropic.com/research/next-generation-constitutional-classifiers)
