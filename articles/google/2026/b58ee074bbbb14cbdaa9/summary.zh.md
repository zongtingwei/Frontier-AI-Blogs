---
article_id: b58ee074bbbb14cbdaa9
source_content_hash: dde4e5c0f2cb1f492591afc7aefb280f4c0369824c96a191e377d9a8680aa000
generated_at: '2026-11-16T12:48:49+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: dde4e5c0f2cb1f492591
source_anchor: we realized the information we wanted to organize didn't even exist.
  So we decided to design a novel satellite constellation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:48+00:00'
  source_content_hash: dde4e5c0f2cb1f492591afc7aefb280f4c0369824c96a191e377d9a8680aa000
  reading_scope: full_text
---

# 与科学家对话：FireSat 如何用 AI 从太空探测小型野火

博客为 Google Research 气候与能源研究组负责人 Chris Van Arsdale 的访谈，介绍 FireSat 卫星星座的野火早期探测方案。团队放弃单个高分辨率大卫星方案，选择用大量低成本卫星配合机器学习弥补精度差异；目标探测下限为 25 平方米（5x5 米）火点。AI 模型初期通过飞越受控烧除采集基线数据，再借助加州上空拍摄场景随时间的变化区分真火与烟囱、烧烤架等误报源。星座部署完成后每 20 分钟拍摄一次地球，并建立哪些火点会演变为大型野火的地面真值记录。

**阅读价值：**了解野火早期探测技术路线（低成本星座+ML）、AI 区分真假火点的训练方法和数据集目标；对火灾机构、城市规划者（如火障选址）具有参考意义。

**证据与限制：**文章为访谈性质的科普内容，属研究愿景和参考价值：全面运行能力预计约 2030 年达成（约 50 颗卫星），未来两年目标是每小时完成一次全球成像；20 分钟全球重访等均为规划目标而非当前能力。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-research/wildfire-tracking-ai)
