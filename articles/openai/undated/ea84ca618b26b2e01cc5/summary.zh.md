---
article_id: ea84ca618b26b2e01cc5
source_content_hash: 2a161b42aab66825724be0d4e5c631c81475cf0e3e12302b825288006ac8a9a7
generated_at: '2026-11-13T15:09:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2a161b42aab66825724b
source_anchor: perform signiﬁcantly better than base and con- trol models on two quantitative
  metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:09+00:00'
  source_content_hash: 2a161b42aab66825724be0d4e5c631c81475cf0e3e12302b825288006ac8a9a7
---

# PALMS报告：用小型价值观定向数据集微调调整GPT-3行为

该技术报告提出 Process for Adapting Language Models to Society（PALMS）：通过人工编写80个问答对构成价值观定向数据集（由受聘专业作者按预设立场撰写，长度40至340词），对GPT-3系列模型（125M至175B参数）进行微调，以在敏感话题上调整模型行为。报告采用迭代流程，根据验证集表现补充针对弱点的训练样本，并设置仅含高质量通用文本的对照组以排除数据质量的干扰。评测包括Perspective API毒性打分、三位人类评估者对立场符合度的1至5分盲评（经Surge.AI招募），以及性别、宗教、种族类别词共现的定性分析。结果显示values-targeted模型在所有指标上显著优于base和control模型，效果随模型规模增大而增强；control模型表明仅高质量数据不足以产生同等行为改变。能力评测中多数项目与base模型差距在1%准确率以内。报告指出测试集40个提示中34个与训练数据无相似提示，提示模型存在泛化。

**阅读价值：**展示了一种低成本的行为对齐路线：仅80条人工编写样本即可显著改变模型在敏感话题上的输出立场，可用于研究小样本微调与价值观数据集构建方法；报告还完整披露了立场框架、写作指南、对照组构建和能力评测细节，可复现参考。

**证据与限制：**研究仅限美式英语，立场基于美国法律与作者文化视角，不代表普适价值；毒性评分和词共现分析存在自身偏见，仅能比较模型在特定维度上的差异；人类评估涉及主观判断；报告观察到的小规模值定向模型在共现评测中仍出现新的偏见（如针对穆斯林、犹太、Black等类别的新刻板词）；能力评测仅对175B模型详细检查，且报告声明该数据集为研究用途而非产品。

[原文](https://cdn.openai.com/palms.pdf)
