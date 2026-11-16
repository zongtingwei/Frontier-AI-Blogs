---
article_id: 1a5326133c0679954860
source_content_hash: 821348e26a0f348b9640ed58664b28ac124754846b190c4cb5f62d39b12581e8
generated_at: '2026-11-16T11:11:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 821348e26a0f348b9640
source_anchor: V2A combines video pixels with natural language text prompts to generate
  rich soundscapes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:58+00:00'
  source_content_hash: 821348e26a0f348b9640ed58664b28ac124754846b190c4cb5f62d39b12581e8
  reading_scope: full_text
---

# V2A 根据视频像素与文本生成同步音轨

V2A 将视频压缩编码后，用扩散模型从噪声迭代生成音频，视觉输入和可选文本提示共同引导，并利用声音描述与对白转写训练视听关联；正负提示可控制声音方向，且无需人工对齐音画。博客当时展示其与 Veo 配对生成配乐、音效和对白，并将 SynthID 纳入全部生成内容。

**阅读价值：**可为无声生成视频、档案素材和无声电影快速试验多版同步音轨，也提供从像素编码、扩散生成到波形解码的研究流程参考。

**证据与限制：**音频质量依赖输入视频，分布外伪影会降低质量；视频模型未按转写生成口型时会出现唇形不同步。当时仍属研究，开放公众使用前还需严格安全评估。

[原文](https://deepmind.google/blog/generating-audio-for-video)
