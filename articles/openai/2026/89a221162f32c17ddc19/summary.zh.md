---
article_id: 89a221162f32c17ddc19
source_content_hash: 5de40115f13644c520248de0975f7bf972976dfbdf9643962f5f68e480f8d45f
generated_at: '2026-11-13T08:23:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e97543df161ad4
source_anchor: We deployed PgBouncer as a proxy layer to pool database connections.
validation: schema, Chinese text, exact source anchor, source version
---

# 扩展 PostgreSQL，为 8 亿 ChatGPT 用户提供支撑

OpenAI 介绍以单个 PostgreSQL 主库和近 50 个跨区域只读副本支撑读密集业务，官方报告服务规模达每秒数百万次查询、覆盖 8 亿用户。工程措施包括迁移写密集负载、优化查询、连接池、缓存锁、多层限流及工作负载隔离，并严格约束表结构变更；文章报告生产可用性为 99.999%，级联复制当时仍在测试。

**阅读价值：**为大型读密集系统提供具体工程参考，可用于排查缓存失效风暴、连接耗尽、昂贵查询及单主库写入瓶颈。

**证据与限制：**结果来自特定生产环境的企业自报，不能直接推广至写密集负载；部分写入已迁往其他系统，超过百个副本的扩展设想尚未验证上线。

[原文](https://openai.com/index/scaling-postgresql)
