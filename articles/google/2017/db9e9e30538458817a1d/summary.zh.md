---
article_id: db9e9e30538458817a1d
source_content_hash: f2214c4b2f5b3131fa50e4fe0221db657db9fcba890e9f423830bbb8749d794a
generated_at: '2026-11-16T12:56:17+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f2214c4b2f5b3131fa50
source_anchor: has been in production for over two years and routes 20 percent
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:16+00:00'
  source_content_hash: f2214c4b2f5b3131fa50e4fe0221db657db9fcba890e9f423830bbb8749d794a
  reading_scope: full_text
---

# Espresso：将 SDN 扩展到公共互联网的对等边缘架构

博客介绍 Google 在 Open Networking Summit 上发布的 Espresso，即 SDN 战略的第四支柱，将对等边缘的网络控制延伸到公共互联网。当时 Espresso 已投产两年多，承载 Google 总流量的 20% 并持续增长；它根据端到端性能实时选择服务用户的接入点，并将流量管理逻辑从单个路由器中分离为分布式系统。

**阅读价值：**说明 Espresso 动态选路和集中控制的两个核心创新，可帮助网络工程师理解大型 peering 边缘架构设计思路，以及其与 Jupiter、B4、Andromeda 构成的 SDN 体系。

**证据与限制：**性能与可用性提升为 Google 自述，基于博客发表时的生产数据；文中的指标与架构描述反映当时状态，不构成当前能力承诺。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/making-google-cloud-faster-more-available-and-cost-effective-extending-sdn-public-internet-espresso)
