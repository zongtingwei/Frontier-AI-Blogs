---
article_id: 360568d876e5ca4d3b22
source_content_hash: 0458a5c14886fe94c46cc8fbefa34a0d7092516c7eb169ccf91d70eed4654bab
generated_at: '2026-11-16T11:09:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0458a5c14886fe94c46c
source_anchor: admins can now configure both Access Management and Access Approvals
  policies together in a single unified rule
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:02+00:00'
  source_content_hash: 0458a5c14886fe94c46cc8fbefa34a0d7092516c7eb169ccf91d70eed4654bab
  reading_scope: full_text
---

# Assured Controls 规则支持按分类标签配置 Access Management 与 Access Approvals

博客介绍 Admin Console 新增 Assured Controls 规则，管理员可在统一规则中同时配置 Access Management 和 Access Approvals 政策，并除 OU 和群组范围外，使用分类标签针对特定 Google Drive 文件生效。此前这两类政策只能在用户级别按 OU 或群组粗粒度应用。博客给出三种用途：结合 DLP 在检测到敏感内容时自动打标签并触发规则、用 EU/US Restricted 等区域标签限制跨国团队的支持人员范围、对 CJIS / IRS 1075 等受监管文件限制支持操作并要求明确批准。Access Approvals 规则适用于带 Assured Controls 或 Assured Controls Plus 加购的 Enterprise Plus 和 Frontline Plus 客户，Access Management 规则需 Assured Controls Plus。

**阅读价值：**管理员可据此按文件敏感度分层执行主权与合规控制，对最敏感文件启用最严格支持访问限制，同时保留一般业务数据的快速支持流程；可参考 DLP 自动打标签的端到端联动方案。

**证据与限制：**仅覆盖 Google Drive 文件；需要特定高阶版本与 Assured Controls 加购，不适用于普通版本客户。

[原文](https://workspaceupdates.googleblog.com/2026/10/configure-access-management-and-access-Approvals-policies-using-classification-labels-with-rules-in-Assured-Controls.html)
