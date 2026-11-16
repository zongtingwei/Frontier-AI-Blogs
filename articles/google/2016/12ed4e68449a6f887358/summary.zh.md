---
article_id: 12ed4e68449a6f887358
source_content_hash: 1e1a4b9fc6bd655eff1cfe7ef2eda910b81055baa7e9ac4c3a784a1d0daef765
generated_at: '2026-11-16T15:46:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1e1a4b9fc6bd655eff1c
source_anchor: WaveNets achieved 5-scale MOSs in naturalness above 4.0, which were
  significantly better than those from the baseline systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:51+00:00'
  source_content_hash: 1e1a4b9fc6bd655eff1cfe7ef2eda910b81055baa7e9ac4c3a784a1d0daef765
  reading_scope: full_text
---

# WaveNet：直接生成原始音频波形的深度生成模型技术报告

报告介绍 WaveNet，一种直接对原始音频波形建模的自回归生成模型。模型将波形联合概率分解为逐样本条件概率，用扩张因果卷积（dilation 按 1,2,4,…,512 循环堆叠）在少量层数下获得指数增长的感受野，配合门控激活单元、残差与跳跃连接，并用 µ-law 压扩将音频量化为 256 个类别后用 softmax 建模。模型支持全局条件（如说话人 ID）与局部条件（如语言学特征），还可用独立的上下文栈扩大长期依赖范围。TTS 实验使用 Google 北美英语（24.6 小时）与中文普通话（34.8 小时）单说话人数据，感受野 240 毫秒；主观 MOS 测试中 WaveNet（语言学特征+F0 条件）分别达 4.21 与 4.08，显著优于 LSTM-RNN 参数式（3.67/3.79）与 HMM 拼接式（3.86/3.47）基线，与自然语音的差距分别缩小 51% 和 69%。多说话人实验在 VCTK（109 名说话人、44 小时）上验证单模型可通过 one-hot 说话人条件切换声音；音乐实验使用约 200 小时 MagnaTagATune 与约 60 小时 YouTube 钢琴数据，生成片段常和谐但缺乏长程一致性；语音识别在 TIMIT 上以双损失训练取得 18.8 PER。

**阅读价值：**帮助读者了解直接波形建模的核心技术细节——因果卷积、扩张卷积堆叠、µ-law 量化、全局/局部条件机制——以及当时最先进 TTS 自然度的量化对比结果和实验设置（数据量、感受野、评测流程），可用于研究音频生成模型的架构设计与主观评测方法参考。

**证据与限制：**报告发表于 2016 年，结果反映当时条件下的表现。TTS 的 MOS 数值仅基于特定训练数据集和测试句子（英语与普通话各 100 句、每条刺激 8 名受试者的众包盲测），不能推广到其他语言或数据；无文本条件的多说话人生成缺乏长程连贯性（感受野约 300 毫秒，仅记住 2–3 个音素）；音乐生成存在秒级风格、音色与音量波动，且定量评测困难；TIMIT 上 18.8 PER 为小数据集音素识别结果，不代表大规模语音识别性能；生成速度未在报告中详述，逐样本自回归采样本身较慢。

[原文](https://arxiv.org/pdf/1609.03499)
