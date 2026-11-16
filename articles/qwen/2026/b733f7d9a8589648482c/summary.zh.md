---
article_id: b733f7d9a8589648482c
source_content_hash: dfe66133e8ec0659a856489d7328e1df53bbd7a7d5c3c28a6ef42da3efa0a44f
generated_at: '2026-11-16T08:43:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dfe66133e8ec0659a856
source_anchor: perceives the world with greater accuracy and sharper multimodal reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:31+00:00'
  source_content_hash: dfe66133e8ec0659a856489d7328e1df53bbd7a7d5c3c28a6ef42da3efa0a44f
  reading_scope: full_text
---

# Qwen3.6-Plus 发布博客：面向真实世界智能体的编程与多模态升级

博客介绍 Qwen3.6-Plus 通过阿里云 Model Studio API 正式上线，默认 1M 上下文窗口，重点提升智能体编程、通用智能体与工具调用及多模态感知推理能力。官方给出与 Claude Opus 4.5、Kimi-K2.5、GLM5 等模型的对比评测表，如 SWE-bench Verified 78.8、Terminal-Bench 2.0 61.6、GPQA 90.4，并附各基准的脚手架与采样参数说明。API 新增 preserve_thinking 选项以在多轮任务中保留历史思考内容，官方报告其可提升智能体任务决策一致性并可能降低 token 消耗；博客还展示了前端网页开发、OpenClaw/Qwen Code/Claude Code 集成、视觉推理定位、UI 截图生成前端代码和视频理解等演示。

**阅读价值：**开发者可据此了解 Qwen3.6-Plus 的能力定位、评测基准设定细节与 API 用法（含兼容 OpenAI 和 Anthropic 协议的示例代码），以及如何在 OpenClaw、Claude Code、Qwen Code 等第三方编程助手中配置接入；preserve_thinking 参数说明可指导多步智能体任务的参数选择。

**证据与限制：**各项分数为官方自报评测结果，部分基准使用内部脚手架、内部基准（QwenClawBench、QwenWebBench）或自行修正的公开数据集（SWE-bench Pro），与第三方结果的可比性有限；博客演示为官方精选样例，实际效果需自行验证。

[原文](https://qwen.ai/blog?id=qwen3.6)
