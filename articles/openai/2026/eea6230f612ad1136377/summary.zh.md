---
article_id: eea6230f612ad1136377
source_content_hash: 0ebd8511461a50609e413060f505f55aa415911935f46c85e3f9f405e062fcbd
generated_at: '2026-12-19T06:31:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0ebd8511461a50609e41
source_anchor: Our most capable and efficient frontier model for professional work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:58+00:00'
  source_content_hash: 0ebd8511461a50609e413060f505f55aa415911935f46c85e3f9f405e062fcbd
  reading_scope: full_text
---

# OpenAI 发布 GPT‑5.4：融合编码、计算机使用与知识工作的前沿模型

博客介绍 GPT‑5.4 在 ChatGPT（GPT‑5.4 Thinking）、API 和 Codex 中发布，整合 GPT‑5.3‑Codex 的编码能力与推理、专业工作能力，并首次为通用模型提供原生计算机使用能力，Codex 实验性支持最高 1M token 上下文。模型在 GDPval 上达到 83.0% 的胜平率（GPT‑5.2 为 70.9%），OSWorld-Verified 达 75.0%，内部投行建模任务平均分 87.3%；相比 GPT‑5.2，事实性错误率降低 33%（单条论断），工具搜索配置在 MCP Atlas 250 个任务上减少 47% 的 token 用量。API 定价为输入 $2.50/M token、输出 $15/M token，Pro 版为 $30/$180。

**阅读价值：**了解 GPT‑5.4 Thinking 的中途调整方向、工具搜索、original 图像输入细节级别等新功能的具体用法与适用场景；开发者可据此对比定价、上下文窗口和各基准分数，选择在 API、Codex 或 ChatGPT 中使用哪个模型版本，并参考 CoT 可控性评估理解其安全特性。

**证据与限制：**各基准在研究环境中运行（除特别说明外推理强度设为 xhigh），结果可能与生产环境略有差异；GDPval 比较中 GPT‑5.2 使用较低推理档位，BrowseComp 因测试日期和屏蔽列表不同，分数不完全可比；GPT‑5.3‑Codex 的 OSWorld 分数依赖新增的保留原始图像分辨率的 API 参数；延迟为离线模拟估计，实际表现受多因素影响；token 效率对比基于特定数据集样本。

[原文](https://openai.com/index/introducing-gpt-5-4)
