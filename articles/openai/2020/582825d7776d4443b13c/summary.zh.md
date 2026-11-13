---
article_id: 582825d7776d4443b13c
source_content_hash: c9ba4aabc8a11f4ce0b5099997ea19d6dc1aae5b65bf57c64f9162becb7d4ec6
generated_at: '2026-11-13T15:44:04+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c9ba4aabc8a11f4ce0b5
source_anchor: We first train three separate VQ-VAE models with different temporal
  resolutions.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:03+00:00'
  source_content_hash: c9ba4aabc8a11f4ce0b5099997ea19d6dc1aae5b65bf57c64f9162becb7d4ec6
---

# Jukebox：基于多尺度离散编码的音乐与歌声生成报告

报告提出直接生成含歌声原始音频的 Jukebox：先独立训练三个 VQ-VAE，将音频按8、32、128倍压缩为离散编码，再用稀疏注意力 Transformer 建模顶层序列并逐层上采样，通过重置低使用率码向量缓解码本坍塌，以多分辨率频谱损失保留中高频信息。研究收集120万首歌曲及配套歌词和元数据，最终歌词条件模型限定于主要语言为英语的歌曲，使用50亿参数顶层先验及10亿参数上采样模型，结合歌手、流派、时间与歌词条件控制生成，并通过滑动窗口生成数分钟音乐或续写已有音频。作者人工评估连贯性、音乐性、多样性与新颖性，观察到可辨识歌声及较稳定的局部风格；在5000段留出音频上的重建消融显示，顶层频谱收敛指标从完整模型的−8.3 dB变为移除频谱损失后的−6.3 dB，但这些重建结果不等同于整曲质量评价，样本仍缺少重复副歌等长期结构并存在音频噪声。

**阅读价值：**可作为原始音频分层生成、离散压缩和歌词条件建模的研究参考；消融实验有助于比较压缩率、码本容量与重建保真度，续写示例则展示了从录音片段探索不同音乐发展方向的方法。

**证据与限制：**生成质量主要依据作者人工听评和展示样本，未提供标准化听众评测；顶层上下文约24秒，不能据此认为模型掌握完整歌曲结构。最终模型的语言范围受英语训练数据限制，跨流派控制也可能被歌手条件压过；报告当时生成一分钟顶层编码约需一小时，后续上采样约需八小时。

[原文](https://arxiv.org/pdf/2005.00341)
