---
article_id: 9f4da4e97ee2754d5306
source_content_hash: 2eb8f78055a0cc0517e700414f5ca3ef1c614d77948de500edf941e839be4b22
generated_at: '2026-12-17T05:37:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2eb8f78055a0cc0517e7
source_anchor: 相较前作监督学习模型 GR-3，GR-RL 在穿鞋带任务上将成功率从 45.7% 提升至 83.3%，减少了近 70% 的失败情况。
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:33+00:00'
  source_content_hash: 2eb8f78055a0cc0517e700414f5ca3ef1c614d77948de500edf941e839be4b22
  reading_scope: full_text
---

# GR-RL 用真机强化学习提升 VLA 穿鞋带成功率

GR-RL 针对模仿学习中的次优演示与训练、推理动作错位，在 VLA 上加入 Critic Transformer，依次进行离线数据过滤、双臂镜像数据增强和在线导向强化学习。官方实验报告显示，在 ByteMini-v2 穿整只鞋鞋带任务中，成功率由 GR-3 的 45.7% 经 61.6%、72.7% 提升至 83.3%，在线阶段约使用 150 条真机轨迹，并观察到滑落后重试和调整初始摆放的行为。

**阅读价值：**其反事实失败轨迹构造、Q 值片段过滤、隐空间噪声探索及双缓冲池设计，为长时程、毫米级精度和柔性物体操作提供了可复现的研究参考；稀疏奖励与三视角观测设置也便于理解实验条件。

**证据与限制：**结果来自团队在单一机器人和特定穿鞋带任务上的真机实验，不能外推到其他机器人、家庭任务或通用操作能力。团队明确指出在线阶段仍有行为偏移和不稳定，轻量噪声预测器容量及隐空间信用分配可能是原因；将经验蒸馏回基础 VLA 仅是后续设想。

[原文](https://seed.bytedance.com/zh/blog/gr-rl-%E5%8F%91%E5%B8%83-%E7%AA%81%E7%A0%B4-vla-%E7%B2%BE%E7%BB%86%E6%93%8D%E4%BD%9C%E7%93%B6%E9%A2%88-%E9%A6%96%E6%AC%A1%E5%AE%9E%E7%8E%B0%E7%9C%9F%E6%9C%BA%E5%BC%BA%E5%8C%96%E5%AD%A6%E4%B9%A0%E7%A9%BF%E9%9E%8B%E5%B8%A6)
