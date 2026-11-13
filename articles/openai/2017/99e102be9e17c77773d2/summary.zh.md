---
article_id: 99e102be9e17c77773d2
source_content_hash: 386088b84a9b24241a39ccce8445ddfad25b6ed966f97a8a239d41827881f8ed
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: we randomly vary colors, textures, lighting conditions, and camera
  settings in simulated scenes.
validation: schema, Chinese text, exact source anchor, source version
---

# 物理世界中的 Spam 午餐肉罐头检测

文章以实体 Spam 午餐肉罐头检测为例，介绍仅用仿真图像训练视觉模型、再部署到真实机器人的方法。研究通过随机改变场景颜色、纹理、照明和相机设置，使基于 VGG16 的网络学习预测罐头的三维位置。官方报告，模型可在真实图像中检测目标，即使周围存在训练时未见过、随机摆放的干扰物，也能进行识别。

**阅读价值：**为低成本构建机器人视觉训练数据提供域随机化案例，说明仿真场景多样性可用于支持杂乱真实场景中的目标定位。

**证据与限制：**这里的 Spam 指实体罐头，不能视为垃圾邮件检测结果；文章未提供定位误差、成功率或广泛物体类别上的验证。

[原文](https://openai.com/index/spam-detection-in-the-physical-world)
