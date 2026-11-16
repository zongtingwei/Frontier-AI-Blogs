---
article_id: 64ca5d85c0fd2491a26f
source_content_hash: 3dda4309be9b9da61eb60806709ae9903ab633960a271b511e7b247e1bf8b5c2
generated_at: '2026-11-16T11:06:37+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3dda4309be9b9da61eb6
source_anchor: achieves super-human performance in the ten hardest exploration Atari
  games
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:37+00:00'
  source_content_hash: 3dda4309be9b9da61eb60806709ae9903ab633960a271b511e7b247e1bf8b5c2
  reading_scope: full_text
---

# BYOL-Explore：基于自举预测的探索智能体

博客介绍 BYOL-Explore，一个好奇心驱动的探索智能体，灵感来自 BYOL。它通过预测自身未来的表征学习世界表征，并以表征层面的预测误差作为内在奖励训练探索策略，同时学习世界表征、动态和探索策略。在 DM-HARD-8 这组视觉复杂、难以探索的 3D 任务上，其在平均截断人类归一化分数 (CHNS) 上超过 RND 和 ICM；在十个最难探索的 Atari 游戏上达到超人类表现，且设计比 Agent57 和 Go-Explore 更简单。

**阅读价值：**可用于借鉴以表征预测误差作为内在奖励的简洁探索方案；博客称其单一网络可跨所有 DM-HARD-8 任务同时训练，无需人类专家演示即可取得进展，适合难探索任务研究参考。

**证据与限制：**结果为博客当时的自报评测，限于 DM-HARD-8 和特定 Atari 游戏子集；博客承认方法尚不适用于高度随机环境，需概率式世界模型才能扩展。

[原文](https://deepmind.google/blog/byol-explore-exploration-with-bootstrapped-prediction)
