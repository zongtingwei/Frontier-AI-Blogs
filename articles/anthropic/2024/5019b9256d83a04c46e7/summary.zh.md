---
article_id: 5019b9256d83a04c46e7
source_content_hash: b37372e3e4f0f83e9f28641f3669ed077bd849af9817ace25ed9da9d7e3e8891
generated_at: '2026-11-16T06:34:15+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: b37372e3e4f0f83e9f28
source_anchor: We successfully extracted millions of features from the middle layer
  of Claude 3.0 Sonnet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:34:15+00:00'
  source_content_hash: b37372e3e4f0f83e9f28641f3669ed077bd849af9817ace25ed9da9d7e3e8891
  reading_scope: full_text
---

# 用可解释特征绘制 Claude 3 Sonnet 的内部概念图谱

博客介绍，Anthropic 将字典学习扩展到 Claude 3.0 Sonnet，从其中间层提取数百万个可解释特征，覆盖实体、抽象概念及安全相关行为，部分特征可跨语言和图像激活。研究按神经元激活模式衡量特征距离，发现相邻特征具有一定语义关联。实验中，人工增强金门大桥、诈骗邮件或奉承相关特征会改变模型回答，为这些特征参与塑造行为提供了因果证据。

**阅读价值：**为研究模型内部概念表示、通过特征干预分析行为提供方法参考，并提出利用安全相关特征监测欺骗、减少偏见和检查训练后残留风险的研究方向。

**证据与限制：**已提取特征仅覆盖模型所学概念的一小部分，现有方法完整提取的计算成本过高；识别特征尚未解释其参与的计算回路。人工干预下的行为不代表模型通常会如此回应，相关方法能否实际改善安全性仍待验证。

[原文](https://www.anthropic.com/research/mapping-mind-language-model)
