---
article_id: 41a7ee23dd72b0a200ec
source_content_hash: b636dc70a82e9d0c30ad951613bd31e6214b288d20334c26ffb711cb8fe430ac
generated_at: '2026-11-13T06:56:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9f4db7894402d4
source_anchor: The verifier agent should be independent from the discovery agent.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用大语言模型保障源代码安全

文章结合 Anthropic 与安全团队的经验，提出威胁建模、沙箱隔离、漏洞发现、独立验证、分级去重和补丁修复六步流程，指出瓶颈正从发现转向后续处理。指南强调明确信任边界、让独立代理尝试推翻发现，并通过可复现概念验证、回归测试和重新攻击检查补丁；同时提供配套技能与扫描框架，要求人工最终负责修复。

**阅读价值：**可作为搭建代码安全扫描流程的参考，尤其帮助团队规划验证与修复容量，减少重复报告、误报和过度修补。

**证据与限制：**效果数据来自不同团队的实践观察，缺少统一评测条件；无法生成可运行的概念验证不等于没有漏洞，沙箱结果也依赖其与生产环境的一致程度。

[原文](https://claude.com/resources/articles/using-llms-to-secure-source-code)
