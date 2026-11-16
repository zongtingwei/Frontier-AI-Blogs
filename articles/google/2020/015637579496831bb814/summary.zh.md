---
article_id: 015637579496831bb814
source_content_hash: e71f9774a1ae3ef5189632fa397ff4acdcc8d85d9f4fc78e10006c3cc5e99c47
generated_at: '2026-11-16T11:30:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e71f9774a1ae3ef51896
source_anchor: The performance of the model was similar on both datasets, suggesting
  the model could be useful
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:05+00:00'
  source_content_hash: e71f9774a1ae3ef5189632fa397ff4acdcc8d85d9f4fc78e10006c3cc5e99c47
  reading_scope: full_text
---

# 通过眼底照片识别贫血迹象

博客介绍发表于 Nature Biomedical Engineering 的研究：深度学习结合 UK Biobank 的去标识眼底照片及年龄、自报性别等元数据，估计血红蛋白并识别贫血。相较仅用元数据，贫血检测 AUC 从74%升至88%；主要以白人血统人群数据开发的模型，在独立亚洲数据集上获得相近表现。解释分析提示视盘及周围血管提供重要信息，研究提出将此方法用于现有眼病筛查的潜在方向。

**阅读价值：**为研究如何从既有眼底检查提取额外健康信息、开展跨人群验证及解释模型关注区域提供参考。

**证据与限制：**AUC 衡量模型区分能力，不等于诊断准确率或临床获益。独立数据集表现相近不能证明适用于所有人群，原文也未证明该方法可替代血液检查或改善治疗结局。

[原文](https://blog.google/innovation-and-ai/technology/health/anemia-detection-retina)
