---
article_id: 69fbec9981f84b435a9d
source_content_hash: f6994cd450f0543a329a8c9cc43ea53fb496709acec3065999767b68b70d5e5f
generated_at: '2026-12-01T04:38:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f6994cd450f0543a329a
source_anchor: uses about 70% less CPU per request and cuts median time to first token
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:07+00:00'
  source_content_hash: f6994cd450f0543a329a8c9cc43ea53fb496709acec3065999767b68b70d5e5f
  reading_scope: full_text
---

# Anthropic 将 Messages API 从 Python 迁移到 Rust 的验证方法

博客介绍 Anthropic 将 Messages API 从 Python 迁移到 Rust 的过程：核心难点不在生成代码，而在验证新系统与生产系统行为一致。由于测试套件不完整、测试与 Python 实现耦合、Claude 输出不确定且不能读取用户请求，团队把生产系统本身当作验证器，通过影子运行、逐步检查点和差异指纹定位差异，并构建内环（沙箱快速验证）、外环（生产流量验证）和记忆环三层验证循环，让 Claude agent 自动修复差异。官方报告迁移后每请求 CPU 使用降低约 70%，中位首 token 时间缩短约 20%，未停服且未冻结功能开发。

**阅读价值：**展示了在无法完全用测试覆盖的大型在线系统中迁移代码时，如何设计影子对比、检查点定位和差异指纹等验证信号，以及如何组织人机协作的多层验证循环；对计划做大规模系统重写或让 agent 参与生产代码维护的团队有具体工程参考价值。

**证据与限制：**数据为 Anthropic 自报的迁移结果，适用于其 Messages API 这一特定高流量推理服务；70% CPU 降低等数字为官方报告口径，未提供独立审计。该方案依赖将模型调用一次后重放输出、以及按差异形状（而非内容）比对以保护隐私等前提，未必适用于确定性服务或可读取流量的场景；文中 agent 修复需人工 PR 审查把关，不能视为全自动可靠流程。

[原文](https://www.anthropic.com/research/migrating-api-to-rust)
