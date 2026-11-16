---
article_id: 74a4ff6f74b4dd959334
source_content_hash: 6f609f7cbb424e281a1cbd57082944a1d6ced27c10dad8e82849601674bd52b3
generated_at: '2026-11-16T11:11:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6f609f7cbb424e281a1c
source_anchor: TacticAI’s suggestions were preferred by human expert raters 90% of
  the time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:56+00:00'
  source_content_hash: 6f609f7cbb424e281a1cbd57082944a1d6ced27c10dad8e82849601674bd52b3
  reading_scope: full_text
---

# TacticAI 用几何深度学习辅助足球角球战术

TacticAI 将球员及位置、速度等特征表示为图，并利用球场四种反射对称约束预测，兼具接球者、射门预测、相似角球检索和反事实布阵生成。其首选检索结果被专家判定相关的比例为63%，直接比较位置相似性的基准为33%；利物浦 FC 专家的盲评中，生成建议在90%的比较里优于真实原布阵。

**阅读价值：**教练可用它检索历史相似角球、评估替代站位，并快速查看为降低射门或接球概率而提出的防守调整。

**证据与限制：**验证集中于角球、有限金标准数据及利物浦 FC 合作专家；检索相关性和盲评偏好不等于建议已在实战中提高胜率或减少失球。

[原文](https://deepmind.google/blog/tacticai-ai-assistant-for-football-tactics)
