---
article_id: 45b66faad922efd28827
source_content_hash: 0e2fdfa4d651e1f1de7d2c3aaac4bfb460bcf313963a147e85e6803aebfff216
generated_at: '2026-11-16T12:47:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0e2fdfa4d651e1f1de7d
source_anchor: a 480B-parameter Mixture-of-Experts model with 35B active parameters
  which supports the context length of 256K
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:08+00:00'
  source_content_hash: 0e2fdfa4d651e1f1de7d2c3aaac4bfb460bcf313963a147e85e6803aebfff216
  reading_scope: full_text
---

# Qwen3-Coder：480B-A35B 代码智能体模型发布

博客发布 Qwen3-Coder 系列，旗舰为 Qwen3-Coder-480B-A35B-Instruct，一个 480B 总参数、35B 激活参数的 MoE 模型，原生支持 256K 上下文（YaRN 外推可达 1M）。预训练使用 7.5T tokens（70% 代码），后训练引入长时程 Agent RL，借助可并行运行 2 万个独立环境的系统，官方称其在 SWE-Bench Verified 上取得开源模型最优且无需测试时扩展，Agentic 编码等能力可与 Claude Sonnet 4 相比。同时开源 Qwen Code 命令行工具，并给出与 Claude Code、Cline 及 DashScope API 的接入方式。

**阅读价值：**提供将 Qwen3-Coder 接入 Qwen Code、Claude Code、Cline 及 OpenAI 兼容 API 的具体配置步骤，适合搭建智能体编码工作流；预训练与 Agent RL 的做法（环境规模扩展）可供训练方法参考。

**证据与限制：**SWE-Bench 等性能为官方自报的基准结果，与 Claude Sonnet 4 的比较未附完整评测细节；Qwen Code 为研究用途的 Gemini CLI 分叉版本。

[原文](https://qwenlm.github.io/blog/qwen3-coder)
