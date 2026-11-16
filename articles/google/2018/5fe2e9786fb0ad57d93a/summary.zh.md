---
article_id: 5fe2e9786fb0ad57d93a
source_content_hash: 76ea0baac073e14df009fb1f149db1aa10d0aa0fbac0778038b22d7facd8bf33
generated_at: '2026-11-16T11:12:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 76ea0baac073e14df009
source_anchor: But this time we’re deploying techniques that run on the compute power
  of a single mobile device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:32+00:00'
  source_content_hash: 76ea0baac073e14df009fb1f149db1aa10d0aa0fbac0778038b22d7facd8bf33
  reading_scope: full_text
---

# DeepMind与Android合作开发自适应电池和亮度

博客介绍DeepMind for Google与Android当时合作开发的两项Android P功能，均计划在单台移动设备上运行。Adaptive Battery用深度卷积神经网络预测未来数小时的应用使用，以减少不必要的后台耗电；Adaptive Brightness学习用户在不同环境光下的亮度偏好并自动调节。内部测试分别显示后台活动显著减少，以及相当比例用户减少了手动亮度调整。

**阅读价值：**可用于理解端侧机器学习如何转化为系统资源管理和个性化交互功能，并参考两项功能的预测目标与实现思路。

**证据与限制：**两项功能当时仅宣布计划于当年稍晚提供；效果仅来自未给出具体数值、样本或测试条件的内部测试，不能据此推断所有设备的节电幅度。

[原文](https://deepmind.google/blog/deepmind-meet-android)
