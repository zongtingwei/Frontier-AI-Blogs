---
article_id: ff44501d216cdf266561
source_content_hash: 91307e4d195d3b27ce6b6c50c2111acbb04be36bb929228d6b5ddd85e561dc88
generated_at: '2026-12-13T12:33:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 91307e4d195d3b27ce6b
source_anchor: In May 2026, Anthropic averaged around 2,500 code changes merged per
  day
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:27+00:00'
  source_content_hash: 91307e4d195d3b27ce6b6c50c2111acbb04be36bb929228d6b5ddd85e561dc88
  reading_scope: full_text
---

# Anthropic 自研版本控制系统 Scion 应对 agent 规模代码增长

博客介绍 Anthropic 因 Claude 自动化写代码导致代码合并量从每天约 2,500 次增至 30,000 次以上，git 镜像与快照方案难以支撑，遂用五个月将 monorepo 迁移到自研的集中式版本控制系统 Scion，并配套代码评审工具 Antique 等组件。Scion 围绕客户端始终在线、服务端集中处理提交与合并、按需稀疏/虚拟化检出等原则设计，服务器缓存命中率超 99%，基础设施 CPU 与内存占用比原 git 镜像架构小 200 倍，CI 检出速度提升两个数量级并节省 25% CPU 容量。团队七人在合并量增长 10 倍的同时完成迁移，并总结了 Claude 参与编码、优化与运维（如组件健康监控的 superfan）的经验。

**阅读价值：**为评估 agent 大规模写代码对版本控制、CI 等开发基础设施的压力提供了具体案例与设计原则，其中的服务端查询 API、稀疏与虚拟化检出、无锁增量提交等思路可供构建或改造大规模 monorepo 工具参考；博客也给出了在不脱离 git 模型下改进 git 服务端架构的建议。

**证据与限制：**博客介绍的是 Anthropic 当时面向超大规模 monorepo（主分支历史近 100 GB、每天数千万次检出）的内部系统，官方明确表示 Scion 不适合作为 git 的通用替代，其配套组件高度定制、难以对外提供；效率与性能数据均为 Anthropic 自报，基于其独特的工作负载与 Claude 使用成本，其他组织难以直接复现。

[原文](https://www.anthropic.com/research/redesigning-source-control)
