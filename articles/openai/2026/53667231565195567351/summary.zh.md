---
article_id: '53667231565195567351'
source_content_hash: dad4f5115422866ec28993fbf25c7b4cbd46714bb8fb9e9fc2aa696db2a8310c
generated_at: '2026-11-21T03:16:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dad4f5115422866ec289
source_anchor: gives the model periodic reminders of the current time so it can adjust
  its work to the deadline
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:26+00:00'
  source_content_hash: dad4f5115422866ec28993fbf25c7b4cbd46714bb8fb9e9fc2aa696db2a8310c
  reading_scope: full_text
---

# OpenAI Agents API 的时间感知与异步输入功能

博客介绍 Agents API 的两项功能：时间感知通过给模型定期提醒当前时间，使其能根据截止期限调整研究深度与写作节奏；异步函数工具（如 request_user_input_async）让智能体在等待用户澄清回答的同时继续检索工作。文中以会前 15 分钟准备客户简报为例，给出完整的代码流程，包括创建 agent、处理异步提问与回复、截止时返回 no_answer、以及用 Responses API 手写循环时在每次请求前附加当前时间。

**阅读价值：**开发者可参照文中的完整示例代码，为个人智能体实现带截止期限的任务流程：配置 experimental.time_awareness 与 web_search 工具、监听事件流处理异步提问、在用户不回复时按 cutoff 返回 no_answer 并兜底交付已有成果。

**证据与限制：**功能基于博客当时的 Agents API 与 gpt-6.2-astra 模型配置（experimental.time_awareness 等），属于实验性接口，接口形态与参数可能随版本变化；示例需将相对时间转换为绝对时间戳，且依赖应用层计时器兜底交付。

[原文](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
