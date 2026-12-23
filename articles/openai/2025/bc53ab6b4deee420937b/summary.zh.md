---
article_id: bc53ab6b4deee420937b
source_content_hash: c6fad8edd136ddbc864e6a3611f807931aff8d27ed0e653b83cb22fd785a4372
generated_at: '2026-12-23T01:39:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c6fad8edd136ddbc864e
source_anchor: measures model performance on economically valuable, real-world tasks
  across 44 occupations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:53+00:00'
  source_content_hash: c6fad8edd136ddbc864e6a3611f807931aff8d27ed0e653b83cb22fd785a4372
  reading_scope: full_text
---

# OpenAI 发布 GDPval：衡量模型在 44 个职业真实工作任务上的表现

OpenAI 官方介绍 GDPval 评测，覆盖美国 GDP 贡献前 9 大行业的 44 个职业，全集 1320 个任务（220 个开放金集），任务基于法律文书、工程蓝图、护理计划等真实工作产物，由平均 14 年经验的从业者编写并经约 5 轮评审。盲评显示 Claude Opus 4.1 表现最佳（在近半数任务上被评为不逊于人类），GPT-5 在准确性方面突出；模型完成任务速度约为人类专家的 100 倍、成本约低 100 倍，但未计入人工监督与迭代环节。

**阅读价值：**了解 GDPval 的任务构成、职业选择标准、专家评分流程和各前沿模型的早期对比结果，可用于评估模型在经济型知识工作上的能力，或通过开放金集和公开评分服务开展后续研究。

**证据与限制：**当前版本为一次性（one-shot）评测，未涵盖需要多轮上下文积累、草稿迭代或处理模糊性的真实工作场景；100 倍速度和成本数据仅反映模型推理时间和 API 计费，不包含实际使用中的人工环节；自动评分工具可靠性低于人类专家，属于实验性研究服务。

[原文](https://openai.com/index/gdpval)
