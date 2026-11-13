# Anthropic 与 Mozilla 合作改进 Firefox 安全性

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-06

文章报告 Anthropic 与 Mozilla 的合作：Claude Opus 4.6 在两周内发现22个 Firefox 漏洞，其中14个被 Mozilla 定为高严重性；团队扫描近6000个 C++ 文件并提交112份独立报告，多数问题当时已在 Firefox 148 修复。另行开展的数百次利用测试仅有两例成功，且依赖削弱防护的环境。文章建议提交最小测试用例、详细概念验证和候选补丁，并分别验证漏洞消除与功能保持。

### 用途

为 AI 辅助漏洞研究与维护者协作提供可参考的报告规范，尤其强调可复现证据、补丁回归检查和协调披露流程。

### 证据与限制

112份报告并不等于112个安全漏洞，部分崩溃案例未逐一人工验证；利用成功不涵盖沙箱逃逸，补丁通过验证器也不意味着可以免除维护者审查。

[原文](https://www.anthropic.com/news/mozilla-firefox-security)
