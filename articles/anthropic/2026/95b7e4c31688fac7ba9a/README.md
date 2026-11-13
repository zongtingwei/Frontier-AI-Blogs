# 评估 Claude Mythos Preview 的网络安全能力

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-07

Anthropic 报告了 Mythos Preview 在漏洞发现、利用开发和闭源软件逆向工程中的内部测试，结合基准与真实零日漏洞案例说明其能力变化。官方报告模型发现了长期存在的 OpenBSD、FFmpeg 漏洞，并在 FreeBSD 和 Linux 案例中生成可运行的漏洞利用，同时说明部分发现未能成功利用。文章介绍隔离测试、人工核验及协调披露流程，并建议防守方缩短补丁周期、扩展自动化分诊与响应。

### 用途

为安全团队评估模型辅助漏洞研究提供方法参考，尤其有助于区分发现缺陷、验证严重性和完成实际利用这三个阶段。

### 证据与限制

主要证据来自官方测试，超过99%的发现当时尚未修补，多数细节无法公开核验；已知漏洞实验不能完全排除训练记忆影响，部分展示还依赖特定权限配置。

[原文](https://www.anthropic.com/research/mythos-preview)
