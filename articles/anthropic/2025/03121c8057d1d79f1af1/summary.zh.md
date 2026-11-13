---
article_id: 03121c8057d1d79f1af1
source_content_hash: 6357d41f0c10f58dc2f0afa851b31d892a09b6c323fa5633c0860a75575816d3
generated_at: '2026-11-13T07:30:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ffffc6a8186d
source_anchor: Now, when you set a cache breakpoint, Claude automatically reads from
  your longest previously cached prefix.
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic API降低token消耗的更新

文章介绍面向Claude 3.7 Sonnet的API效率更新：缓存读取token不再计入每分钟输入限额，缓存管理自动选择最长已缓存前缀，而输出限额保持不变。官方称当时测试版高效工具调用最高减少70%的输出token，早期用户平均减少14%。新增文本编辑工具支持局部修改，旨在降低文档和代码协作中的token消耗与延迟。

**阅读价值：**为重复使用长上下文、频繁工具调用和局部文本修改的应用提供优化方向，并帮助区分输入吞吐限制与输出token成本。

**证据与限制：**节省比例是官方上限或早期用户平均值，不能保证每个工作负载达到；模型支持、平台覆盖和beta请求方式均是当时状态。

[原文](https://claude.com/resources/articles/token-saving-updates)
