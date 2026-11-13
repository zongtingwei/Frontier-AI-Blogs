---
article_id: afb3f994b65f5b7d43a7
source_content_hash: ec05b9c375a409d46c6a05762eabee0badeaad70434aa491b169a8f3b4909200
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: After this training phase, the learned policy works on the real robot
  without any fine-tuning.
validation: schema, Chinese text, exact source anchor, source version
---

# 学习灵巧操作：Dactyl 从模拟迁移到实体机械手

文章介绍 Dactyl 在随机化物理与视觉条件的模拟环境中训练，再无需现实微调地控制实体机械手旋转物体。系统结合指尖位置、三台RGB相机及独立的视觉与控制网络；方块实验中，随机化加视觉估计取得连续成功次数中位数11.5，运动追踪条件下为13，而未随机化的运动追踪版本为0，支持该任务中的模拟到现实迁移。

**阅读价值：**为机器人研究提供域随机化、感知与控制分离、记忆网络和硬件时序排错的具体参考，并展示通过实体实验检验迁移效果的方法。

**证据与限制：**验证集中于特定机械手和物体重定向任务，球体表现较弱；新棱柱使用重新训练的策略，不能解读为同一策略直接泛化到任意物体。

[原文](https://openai.com/index/learning-dexterity)
