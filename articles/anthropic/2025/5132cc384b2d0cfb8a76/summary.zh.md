---
article_id: 5132cc384b2d0cfb8a76
source_content_hash: 0ab123de8f835e81a5b17ffc7b1b1ce3de6984269b415016cced25029576c013
generated_at: '2026-11-13T07:19:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b0e7e9b29aff48
source_anchor: Progressive disclosure is the core design principle that makes Agent
  Skills flexible and scalable.
validation: schema, Chinese text, exact source anchor, source version
---

# 用 Agent Skills 为智能体配备现实任务所需的专业知识

文章从工程设计角度解释 Agent Skills 的渐进式加载：启动时只读取技能名称和描述，任务匹配后加载 SKILL.md 正文，再按需读取附属资料或执行脚本。作者以 PDF 表单处理说明如何将专业流程拆成可组合资源，减少一次性占用上下文，并建议从代表性任务评测出发，通过观察调用过程持续调整技能结构与触发描述。

**阅读价值：**适合技能开发者参考目录组织、元数据编写、脚本与参考资料分工，以及基于实际失败案例迭代技能的方法。

**证据与限制：**这是架构说明与实践建议，未提供系统性的任务成功率或成本对照；按需加载不意味着上下文窗口无限，恶意指令、脚本及外部连接仍需审查。

[原文](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
