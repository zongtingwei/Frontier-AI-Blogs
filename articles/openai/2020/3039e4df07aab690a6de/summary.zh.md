---
article_id: 3039e4df07aab690a6de
source_content_hash: 6f77e01cbc770fc06c64e72f4627db17faa8a696324b9e65c5bd9e36c562f622
generated_at: '2026-11-13T07:47:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 650c41e2d875e5
source_anchor: Provided with genre, artist, and lyrics as input, Jukebox outputs a
  new music sample produced from scratch.
validation: schema, Chinese text, exact source anchor, source version
---

# Jukebox：生成含初步歌声的音乐音频

文章介绍Jukebox依据曲风、艺术家和歌词生成原始音乐音频，包括初步歌声。模型先用三级VQ‑VAE压缩音频，再以自回归模型生成离散编码并逐级恢复音质，训练数据包含120万首歌曲。官方当时发布了权重、代码和样例浏览工具，同时指出生成音乐虽有局部连贯性，但仍缺少重复副歌等较完整的结构。

**阅读价值：**为理解长音频的分层压缩生成、歌词与音频对齐，以及条件控制提供具体研究案例。

**证据与限制：**输出有可闻噪声，完整生成一分钟音频约需九小时，当时不适合交互应用；训练侧重英语歌词与西方音乐，受访音乐人也未认为其可立即融入创作流程。

[原文](https://openai.com/index/jukebox)
