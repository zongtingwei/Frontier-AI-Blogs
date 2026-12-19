---
article_id: 4e33c3e8216e3e5b8a48
source_content_hash: fc9a71d082a7fa0f17cd8b71cff708cd6cc0b79aa8dfc8f130cde7eb578e22fa
generated_at: '2026-12-19T06:33:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc9a71d082a7fa0f17cd
source_anchor: Trained on 70,000 hours of IDM-labeled online video, our behavioral
  cloning model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:17+00:00'
  source_content_hash: fc9a71d082a7fa0f17cd8b71cff708cd6cc0b79aa8dfc8f130cde7eb578e22fa
  reading_scope: full_text
---

# OpenAI 介绍用视频预训练（VPT）让神经网络学会玩 Minecraft

OpenAI 提出半监督模仿学习方法 Video PreTraining（VPT）：先用少量带键盘和鼠标动作标注的承包商数据训练逆动力学模型（IDM），再用其标注 70,000 小时的网络视频进行行为克隆。所得 VPT 基础模型学会砍树、合成木板和工作台等技能，行为克隆微调后能制作木制和石制工具；再经强化学习微调，模型可在 10 分钟回合中 2.5% 的情况下合成钻石镐，这是首次有计算机智能体在 Minecraft 中合成钻石工具，该任务熟练人类平均需超过 20 分钟（24,000 次操作）。

**阅读价值：**了解如何用 IDM 标注无标签视频以构建大规模行为先验，以及行为克隆与强化学习微调相结合的完整流程；官方同时开源了承包商数据、Minecraft 环境、模型代码和权重，可用于复现研究或参与 MineRL NeurIPS 竞赛。

**证据与限制：**结果仅在 Minecraft 中验证，其他领域（如计算机操作）只是作者基于开放性和原生人类界面的类比推测；钻石镐合成成功率为 2.5%，距稳定掌握尚远；该博客介绍的是当时（2022 年）的模型与开源资源。

[原文](https://openai.com/index/vpt)
