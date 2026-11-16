---
article_id: f5d2df7eb42db375e059
source_content_hash: 425434cb0b35085501600be5116d0db4791d9aad5833a546397558cd5b5b6903
generated_at: '2026-11-16T11:12:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 425434cb0b3508550160
source_anchor: the correlation between our prediction and the simulation's ground
  truth is 96%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:10+00:00'
  source_content_hash: 425434cb0b35085501600be5116d0db4791d9aad5833a546397558cd5b5b6903
  reading_scope: full_text
---

# 用图神经网络模拟并理解玻璃动力学

研究把三维模拟玻璃中的粒子表示为节点，将两个粒子直径内的邻居连边，通过通常7次边和节点更新预测不同温度、时间尺度下的粒子迁移率。预测与模拟真值的相关性在很短时间尺度为96%，到玻璃弛豫时间仍为64%，较前最佳方法提高40%；逐层粒子壳扰动实验还显示，低温长期预测会利用更远邻域。

**阅读价值：**提供兼具置换不变性和局部关系结构的玻璃建模方法，并用网络敏感性分析估计粒子影响距离，为其他多体物理系统的预测与机制研究提供参考。

**证据与限制：**证据来自计算机模拟而非材料湿实验；模型得到的“机器学习关联长度”不能直接转为可测物理量，只能支持接近玻璃转变时空间关联增长的解释，尚未解决玻璃相变理论。

[原文](https://deepmind.google/blog/towards-understanding-glasses-with-graph-neural-networks)
