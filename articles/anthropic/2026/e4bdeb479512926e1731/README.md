# Anthropic官方博客介绍如何在claude.ai、Claude Code与Claude Cowork中遏制Claude的安全实践

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-25

博客介绍Anthropic在三类代理产品中限制智能体“爆炸半径”的遏制架构：claude.ai使用gVisor容器隔离的临时服务端沙箱；Claude Code采用人在环审批加OS级沙箱，使权限提示减少84%；Claude Cowork使用本地VM隔离并按只读/读写/不可删除模式挂载文件。文章复盘多个安全事件：信任对话框前执行的钩子、通过员工用户身份的直接注入（25次重试24次成功外泄）、经由api.anthropic.com白名单的外泄，以及VM隔离导致EDR无法检视的问题。

### 用途

为构建AI代理系统安全边界提供具体工程模式和教训：环境层硬边界优先于模型层概率防御；按用户技术能力匹配隔离强度；自研组件（如白名单代理）比成熟基础件更易出漏洞。还讨论了持久记忆投毒、多代理信任升级与代理身份等前瞻风险。

### 证据与限制

为Anthropic官方自述，基于其特定产品和部分内部红队与遥测数据（如93%审批率、24/25外泄成功率），未含第三方独立验证；部分度量（如Claude Opus 4.7在Gray Swan基准上的注入成功率）为厂商报告，安全架构描述仅为当时状态，不保证持续适用。

[原文](https://www.anthropic.com/research/how-we-contain-claude)
