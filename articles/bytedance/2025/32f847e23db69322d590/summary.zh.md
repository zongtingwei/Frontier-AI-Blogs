---
article_id: 32f847e23db69322d590
source_content_hash: 5c1b5c9af53964596d312d5720758ff804dafd228526adb19fd86d9dd50e2947
generated_at: '2026-12-16T04:23:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5c1b5c9af53964596d31
source_anchor: a patch-based autoregressive framework combining a language model with
  a diffusion transformer
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:27+00:00'
  source_content_hash: 5c1b5c9af53964596d312d5720758ff804dafd228526adb19fd86d9dd50e2947
  reading_scope: full_text
---

# DiTAR报告：扩散Transformer与自回归建模结合的语音生成方法

报告提出Diffusion Transformer Autoregressive Modeling（DiTAR），一种面向连续语音表征的patch级自回归框架：因果注意力语言模型负责patch间预测，双向注意力的扩散Transformer（LocDiT）负责patch内生成，并引入历史patch作为上下文以贴近outpainting任务。推理方面，报告将温度定义为反向扩散ODE中引入噪声的时间点，提出兼容快速ODE求解器的温度采样方法，并设计了LM guidance（仅需两次扩散头与一次LM计算）。实验在零样本TTS上进行：基于VAE将24kHz波形压缩为40Hz、64维潜变量，模型规模0.6B（patch大小4、NFE=10）时，在LibriSpeech test-clean两个子集上WER为1.78%/2.39%，SIM为0.64/0.67，计算量约2.75 TFLOPs，较对比NAR系统降低约3至43倍；扩展到1B参数、28万小时数据后，在Seed-EN/Seed-ZH上WER为1.685%/1.023%。消融显示patch大小、历史patch数量和LM guidance对性能影响显著，扩大语言模型和LocDiT规模优于扩大编码器。

**阅读价值：**了解如何在不依赖离散语音token的情况下做自回归连续表征生成的具体架构设计（分治patch、上下文扩散头、LM guidance）；其温度采样定义可迁移到其他连续值自回归模型的推理调参；表格数据可用于与VALL-E、F5TTS、MaskGCT等系统的WER、SIM和计算量对比参考。

**证据与限制：**结果由ByteDance Seed团队报告，主观评测由10名英文评审完成，CMOS等主观指标依赖该评测设置；部分对比数据取自其他论文或闭源系统（如Seed-TTS）的自报结果；评测集中于英中两语的TTS任务，结论未必适用于其他模态或其他语言；WER依赖特定ASR模型转录，不同测试集使用了不同ASR工具。

[原文](https://arxiv.org/pdf/2502.03930)
