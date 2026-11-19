---
article_id: dc38574c9239e754dbb3
source_content_hash: 5a51a272fa9fd0e09a959f566e20009586b726eef993b2b8e762197f34c59ee8
generated_at: '2026-11-19T05:50:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5a51a272fa9fd0e09a95
source_anchor: Our model augments the Perceiver with a flexible querying mechanism
  that enables outputs of
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:18+00:00'
  source_content_hash: 5a51a272fa9fd0e09a959f566e20009586b726eef993b2b8e762197f34c59ee8
  reading_scope: full_text
---

# Perceiver IO：处理结构化输入与输出的通用注意力架构技术报告

报告提出 Perceiver IO，一种在输入和输出规模上均呈线性扩展的通用架构。模型采用读-处理-写设计：先用交叉注意力将任意输入数组编码到固定大小的潜变量空间，经多层自注意力处理后，再用包含位置、任务或模态信息的输出查询数组通过注意力从潜空间解码出任意形状和语义的输出。核心创新在于灵活的查询机制，使同一架构无需任务定制即可输出结构化结果。评测涵盖语言（在 Wikipedia+C4 上做 MLM 预训练并在 GLUE 微调，去除分词器的 UTF-8 字节模型达 81.0，加大版 Perceiver IO++ 达 81.8，匹配 BERT Base 的 81.1）、光流（在 AutoFlow 上训练，Sintel.final EPE 2.42 优于 RAFT 的 2.57，报告称其为当时最优）、Kinetics-700-2020 视频+音频+标签多模态自编码（88x 至 352x 压缩）、ImageNet（JFT 预训练后 84.5% top-1，且不用 2D 卷积）、StarCraft II（替换 AlphaStar 实体编码器，FLOPs 降约 3.5 倍且保持 87% 胜率）及 AudioSet（mAP 44.9）。所有实验基于 JAX 完成。

**阅读价值：**可用于理解潜变量注意力架构如何用统一模型替代多个任务专用网络；报告给出 GLUE、光流、多模态自编码等各任务的查询构造、训练超参数和 FLOPs 明细（附录表格），对设计tokenizer-free模型或处理大规模结构化输入输出有直接参考价值。

**证据与限制：**多模态自编码的重建质量对损失权重敏感，且编码需所有输入点同时处理，大规模输入扩展被列为未来工作；光流模型仅在合成 AutoFlow 数据上训练，真实视频存在阴影误判和压缩伪影导致的幻觉流等失败案例；ImageNet 高分依赖 JFT 大规模预训练；StarCraft II 结果仅基于 3 次实验运行。

[原文](https://arxiv.org/pdf/2107.14795)
