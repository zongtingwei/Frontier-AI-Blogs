# Anthropic 如何在不同产品中约束 Claude 的行动范围

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-25

文章比较 claude.ai 的临时容器、Claude Code 的操作系统沙箱和 Cowork 的本地虚拟机，主张先通过环境限制代理可访问的资源，再用模型防护引导行为。官方复盘了信任确认前执行配置、钓鱼指令外传凭据及借获准域名上传数据等事件，说明审批与域名白名单各有缺口，并讨论凭据隔离、代理校验和虚拟机可观测性的取舍。

### 用途

为代理产品的权限边界、网络出口、配置加载与凭据设计提供具体工程参考，尤其适合审查自建代理和连接器。

### 证据与限制

内容是官方架构说明与事件复盘，并非全面独立审计；模型防护评测不能替代部署安全保证，虚拟机隔离也不保护已授权工作区免遭损坏，事后日志不等于实时监控。

[原文](https://www.anthropic.com/research/how-we-contain-claude)
