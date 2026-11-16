---
article_id: 9a7d9f24276ac9de3ce2
source_content_hash: 7430b9e2a94d5dac77280b1fb8e84148357746238f0c0265f53a1dae813f64cc
generated_at: '2026-11-16T11:05:33+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7430b9e2a94d5dac7728
source_anchor: AlphaGeometry solved 25 problems under competition time limits
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:33+00:00'
  source_content_hash: 7430b9e2a94d5dac77280b1fb8e84148357746238f0c0265f53a1dae813f64cc
  reading_scope: full_text
---

# AlphaGeometry：达到 IMO 奖牌水平的几何定理证明 AI 系统

DeepMind 在 Nature 发表的 AlphaGeometry 采用神经符号方法：语言模型预测需要添加的辅助构造（点、线、圆），符号演绎引擎据此推进证明，两者交替循环。通过“符号演绎与回溯”从十亿随机图形中生成一亿条去重后的合成训练数据，无需人类示范。在 2000–2022 年 IMO 几何题构成的 IMO-AG-30 基准上，AlphaGeometry 在竞赛时限内解出 25 题，接近人类金牌选手平均 25.9 题，此前最优的“吴方法”为 10 题；官方称其足以通过 2000 与 2015 年 IMO 的铜牌线。

**阅读价值：**了解神经符号推理与大规模合成数据训练如何结合的范例；代码与模型已开源，可用于几何定理证明研究或复现其合成数据生成流程。

**证据与限制：**仅适用于几何类问题（IMO 每场约六题中通常仅两题几何，约占三分之一），金牌选手的对比为平均分而非个别年份；方案经机器验证并由前金牌选手 Evan Chen 抽样评估，但泛化到更广数学领域尚属未来目标。

[原文](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry)
