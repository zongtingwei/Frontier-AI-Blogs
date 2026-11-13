---
article_id: 59f33a7592ea074b14a5
source_content_hash: ab63104489e32ca1519ab04d22ec6fa06f52ff6dbf8892bdf08b63575186ceb8
generated_at: '2026-11-13T15:10:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab63104489e32ca1519a
source_anchor: 95% synthetic captions and 5% ground truth captions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:28+00:00'
  source_content_hash: ab63104489e32ca1519ab04d22ec6fa06f52ff6dbf8892bdf08b63575186ceb8
---

# DALL-E 3 技术报告：用更高质量的合成图像描述提升文生图的提示跟随能力

报告提出文生图模型提示跟随能力差主要源于训练数据中图像描述（caption）噪声大、信息不全。方法为先基于 CLIP 图像嵌入与语言建模联合训练一个图像描述器，再用两轮微调分别产出短合成描述（SSC）和高细节描述合成描述（DSC），对训练集重新生成描述。消融实验用相同 T5 条件化的 U-Net 潜空间扩散模型，训练 50 万步、batch size 2048（约 10 亿张图），并用 CLIP Score（ViT-B/32）评测：合成描述训练的模型均优于仅用原始描述的基线，且合成描述占比越高（65%/80%/90%/95%）CLIP 分数越高。由于模型会适应长描述分布，报告引入用 GPT-4 将短提示"上采样"为细节描述的推理流程。DALL-E 3 以 95% 合成描述 + 5% 原始描述训练，在 MSCOCO CLIP score（32.0 对 DALL-E 2 的 31.4、SDXL 的 30.5）、GPT-V 评测的 Drawbench（短提示 70.4%、长提示 81.0%）及 T2I-CompBench 颜色/形状/纹理绑定上均优于对比模型；人类偏好评测（ELO）在提示跟随、风格、连贯性三项上也领先 Midjourney v5.2、SDXL 和 DALL-E 2。报告同时说明该评测不应被解读为仅因合成描述带来的性能对比，因模型还含其他未消融的改进。

**阅读价值：**展示了一种可复用的数据质量改进路线：训练专用描述器重写图文对数据，可系统性提升文生图模型的提示跟随能力；报告中合成描述与原始描述混合比例实验、GPT-4 提示上采样的 prompt 模板、以及 GPT-V 自动评测与人类评测协议均对同类研究和评测基准搭建有直接参考价值。样本与评测代码已发布于 GitHub，可用于复现比较。

**证据与限制：**模型架构与训练细节未公开，评测成绩不能归因于合成描述单一因素；DALL-E 3 在空间方位词（左/右/下/后）、文字渲染（缺字多字）和物种等专有名词生成上仍不可靠，报告归因于描述器自身同类缺陷及 T5 编码器特性；MSCOCO 评测可能存在训练数据泄漏；GPT-V 自动评测在计数类任务上接近随机水平，需人工评测补充；安全与偏见评估另见 DALL-E 3 system card。

[原文](https://cdn.openai.com/papers/dall-e-3.pdf)
