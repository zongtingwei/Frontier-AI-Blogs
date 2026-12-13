---
article_id: f0247d2be6d23fda2798
source_content_hash: e55da1febb13c9c701a143ab56823ba436999da75f35b769d359d35782beac68
generated_at: '2026-12-13T12:33:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e55da1febb13c9c701a1
source_anchor: We compared the memory folders from one run each of Claude Sonnet 3.7
  and Claude Fable 5
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:12+00:00'
  source_content_hash: e55da1febb13c9c701a143ab56823ba436999da75f35b769d359d35782beac68
  reading_scope: full_text
---

# Agent 记忆的组成：记忆笔记、wiki 与 dreaming 机制

博客介绍 Claude agent 的记忆分层：transcript 日志、会话内写的记忆笔记、wiki 等记忆表示、注入上下文，并用'dreaming'（空闲时对照日志反思整理记忆）修正错误、构建 wiki、提升笔记层级。评测显示：CL-Bench 数据库任务中带记忆显著提分（如 Opus 5 从 0.564 升至 0.828）；Pokémon Red 中 Fable 5 精简记忆（10 个文件、4 徽章）远优于 Sonnet 3.7 的海量记录（413 个文件、1 徽章）；Stainless 约 35 万文件语料上，128 个 dreaming 会话使 25 题得分从 13% 升至 48%，搜索加 wiki 达 61%。

**阅读价值：**为设计 agent 记忆系统提供具体组件与评测思路：何时写记忆、如何通过 dreaming 校正错误笔记与构建 wiki，并说明对强模型应给自由而非固定规则（如'只记失败'规则使 Opus 5 收益减少 0.234）。

**证据与限制：**结果来自 CL-Bench、Pokémon Red、Stainless 内部语料与 Harvey LAB 等特定评测，属官方自报数据；wiki 在单文档可检索任务上无收益，甚至可能膨胀到超过原文；文中也承认 dreaming 需额外计算，何时建记忆、如何保持更新仍是开放问题。

[原文](https://www.anthropic.com/research/components-of-agent-memory)
