---
article_id: 59f93ab4cdf50d0ef1a5
source_content_hash: 8e6a984116ccded1635681a711b34c732767b74e02aa04642272015a1f9c8a44
generated_at: '2026-11-16T11:51:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8e6a984116ccded16356
source_anchor: restricting access to CJIS-authorized and IRS-1075-authorized personnel
  within Google
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:46+00:00'
  source_content_hash: 8e6a984116ccded1635681a711b34c732767b74e02aa04642272015a1f9c8a44
  reading_scope: full_text
---

# Google Workspace Assured Controls 扩展访问管理控制与新增日志字段

博客介绍 Google Workspace Assured Controls 的 Access Management 更新：客户可设置策略将数据支持操作限制为 CJIS 和 IRS 1075 授权的 Google 人员，以支持相应合规要求；覆盖范围扩展到 Google Chat、Meet、Forms 和 Sites。Access Transparency 日志新增“Access Management Policy”和“On Behalf Of”字段，分别记录访问时验证的策略和访问目标用户。这些功能于 2022 年 3 月底前推出，Assured Controls 为 Enterprise Plus 客户的附加组件。

**阅读价值：**公共部门等受监管行业的管理员可据此了解如何用 Access Management 满足 CJIS 与 IRS 1075 合规要求，并利用新日志字段审计支持人员对数据的访问操作，无需迁移到单独的 GovCloud 环境。

**证据与限制：**该功能仅面向已购买 Assured Controls 附加组件的 Enterprise Plus 等特定版本客户，Essentials、Business 及多数 Education 和 legacy G Suite 版本不可用；博客为 2022 年官方更新公告，具体可用性以当时官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2022/03/expanded-access-management-controls.html)
