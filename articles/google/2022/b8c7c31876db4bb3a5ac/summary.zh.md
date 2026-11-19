---
article_id: b8c7c31876db4bb3a5ac
source_content_hash: 5166762b95b7eeefc277f6564a0173e27a51ff7f1b9a72d7bc6c32ea54460d8e
generated_at: '2026-11-19T05:50:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5166762b95b7eeefc277
source_anchor: General-purpose, long-context autoregressive modeling with Perceiver
  AR
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:16+00:00'
  source_content_hash: 5166762b95b7eeefc277f6564a0173e27a51ff7f1b9a72d7bc6c32ea54460d8e
  reading_scope: full_text
---

# Perceiver AR：基于交叉注意力的通用长上下文自回归建模技术报告

该报告介绍 Perceiver AR，一种模态无关的自回归架构：先用因果掩码的交叉注意力将长输入（最多可超过10万token）压缩到少量潜变量，再在潜变量堆栈中做因果掩码自注意力，从而把输入长度与模型深度解耦。报告在合成复制任务上验证了模型可精确处理13万token距离的依赖，并在 ImageNet 64×64（3.40 bits/dim）、PG-19（test ppl 28.9）、内部图书数据集、Wikitext-103、MAESTRO 符号音乐与 SoundStream 音频等多领域取得当时领先或具有竞争力的密度估计结果。报告还展示测试时可改变潜变量数量以权衡计算量与质量，训练速度在长上下文下优于标准 Transformer 和 Transformer-XL。

**阅读价值：**适合需要处理长序列（长文本、图像、音乐、音频）的建模与生成任务的研究者参考：报告给出架构设计细节、因果掩码实现、旋转位置编码、交叉注意力dropout、推理时激活缓存等工程方法，以及各基准上的可复现配置；模型代码当时在 google-research/perceiver-ar 公开。

**证据与限制：**结果基于报告当时的实验设置与 TPUv2/v3 环境测量；PG-19 上超过2k token 的上下文未带来提升（作者引用 Sun et al. 2021 的类似观察），Wikitext-103 上增至4096/8192上下文反而有害；Books 数据集为内部未公开数据；图像与音频结果为密度估计和生成样本，需自行评估实际质量；测试时改变潜变量数量的灵活性依赖于训练中未学习的位置特定参数。

[原文](https://arxiv.org/pdf/2202.07765)
