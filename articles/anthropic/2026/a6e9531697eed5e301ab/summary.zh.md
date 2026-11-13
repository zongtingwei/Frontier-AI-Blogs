---
article_id: a6e9531697eed5e301ab
source_content_hash: 2563cdf41f77b60aa3b2bfc0df1c7dc0fccb4a7ff4a8527bd7681f143f892156
generated_at: '2026-11-13T06:20:07+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: each Claude model was queried three times per compound and averaged
validation: schema, Chinese text, exact source anchor, source version
---

# 让 Claude 成为化学助手

文章以20个化合物比较三款 Claude 与 ChemDraw、MestReNova 的一维 NMR 预测：Opus 4.7 的氢化学位移平均误差为0.079 ppm，碳预测与 MestReNova 接近，并在部分峰形与耦合间距任务上表现较好。逆向结构解析中，模型每次最多提出三个候选，八个较简单目标均在重复运行中恢复正确结构，七个复杂目标则额外获得起始物结构提示。官方将结果定位为辅助化学家日常分析的初步证据。

**阅读价值：**为评估通用模型辅助 NMR 解析提供研究参考，包括逐峰配对误差、重复运行稳定性及复杂目标所需额外信息，可帮助设计更大规模验证。

**证据与限制：**正向仅20个化合物、四类骨架，逆向仅15题；复杂题依赖起始物提示，正确结构进入候选不等于首选命中。未评估二维 NMR、立体化学、复杂天然产物及多种溶剂，结果不能替代实验确认。

[原文](https://www.anthropic.com/research/making-claude-a-chemist)
