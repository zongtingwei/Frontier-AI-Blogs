---
article_id: 522954af0ee34ae2c67e
source_content_hash: 72db5bf1814644b4a01715c39a9d1763783d5317a573af56829c10dc8fcbe77e
generated_at: '2026-11-16T13:01:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 72db5bf1814644b4a017
source_anchor: After months of efforts, we are pleased to announce the evolution from
  Qwen1.5 to Qwen2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:51+00:00'
  source_content_hash: 72db5bf1814644b4a01715c39a9d1763783d5317a573af56829c10dc8fcbe77e
  reading_scope: full_text
---

# Qwen2：多尺寸、多语言与长上下文模型系列

Qwen2 从 Qwen1.5 演进而来，发布 0.5B、1.5B、7B、57B-A14B 和 72B 五种规模的基础与指令模型，并在英语和中文之外加入 27 种语言训练数据。博客介绍了全系列采用 GQA、部分模型支持最高 128K 上下文，以及通过 YARN 或 Dual Chunk Attention 扩展长上下文；Qwen2-72B-Instruct 在博客列出的 16 项基准和多语言评测中表现出较强能力。模型已开放到 Hugging Face 和 ModelScope，除 Qwen2-72B 及其指令模型继续使用 Qianwen License 外，其他规模采用 Apache 2.0。

**阅读价值：**可用于多语言文本生成、代码与数学任务、长文档信息抽取，以及基于 Hugging Face、ModelScope 和社区框架的微调、量化、部署与本地运行。

**证据与限制：**性能和安全结论来自博客自报的基准、人工评测及多语言有害回答测试，属于特定设置下的比较结果。128K 长上下文能力由 Needle in a Haystack 等测试支持，不能直接等同于所有长文档任务中的可靠理解；不同模型的上下文上限和许可证不同。

[原文](https://qwenlm.github.io/blog/qwen2)
