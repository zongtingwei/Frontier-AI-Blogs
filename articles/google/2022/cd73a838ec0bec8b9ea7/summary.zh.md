---
article_id: cd73a838ec0bec8b9ea7
source_content_hash: c8bcdecaa0199cd5c0550e1e030f5919b8ccd8596dd18a00f8c0d363dde1a812
generated_at: '2026-11-16T11:30:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c8bcdecaa0199cd5c055
source_anchor: we demonstrated that about 300 previously-uncharacterized proteins
  are related to “phage capsid” proteins.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:27+00:00'
  source_content_hash: c8bcdecaa0199cd5c0550e1e030f5919b8ccd8596dd18a00f8c0d363dde1a812
  reading_scope: full_text
---

# 用机器学习扩展蛋白质功能与家族注释

博客通过访谈介绍 Google 如何用机器学习识别蛋白质亲缘关系，并与专家审校配合扩展 Pfam 注释。团队报告识别出约300个此前未表征、与噬菌体衣壳蛋白相关的蛋白质，经与 Pfam 合作确认后纳入数据库，也为此前缺乏分类的人类蛋白质补充注释。当时团队还计划在 Google Cloud 提供 Pfam 和 MGnify 数据，并与 UniProt 合作用语言模型为未表征蛋白质命名。

**阅读价值：**为蛋白质注释研究提供机器学习预测与数据库专家审校结合的参考流程，并指明相关工具和数据资源。

**证据与限制：**原文报告的是亲缘关系识别与数据库注释，未给出这些蛋白质的湿实验功能验证、药物递送效果或详细性能指标；云端数据及命名合作当时属于计划。

[原文](https://blog.google/innovation-and-ai/technology/health/machine-learning-to-understand-proteins)
