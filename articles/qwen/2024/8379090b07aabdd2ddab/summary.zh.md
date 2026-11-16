---
article_id: 8379090b07aabdd2ddab
source_content_hash: 2847028c192445ff67e5b89464e1a2d6a852d3d5add72e633c4bc1a006cd9068
generated_at: '2026-11-16T12:47:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2847028c192445ff67e5
source_anchor: Qwen2.5-Coder-32B-Instruct scored 73.7, performing comparably to GPT-4o
  on Aider
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:30+00:00'
  source_content_hash: 2847028c192445ff67e5b89464e1a2d6a852d3d5add72e633c4bc1a006cd9068
  reading_scope: full_text
---

# Qwen2.5-Coder 系列发布：开源代码模型覆盖 0.5B 至 32B

博客介绍 Qwen2.5-Coder 系列开源发布，新增 0.5B/3B/14B/32B 四个尺寸，加上此前的 1.5B/7B 共六个尺寸，并区分 Base 与 Instruct 模型。官方报告 Qwen2.5-Coder-32B-Instruct 在 EvalPlus、LiveCodeBench、BigCodeBench 等基准上达到开源模型最优，Aider 代码修复得分 73.7，McEval 得 65.9、MdEval 得 75.2，表现与 GPT-4o 相当；32B 预训练模型在 Humaneval-Infilling 等 5 项代码补全基准上达 SOTA。博客还展示了在 Cursor 代码助手与 Open WebUI Artifacts 场景的示例。

**阅读价值：**帮助开发者按资源条件选择合适尺寸的代码模型：Base 模型可自行微调，Instruct 模型可直接对话使用；文中许可信息（多数 Apache 2.0，3B 为 Qwen Research 许可）与代码补全、多语言评测数据可用于选型对比。

**证据与限制：**评测结果为官方自报，与 GPT-4o 的对比基于其指定基准与设置（如 FIM 模式、8K 序列长度）；偏好对齐使用内部 Code Arena 且以 GPT-4o 作评判，属主观评测；Cursor 与 Artifacts 部分仅为示例展示。

[原文](https://qwenlm.github.io/blog/qwen2.5-coder-family)
