---
article_id: 99e102be9e17c77773d2
source_content_hash: e22b4aee24a1507b35e58db911ff008c6856580f2d3205b6d8d4571ade5e25ad
generated_at: '2026-12-19T06:33:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e22b4aee24a1507b35e5
source_anchor: we randomly vary colors, textures, lighting conditions, and camera
  settings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:43+00:00'
  source_content_hash: e22b4aee24a1507b35e58db911ff008c6856580f2d3205b6d8d4571ade5e25ad
  reading_scope: full_text
---

# OpenAI介绍完全在模拟中训练并部署到实体机器人的Spam检测系统

OpenAI官方博客介绍了一个仅在仿真环境中训练、部署到实体机械臂上的Spam罐头检测系统。方法采用domain randomization：在模拟场景中随机变化颜色、纹理、光照和相机设置，生成足够多样的数据，使基于VGG16架构的神经网络能在真实图像中预测Spam的精确3D位置。该网络在真实环境中可检测随机摆放、从未见过的干扰物品中的Spam。

**阅读价值：**展示了domain randomization在杂乱场景中实现sim-to-real迁移的具体做法，对研究模拟数据训练机器人感知系统的读者有直接参考意义，可复现其随机化训练思路。

**证据与限制：**任务仅限检测单一物品（YCB数据集的Spam模型），范围窄；博客未报告量化检测精度或成功率数据；扩展到检测phishing等仅列为未来计划，未有结果。

[原文](https://openai.com/index/spam-detection-in-the-physical-world)
