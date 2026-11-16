---
article_id: 097bd60d0619e123616c
source_content_hash: 5d00ca9adac5ec320cadf391fed9db6f5b6a3034f6b88c545dd37eadd9ef1604
generated_at: '2026-11-16T11:09:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5d00ca9adac5ec320cad
source_anchor: connects Adaptive from Workday (formerly known as Workday Adaptive
  Planning) directly
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:09+00:00'
  source_content_hash: 5d00ca9adac5ec320cadf391fed9db6f5b6a3034f6b88c545dd37eadd9ef1604
  reading_scope: full_text
---

# Workday for Google Sheets 插件连接 Adaptive 进行财务规划

博客介绍 Google Workspace Marketplace 新增 Workday for Google Sheets 插件，将 Adaptive from Workday（原名 Workday Adaptive Planning）直接接入 Sheets，省去手动导出 CSV。功能包括动态即席报表（拉取账户、维度、层级、版本和期间并可刷新）、可复用模板与滚动日期、层级展开与单元格钻取（Explore Cell 追溯底层数据），以及受管控的双向写回：在有效叶子层交叉点用标准公式编辑预算并可提交回 Adaptive，遵循既有访问规则并记录审计日志。

**阅读价值：**财务分析师可在 Sheets 内直接构建动态报表、做偏差分析并提交计划更新，缩短规划周期且不破坏数据完整性。

**证据与限制：**需 Workday 管理员在 Tenant Setup 和 Adaptive 权限集中配置，并需 Adaptive from Workday 许可证（对 Adaptive 客户不额外收费）；管理员需通过 Marketplace 安装；Rapid 与 Scheduled Release 域均已可用。

[原文](https://workspaceupdates.googleblog.com/2026/09/use-ai-to-supercharge-your-financial-analysis-with-Workday-for-Google-Sheets.html)
