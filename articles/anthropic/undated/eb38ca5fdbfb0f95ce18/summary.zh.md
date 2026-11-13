---
article_id: eb38ca5fdbfb0f95ce18
source_content_hash: 189cf806ae8cde75109a5976407872bc95a56d232a523281d589598bf1ee55e1
generated_at: '2026-11-13T15:09:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 189cf806ae8cde75109a
source_anchor: "Claude 3 Opus achieves state-of-the-art results\n           on evaluations\
  \ like GPQA"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:11+00:00'
  source_content_hash: 189cf806ae8cde75109a5976407872bc95a56d232a523281d589598bf1ee55e1
---

# Claude 3 模型家族技术报告与模型卡

报告介绍 Claude 3 三个模型：Opus（能力最强）、Sonnet（平衡）、Haiku（最快最便宜），均为多模态（支持图像输入），知识截止2023年8月，训练基于 Constitutional AI 等方法。评测显示 Opus 在 MMLU 5-shot 达 86.8%，GPQA Diamond 0-shot CoT 50.4%、Maj@32 5-shot 59.5%，MGSM 多语言数学 0-shot 达 90.7%，AI2D 图表理解 Sonnet 89.2%。长上下文方面，模型训练支持最高约 1M token，发布时生产环境提供 200K，Opus 在 Needle In A Haystack 200K 上下文平均召回 98.3%。行为设计上过度拒答显著降低，Opus 在 XSTest 错误拒答率从 Claude 2.1 的 35.1% 降至 9%。依据 RSP 对生物、网络、自主复制（ARA）三类灾难性风险做评估，均未触发 ASL-3 阈值，全部模型定为 ASL-2。2024年6月补充附录加入 Claude 3.5 Sonnet，其多项基准超越 Opus，内部 agentic coding 评测通过率 64% 对 Opus 的 38%，XSTest 错误拒答率降至 1.7%，同样定为 ASL-2。

**阅读价值：**可用于了解 Claude 3 家族各模型的定位差异、基准成绩、长上下文与视觉能力边界，以及 Anthropic RSP 安全评估的具体方法与阈值设定；附录取舍数据也便于对比 Claude 3.5 Sonnet 与 Opus 的实际表现。

**证据与限制：**所有成绩为 Anthropic 自报评测结果，部分基于内部题集（如 100Q Hard、agentic coding），缺少独立复核；灾难性风险评估承认可能低估模型潜在能力（under-elicitation），结果不彻底排除风险；图像理解在低分辨率图像上表现较差且可能产生幻觉；模型不支持联网检索，低资源语言表现较弱；报告发布于2024年3月，数据反映当时状态。

[原文](https://www-cdn.anthropic.com/f2986af8d052f26236f6251da62d16172cfabd6e/claude-3-model-card.pdf)
