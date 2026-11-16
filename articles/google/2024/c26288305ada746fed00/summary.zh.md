---
article_id: c26288305ada746fed00
source_content_hash: f68badc569c3bdb6fa7ce7926629759166045acc34349aa89c2e4cf97f84249f
generated_at: '2026-11-16T15:43:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f68badc569c3bdb6fa7c
source_anchor: Sparse autoencoders (SAEs) are an unsupervised method for learning
  a sparse decomposition of a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:41+00:00'
  source_content_hash: f68badc569c3bdb6fa7ce7926629759166045acc34349aa89c2e4cf97f84249f
  reading_scope: full_text
---

# Gemma Scope：面向 Gemma 2 的开源 JumpReLU 稀疏自编码器套件技术报告

报告介绍 Google DeepMind 训练并开源的 Gemma Scope：一组在 Gemma 2 2B 和 9B 预训练模型的每一层、每个子层（注意力输出、MLP 输出、post-MLP 残差流）上训练的 JumpReLU 稀疏自编码器（SAE），并为 27B 模型的部分层以及 9B IT 模型训练了 SAE。主版本含 400 多个 SAE，总计超过 3000 万个学习到的 latent，每个 SAE 在 4B-16B token 上训练，总计算量约为 GPT-3 训练计算的 20%，权重以 CC-BY-4.0 许可在 HuggingFace 发布。训练使用 L0 正则和直通估计器训练阈值参数，ε=0.001、学习率 7×10⁻⁵；为支撑高吞吐数据读取，构建了共享服务器缓冲与分布式磁盘读取管线。评测用 delta LM loss 和 FVU 衡量稀疏性-保真度权衡：残差流 SAE 的 delta loss 一致高于 MLP 和注意力 SAE；131K 宽度以上更宽的 SAE 重建更好但存在特征分裂迹象；注意力 SAE 重建损失随序列位置上升，MLP SAE 在第 10 个 token 左右达峰。报告还发现基座模型 SAE 对 IT 模型激活的重建损失增量接近 IT SAE，在 The Pile 各子集中数学数据表现最好、Europarl 最差，bfloat16 推理对性能影响可忽略，并列出了可用于 SAE 修正、电路分析等方向的开放问题清单。

**阅读价值：**研究者可直接下载开源 SAE 权重，对 Gemma 2 2B/9B/27B 做机制可解释性研究，如电路分析、特征词典对照、SAE 宽度与稀疏性研究；报告中的训练细节、基础设施方案和开放问题列表也可作为训练与评估 SAE 的工程与方法参考；Neuronpedia 提供交互式演示便于快速探索 latent。

**证据与限制：**SAE 质量评估基于与训练数据同分布（Gemma 1 预训练分布）的 2,048 条长度 1,024 的序列，社区尚无公认的 SAE 质量指标；27B 模型仅覆盖部分层，宽度组合不全；IT 模型仅训练了 9B 的部分残差流 SAE；FVU 与 delta loss 结论不完全一致；报告声明 SAE 可解释性结论（如特征分裂、latent 解释性对比）为参考性研究发现，不能直接等同于模型真实内部特征的因果证明。

[原文](https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)
