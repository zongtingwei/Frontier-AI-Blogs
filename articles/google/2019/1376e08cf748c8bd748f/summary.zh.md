---
article_id: 1376e08cf748c8bd748f
source_content_hash: ecaf9e2318521fc0af606564820a82e8e965fdcf17d54b4962462c8e8dffaadf
generated_at: '2026-11-16T12:53:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ecaf9e2318521fc0af60
source_anchor: anomalous alert activity for Google Drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:04+00:00'
  source_content_hash: ecaf9e2318521fc0af606564820a82e8e965fdcf17d54b4962462c8e8dffaadf
  reading_scope: full_text
---

# G Suite 警报中心异常检测 beta：Google Drive 数据外泄风险提醒

博客介绍 G Suite 警报中心推出 Google Drive 异常活动检测 beta（2019年9月25日更新：该 beta 已关闭，不再接受新申请）。机器学习模型分析 Drive 内安全信号，在外部共享或下载行为异常时提醒管理员潜在数据外泄风险，新增 Drive External Sharing Anomalous Activity 和 Drive Download Anomalous Activity 两类警报。警报中心与安全中心调查工具集成，可直接启动处置。

**阅读价值：**管理员可据此了解该功能当时覆盖的警报类型与可用版本，评估是否用于发现异常外部共享和下载行为。

**证据与限制：**仅面向 G Suite Enterprise 和 G Suite Enterprise for Education，Basic、Business、G Suite for Education 及非营利版不可用；仅管理员受影响；该 beta 已于2019年9月25日关闭。

[原文](https://workspaceupdates.googleblog.com/2019/07/anomaly-detection-gsuite.html)
