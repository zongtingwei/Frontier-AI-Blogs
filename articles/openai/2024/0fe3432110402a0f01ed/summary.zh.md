---
article_id: 0fe3432110402a0f01ed
source_content_hash: 584b78cbcc44f4d4b12eb5bb5c1a2ab24a4765eb569c8b1fd4467c8f1b227fb5
generated_at: '2026-11-13T08:32:10+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 7083cbdb0d15ec
source_anchor: We leverage a transformer architecture that operates on spacetime patches
  of video and image latent codes.
validation: schema, Chinese text, exact source anchor, source version
---

# 视频生成模型作为世界模拟器

这份技术报告介绍Sora以时空潜在块统一表示图像和视频，并使用扩散Transformer联合训练不同长度、分辨率和宽高比的数据，官方报告其可生成最长一分钟的高清视频。文章展示文本、图像和视频条件下的生成编辑，以及部分三维一致性、物体持续性和数字世界模拟现象。作者据此提出扩大视频模型规模可能通向通用模拟器，同时承认基础物理、状态变化和长视频一致性仍存在明显缺陷。

**阅读价值：**为理解视频生成的统一表示、可变尺寸训练与扩展规律提供技术概览，也为世界模型研究提出可进一步验证的方向。

**证据与限制：**报告侧重定性样例，未公开完整模型和实现细节；视觉连贯或局部模拟现象不等于可靠掌握物理规律，通用模拟器仍是研究判断。

[原文](https://openai.com/index/video-generation-models-as-world-simulators)
