---
article_id: f3b98ebd5cc3efb04e7a
source_content_hash: 3afe79ccdb1999a885bc73f8d03b7e4a80f3d38f164c4ebcb5766a45bb695191
generated_at: '2026-12-11T03:01:16+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3afe79ccdb1999a885bc
source_anchor: AlphaFold Kinome predicts how a cell’s signaling enzymes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:16+00:00'
  source_content_hash: 3afe79ccdb1999a885bc73f8d03b7e4a80f3d38f164c4ebcb5766a45bb695191
  reading_scope: full_text
---

# AlphaFold Kinome预测激酶信号网络

博客介绍基于AlphaFold 3的AlphaFold Kinome，将激酶、全长靶蛋白和化学辅因子联合建模，并与EMBL-EBI发布六个物种逾1.5亿条预测。官方评测称，人类位点中已知激酶通常进入前12名，湿实验肽筛选为前33名；模型仅用人和小鼠数据训练，在裂殖酵母中达到中位第4名，Ark1部分新靶点经活细胞实验支持。

**阅读价值：**可用带置信度的候选激酶排序缩小实验范围，并辅助重建信号通路和提出可检验假设。

**证据与限制：**多数结果是计算预测，不能替代细胞时空共定位或实验确认；极低信任位点应弃权。Ark1活细胞验证仅支持所测酵母靶点，官方性能数字不等于其他物种或疾病疗效。

[原文](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell)
