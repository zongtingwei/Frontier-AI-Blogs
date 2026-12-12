---
article_id: 3410963ab5c6a7ce9514
source_content_hash: 035f77aa62d78d44417d1a6b1ee10dbe7dd44adc4038c0c7c31b7da7e7041203
generated_at: '2026-12-12T02:41:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 035f77aa62d78d44417d
source_anchor: Runs are deleted based on your chat retention period, or your retention
  period for all data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:36+00:00'
  source_content_hash: 035f77aa62d78d44417d1a6b1ee10dbe7dd44adc4038c0c7c31b7da7e7041203
  reading_scope: full_text
---

# 自定义数据保留期覆盖多数 Cowork 定时任务运行

博客介绍，Enterprise 套餐的自定义数据保留期当时已覆盖多数 Claude Cowork 定时任务运行；按聊天保留期删除，若全数据保留期更短则采用后者。每次运行自最后活动起计，期满后与 transcript 和工作区文件一并永久删除，所有者可组织设置中配置。

**阅读价值：**便于企业将定时任务产物纳入既有数据治理和自动删除策略，并明确保留期的起算点与管理员配置入口。

**证据与限制：**覆盖的是多数而非全部运行；具体删除范围须查帮助中心，且仅说明 Enterprise 套餐。

[原文](https://claude.com/changelog/retention-covers-scheduled-task-runs)
