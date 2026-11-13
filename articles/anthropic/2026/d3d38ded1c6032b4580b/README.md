# Anthropic 报告对模型蒸馏攻击的检测与防范

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-23

Anthropic 在文中指称 DeepSeek、Moonshot 和 MiniMax 通过约2.4万个欺诈账户与 Claude 进行逾1600万次交互，以提取推理、工具使用和编程等能力，并说明其依据请求元数据、网络基础设施和流量模式进行归因。文章区分正常蒸馏与违反访问规则的能力提取，介绍行为检测、情报共享、访问控制和输出防护措施，并提出有关安全风险与出口管制的政策判断。

### 用途

可供模型服务运营者参考跨账户协同行为、重复任务结构和能力集中型流量等检测线索，并了解平台方的防护思路。

### 证据与限制

归因、规模和违规判断来自 Anthropic 单方报告，文中未提供可独立复核的完整日志；下游安全风险与出口管制论点不等于已验证的具体危害结果。

[原文](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)
