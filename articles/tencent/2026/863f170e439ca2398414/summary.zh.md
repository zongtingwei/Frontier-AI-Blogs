---
article_id: 863f170e439ca2398414
source_content_hash: cbacf9f9cfcd9acebb884505d7b06d8877a8226027885dd80e532e74ebee8569
generated_at: '2026-11-16T07:27:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cbacf9f9cfcd9acebb88
source_anchor: GradLoc reveals that anomalies stem from semantically coherent tokens
  with pathological numerical properties
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:23+00:00'
  source_content_hash: cbacf9f9cfcd9acebb884505d7b06d8877a8226027885dd80e532e74ebee8569
  reading_scope: full_text
---

# GradLoc：用 token 级梯度诊断与层级裁剪稳定 RLVR 训练

腾讯混元博客介绍 RLVR 训练中梯度尖峰导致崩溃的问题，并提出分布式二分搜索工具 GradLoc，以 O(log N) 复杂度将全局梯度尖峰定位到具体 token。诊断发现两类异常：Type A 为训练-推理不一致（token 级或序列级 IS 比率偏离 1，可用 TokenClip、SeqClip 缓解）；Type B 为新发现的层级梯度异质性——IS 比率接近 1 的 token 仍在少数浅层出现梯度爆炸。博客据此提出 LayerClip，按各层 EMA/滑动平均统计量做层级自适应裁剪，避免全局裁剪抑制健康层；在 Qwen3-4B-Instruct 实验中逐级应用三类方法使训练更稳定，并提供定位成功率的理论分析（模型维度远大于批内 token 数时高维二分搜索有效）。

**阅读价值：**对做 RLVR/GRPO 大模型强化学习训练的工程与研究团队有直接参考价值：可借鉴 GradLoc 的四阶段定位流程、按聚合规模自适应的阈值推导，以及 LayerClip 的层级裁剪实现思路；代码仓库 Tencent-Hunyuan/GradLoc 可直接复用；博客将 TIS、ICEPOP、SeqClip 统一到一个广义目标函数形式，便于对比各裁剪策略。

**证据与限制：**实验主要基于 Qwen3-4B-Instruct 及 GRPO 目标，博客给出的训练稳定性与性能提升属于官方自报结果，未覆盖其他模型规模与算法组合；Type B 异质的成因仅为假设（如数据陈旧放大或注意力头瞬态不稳定），LayerClip 只缓解症状而非根因；理论定理依赖高斯梯度假设，实际训练中未必成立。

[原文](https://hunyuan.tencent.com/blog/100015)
