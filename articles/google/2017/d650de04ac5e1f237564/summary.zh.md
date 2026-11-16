---
article_id: d650de04ac5e1f237564
source_content_hash: 69f3f49ffe3675719a70e80df252e028656f595b67c0f7499cca658b717e5dcd
generated_at: '2026-11-16T11:05:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 69f3f49ffe3675719a70
source_anchor: generation of each sample does not depend on any of the previously
  generated samples
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  source_content_hash: 69f3f49ffe3675719a70e80df252e028656f595b67c0f7499cca658b717e5dcd
  reading_scope: full_text
---

# Parallel WaveNet：概率密度蒸馏实现高保真并行语音合成

博客介绍Parallel WaveNet的技术细节：原WaveNet逐样本自回归生成、质量高但太慢，难以用于生产。新方法'概率密度蒸馏'用一个训练好的WaveNet作教师，训练一个更小、完全并行的'学生'膨胀卷积网络，通过最小化师生输出分布的KL散度学习一次并行生成全部音频样本，并辅以感知损失、对比损失和功率损失（否则模型只会耳语）。博客报告并行版比原版快1000倍以上，MOS评分与原版相当（人类语音约4.667），当时已用于Google Assistant的美式英语和日语语音。

**阅读价值：**了解生成模型蒸馏（概率密度蒸馏）的原理与损失设计，以及从研究原型到产品化部署所需的工程协作，可作语音合成与模型加速的方法参考。

**证据与限制：**速度与质量数据为官方报告，MOS基于人工听测；'用于Google Assistant'反映当时部署情况，不代表当前状态。

[原文](https://deepmind.google/blog/high-fidelity-speech-synthesis-with-wavenet)
