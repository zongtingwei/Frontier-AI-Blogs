---
article_id: 71ce06f7754d39f2f653
source_content_hash: 39dfdd614b5a71cebbaaff1786bc193c9c141012919d3df8ea1702a54f71d010
generated_at: '2026-12-12T02:55:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 39dfdd614b5a71cebbaa
source_anchor: We develop evaluations based on auditing tasks that test the ability
  of NLAs to surface latent knowledge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:55:19+00:00'
  source_content_hash: 39dfdd614b5a71cebbaaff1786bc193c9c141012919d3df8ea1702a54f71d010
  reading_scope: full_text
---

# 自然语言自编码器（NLA）的审计评测与训练改进报告

报告针对自然语言自编码器（NLA，由激活 verbalizer 和激活重构器组成，联合训练以最小化激活重构 MSE）提出三项基于审计任务的评测：测试能否揭示模型无法直接说出的潜在知识（博客作者年龄、书籍历史时期、母语）、判断多选题错误是否由误导性提示引起、以及识别模型的静默编造行为；另用 taboo、MATH、claim accuracy、steering 敏感性等辅助评测。实验以 Qwen3-8B 为审计对象和 NLA 初始化来源，用 GRPO 在 FineWeb 激活上训练 500 迭代（batch 256、group size 8、学习率 5e-6）。改进方案包括：输入多层激活（h8–h35）、用注意力池化纳入前文位置激活、训练末期加 50 迭代的事实性监督（LLM judge 奖真罚假）、以及支持不同均值池化宽度的多尺度训练。改进版 NLA 在多数评测上优于基线；潜在知识评测中，Qwen3-8B 拿到 NLA verbalization 时的判断准确率普遍高于直接读原文。报告还发现前 100 迭代各项评测均大幅提升，但继续训练后部分评测保持平稳或下降（如 hint influence、blog author age），作者归因于激活中信息有限、重构目标未奖励相关信息或优化尚不充分三种可能。

**阅读价值：**为 NLA/激活解释研究提供可复用的审计评测套件（代码已开源）与具体训练改进配方，可用于设计模型审计评测、选择池化宽度和安排事实性监督的时机；报告对各评测随训练变化的轨迹分析可指导训练时长与配方取舍。

**证据与限制：**评测基于 Qwen3-8B 及其激活特性，报告明确指出评测不能直接迁移到其他模型（对 Claude Opus 4.8 等更强模型，潜在知识设定不成立）；fabrication 评测种子噪声大，不用于比较 NLA 变体；事实性监督仅适用于可从上下文验证的声明；训练动态结论为基于该设置的观察性分析，属参考价值。

[原文](https://arxiv.org/pdf/2611.19507)
