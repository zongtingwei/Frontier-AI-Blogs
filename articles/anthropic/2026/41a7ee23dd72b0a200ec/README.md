# 用 Claude Opus 构建源码漏洞发现与修复流程

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-27

博客介绍用 Claude Opus 开展源码安全的六步循环：威胁建模、沙箱搭建、漏洞发现、独立验证、按根因去重分级，以及测试驱动的补丁修复，并强调发现已可并行化、瓶颈转移到验证与修复环节。官方报告其开源软件扫描截至2026年5月22日已披露1596个漏洞，其中97个已修复。文章给出各阶段具体实践，如独立验证代理、对抗性验证、构建 PoC、用威胁模型校准严重度等。

### 用途

安全团队可直接套用这套六步流程与配套 GitHub 仓库（defending-code-reference-harness）中的 skills 和自主扫描 harness，搭建自己的威胁模型、扫描与验证流水线；各阶段的提示词技巧和去重/分级规则可减少误报并降低下游修复负担。

### 证据与限制

文中效率数据（如“90%可利用”“误报率近零”）来自少数合作团队的自报经验，非严格评测；模型扫描结果具有随机性，长尾漏洞不会归零，所有发现仍需人工验证与修复；沙箱与生产环境不一致会导致漏报或误报。

[原文](https://claude.com/resources/articles/using-llms-to-secure-source-code)
