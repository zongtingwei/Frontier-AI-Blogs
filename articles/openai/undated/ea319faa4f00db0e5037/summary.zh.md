---
article_id: ea319faa4f00db0e5037
source_content_hash: cc10d5edf24c9264c5de9e1338cf64e5d7dfda69e0cfb1ab6e74d547ad3a4e8f
generated_at: '2026-11-13T15:09:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cc10d5edf24c9264c5de
source_anchor: reaching 1.5B parameters on ImageNet 512×512
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:09+00:00'
  source_content_hash: cc10d5edf24c9264c5de9e1338cf64e5d7dfda69e0cfb1ab6e74d547ad3a4e8f
---

# sCM：简化、稳定并扩展连续时间一致性模型（ICLR 2025 技术报告）

这是 OpenAI 研究员 Cheng Lu 和 Yang Song 发表于 ICLR 2025 的技术报告，提出 sCM，用于解决连续时间一致性模型（CM）训练不稳定的问题。报告提出 TrigFlow 框架，统一 EDM 与 Flow Matching 的参数化，并给出稳定训练的完整方案：恒等时间变换 cnoise(t)=t、位置时间嵌入、自适应双归一化（adaptive double normalization）、切向归一化（tangent normalization，c=0.1）、自适应加权、切向预热（tangent warmup）以及 JVP 重排和 Flash Attention 的 JVP 实现。基于这些改进，报告将连续时间 CM 扩展到 1.5B 参数（sCT 与 sCD 在 CIFAR-10、ImageNet 64×64 与 ImageNet 512×512 上训练，架构沿用 EDM2 配置 S 至 XXL）。两步采样的 FID 为：CIFAR-10 2.06（教师模型 2.01）、ImageNet 64×64 1.48（教师 1.33）、ImageNet 512×512 1.88（教师 1.73），将两步生成与最优扩散模型的 FID 差距缩小到 10% 以内。缩放实验显示 sCD 的 FID 相对差距随模型规模保持恒定，与教师扩散模型具有相同的缩放性质；与 VSD 相比，sCD 样本多样性更高且对 guidance 更兼容。附录还给出离散时间 sCM 算法、自适应 VSD（aVSD）目标及详细实验设置。

**阅读价值：**为研究和实现少步扩散生成提供完整可复现的训练方案：TrigFlow 简化了扩散与一致性模型的统一公式，附录 A/E 给出连续与离散时间 sCM 的伪代码，附录 F 给出 Flash Attention 的 JVP 算法，附录 G 列出 CIFAR-10 与 ImageNet 各规模模型的完整超参数，可用于复现或在此基础上改进少步采样蒸馏方法；缩放曲线与 sCT/sCD 对比结论也可指导方法选择。

**证据与限制：**结果基于图像生成基准（CIFAR-10、ImageNet），报告自述 2-step sCM 仍存在可见伪影，与最优扩散模型仍有小差距；sCT 在大规模（ImageNet 512×512 潜空间）方差较大、效果不如 sCD；sCD 依赖预训练扩散模型的质量与架构；稳定性改进需要对网络架构做较大修改，可能不适用于某些为扩散模型设计的架构；FID 不能涵盖全部语义细节，扩展到更高分辨率图像或视频生成尚需进一步验证。

[原文](https://arxiv.org/pdf/2410.11081)
