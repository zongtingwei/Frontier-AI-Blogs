---
article_id: b22d8c99fffc95fe1ddb
source_content_hash: cd044544897b43fd2b6d925c140bfacef4c99c41d1406ff181ae687916c55d27
generated_at: '2026-11-13T06:15:59+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a0bb827ef9d01f
source_anchor: While each request is smaller with message threads, Claude still reads
  the full conversation on every turn
validation: schema, Chinese text, exact source anchor, source version
---

# 用消息线程加快长时间运行的智能体

文章介绍当时进入公开测试的 Messages API 消息线程：首次提交完整对话，后续仅发送新增消息和上一响应 ID，以减少长会话重复上传造成的等待。官方报告，在多数 Claude Code 用户默认启用后，50 万至 100 万 token 请求的首 token 延迟中位数约下降 35%。线程加密保存在内存、不写入磁盘，最后一次请求五分钟后过期；模型每轮仍读取完整对话，因此 token 用量不变。

**阅读价值：**适合评估长编码会话、连续截图和文档密集任务的传输优化；客户端需保存完整历史，以便线程过期后重新建立。

**证据与限制：**35% 是特定上下文规模下的官方延迟统计，并非所有任务的整体提速；该机制不降低 token 用量，且当时仍处于公开测试阶段。

[原文](https://claude.com/resources/articles/message-threads)
