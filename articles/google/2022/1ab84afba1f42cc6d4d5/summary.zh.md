---
article_id: 1ab84afba1f42cc6d4d5
source_content_hash: c74c4a5751031ca55d2df49efdcbbf226de44b9c3d2f63fa9a3b689d256ab3df
generated_at: '2026-11-16T11:12:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c74c4a5751031ca55d2d
source_anchor: Both of these methods relied on deep neural networks that are trained
  to predict properties
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:10+00:00'
  source_content_hash: c74c4a5751031ca55d2df49efdcbbf226de44b9c3d2f63fa9a3b689d256ab3df
  reading_scope: full_text
---

# AlphaFold：用计算方法预测蛋白质三维结构

博客介绍早期 AlphaFold 仅依据遗传序列预测蛋白质三维结构，并在 CASP13 参赛排名中位列第一，重点处理不使用已解析蛋白模板的从头建模。两个方法都以神经网络预测氨基酸残基间距离和化学键角度，再把预测转为结构评分：一种用生成网络提出新片段并反复替换，另一种对整条蛋白链直接做梯度下降优化。文章将结构预测与疾病研究、药物发现和蛋白设计联系起来，但把这些应用写作未来潜力。

**阅读价值：**可用于理解从序列到距离与角度分布、结构评分再到构象搜索的技术链路，以及片段生成和全链梯度下降两类优化思路；CASP 排名提供当时的计算预测竞赛参照。

**证据与限制：**这是当时官方对 CASP13 早期结果的报告，发表时论文尚未发布；页面虽补充了 2022 年 7 月结构预测发布的信息，本文证据仍限于计算预测竞赛，不是湿实验验证、药物疗效或临床结果。疾病治疗、环境应用和实验降本均未在文中得到量化验证。

[原文](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery)
