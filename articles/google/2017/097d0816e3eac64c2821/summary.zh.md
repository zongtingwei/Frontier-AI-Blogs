---
article_id: 097d0816e3eac64c2821
source_content_hash: 0a1c890e6aa273e79dda9ddccf701c983d56cd8ad3cd4783674ba0718990a3c8
generated_at: '2026-11-16T12:52:53+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0a1c890e6aa273e79dda
source_anchor: Existing Realtime API client applications will continue to work normally
  until
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:53+00:00'
  source_content_hash: 0a1c890e6aa273e79dda9ddccf701c983d56cd8ad3cd4783674ba0718990a3c8
  reading_scope: full_text
---

# Google 宣布弃用 Realtime API 并给出具体停用时间表

G Suite 官方博客宣布弃用2013年推出的 Google Realtime API，转向 Cloud SQL、Firebase Realtime Database 和 Cloud Firestore 等存储方案。博客给出具体时间表：2017年11月28日起新项目无法使用该 API，2018年12月11日文档变为只读，2019年1月15日 API 关闭但保留 JSON 导出功能。

**阅读价值：**帮助使用 Realtime API 的开发者了解确切弃用时间节点，博客提供了迁移指南说明如何导出文档数据并导入 Cloud Firestore，可用于规划协作应用的存储迁移。

**证据与限制：**内容反映2017年的官方决定，所述 API 状态和替代方案为当时情况。替代方案并非 Realtime API 的直接对等物，迁移工作量需自行评估。

[原文](https://workspaceupdates.googleblog.com/2017/11/committed-to-storage-apis-retiring.html)
