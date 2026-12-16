---
article_id: 364d5c1179362a13dd66
source_content_hash: 74679e6868ab6b43cfbf4e050d0ed6db596f6f9f6ff0708f67ecdcd1b75ae681
generated_at: '2026-12-16T04:23:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 74679e6868ab6b43cfbf
source_anchor: achieves an XCOMET-XXL score of 0.6159, significantly outperforming
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:28+00:00'
  source_content_hash: 74679e6868ab6b43cfbf4e050d0ed6db596f6f9f6ff0708f67ecdcd1b75ae681
  reading_scope: full_text
---

# HY-MT1.5 技术报告：腾讯混元 1.8B/7B 机器翻译模型

报告介绍腾讯混元团队的 HY-MT1.5-1.8B 与 HY-MT1.5-7B 翻译模型，训练流程包括通用与翻译导向预训练、监督微调、on-policy 蒸馏（用训练好的 7B 作教师、约 100 万单语样本、逐 token 反向 KL）以及采用 GRPO 的强化学习；奖励改用基于 rubrics 的多维评价（准确性、流畅性、一致性、文化适宜性、可读性）。基于 HY-1.8B/7B-Base，支持 33 种语言。评测用 XCOMET-XXL 与 CometKiwi：Flores-200 上 7B 模型 ZH⇔XX 0.8690、EN⇔XX 0.9093；WMT25 上 7B 得 0.6159、1.8B 得 0.5308；汉语⇔少数民族语言（藏、蒙、维、哈）测试集上 7B 得 0.6174，超过 Gemini 3.0 Pro（0.5921）。人工评估中 1.8B 以均分 2.74 高于对比商用系统。速度测试中 1.8B 平均响应 0.18 秒、7B 0.45 秒。量化方面 FP8 接近原模型（ZH⇔XX 0.8379 vs 0.8361），Int4 有明显下降，2-bit 采用带偏置的对称量化 QAT。模型还支持术语干预、上下文翻译与格式保留三类提示驱动功能。

**阅读价值：**可了解小参数量翻译模型的完整训练流水线（蒸馏、GRPO、多维奖励）与量化部署方案；对比表格可作为机器翻译模型选型与基准测试的参考；三个提示模板可直接用于术语、上下文和格式受限的翻译场景。

**证据与限制：**评测主要依赖 XCOMET-XXL 与 CometKiwi 自动指标及少量人工评估，人工评估仅覆盖中英方向且规模有限；速度测试基于 100 条平均 50 token 的短文本；2-bit 量化权重当时尚未发布；对比商用 API 的分数可能因语言对覆盖差异（部分基线仅计支持语言对）不完全可比；所有结果为报告发布时的自报数据。

[原文](https://arxiv.org/pdf/2512.24092)
