# 超越权限弹窗：通过沙箱提升 Claude Code 的安全性与自主性

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-20

文章介绍 Claude Code 的沙箱化 Bash 工具与云端隔离会话，以文件系统和网络双重边界允许代理在限定范围内自主执行，并报告内部使用中的权限提示减少了84%。本地方案利用操作系统隔离机制和域名代理约束命令及子进程，网页方案则把敏感 Git 凭据留在沙箱外，由代理校验受限凭据和目标分支后转发请求。

### 用途

为开发编码代理提供权限边界设计参考，尤其是同时限制文件修改与网络访问，以及将真实服务凭据与执行环境分离。

### 证据与限制

84% 是官方内部使用结果，文中未交代样本规模与测试条件；运行时当时为研究预览，安全性描述不等于独立验证或对所有攻击的保证。

[原文](https://www.anthropic.com/research/claude-code-sandboxing)
