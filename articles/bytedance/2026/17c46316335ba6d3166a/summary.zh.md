---
article_id: 17c46316335ba6d3166a
source_content_hash: 8f0324c66e1dccd21f15d8cfe7290facc13778bc5466a70efdcf891eaa615cf4
generated_at: '2026-12-11T03:18:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f0324c66e1dccd21f15
source_anchor: the success rate at the challenging 5-turn editing increases from 5%
  to 22% when scaling the training
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:47+00:00'
  source_content_hash: 8f0324c66e1dccd21f15d8cfe7290facc13778bc5466a70efdcf891eaa615cf4
  reading_scope: full_text
---

# VINCIE：从视频学习上下文图像编辑的技术报告

该报告提出 VINCIE，探索仅用原生视频（不使用任何独立图像对）学习上下文图像编辑。方法上，报告将视频稀疏采样为帧序列，用 VLM 标注帧间视觉转场文本，并用 GroundingDINO 与 SAM2 生成编辑区域（RoE）分割掩码，构建约 1000 万条交错多模态会话数据；随后在初始化自视频基础模型的 Diffusion Transformer（3B 与 7B，在 256 张 H100 上分别训练约 30/150 小时）上联合训练三个代理任务：下一图像预测（NIP）、当前分割预测（CSP）与下一分割预测（NSP），并比较全注意力与块级因果注意力两种变体。评测使用 MagicBrush 多轮设置与自建的 MSE-Bench（100 个五轮编辑实例，GPT-4o 判定成功率）：在 MSE-Bench 上第 5 轮成功率达 25%（7B+SFT 为 48.7%），优于多数学术基线但低于 GPT-4o（62.7%）与 Nano Banana；训练数据从 0.25M 扩展到 10M 会话时 5 轮成功率从 5% 升至 22%，显示可扩展性。消融表明分割预测可缓解视频训练带来的主体位置漂移并减少多轮编辑的伪影累积；模型还表现出多概念组合、故事生成和 Chain-of-Editing 等未显式训练的能力。

**阅读价值：**可用于了解如何将原生视频转化为交错图文编辑训练数据的流水线、三个代理任务与上下文组成的设计，以及 MSE-Bench 这一多轮编辑基准的构建与评测协议；报告中的数据规模消融、注意力与 RoPE 消融、相机运动解耦策略对训练视频驱动的编辑模型有直接参考价值。

**证据与限制：**主要结果依赖 GPT-4o 自动评分（报告给出与人工评估的 Pearson r 为 0.4858），人工评估中本方法第 5 轮成功率仅 7%，明显低于 GPT-4o 的 49.1%；与专有模型相比仍有差距。T5 文本编码器限制复杂指令理解；VLM 标注准确率约 75.14%、召回约 69.06%，存在标注噪声；报告自述仅标注 1000 万样本，且表 3 等消融使用中间检查点，数字与其他表不可直接比较。

[原文](https://arxiv.org/pdf/2506.10941)
