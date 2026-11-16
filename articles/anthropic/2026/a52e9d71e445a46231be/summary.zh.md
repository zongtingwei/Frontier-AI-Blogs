---
article_id: a52e9d71e445a46231be
source_content_hash: 266c4b6fe8a98fc7e653d2c5d079aa767141ffd0791cb3be39ad4baa2985d7c2
generated_at: '2026-11-16T06:30:44+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 266c4b6fe8a98fc7e653
source_anchor: By the end of this effort, we produced 354 binders against 14 of 15
  targets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:44+00:00'
  source_content_hash: 266c4b6fe8a98fc7e653d2c5d079aa767141ffd0791cb3be39ad4baa2985d7c2
  reading_scope: full_text
---

# Claude 编排蛋白结合物设计与解析化学实验数据

官方报告，Mythos Preview 与 Opus 4.8 自主调用专用蛋白设计和折叠模型，提交的1,320个设计经外部实验室湿实验检测，得到针对15个靶点中14个的354个结合物，各实验设置命中率为22.6%至35.1%。另一项常规质控样本实验中，Opus 5 从原始文件出发，分别用23和19分钟完成 NMR 与 LC-MS 分析，逐峰氢计数与实验室结果相差不超过0.08，纯度结果为96.4%，实验室为96.33%。

**阅读价值：**公开的提示词及体内外计算与实验数据可为结合物设计流程研究提供参考；化学案例展示了原始仪器文件解码、谱峰定量、结果自检及复用解析代码的具体流程。

**证据与限制：**蛋白设计使用大量 GPU 算力和专用模型，MBP 靶点未获得确认结合物，命中率与亲和力仍计划进一步表征；与既往活动的比较并非统一条件下的人机对照。湿实验结合不等于药效或临床疗效；化学结果仅来自一个质控样本，报告交付时差也不能直接视为人工分析耗时差。

[原文](https://www.anthropic.com/research/Claude-accelerates-protein-design)
