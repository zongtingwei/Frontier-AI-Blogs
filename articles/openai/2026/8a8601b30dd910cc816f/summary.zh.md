---
article_id: 8a8601b30dd910cc816f
source_content_hash: 7afbfd5e36b18817deb9c7509fa7aa3f1ace41aa40f042f3528c9530937f5273
generated_at: '2026-12-19T06:31:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7afbfd5e36b18817deb9
source_anchor: 'we made a deliberate design choice: we didn’t start by importing a
  static analysis report and asking the agent to triage it'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:56+00:00'
  source_content_hash: 7afbfd5e36b18817deb9c7509fa7aa3f1ace41aa40f042f3528c9530937f5273
  reading_scope: full_text
---

# 为什么 Codex Security 不以 SAST 报告作为起点

博客介绍 Codex Security 的设计选择：不从静态应用安全测试（SAST）报告出发做分诊，而是从仓库本身的架构、信任边界和预期行为开始分析。理由是 SAST 擅长追踪数据流，但难以判断验证与净化是否在后续转换（如 URL 解码、重定向解析）后仍然成立，许多真实漏洞是约束传播失效而非数据流问题。系统会提取最小可测代码切片并编写微型 fuzzer，可用 z3-solver 处理输入约束问题，并在沙箱环境中执行假设验证以产出端到端 PoC。

**阅读价值：**帮助安全团队理解以 SAST 报告作为智能体起点的三类失败模式：过早收窄搜索范围、引入难以撤回的隐式假设、难以分离智能体自主发现与继承结论。文中以 Express 的 CVE-2024-29041 开放重定向漏洞说明“先验证后解码”模式的危害，可用于评估代码中验证逻辑与实际语义是否匹配。

**证据与限制：**博客属于 OpenAI 官方对自家产品设计的说明，验证方法（fuzz、z3、沙箱 PoC）为官方描述，未提供系统性评测数据。文中指出 SAST 工具在强制安全编码规范、捕获已知模式方面仍有价值；许多漏洞属状态与不变量问题，纯数据流思维不适用。

[原文](https://openai.com/index/why-codex-security-doesnt-include-sast)
