---
article_id: ab3a958fbe3fa298b66f
source_content_hash: 6090987fca721b7db9d7471ef7e7246a5b92616058fecdbe27df2a566cb95978
generated_at: '2026-11-13T07:10:52+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80129b8af849c6
source_anchor: We use reinforcement learning to build prompt injection robustness
  directly into Claude's capabilities.
validation: schema, Chinese text, exact source anchor, source version
---

# 降低浏览器使用中的提示注入风险

文章说明网页、邮件和界面中的恶意指令可能劫持浏览器代理，导致越权操作或信息外泄，并介绍强化学习训练、不可信内容分类器与专家红队测试三类防御。官方内部自适应Best-of-N攻击评测显示，Opus 4.5单模型的攻击成功率为8.0%，配合改进防护后为1.4%。这些改进支持了当时Claude for Chrome向Max用户扩大测试开放，但文章明确指出提示注入仍未解决。

**阅读价值：**帮助浏览器代理开发者理解不可信内容与行动权限结合产生的风险，并参考模型训练、运行时检测和人工红队相结合的防御思路。

**证据与限制：**攻击成功率取决于内部攻击者、测试环境和防护配置，不代表真实部署中的统一风险水平；低成功率仍可能造成实质损害，也不构成对未知攻击的免疫保证。

[原文](https://www.anthropic.com/research/prompt-injection-defenses)
