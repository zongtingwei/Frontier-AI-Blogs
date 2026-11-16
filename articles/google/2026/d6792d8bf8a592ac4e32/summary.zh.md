---
article_id: d6792d8bf8a592ac4e32
source_content_hash: ac8c9b4aa9a1fe5ce890d86edec30ae10495f819afe069106f7b125293acb6a2
generated_at: '2026-11-16T11:09:34+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ac8c9b4aa9a1fe5ce890
source_anchor: automatically consolidating direct permissions, group memberships,
  and public links into clear signals
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:34+00:00'
  source_content_hash: ac8c9b4aa9a1fe5ce890d86edec30ae10495f819afe069106f7b125293acb6a2
  reading_scope: full_text
---

# Drive Inventory Reporting 增强外部共享洞察字段

博客介绍 BigQuery 中的 Drive Inventory Reporting 新增外部共享字段，自动将直接权限、组成员关系和公开链接整合为清晰信号，管理员可区分人类用户、服务账号和已发布到网络的文件，并与 DLP 元数据交叉比对以优先处理高风险数据。功能默认关闭，需在管理控制台开启。

**阅读价值：**管理员可快速识别 Drive 环境中的外部暴露面并排序整改优先级，无需手工解析复杂的权限结构。

**证据与限制：**仅限 Enterprise Standard/Plus、Education Standard/Plus、Frontline Plus、Enterprise Essentials Plus 和 Cloud Identity Premium；对大型 Google 群组，开启计算可能延长处理时间并影响报告交付排期。

[原文](https://workspaceupdates.googleblog.com/2026/08/enhanced-external-sharing-insights-now-available-in-Drive-Inventory-Reporting.html)
