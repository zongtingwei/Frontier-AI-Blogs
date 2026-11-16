---
article_id: 795d47dfffd490f69f81
source_content_hash: 4bb81a9088b229cdea59368793bf9d90e942be6cb7cf1f100372045f8497f8c7
generated_at: '2026-11-16T11:27:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4bb81a9088b229cdea59
source_anchor: we’ve combined differential privacy and federated learning to train
  the models that allow for next word prediction
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:40+00:00'
  source_content_hash: 4bb81a9088b229cdea59368793bf9d90e942be6cb7cf1f100372045f8497f8c7
  reading_scope: full_text
---

# Google 介绍应用内安全警报与隐私控制更新

博客介绍当时计划推出的 Google 应用内严重账号风险警报，以及可通过语音开启、不会将该模式下的交互保存至账号的 Assistant 访客模式。官方报告，2015 年采用 Android 安全通知后，一小时内响应通知的人数较邮件通知增加至20倍；文章还介绍位置记录编辑、搜索中的隐私设置入口，以及 Android 11 中结合差分隐私与联邦学习训练 Gboard 下一词预测模型的做法。

**阅读价值：**可供设计账号风险提醒、共享设备隐私模式及端侧输入功能时参考，尤其有助于比较通知入口与数据保存控制的设计。

**证据与限制：**功能发布涉及当时的有限推出及后续计划，不代表当前可用性；通知响应数据为官方报告，文章未提供样本、评估方法或攻击减少的证据。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/how-we-keep-you-safe-online-every-day)
