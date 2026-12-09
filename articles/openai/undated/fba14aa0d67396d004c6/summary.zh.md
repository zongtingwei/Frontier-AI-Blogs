---
article_id: fba14aa0d67396d004c6
source_content_hash: c51c4911031fc2a023bf1b2b99a986ea441485cc7ac6c0d7c0832b7f3bf8d0f2
generated_at: '2026-12-09T01:06:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c51c4911031fc2a023bf
source_anchor: OpenAI applies textGrain to eligible text outputs from ChatGPT and
  Codex in the European Union
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:06:41+00:00'
  source_content_hash: c51c4911031fc2a023bf1b2b99a986ea441485cc7ac6c0d7c0832b7f3bf8d0f2
  reading_scope: full_text
---

# textGrain：基于熵校准的最优传输语言模型文本水印技术报告

报告介绍 textGrain，一种无偏文本水印方法：将水印构造表述为熵正则化的最优传输问题，用 KL 散度作为正则项，其值等于采样熵的平均损失，即采样 token 与密钥伪随机量之间的互信息。用户可按每个 token 位置设定熵损失预算 β（占原始 NTP 熵的比例），连续调节检测能力与生成多样性之间的权衡。为降低计算成本，方法在密钥驱动的词表块上构建耦合，并支持与 speculative sampling 结合。实验在 GPT-5.6 Sol 等 1000 条 KILT ELI5 问题上评测：β=0.36 时 B=32 配置保留约 66%–67% NTP 熵、1% FPR 下检测功率约 92.8%–92.9%，全词表配置保留 64.87%、功率 94.25%，与 SynthID-Text 和 TextSeal 相当或更优；在 24 种欧盟官方语言均可检测（部分语言需调高 β），在匹配熵保留率的编辑鲁棒性测试中优于基线，且在多任务基准上与无水印生成表现接近。报告说明截至 2026 年 12 月，OpenAI 将 textGrain 应用于欧盟地区符合条件的 ChatGPT 与 Codex 文本输出，全球 API 客户可自愿启用。

**阅读价值：**了解如何在保持输出分布无偏的前提下，用一个可解释的熵预算参数精确控制水印检测强度与生成多样性的权衡；报告给出完整的嵌入算法、检测校准（蒙特卡洛随机密钥与 Gamma 阈值）、低误报率验证和编辑鲁棒性数据，可为水印系统设计、参数选择与公平基准比较提供参考。

**证据与限制：**结果限于报告评测的模型、配置与编辑方式；大量编辑可移除水印证据或破坏检测上下文，短文本或低熵文本证据较少，未检出水印不代表未加水印。检测功率依赖理想化伪随机性假设，有限求解迭代下实际熵损失可能偏离设定预算。多语言评测中 β 在同一批提示上选择，需独立提示验证；低 FPR 端（10^-5）置信区间较宽。

[原文](https://cdn.openai.com/pdf/5355b4b4-9738-4fb1-9027-5c1cbbc4200c/textgrain-entropy-calibrated-watermarking-for-language-model-text-dec-2026.pdf)
