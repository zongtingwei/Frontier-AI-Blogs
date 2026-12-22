---
article_id: 80d88fd69c14083cdc14
source_content_hash: 1c4789f2ed8beff555c9e0c0ce67c2767ac21ff555ed083b8196cdaa85bf815c
generated_at: '2026-12-22T05:57:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1c4789f2ed8beff555c9
source_anchor: The next day, the customer’s dot passes back the conversation ID your
  agent returned on the first visit.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:04+00:00'
  source_content_hash: 1c4789f2ed8beff555c9e0c0ce67c2767ac21ff555ed083b8196cdaa85bf815c
  reading_scope: full_text
---

# WebMCP 介绍页：dot 与网站 agent 跨两次访问协作预约

博客介绍 WebMCP 场景下，客户的 dot 与网站 agent 通过 message_agent 工具跨两次访问完成预约：首次访问返回 conversation_id 保存请求，次日 dot 携带该 ID 回访，网站验证访问权限后检查排期并发回预订链接。结账时网站验证客户授权条款，若出现费用或条款不符，dot 需再次请求确认，重试时返回同一预订以避免重复。博客还建议通过 A/B 测试观察完成率、dot 是否遵守客户条款，以及重试是否导致重复预订或扣费。

**阅读价值：**为网站开发者说明如何设计可被助手续接的会话：保存请求、返回会话 ID、验证访问权限与授权、用明确措辞（如“本周四晚已满”）区分一次性与长期答复，减少用户流失和重复预订。

**证据与限制：**这是介绍性博客，以脚本化浏览器测试演示流程，未给出真实用户数据；注册 WebMCP 工具不保证助手会调用，效果需通过 A/B 测试和对话分析验证；重复访问与完成率的因果关系属于参考价值。

[原文](https://developers.openai.com/blog/webmcp-with-dots)
