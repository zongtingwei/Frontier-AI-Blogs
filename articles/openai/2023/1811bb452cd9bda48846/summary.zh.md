---
article_id: 1811bb452cd9bda48846
source_content_hash: a7c067c20c1c6929355ed117bf8ac08579ee33780750421d280f8e927a38cc9d
generated_at: '2026-11-13T08:34:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1ddce41168696f
source_anchor: This bug only appeared in the Asyncio redis-py client for Redis Cluster,
  and has now been fixed.
validation: schema, Chinese text, exact source anchor, source version
---

# 3 月 20 日 ChatGPT 服务中断：原因与修复

官方复盘称，redis-py 在异步请求取消后可能让连接残留响应被其他请求读取，导致部分用户看到他人的聊天标题，特定情况下也可能看到新对话首条消息。调查称同一缺陷可能使特定九小时窗口内活跃 Plus 订阅者中 1.2% 的部分支付信息可被他人看到，但完整卡号未泄露；官方报告已修复缺陷，并加强用户匹配校验、日志和集群稳健性。

**阅读价值：**为异步连接池、缓存隔离和事故响应提供具体案例，尤其有助于理解请求取消如何演变成跨用户数据暴露。

**证据与限制：**1.2% 指特定窗口内活跃 Plus 订阅者的潜在受影响范围，不是全部用户或已确认泄露比例；调查与修复结论均为官方自报。

[原文](https://openai.com/index/march-20-chatgpt-outage)
