---
article_id: 733f9acca91279db264a
source_content_hash: 360196912d3a102c32ad1c066b00303d1c7ce9649cc5ea782e479f1d312c8c90
generated_at: '2026-11-16T13:02:09+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 360196912d3a102c32ad
source_anchor: Qwen2-VL can understand videos over 20 minutes for high-quality video-based
  question answering
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:09+00:00'
  source_content_hash: 360196912d3a102c32ad1c066b00303d1c7ce9649cc5ea782e479f1d312c8c90
  reading_scope: full_text
---

# Qwen2-VL：增强图像、视频与视觉代理能力

博客介绍基于 Qwen2 的 Qwen2-VL，发布 Apache 2.0 的2B和7B模型并提供72B API。模型支持不同分辨率图像、多图、20分钟以上视频、多语言图中文字理解，以及结合函数调用的视觉代理；架构加入动态分辨率和 M-ROPE。官方报告其在视觉、文档、视频和代理基准上表现突出，并给出 Transformers、vLLM 与 API 示例。

**阅读价值：**可用于图像和视频问答、文档与表格理解、图表分析、代码题视觉解析，以及连接外部工具的视觉交互应用。

**证据与限制：**博客说明模型无法从视频中提取音频，知识截至2023年6月；复杂指令和场景不保证完全准确，在计数、字符识别和三维空间理解方面相对较弱。72B以 API 形式提供，2B和7B为开源模型，部署方式和许可范围不同。

[原文](https://qwenlm.github.io/blog/qwen2-vl)
