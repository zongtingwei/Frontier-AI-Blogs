---
article_id: 2fce942bef9f44eb17ef
source_content_hash: 34510faba3c7ea6933ecc2f006c1030254946fc8dda4255f122ac2c28e0e3eba
generated_at: '2026-11-19T03:45:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 34510faba3c7ea6933ec
source_anchor: 'The surrounding architecture of an always-on agent has five core primitives:
  an event inbox'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:26+00:00'
  source_content_hash: 34510faba3c7ea6933ecc2f006c1030254946fc8dda4255f122ac2c28e0e3eba
  reading_scope: full_text
---

# 构建常驻型（Always-on）Agent 的架构指南

博客介绍 always-on agent 的核心循环与五大基础组件：事件收件箱（含去重、单一 worker、批量处理等实践）、定时器（follow-up 与 schedule）、记忆（用户指令、笔记、历史消息、任务进度四类文件的目录式存储）、权限（代理注入凭证、auto mode 分类器、可延迟的工具调用）和发件箱。文中说明 agent 实际大部分时间休眠，仅按事件周期性运行，并给出各组件的推荐实现方式，如收件箱用数据库表、记忆只存无法再查到的信息。

**阅读价值：**为想把现有 agent 改造为主动式、跨会话持续运行的团队提供具体架构蓝图和实现细节，包括各组件的最简实现（数据库表加后台服务）与常见失败模式的规避方法。

**证据与限制：**内容为官方工程指南，基于 Claude 产品生态（Claude Code、Messages API 等当时的功能）举例；文中成本数据为特定基准报告（如 Opus 5.5 在某长程编码基准上每解决任务成本较 Opus 5 降低 78%），不代表通用场景；架构建议需结合自身系统验证。

[原文](https://claude.com/resources/articles/building-always-on-agents)
