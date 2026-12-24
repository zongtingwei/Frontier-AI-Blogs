---
article_id: 3469fb61857b62c2b523
source_content_hash: 0d5cc97987189ab83f4de53a56e3319d794bd1b18f136e9df72a378f5f679059
generated_at: '2026-12-24T02:05:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0d5cc97987189ab83f4d
source_anchor: covers the most important and active parts of quantum topology, including
  proofs of the cobordism hypothesis
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:05:18+00:00'
  source_content_hash: 0d5cc97987189ab83f4de53a56e3319d794bd1b18f136e9df72a378f5f679059
  reading_scope: full_text
---

# 构建数学“黄金图书馆”的工具集：量子拓扑的 Lean 形式化实践

数学家 David Jordan 与 Anthropic 合作，用 Claude Opus 5.5、Opus 5.6 和 Fable 5.2 将量子拓扑领域形式化为 Lean 代码库，包含 421 个 pinnacle（385 个标志性定理和 36 个公开猜想）、24,957 个定义、约 7700 万行 Lean 代码。博客介绍了编目器、作者、裁判、审计员等分工工具，指出 LLM 自然语言证明会出现引用失真、中途错误、断言未证命题等失败模式，而 Lean 内核能机械检查证明，但定义漂移和“空洞化”（假设矛盾导致定理技术上真却无用）难以察觉。抽样检查显示六个外部 AI 生成库约 1% 的样本定理与定义存在重大或严重错误。

**阅读价值：**了解大规模 AI 形式化数学的工作流程：如何用测试事实、保留测试、非退化示例和植入错误检验定义忠实度，以及如何用 faithfulness 评分和裁判机制防止定义漂移；对想用 LLM 辅助 Lean 形式化的研究者和工程团队有直接参考价值。

**证据与限制：**文中对 11 个外部库的审计结果由工具标记、尚未经人工确认；合作者博客自述项目经验，两周编译效果仅针对量子拓扑领域，不可直接推广；公开猜想的报告与已证定理性质不同。

[原文](https://www.anthropic.com/research/tools-for-a-golden-library)
