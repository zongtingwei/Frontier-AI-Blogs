---
article_id: 85f8010b21cce0026ef9
source_content_hash: 6840359fe3f878e67e7b635ca7eec1f97d4a3a820aaaf297439623845c985b5c
generated_at: '2026-11-13T07:08:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1fa5fbb5a3a498
source_anchor: With the JetBrains MCP, Codex can discover and run these configurations
  on demand.
validation: schema, Chinese text, exact source anchor, source version
---

# Skyscanner 通过 JetBrains MCP 增强 Codex

Skyscanner 开发者介绍将 Codex CLI 接入 JetBrains MCP，使其能读取 IDE 检查结果并调用已有测试、格式化和检查配置。文中以错误生成 Databricks Java SDK 异常构造函数为例，说明 Codex 如何借助文件问题检查快速获得编译错误反馈；作者认为这种集成减少了人工转贴错误信息和反复提示，使修复过程更贴合现有开发流程。

**阅读价值：**提供把编码助手接入 IDE 诊断与运行配置的具体思路，可用于缩短生成代码、发现问题和验证修复之间的反馈循环。

**证据与限制：**证据主要是作者的实践观察及单个错误案例，没有量化对照实验；效果依赖 IDE 检查能力和预先配置的工具，不能保证所有修改均正确或通过测试。

[原文](https://developers.openai.com/blog/skyscanner-codex-jetbrains-mcp)
