---
article_id: c24d318bbbd84f99c601
source_content_hash: 08dd5503ea2db005fbfd1c053179d5034cd3cbfb712b63e8374fcb7d9a9d365d
generated_at: '2026-11-13T08:31:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ecbbfb1370fad1
source_anchor: They support fast one-step generation by design, while still allowing
  multistep sampling
validation: schema, Chinese text, exact source anchor, source version
---

# 一致性模型：从噪声直接生成数据

文章提出一致性模型，将噪声直接映射为数据，支持单步生成，也可通过多步采样权衡计算量与质量，并用于无需专门任务训练的图像修补、上色和超分辨率。模型既可蒸馏预训练扩散模型，也可独立训练；作者报告其单步生成在 CIFAR-10 和 ImageNet 64×64 上的 FID 分别为3.55和6.20，优于当时已有扩散模型蒸馏方法。

**阅读价值：**为研究低采样步数的生成模型提供方法入口，并提示可比较蒸馏训练、独立训练和多步采样的质量取舍。

**证据与限制：**所给文本是研究概述，缺少完整实验配置与复现细节；图像基准上的 FID 结果不能直接推广为所有数据模态或编辑任务的效果。

[原文](https://openai.com/index/consistency-models)
