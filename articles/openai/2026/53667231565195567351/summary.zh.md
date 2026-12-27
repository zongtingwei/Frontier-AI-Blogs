---
article_id: '53667231565195567351'
source_content_hash: c1844348a5a0c95885795ed5f5f22c58db90dd788953f79e5dc7c775bfbb85eb
generated_at: '2026-12-27T04:40:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c1844348a5a0c9588579
source_anchor: gives the model periodic reminders of the current time so it can adjust
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T04:40:43+00:00'
  source_content_hash: c1844348a5a0c95885795ed5f5f22c58db90dd788953f79e5dc7c775bfbb85eb
  reading_scope: full_text
---

# 个人代理的时间感知与异步输入（Time awareness and async input for personal agents）

博客介绍 Agents API 新增的时间感知功能（experimental.time_awareness）与异步函数工具（async function tools），并以会前简报为例演示完整流程：15 分钟内研究客户公司、通过 request_user_input_async 工具在等待用户澄清会议目的时继续搜索，并按截止时间交付简报。文章给出创建代理、启动带截止时间的会话、监听事件流处理提问、返回 answered 或 no_answer 工具结果、检索 final_answer 等代码步骤，另提供手写 Responses API 循环的替代实现，即每次请求前追加当前时间的 developer 消息并用应用定时器强制交付。

**阅读价值：**为开发有截止时间要求的个人代理提供可直接套用的配置与代码模式：如何设置时间感知、启用 live 模式 web_search、定义异步提问工具、将“15 分钟后”等表述转换为绝对时间戳、处理无人应答时的降级交付，以及流断开后的恢复与清理。

**证据与限制：**内容基于博客发布时 Agents API 与 Responses API 的接口说明，字段（如 experimental.time_awareness）为当时实验性设置；示例使用 gpt-6.3-astra 模型并需具有 Agents API 访问权限的项目 API key；文中为示例场景演示，非产品疗效或评测结论。

[原文](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
