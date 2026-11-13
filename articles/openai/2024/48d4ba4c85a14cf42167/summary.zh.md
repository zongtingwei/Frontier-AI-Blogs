---
article_id: 48d4ba4c85a14cf42167
source_content_hash: 5bf17f713f290e24c3281fab6236eecb70fb6a980a2c267dc2059aa5e7bd2e94
generated_at: '2026-11-13T08:29:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0325e251016f66
source_anchor: This approach achieves comparable sample quality to leading diffusion
  models, while using only two sampling steps.
validation: schema, Chinese text, exact source anchor, source version
---

# 简化、稳定并扩展连续时间一致性模型

文章介绍 sCM，通过简化连续时间一致性模型的理论形式并稳定训练，在 ImageNet 512×512 上扩展到15亿参数。官方报告，两步采样的 FID 与教师扩散模型相差不足10%，有效采样计算量低于此前最佳方法的10%；最大模型在单张 A100 上生成单个样本耗时0.11秒，但仍依赖预训练扩散模型的初始化与蒸馏。

**阅读价值：**为研究低步数图像生成、蒸馏扩展规律，以及质量与推理计算量的权衡提供参考。

**证据与限制：**结果主要来自指定图像基准和硬件条件；FID 接近不等于实际观感相同，音频与视频应用仍属展望。

[原文](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models)
