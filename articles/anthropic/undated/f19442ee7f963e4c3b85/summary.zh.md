---
article_id: f19442ee7f963e4c3b85
source_content_hash: b3d64ba610c43f9d73d598ff57715bce5c2f5dac795187f889919c3200cabd80
generated_at: '2026-11-13T14:57:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b3d64ba610c43f9d73d5
source_anchor: 'We currently evaluate models for three potential sources of catastrophic
  risk: biological capabilities'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:44+00:00'
  source_content_hash: b3d64ba610c43f9d73d598ff57715bce5c2f5dac795187f889919c3200cabd80
---

# Claude 3 系列 System Card：Opus、Sonnet、Haiku 模型卡及 3.5 版本附录

该技术报告介绍 Anthropic 于 2024 年 3 月发布的 Claude 3 模型家族（Opus、Sonnet、Haiku），均为多模态模型，支持图像输入（JPEG/PNG/GIF/WebP），采用 Constitutional AI 等方法训练，知识截止 2023 年 8 月，当时仅提供 200K token 上下文（内部测试显示可支持至少 1M token）。评测方面，Opus 在 GPQA Diamond 0-shot CoT 达 50.4%、MMLU 5-shot 86.8%、MATH 0-shot CoT 60.1%、HumanEval 84.9%、多语言数学 MGSM 0-shot 90.7%；视觉评测 AI2D 上 Sonnet 达 89.2%；Needle In A Haystack 检索中 Opus 平均召回 99.4%（200K 上下文 98.3%）。行为设计上，Opus 在 XSTest 的错误拒绝率从 Claude 2.1 的 35.1% 降至 9%；事实性评测“100Q Hard”中 Opus 正确率 46.5%，约为 Claude 2.1 的两倍。安全方面，依据 Responsible Scaling Policy 对 Opus 进行生物、网络和自主复制（ARA）三类灾难性风险评估，均未超过 ASL-3 预警阈值，模型被定为 ASL-2。报告另附两个附录：2024 年 6 月的 Claude 3.5 Sonnet 附录（在 GPQA、MMLU、HumanEval、MathVista 等基准上超越 Claude 3 Opus，内部 agentic 编码评测通过率 64% 对 Opus 的 38%，定级 ASL-2），以及 2024 年 10 月的附录，涵盖升级版 Claude 3.5 Sonnet 与 Claude 3.5 Haiku：升级版 Sonnet 新增“computer use”能力（OSWorld 截图输入成功率 14.9%，放宽至 50 步后为 22%，远低于人类 72.36%），SWE-bench Verified pass@1 达 49.0%，TAU-bench 零售域 69.2%；Haiku 在 SWE-bench Verified 达 40.6%。两个新模型经 CBRN、网络和自主能力评测后仍定级 ASL-2，升级版 Sonnet 的部署前测试由美国和英国 AI Safety Institute 联合进行，METR 亦做独立评估。

**阅读价值：**可作为研究 Claude 3 系列模型能力、评测方法（GPQA 方差处理、Maj@32 多数投票、长上下文检索评测设计）和 RSP 灾难性风险评估流程的一手资料；附录中的基准数据可与 GPT-4、Gemini 等同期模型横向对比，agentic 编码与 computer use 评测结果可用于了解当时前沿模型在自主任务上的实际水平。

**证据与限制：**所有性能数据为 Anthropic 自报的基准评测结果，人偏好评测依赖众包与领域专家评分，信号有噪声且场景未必代表真实使用；catastrophic risk 评测为当时方法学的初步结果，报告明确表示不能全面排除风险，生物类评测为实验性且可能低估模型能力（elicitation 不足）；computer use 处于早期阶段，OSWorld 成功率远低于人类；模型不支持联网搜索、拒绝识别人物图像、低资源语言表现较弱。3.5 附录数据对应当时发布的模型版本，不代表后续版本表现。

[原文](https://www-cdn.anthropic.com/c6a80a657af445f40e31afac050f3bf76d3b1404.pdf)
