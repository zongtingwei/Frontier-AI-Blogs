---
article_id: a0fc2dc8120f49415e6c
source_content_hash: 8e55253feb4c2ac4d675511f535c4937015fbd37b27df1b638b21eb092362d07
generated_at: '2026-12-16T04:24:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8e55253feb4c2ac4d675
source_anchor: 'X-Dyna: Expressive Dynamic Human Image Animation'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:20+00:00'
  source_content_hash: 8e55253feb4c2ac4d675511f535c4937015fbd37b27df1b638b21eb092362d07
  reading_scope: full_text
---

# X-Dyna：面向动态细节的单图人体动画技术报告

报告提出X-Dyna，一个基于扩散模型（以SD 1.5为骨干、AnimateDiff作时序模块）的零样本单图人体动画流水线，用驱动视频中的姿态与表情重演参考人物，并同时生成人物与背景的自然动态。核心组件包括：轻量的Dynamics-Adapter，通过共享权重并行UNet分支、以可训练query投影与零初始化输出投影的残差自注意力注入参考外观，替代ReferenceNet/IP-Adapter，避免外观约束导致背景僵化；S-Face ControlNet利用跨身份换脸patch隐式学习身份解耦的表情与头部控制，推理时无需换脸网络；以及混合人像视频（约107,546段、共900小时，裁剪至896×512）与自然场景视频（Skyscape 3000段天空延时）的混合训练策略。在TikTok测试集上，X-Dyna的Face-Cos达0.497、Face-Det为94.8%；在自建Pexels动态测试集上DTFVD为1.518，显著低于MagicAnimate（2.601）、Animate-Anyone（2.310）、MagicPose（2.412）和MimicMotion（3.590）；100名用户对50个案例的评分中X-Dyna综合得分4.09，且ANOVA显示差异显著（p值均≤0.05）。消融实验证实去掉混合数据训练会使DTFVD升至1.652，去掉S-Face ControlNet则Face-Cos降至0.442。

**阅读价值：**可用于了解如何在图像到视频扩散模型中以轻量adapter注入参考外观而不牺牲动态生成能力，Dynamics-Adapter设计、跨身份人脸控制训练方式与混合人像/场景视频的数据策略对做可控人体动画和外观一致性研究有直接参考价值；DTFVD、Face-Cos等评测协议也可复用。

**证据与限制：**结果基于SD 1.5骨干和报告自述评测：TikTok测试集仅有静态背景，动态指标依赖自建Pexels测试集（约100段2秒视频）与预训练DTDB骨干的DTFVD；Animate-Anyone结果来自非官方实现。报告自认在目标姿态与参考人物偏差过大（如极端推拉）时外观与身份保持不完美，手部姿态生成仍有缺陷。代码当时开源于GitHub，但报告未涉及更长视频、更高分辨率或后续模型的扩展。

[原文](https://arxiv.org/pdf/2501.10021)
