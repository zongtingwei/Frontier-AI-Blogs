---
article_id: 2fce942bef9f44eb17ef
source_content_hash: 7c65d4ef8f9b2fb590da0366a92742254777c0ae987f0e21316985c1386cb5eb
generated_at: '2026-12-20T01:20:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7c65d4ef8f9b2fb590da
source_anchor: always-on agents are stateful and proactive, meaning they manage context
  across sessions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-20T01:20:44+00:00'
  source_content_hash: 7c65d4ef8f9b2fb590da0366a92742254777c0ae987f0e21316985c1386cb5eb
  reading_scope: full_text
---

# 构建 always-on 代理：五大核心原语详解

官方资源文章介绍 always-on 代理的运行模型：代理以“事件到达—会话内运行—写回状态—休眠”的循环周期性工作，并非真正持续在线。文章给出五个核心原语及其实现要点：事件收件箱（持久化事件表加 worker）、定时器（follow-up 与 schedule 两类，由调度器轮询触发）、记忆（仅保存无法再次查询的内容，如用户指令、偏好、进度）、权限（凭证代理、auto mode 分类器、可延迟工具调用）和发件箱（由 dispatcher 投递结果）。文章还说明每次运行加载的上下文开销应保持精简并用 prompt caching 降本。

**阅读价值：**可用于设计需要跨会话保持状态、主动行动的后台代理架构，直接照搬五个原语的数据表与组件划分（收件箱、定时器表、记忆文件目录、凭证代理、发件箱），以及事件去重、单 worker、批量合并事件、消息频率通过 eval 调优等工程实践建议。

**证据与限制：**属于架构指导而非可直接部署的代码；文章以 Claude Code 与 Messages API 等自身产品为参照实现，成本对比数据（如 Opus 5.5 在某长程编码基准上每解出任务成本较 Opus 5 低 78%，典型负载低 40%）来自官方自报的单一基准。

[原文](https://claude.com/resources/articles/building-always-on-agents)
