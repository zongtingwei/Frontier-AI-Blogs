# BYOL-Explore：基于自举预测的探索智能体

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-20

博客介绍 BYOL-Explore，一个好奇心驱动的探索智能体，灵感来自 BYOL。它通过预测自身未来的表征学习世界表征，并以表征层面的预测误差作为内在奖励训练探索策略，同时学习世界表征、动态和探索策略。在 DM-HARD-8 这组视觉复杂、难以探索的 3D 任务上，其在平均截断人类归一化分数 (CHNS) 上超过 RND 和 ICM；在十个最难探索的 Atari 游戏上达到超人类表现，且设计比 Agent57 和 Go-Explore 更简单。

### 用途

可用于借鉴以表征预测误差作为内在奖励的简洁探索方案；博客称其单一网络可跨所有 DM-HARD-8 任务同时训练，无需人类专家演示即可取得进展，适合难探索任务研究参考。

### 证据与限制

结果为博客当时的自报评测，限于 DM-HARD-8 和特定 Atari 游戏子集；博客承认方法尚不适用于高度随机环境，需概率式世界模型才能扩展。

[原文](https://deepmind.google/blog/byol-explore-exploration-with-bootstrapped-prediction)
