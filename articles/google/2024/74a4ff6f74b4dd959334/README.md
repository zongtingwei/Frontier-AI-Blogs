# TacticAI 用几何深度学习辅助足球角球战术

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-19

TacticAI 将球员及位置、速度等特征表示为图，并利用球场四种反射对称约束预测，兼具接球者、射门预测、相似角球检索和反事实布阵生成。其首选检索结果被专家判定相关的比例为63%，直接比较位置相似性的基准为33%；利物浦 FC 专家的盲评中，生成建议在90%的比较里优于真实原布阵。

### 用途

教练可用它检索历史相似角球、评估替代站位，并快速查看为降低射门或接球概率而提出的防守调整。

### 证据与限制

验证集中于角球、有限金标准数据及利物浦 FC 合作专家；检索相关性和盲评偏好不等于建议已在实战中提高胜率或减少失球。

[原文](https://deepmind.google/blog/tacticai-ai-assistant-for-football-tactics)
