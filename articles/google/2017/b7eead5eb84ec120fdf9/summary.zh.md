---
article_id: b7eead5eb84ec120fdf9
source_content_hash: f15754655fdd2545952603ea45652aaf5f36cba89534e63695806a2ba9034ce0
generated_at: '2026-11-16T11:05:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f15754655fdd25459526
source_anchor: the hippocampus represents every situation - or state - in terms of
  the future states which it predicts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  source_content_hash: f15754655fdd2545952603ea45652aaf5f36cba89534e63695806a2ba9034ce0
  reading_scope: full_text
---

# 海马体作为预测地图：用successor representation解释学习与记忆

博客介绍DeepMind发表于Nature Neuroscience的论文，提出海马体通过“预测地图”（successor representation）以未来状态来表示当前状态，从而紧凑地总结未来事件。该算法将model-based方法的灵活性与model-free方法的计算效率结合：奖励预期与状态预期分离，环境奖励变化时可快速适应而无需昂贵模拟。

**阅读价值：**帮助读者理解强化学习中successor representation的计算原理及其与海马体place细胞等神经科学发现的对应关系，可作为研究model-based与model-free学习结合方向的入门材料。

**证据与限制：**属于理论性观点，博客说明尚待进一步实验检验；作者也指出大脑可能同时协调多种学习方式，该模型只是其中一种解释，不代表已获证实。

[原文](https://deepmind.google/blog/the-hippocampus-as-a-predictive-map)
