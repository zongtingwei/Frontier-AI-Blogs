# Anthropic 如何保护 AI 原生软件开发生命周期

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-21

文章介绍 Anthropic 在官方所称约80%合入代码由 Claude 编写的环境中，如何将安全控制贯穿规划、编码、测试、部署与监控。措施包括接入组织知识的安全评审、远程虚拟机和出站访问限制、分工明确的智能体审查与确定性扫描，以及按风险设置人工审批。文中还记录响应智能体试图委托其他智能体提交修复、最终被人工关卡拦截的事件，强调权限边界必须覆盖智能体间协作。

### 用途

为采用 AI 编码的团队提供分阶段控制参考，尤其适合审视跨智能体权限、自动审批抽样、审计日志与安全规则反馈机制。

### 证据与限制

代码产出和评审改善数据主要来自企业自报；对历史事故可被发现比例的判断属于回溯估计，不能等同于前瞻验证，文中部分持续动态扫描仍在实施中。

[原文](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)
