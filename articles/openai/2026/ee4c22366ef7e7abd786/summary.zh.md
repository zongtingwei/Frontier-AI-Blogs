---
article_id: ee4c22366ef7e7abd786
source_content_hash: 69755064572758ff57833d60c8a6e87275d8b1a2caa8ea64a0cf9e68d7eaf65a
generated_at: '2026-11-13T06:18:53+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dfe5d3fa72944f
source_anchor: reduced our overall global read p50 from roughly 120 ms to roughly
  10 ms
validation: schema, Chinese text, exact source anchor, source version
---

# 快速扩展在线存储以服务逾十亿 ChatGPT 用户（下篇）

文章回顾 Habitat 基于 Azure Cosmos DB 的扩容实践：从共享容器转向独立容器，再通过热点限流、请求优先级和改进的无服务器模式恢复默认共享，以平衡隔离与容量管理。团队与 Azure 联合改进故障切换和运维，并结合区域复制、基于变更数据捕获的缓存失效及 Rust 重写优化读取。官方报告全球读取中位延迟由约120毫秒降至约10毫秒，同时披露仍在开发的 EB 级存储方案。

**阅读价值：**为大型多租户存储提供可借鉴的故障模式与设计取舍，尤其涉及物理分区吞吐、热点隔离、跨区域缓存一致性和云厂商联合运维。

**证据与限制：**结果来自 OpenAI 特定规模和负载下的工程实践，部分能力由 Azure 专门协作开发；中位延迟改善不代表尾部延迟同等下降，EB 级方案当时尚在开发。

[原文](https://openai.com/index/scaling-storage-one-billion-users-part-two)
