---
article_id: 3039e4df07aab690a6de
source_content_hash: 9e6571ce0b88390fdc075b5636a0147581aff71409b7aa33307981bceab5bee7
generated_at: '2026-12-18T02:47:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9e6571ce0b88390fdc07
source_anchor: a neural net that generates music, including rudimentary singing, as
  raw audio in a variety of genres and artist styles
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:14+00:00'
  source_content_hash: 9e6571ce0b88390fdc075b5636a0147581aff71409b7aa33307981bceab5bee7
  reading_scope: full_text
---

# Jukebox：基于原始音频的音乐生成神经网络介绍

博客介绍Jukebox，一个以原始音频形式生成多种流派和艺术家风格音乐（含初步演唱）的神经网络。官方采用三层VQ-VAE将44kHz音频分别压缩8x、32x、128x，再用基于Sparse Transformers的分层先验模型生成压缩编码，并以艺术家、流派和歌词作为条件输入。训练数据为120万首歌曲（其中60万首为英文），配以LyricWiki的歌词和元数据。

**阅读价值：**了解直接在原始音频域生成音乐的技术路线，包括VQ-VAE压缩、随机重启缓解码本塌缩、谱损失、歌词线性对齐加NUS AutoLyricsAlign精确对齐等具体做法，可用于音频生成研究参考；官方当时发布了模型权重、代码和样本探索工具。

**证据与限制：**生成歌曲缺乏熟悉的整体音乐结构（如重复的副歌），上下采样过程引入可察觉的噪声；自回归采样极慢，渲染一分钟音频约需9小时，无法用于交互式应用；当时仅以英文歌词和以西方音乐为主的数据训练。接受反馈的10位音乐人认为该研究尚不能直接用于其创作流程。

[原文](https://openai.com/index/jukebox)
