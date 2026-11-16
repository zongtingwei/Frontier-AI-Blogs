---
article_id: 04754b43f0f413278728
source_content_hash: 168b41358621a47a847f34833f41191a437b99fd06aef6b637e5e9ac0d871b2a
generated_at: '2026-11-16T11:35:23+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 168b41358621a47a847f
source_anchor: Google Drive Inventory reporting now supports scheduling a daily export
  of your Drive data assets to BigQuery
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:21+00:00'
  source_content_hash: 168b41358621a47a847f34833f41191a437b99fd06aef6b637e5e9ac0d871b2a
  reading_scope: full_text
---

# Google Drive 资产清单支持每日导出至 BigQuery 公开测试

博客介绍 Drive Inventory reporting 在原有每周导出之外新增每日导出至 BigQuery，并以公开测试形式开放；管理员可分析数据分类、访问和使用情况，辅助识别安全风险与合规检查。功能当时默认关闭，可在网域层面启用，已配置每周导出的客户可在“Export Schedule”中改选 Daily，终端用户不受影响。

**阅读价值：**为管理员提供提高资产清单更新频率的配置方法，可用于更频繁地检查数据访问和分类变化。

**证据与限制：**须为 Google Cloud 项目配置结算，BigQuery 存储与查询产生费用；当时限 Enterprise Standard/Plus、Frontline Plus、Education Standard/Plus、Enterprise Essentials Plus 和 Cloud Identity Premium。原文未验证风险识别效果，也不保证合规结果；公开测试状态属于历史信息。

[原文](https://workspaceupdates.googleblog.com/2025/08/daily-exports-for-google-drive.html)
