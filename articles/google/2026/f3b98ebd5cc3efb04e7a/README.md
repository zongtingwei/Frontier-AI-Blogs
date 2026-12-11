# AlphaFold Kinome预测激酶信号网络

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

博客介绍基于AlphaFold 3的AlphaFold Kinome，将激酶、全长靶蛋白和化学辅因子联合建模，并与EMBL-EBI发布六个物种逾1.5亿条预测。官方评测称，人类位点中已知激酶通常进入前12名，湿实验肽筛选为前33名；模型仅用人和小鼠数据训练，在裂殖酵母中达到中位第4名，Ark1部分新靶点经活细胞实验支持。

### 用途

可用带置信度的候选激酶排序缩小实验范围，并辅助重建信号通路和提出可检验假设。

### 证据与限制

多数结果是计算预测，不能替代细胞时空共定位或实验确认；极低信任位点应弃权。Ark1活细胞验证仅支持所测酵母靶点，官方性能数字不等于其他物种或疾病疗效。

[原文](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell)
