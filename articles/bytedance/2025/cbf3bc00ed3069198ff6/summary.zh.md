---
article_id: cbf3bc00ed3069198ff6
source_content_hash: e41e3da76cbaece776c694a62e05cbd961e6367ee96b488b90e858714e6da22b
generated_at: '2026-12-19T06:55:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e41e3da76cbaece776c6
source_anchor: Seed-X achieves performance comparable to leading closed-source models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:20+00:00'
  source_content_hash: e41e3da76cbaece776c694a62e05cbd961e6367ee96b488b90e858714e6da22b
  reading_scope: full_text
---

# Seed-X 技术报告：7B 参数的开源多语言翻译大模型

报告介绍字节跳动 Seed 团队推出的开源翻译模型系列 Seed-X，含 instruct 模型、RL 模型和奖励模型，基于 Mistral-7B 架构从头训练，词表扩至 65,269。预训练分三阶段：先用约 6 万亿 token 的单语数据（覆盖 28 语言）建立基础能力，再逐步增加多语言与双语数据，最后仅用经多轮过滤和重写的高质量平行语料继续训练。后训练采用 236K 条翻译指令（含语言学家人工标注的 CoT 数据）做 SFT，再用 PPO 强化学习，奖励来自约 2 万对高资源语言的人类偏好数据及基于 DuPO 的回译对偶奖励，避免直接用 BLEU/BLEURT/COMET 等自动指标作为奖励。评测显示 Seed-X 在 FLORES-200 和 WMT-25 上自动指标（BLEURT 均值约 76.25）可比肩 Gemini-2.5-Pro、GPT-4o、Claude-3.5 等闭源大模型，在 Seed-X-Challenge 集合上人工评分（14 个方向平均 3.73）居首，且显著优于 Gemma3-27B、Qwen3-235B-A22B 等更大的开源模型。报告还分享经验：单语数据质量与多样性提升事实准确性与翻译质量、纯平行数据继续训练需防过拟合、多平行语料在指令微调阶段反而损害性能等。

**阅读价值：**可了解 7B 级翻译专用模型的完整训练配方（数据构建、三阶段预训练、CoT SFT、PPO）；其消融结论（语言标签分隔符优于 <SEP>、省略源语言提示更稳健、多平行数据过拟合风险、单语数据增强事实准确性）可直接指导构建翻译类 LLM；发布的人工标注 CoT 方法、Seed-X-Challenge 难题集与开源权重可用于翻译研究和应用开发。

**证据与限制：**评测以 FLORES-200/WMT-25 自动指标和官方自建 Seed-X-Challenge 的人工评测为主，人工评测覆盖中/英到 7 种语言，低资源语言覆盖有限；为翻译专门化训练，报告明确说明数学、代码等领域能力受限，通用能力（尤其推理）在纯平行数据阶段有下降；人类偏好奖励数据仅覆盖高资源语言对；对比为报告发布时点的系统表现，部分对比模型为闭源接口，结果由报告方自行组织评测。

[原文](https://arxiv.org/pdf/2507.13618)
