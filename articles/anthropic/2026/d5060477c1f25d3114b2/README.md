# OSS Scanner 面向开源项目推出

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-08

博客介绍，OSS Scanner 当时是面向开源维护者的免费、选择性加入服务。加入项目会由包括 Claude Mythos 在内的 Anthropic 最强模型定期深入扫描；每份报告包含独立复现程序、漏洞解释，以及存在时的候选补丁。报告直接由模型生成，没有人工审核或分诊，因此扫描更快、更频繁，但报告可能出错。符合条件项目的核心维护者通过向 GitHub 的 OSS Scanner 仓库提交 pull request 报名，资格按项目对基础设施和用户安全的关键影响逐案决定。

### 用途

维护者可将复现程序、漏洞说明和候选补丁作为排查输入，但应先独立验证并审查补丁，再决定披露或修复。

### 证据与限制

并非所有开源项目都符合资格，加入需主动申请；模型报告未经人工审核或分诊，可能错误，候选补丁也不保证存在或正确。

[原文](https://claude.com/changelog/oss-scanner)
