---
article_id: 7f913cb6f92e7cb3af9a
source_content_hash: a2fba11ee7b03053e4b895d614dbcad596aa44e9019a097fbd4f11f16dbe4b9b
generated_at: '2026-11-16T15:43:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a2fba11ee7b03053e4b8
source_anchor: we employ a two-stage fine-tuning process. First, supervised fine-tuning
  is performed using a rich mixture of high-quality large-scale synthetic parallel
  data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:10+00:00'
  source_content_hash: a2fba11ee7b03053e4b895d614dbcad596aa44e9019a097fbd4f11f16dbe4b9b
  reading_scope: full_text
---

# TranslateGemma 技术报告：基于 Gemma 3 的开放机器翻译模型

报告介绍 TranslateGemma，一套基于 Gemma 3（4B/12B/27B）两阶段微调得到的开放机器翻译模型。第一阶段用 Gemini 2.5 Flash 生成的合成平行数据（基于 MADLAD-400 语料，每语言对最多 10K 条，经 MetricX 24-QE 从 128 个采样中筛选）、SMOL 和 GATITOS 人工翻译数据，以及 30% 通用指令数据做 SFT；第二阶段用 MetricX-24-XXL-QE、Gemma-AutoMQM-QE、ChrF、Naturalness Autorater 和通用奖励模型组成的奖励集合做强化学习，并引入 token 级优势提升训练效率。自动评测显示 WMT24++ 55 个语言对上 MetricX 和 Comet22 一致优于基线 Gemma 3，例如 27B MetricX 从 4.04 降到 3.09；12B TranslateGemma 甚至超过 27B 基线。WMT25 测试集 10 个语言对的 MQM 人工评测大体确认自动指标趋势，但英→德两模型持平，日→英出现因命名实体误译导致的回归。Vistra 图像翻译评测表明多模态能力得到保留（未用多模态训练数据），27B MetricX 从 2.03 提升至 1.58。

**阅读价值：**了解如何用合成数据筛选（低成本的 2 采样预筛加 128 采样 QE 解码）、奖励模型集成与 token 级优势做翻译强化学习，以及小模型微调可达到大基线模型的翻译质量；报告还给出推荐翻译提示词、每语言对详细 MetricX 分数和完整 SFT 语言列表，可直接用于复现或选型。

**证据与限制：**评测基于 WMT24++/WMT25 与 Vistra 基准及有限语言对的人工 MQM，日→英方向存在回归，12B 在 Vistra 的 Comet22 上表现下降；27B 受益于语言覆盖的说法仅为假设，作者称无直接实验证实；多模态评测只选了含单处文字的 264 张图像，协议经过简化。

[原文](https://arxiv.org/pdf/2601.09012)
