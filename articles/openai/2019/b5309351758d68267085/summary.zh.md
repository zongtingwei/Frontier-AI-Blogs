---
article_id: b5309351758d68267085
source_content_hash: 71bf20deef1fad36f56fd43fd7c19414641298dbf9b1ec4d885e2f65421c0e78
generated_at: '2026-12-13T13:20:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 71bf20deef1fad36f56f
source_anchor: 'Neural MMO: A Massively Multiagent Game Environment'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:20:55+00:00'
  source_content_hash: 71bf20deef1fad36f56fd43fd7c19414641298dbf9b1ec4d885e2f65421c0e78
  reading_scope: full_text
---

# Neural MMO：用于训练与评估智能体的大规模多智能体游戏环境技术报告

报告介绍 Neural MMO 平台：以 MMORPG 为蓝本，在 Perlin 噪声分形程序生成的瓦片地图上构建觅食与战斗系统，支持大量且数量可变的持久化智能体，每存活一个时间步获得奖励 1。智能体观察 15x15 局部地图裁剪，使用小型全连接网络（约 50-100k 参数）加策略梯度、Adam（lr=1e-3）、折扣因子 0.99 训练。每个实验使用 100 个世界，训练时每实验最多测试了在 100 个 CPU 核心上 1 周内运行多达 1 亿条智能体轨迹（寿命）。锦标赛实验显示训练人口越大（并发智能体上限 16/32/64/128），探索越充分、策略越鲁棒；权重不共享的物种数越多，生态位分化越明显，不同种群趋向占据地图不同区域。带战斗训练的种群在锦标赛中全面胜过仅觅食训练的种群。平台承诺完整开源，含 3D 客户端与可视化工具。

**阅读价值：**为大规模多智能体强化学习研究提供一个持久化、程序生成、可配置的开源环境基线；其人口规模与生态位分化实验可作为设计多智能体竞争环境和锦标赛式评估方法的参考，附带的 Gym 封装与原生 API 便于复现实验。

**证据与限制：**结果基于作者自设的简化瓦片环境与小型全连接网络，结论限于该平台的觅食/战斗设定；环境机制参数需人工平衡调优，生态位形成依赖环境随机化且在部分设定下视觉较杂乱；报告未提供与外部基准的对比，锦标赛评估属自建协议。

[原文](https://arxiv.org/pdf/1903.00784)
