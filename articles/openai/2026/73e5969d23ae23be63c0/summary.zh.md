---
article_id: 73e5969d23ae23be63c0
source_content_hash: 0c6815f09468132d516099d59ee2bf5772c814a55147c6ce72d9525fa282c650
generated_at: '2026-11-13T14:57:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0c6815f09468132d5160
source_anchor: we are treating GPT-6 Luna (October 29) as High capability in both
  Cybersecurity and Biological and Chemical domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:14+00:00'
  source_content_hash: 0c6815f09468132d516099d59ee2bf5772c814a55147c6ce72d9525fa282c650
---

# GPT-6 Luna（10月29日更新）系统卡附录：更新版模型安全评测与 Preparedness 评估

报告是 GPT-6 Luna（10月7日发布于 ChatGPT）更新的 System Card 附录，更新版回应更简洁、减少过度附和语言。在 Preparedness Framework 下，报告将 GPT-6 Luna（10月29日）评为网络安全 High、生物化学（Bio and Chemical）High，未达 AI Self-Improvement 的 High 阈值，沿用 10月7日版的安全防护栈。安全评测显示：Production Benchmarks 中 gore 项相对 10月7日版提升（0.812→0.858）；未成年用户评测中 sexual content、eating disorders、emotional reliance、gore 四项提升（如 emotional reliance 0.734→0.870）；视觉安全评测与原版持平，harms-erotic 回归无统计学意义。越狱多轮评测在各攻击预算下防御成功率均高于原版；prompt injection 方面 instruction hierarchy 评测达 99.91% 鲁棒，但 GPT-Red 间接注入鲁棒性由 95.80% 降至 94.50%。动态自伤评测提升（0.884→0.926），Mental health 动态评测小幅回归（0.991→0.971）；事实性评测中六个指标的错误率均高于原版但低于 GPT-5.6 Luna。能力评测方面，生物化学 High 阈值评测多数达标（如 Tacit Knowledge and Troubleshooting 90.80% 超过 80% 指示阈值），Critical 阈值评测均未达标；网络安全 ExploitBench 得分 46.19%，SEC-Bench Pro 得分 51.75%（低于 GPT-6 Astra 的 85.4%）。生物拒绝评测中 severe 项提升、dual use 项回归（0.968→0.922），网络安全安全评测与原版持平。

**阅读价值：**可用于了解 GPT-6 Luna 更新版在安全、鲁棒性、健康、幻觉、对齐与能力评估上的具体指标变化，包括相对原版的改进项与回归项，以及 Preparedness 框架下 High 级别的定性结论和对应防护措施概述。

**证据与限制：**评测结果均为 OpenAI 自报的基准与内部评测数据，部分攻击评测因基础设施问题提前中止；间接 prompt injection 鲁棒性与多项事实性、心理健康指标存在回归；历史模型对比值可能反映其后续版本，与发布时数值不同；Cyber 与 Bio/Chem 的 High 定级基于报告自述的 Preparedness 流程，内部 Safeguards Report 仅公开摘要，细节未公开。

[原文](https://deploymentsafety.openai.com/gpt-6-luna-october-28-2026-addendum/gpt-6-luna-october-28-2026-addendum.pdf)
