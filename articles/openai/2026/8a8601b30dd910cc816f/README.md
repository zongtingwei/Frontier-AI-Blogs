# 为什么 Codex Security 不以 SAST 报告为起点

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-16

文章解释 Codex Security 为何从仓库架构、信任边界和预期行为出发，而非先导入静态应用安全测试报告。核心问题是验证或清洗步骤能否在后续解码、规范化和解析后继续保证安全，而不只是确认数据流经过检查。文中介绍结合仓库上下文、最小代码片段、微型模糊测试、约束求解及沙箱验证来提高发现的证据强度，并讨论静态报告可能造成的搜索偏向。

### 用途

为安全审查提供可操作思路：围绕系统必须保持的条件提出可检验假设，检查转换链和状态逻辑，再用复现证据减少人工分诊负担。

### 证据与限制

这是设计理念与方法说明，未提供召回率、误报率或相对 SAST 的量化比较；沙箱验证以可执行条件为前提，文章仍认可 SAST 在纵深防御中的作用。

[原文](https://openai.com/index/why-codex-security-doesnt-include-sast)
