---
article_id: 1705da0de277b6027b77
source_content_hash: ca377db137b057205c6bc829710b53af86b8a98e7c5356611eb312f6ee367258
generated_at: '2026-11-16T11:11:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ca377db137b057205c6b
source_anchor: The first of our three-part series, which gives brief descriptions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:59+00:00'
  source_content_hash: ca377db137b057205c6bc829710b53af86b8a98e7c5356611eb312f6ee367258
  reading_scope: full_text
---

# DeepMind在ICML 2017的论文概览：第一部分

六篇论文涵盖：Synthetic Gradients解除网络更新对完整反向传播的依赖；并行多尺度自回归模型生成512×512图像并加速采样；另一项工作解释合成梯度的收敛条件及与反向传播模型的差异。其余研究给出有限时域MDP更紧的探索遗憾界，Video Pixel Networks预测Moving MNIST及最多18帧机械臂未来，并指出既有宽窄极小值定义不足以支持批大小与泛化的因果解释。

**阅读价值：**可用于定位异步训练、图像与视频生成、强化学习理论和深度网络泛化研究的问题设定、理论结论及基准。

**证据与限制：**这是作者摘要而非完整评审；理论保证依赖相应假设，实验结果限于所列任务。尖锐极小值论文只否定所提定义下的解释，并未解决全部泛化机制。

[原文](https://deepmind.google/blog/deepmind-papers-at-icml-2017-part-one)
