---
article_id: 8a8601b30dd910cc816f
source_content_hash: 92a4be6c80163675b8b4af819c6a21b60ea99a26fe52e19891a22435f53eace8
generated_at: '2026-11-13T07:03:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ff59009b57d5b3
source_anchor: We designed the system to start with the repository itself—its architecture,
  trust boundaries, and intended behavior
validation: schema, Chinese text, exact source anchor, source version
---

# 为什么 Codex Security 不以 SAST 报告为起点

文章解释 Codex Security 为何从仓库架构、信任边界和预期行为出发，而非先导入静态应用安全测试报告。核心问题是验证或清洗步骤能否在后续解码、规范化和解析后继续保证安全，而不只是确认数据流经过检查。文中介绍结合仓库上下文、最小代码片段、微型模糊测试、约束求解及沙箱验证来提高发现的证据强度，并讨论静态报告可能造成的搜索偏向。

**阅读价值：**为安全审查提供可操作思路：围绕系统必须保持的条件提出可检验假设，检查转换链和状态逻辑，再用复现证据减少人工分诊负担。

**证据与限制：**这是设计理念与方法说明，未提供召回率、误报率或相对 SAST 的量化比较；沙箱验证以可执行条件为前提，文章仍认可 SAST 在纵深防御中的作用。

[原文](https://openai.com/index/why-codex-security-doesnt-include-sast)
