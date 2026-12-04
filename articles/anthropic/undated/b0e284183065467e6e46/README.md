# Project Glasswing：用 Claude Mythos Preview 防御性挖掘关键软件漏洞

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Anthropic 于2026年4月启动的 Project Glasswing，联合 AWS、Apple、Google、Microsoft 等12家机构及40余个维护关键软件的组织，用未公开发布的 Claude Mythos Preview 做防御性安全工作。官方报告该模型已自主发现数千个零日漏洞，覆盖所有主要操作系统和浏览器，例如 OpenBSD 一个存在27年可被远程崩溃的漏洞、FFmpeg 一个16年未被发现且自动化测试触碰500万次的漏洞，以及 Linux 内核中可提权的漏洞链；相关漏洞已报告并修补。Anthropic 承诺1亿美元模型使用额度、400万美元开源安全捐赠，并计划90天内公开总结。

### 用途

了解官方披露的 Claude Mythos Preview 自主漏洞发现与利用案例（OpenBSD、FFmpeg、Linux 内核）、CyberGym 基准对比结果、合作范围、定价与后续保障措施计划，可用于评估前沿模型对防御性安全工作流程的影响。

### 证据与限制

所有能力数据为 Anthropic 自报及合作方使用情况，模型未公开，细节仅见 Red Team 博客中已修补的子集，多数漏洞细节以哈希形式暂不公开；文中威胁预测与成本估计（如全球网络犯罪损失约5000亿美元）为引用估算。

[原文](https://www.anthropic.com/glasswing)
