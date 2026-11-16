---
article_id: bc4b4daa002645135c3a
source_content_hash: d256c2dd9a9cf3ffc6e077a8d54614372c0eac211132f8feb8451318ecde6952
generated_at: '2026-11-16T07:18:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d256c2dd9a9cf3ffc6e0
source_anchor: reaches the 3.28 validation loss target at step 3175, setting a new
  SOTA for MuonH
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:29+00:00'
  source_content_hash: d256c2dd9a9cf3ffc6e077a8d54614372c0eac211132f8feb8451318ecde6952
  reading_scope: full_text
---

# 从LR到ELR：用有效学习率控制预训练方向性更新

腾讯混元博客介绍以角更新大小（AUS）刻画归一化权重下的方向性变化，并提出通过有效学习率（ELR）η·||Opt||/||w||直接控制AUS。推导表明Hyperball优化器的LR隐式充当ELR；将基线优化器的AUS轨迹回放为Hyperball的LR调度可复现几乎相同的损失曲线。ELR还使多幂律（MPL）损失预测更准确，且最优ELR在GPT-2宽度与深度缩放扫描中比LR迁移更稳定。基于AUS的两阶段动态（早期短warmup高峰值、后期随LR形状衰减），博客提出minus-square-root调度，MuonH-msqrt在modded-nanoGPT Track 3上3175步达到3.28验证损失目标，较此前MuonH-linear纪录减少75步；独立PR #345的MuonH-power（峰值相同、指数0.4衰减）以3150步达到同一目标。在6B-MoE（约32.7B token）训练和缩放阶梯上，MuonH-msqrt取得所测算力下最低验证损失，但其拟合缩放斜率略缓，外推显示更大算力下优势可能消失。

**阅读价值：**帮助优化器设计者理解LR在尺度不变权重上的局限，学习以ELR/AUS视角分析训练动态；博客给出的minus-square-root与分段线性调度公式、AUS权重范数推导和warmup/峰值扫描结果，可直接参考用于Muon/Hyperball类实验的调度设计。

**证据与限制：**结论主要来自官方自报的GPT-2（124M）、6B-MoE和modded-nanoGPT基准实验，涉及特定优化器（Muon/MuonH/Hyperball）与调度；ELR调度在不同训练时域间迁移不可靠，分段线性调度的可迁移性仍是开放问题；损失预测对比基于同一调度族，MPL跨调度泛化是外部工作；6B-MoE结果未说明是否含外部独立验证。

[原文](https://hunyuan.tencent.com/elr)
