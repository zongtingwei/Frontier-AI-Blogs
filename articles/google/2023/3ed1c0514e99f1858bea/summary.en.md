---
article_id: 3ed1c0514e99f1858bea
source_content_hash: 36e1a7f990bf392d3da2f2945670f71dc76daa72700a5eea200d0e4671421c7d
source_summary_hash: bfc6b0ec6d87a2e5e4692f2d9672edf522199a62a311ae18ce83f10333e43b98
generated_at: '2026-11-16T15:50:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "SARA-RT relies on the\n                                        new\
  \ method of fine-tuning proposed by us, called up-training"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: c8865fa10c258cd9523aa439b9789b073487e78f0031811c485db0f836258660
---

# SARA-RT: Scaling up Robotics Transformers with Self-Adaptive Robust Attention

The SARA-RT technical report introduces an up-training fine-tuning method that converts quadratic-complexity pretrained or fine-tuned Transformer robot policies into high-quality linear-attention versions. Inputs pass through a learnable matrix G and vector v preprocessing (m = d) so simple mappings like ReLU approximate softmax attention, with a kernelization-based mathematical analysis showing randomized exp maps give unbiased estimates of the softmax kernel. On Point Cloud Transformer grasping (trained with blackbox optimization in simulation, deployed on a Kuka IIWA arm), SARA-PCT achieved an average reward of 0.75 vs 0.64 for regular PCT in AB tests over 200 random object configurations, with inference time staying around 100ms as point clouds grew from 0 to ~5000 points so attention is no longer the bottleneck. Injecting SARA into the ViT encoder of RT-2 (5B PaLI-X backbone) yielded 65.1% average accuracy across seven manipulation tasks vs 65.8% for regular RT-2, diverse pick generalization of 48% vs 33%, and TPU forward passes of 45.7ms vs 53.2ms (14% speedup); a variant with history frames H=3 and vector action representations reached 76.4% average accuracy, with 100% on pick across 36 evaluations.

## Practical use

Offers a practical acceleration path for large Transformer policies deployed on robot hardware: existing RT-2 or point cloud Transformer policies can be converted to linear attention without retraining the whole model. Readers also get reusable engineering details on the up-training pipeline and vector action representations, plus an explanation of why learnable preprocessing beats fixed random features.

## Evidence and limitations

All results come from the report authors' evaluations on specific robot platforms (Kuka IIWA, mobile manipulation data) and specific task sets; the RT-2 comparison was only on the PaLI-5B variant, fuser injection of linear attention was untested (left as future work), and combining higher-resolution image inputs with linear attention is only planned. Up-training requires downstream robot task data for fine-tuning, and effectiveness on other tasks and model architectures is unverified.

[Source](https://arxiv.org/pdf/2312.01990)
