# 用 Claude 自动化缩减代码攻击面

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-20

Anthropic 报告了用 Claude 对 25 个开源项目（超过五百万行 C、C++、Java、PHP、Python 代码）做攻击面分析的结果：通过默认配置、配置组合冲突和早期可达性三种方法，共发现 493 个问题，包括 94 个会静默关闭安全控制的配置组合。案例研究中，Claude 发现 OpenSSH 10.4 默认配置下未认证客户端可达约 4500 行 ML-DSA-44 后量子签名解析代码，约占 sshd 预认证代码的 16%；相关修复已进入 10.5/10.6 版本。官方还将三种方法整合为一个可复用的 Claude skill，计划集成进 OSS-Scanner。

### 用途

介绍了一条不依赖逐个找漏洞的软件安全思路：先绘制代码可达性，再把不必要暴露的功能移到认证之后或显式开启。开发者可参考文中三步式 skill 流程（默认配置、硬门控前代码、配置组合）用于自己的代码库，并了解 OpenSSH 案例中可借鉴的修复模式。

### 证据与限制

结果基于 Anthropic 自选的 25 个开源项目和其自报的发现数量，文中未说明独立复核比例；发现本身多为“扩大暴露面”类问题，官方说明其单独不构成可直接利用的漏洞。OpenSSH 修复由维护者合入，但整体方法的有效性评价仍属厂商自报，读者应以参考价值看待。

[原文](https://www.anthropic.com/research/attack-surface-reduction)
