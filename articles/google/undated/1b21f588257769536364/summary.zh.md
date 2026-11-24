---
article_id: 1b21f588257769536364
source_content_hash: 19d58fce4fc92262f938a326a34c02219e2c64a343e9dc6d33928abebf737993
generated_at: '2026-11-24T06:26:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 19d58fce4fc92262f938
source_anchor: checks the safety of both synthetic and natural images against key
  categories to
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:28+00:00'
  source_content_hash: 19d58fce4fc92262f938a326a34c02219e2c64a343e9dc6d33928abebf737993
  reading_scope: full_text
---

# ShieldGemma 2 模型卡：基于 Gemma 3 4B 的图像安全分类模型

报告介绍 ShieldGemma 2，一个基于 Gemma 3 4B IT 检查点训练的 40 亿参数图像安全分类模型，用于检查合成或自然图像是否违反安全政策。模型以图像和带政策定义的提示指令为输入，以评分模式输出 Yes/No 令牌的概率，Yes 分数越高表示内容越可能违反政策。覆盖三类危害：色情内容、危险内容、暴力/血腥内容，仅限英语。训练数据包括 WebLI 数据集中与安全任务相关的自然图像子集，以及通过内部数据生成管线可控生成的合成图像，数据准备中应用了 CSAM 过滤；训练使用 TPUv5e 硬件及 JAX 和 ML Pathways。内部基准（每类约 500 例，阳性比例分别为色情 39%、危险内容 67%、暴力 32%）上，ShieldGemma-2-Image-4B 在色情/危险/暴力三类上报告数值为 87.6/89.7/88.6、95.6/91.9/93.7、80.3/90.4/85.0，高于表中对比的 LlavaGuard 7B、GPT-4o mini 和 Gemma-3-4B-IT。报告建议将其用作视觉语言模型的输入过滤器或图像生成系统的输出过滤器。

**阅读价值：**帮助开发者在构建图像生成或多模态应用时，按色情、危险、暴力三类政策对输入或输出图像进行安全过滤，并可通过 Yes/No 概率进行分类指标计算与校准；模型卡还提供了可用于自定义提示的安全政策指引文本。

**证据与限制：**报告指出可用于内容审核评测的基准有限，训练和评测数据可能不代表真实场景；模型对用户提供的具体安全原则描述高度敏感，在需要理解语言歧义和细微差别的条件下可能表现不可预测。内部基准为自建合成数据，外部基准评测结果在另一份技术报告中发布；内部基准表格未说明所用指标类型。模型受 Google 禁止使用政策约束。

[原文](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
