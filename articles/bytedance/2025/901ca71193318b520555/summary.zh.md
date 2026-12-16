---
article_id: 901ca71193318b520555
source_content_hash: 08fe4ad9bbbba0b5a00ed1b80d9fe506feb8e816aaecd230334cbedd621960b2
generated_at: '2026-12-16T04:23:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 08fe4ad9bbbba0b5a00e
source_anchor: Diffusion Adversarial Post-Training for One-Step Video Generation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:31+00:00'
  source_content_hash: 08fe4ad9bbbba0b5a00ed1b80d9fe506feb8e816aaecd230334cbedd621960b2
  reading_scope: full_text
---

# APT：扩散模型对抗后训练实现一步生成视频与图像（ByteDance Seed 技术报告）

报告提出 Adversarial Post-Training（APT）方法：以预训练文本到视频扩散 transformer（Seaweed，MMDiT 架构）为初始化，直接在真实数据上进行对抗训练，而非以扩散模型为教师做蒸馏。生成器先经一致性蒸馏初始化，判别器基于扩散权重初始化，并在第16/26/36层加入交叉注意力输出头、跨时间步集成、直接使用未加噪样本，并提出近似 R1 正则化（λ=100，图像 σ=0.01、视频 σ=0.1）以防止训练崩溃。图像阶段用128–256张 H100 训练1024px图像，视频阶段用1024张 H100 训练1280×720、24fps、2秒（49帧）视频，生成器与判别器均为8B参数（共约16B）。用户研究（50,328次比较）显示：一步图像生成视觉保真度优于原25步扩散模型（+37.2%），相对偏好排序第一；一步视频生成视觉保真度优于25步基线（+10.4%），但在单张 H100 上生成2秒720p视频需6.03秒，8卡并行可达实时。报告自认为这是首个单步生成1280×720 24fps视频的概念验证。

**阅读价值：**了解大规模 GAN 式对抗后训练的稳定化设计（近似 R1、判别器集成、多层特征头）及其消融证据；报告中的用户研究偏好分数、训练配置和失效案例分析可作为少步视频生成研究的对照参考。

**证据与限制：**训练自报数据，视频最长仅2秒；一步生成在结构完整性和文本对齐上均低于25步扩散模型（视频一步结构完整性 −38.5%）；文本对齐弱是方法本身局限，CLIP 损失等改进尝试无效；FID/CLIP 自动指标与人工评估明显不一致，结论主要依赖小规模用户研究（96个自定义视频提示、3名评分者）；报告自称概念验证，且为当时（2025年）结果，不表示当前可用状态。

[原文](https://arxiv.org/pdf/2501.08316)
