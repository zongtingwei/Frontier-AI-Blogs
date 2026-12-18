---
article_id: 1811bb452cd9bda48846
source_content_hash: d5438e1b0bb7b3b2cdb5f2c255ad7cfb7024193486c02c5fb338b6726c278003
generated_at: '2026-12-18T02:47:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d5438e1b0bb7b3b2cdb5
source_anchor: a bug in an open-source library which allowed some users to see titles
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:03+00:00'
  source_content_hash: d5438e1b0bb7b3b2cdb5f2c255ad7cfb7024193486c02c5fb338b6726c278003
  reading_scope: full_text
---

# 3月20日 ChatGPT 故障：聊天记录与部分 Plus 用户支付信息泄露事件说明

博客介绍，3月20日 ChatGPT 因开源库 redis-py 在 Asyncio 环境下连接被取消后残留数据的 bug 而下线，部分活跃用户可能看到他人聊天标题或新会话首条消息。同一 bug 还可能使特定9小时窗口（太平洋时间凌晨1点至10点）内活跃的1.2% ChatGPT Plus 订阅者的姓名、邮箱、支付地址、卡类型、卡号后四位及有效期被他人看到，完整卡号未泄露。官方已修补 bug、恢复服务与历史功能，并通知受影响用户。

**阅读价值：**了解该事件的具体成因、受影响范围判断条件（如需在指定时间窗口打开订阅确认邮件或点击 Manage my subscription）、以及 OpenAI 采取的修复与加固措施，可作同类 Redis Cluster 缓存串数据问题的排查参考。

**证据与限制：**官方认为实际数据被泄露的用户数极少，且3月20日之前是否也有类似情况未获确认；泄露可能性仅针对特定时间窗口内活跃的 Plus 用户，非全体用户。

[原文](https://openai.com/index/march-20-chatgpt-outage)
