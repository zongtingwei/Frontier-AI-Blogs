---
article_id: 18816edf464a073a0120
source_content_hash: 63ead31c5a08593d645165b7cc72ecc4dd93794feb128bac2441cff918810f8e
generated_at: '2027-01-02T14:28:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 63ead31c5a08593d6451
source_anchor: maintaining focus for more than 30 hours on complex, multi-step tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:28:10+00:00'
  source_content_hash: 63ead31c5a08593d645165b7cc72ecc4dd93794feb128bac2441cff918810f8e
  reading_scope: full_text
---

# Claude Sonnet 4.5 发布：编码、智能体与计算机使用能力提升

博客介绍 Claude Sonnet 4.5，官方称其为编码与复杂智能体构建能力最强的模型。据报告，SWE-bench Verified 得分 77.2%（10 次平均、200K thinking budget，高计算配置为 82.0%），OSWorld 计算机任务达 61.4%，并观察到其在复杂多步任务上可保持专注超过 30 小时。同时发布 Claude Code 检查点与 VS Code 扩展、API 上下文编辑与记忆工具、应用内代码执行与文件创建，以及基于 Claude Code 基础设施的 Claude Agent SDK。

**阅读价值：**帮助开发者了解该模型在各基准上的具体得分与测试配置（含脚手架、采样次数、提示补充等方法论细节），以及随版本发布的产品功能更新和 Agent SDK 的用途，便于评估是否升级并将 SDK 用于自建智能体。

**证据与限制：**各项评测数字为官方或第三方排行榜（如 Vals AI）自报结果，含特定脚手架与提示补充设置，实际效果因任务而异；模型在 ASL-3 防护下运行，CBRN 分类器可能误报正常内容；"Imagine with Claude" 为限期五天、面向 Max 订阅者的研究预览。

[原文](https://www.anthropic.com/news/claude-sonnet-4-5)
