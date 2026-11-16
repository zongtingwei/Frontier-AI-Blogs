---
article_id: 9f4da4e97ee2754d5306
source_content_hash: 432fc7350e47a4b0ed987fa60ac5b224954ba12e19514ef7be6aa4beaa77c04a
generated_at: '2026-11-16T13:05:11+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 432fc7350e47a4b0ed98
source_anchor: GR-RL 发布：突破 VLA 精细操作瓶颈，首次实现真机强化学习穿鞋带
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:11+00:00'
  source_content_hash: 432fc7350e47a4b0ed987fa60ac5b224954ba12e19514ef7be6aa4beaa77c04a
  reading_scope: full_text
---

# GR-RL通过真机强化学习提升VLA穿鞋带能力

字节跳动Seed发布GR-RL，用离线数据筛选、镜像增强和在线真机强化学习训练VLA模型完成整只鞋连续穿鞋带。博客报告在ByteMini-v2上，GR-3模仿学习基线成功率为45.7%，数据过滤后为61.6%，加入增强后为72.7%，约150条真机轨迹在线探索后达到83.3%；模型还表现出失误重试和主动调整摆放的行为。

**阅读价值：**可作为柔性物体、高精度长时程机器人操作的训练案例，参考Critic价值筛选、反事实失败样本、隐空间探索和双缓冲池设计。

**证据与限制：**成功率和“首次”等表述来自官方博客，实验仅涉及ByteMini-v2的穿鞋带任务和特定观测、奖励设置，不能推断到其他机器人或任务。文章同时指出在线强化学习存在行为偏移、稀疏噪声奖励和信用分配困难，结果不等于通用能力或临床效果。

[原文](https://seed.bytedance.com/zh/blog/gr-rl-%E5%8F%91%E5%B8%83-%E7%AA%81%E7%A0%B4-vla-%E7%B2%BE%E7%BB%86%E6%93%8D%E4%BD%9C%E7%93%B6%E9%A2%88-%E9%A6%96%E6%AC%A1%E5%AE%9E%E7%8E%B0%E7%9C%9F%E6%9C%BA%E5%BC%BA%E5%8C%96%E5%AD%A6%E4%B9%A0%E7%A9%BF%E9%9E%8B%E5%B8%A6)
