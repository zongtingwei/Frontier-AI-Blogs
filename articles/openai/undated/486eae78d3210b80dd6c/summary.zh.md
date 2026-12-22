---
article_id: 486eae78d3210b80dd6c
source_content_hash: 9353767a16a9098fe59ebd269b73451665d5b40fc26ec544c752c5e14b73c4ee
generated_at: '2026-12-22T06:22:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9353767a16a9098fe59e
source_anchor: Sora can generate videos up to a minute long while maintaining visual
  quality and adherence to the user’s prompt.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:22:08+00:00'
  source_content_hash: 9353767a16a9098fe59ebd269b73451665d5b40fc26ec544c752c5e14b73c4ee
  reading_scope: full_text
---

# Sora 文生视频模型介绍

OpenAI 介绍文本生成视频模型 Sora，可生成最长一分钟的 视频，支持多角色、特定运动和单视频内多镜头的角色与风格延续；页面展示大量由提示词直接生成的示例视频。技术上 Sora 是扩散模型，采用 transformer 架构，将视频表示为类似 GPT token 的 patch，并沿用 DALL·E 3 的 recaptioning 技术；还支持由静态图像生成视频、延长现有视频或补全缺失帧。官方同时列出局限：复杂场景物理模拟不准、因果关系理解不足、左右等空间细节混淆、多实体场景中人物或动物可能凭空出现、物体变形等。

**阅读价值：**了解 Sora 当时的技术路线（扩散 transformer、patch 表示、recaptioning）、能力范围与官方承认的弱点示例，可用于研究文生视频模型的历史资料或对比分析；页面还说明检测分类器与 C2PA 元数据等安全安排。

**证据与限制：**截至 2026 年 4 月 26 日，Sora 产品已不再可用，文中描述为当时状态；示例视频由官方提供，未经独立评测；页面属产品介绍，无量化性能数据。

[原文](https://openai.com/index/sora)
