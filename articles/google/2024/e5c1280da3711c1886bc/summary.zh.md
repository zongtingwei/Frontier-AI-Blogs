---
article_id: e5c1280da3711c1886bc
source_content_hash: 2b8f1834ba804101656c1cd7ffb8643b0a8938d0e7e12137fad90dee66919c3c
generated_at: '2026-11-16T11:22:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2b8f1834ba804101656c
source_anchor: After processing the inputs, AlphaFold 3 assembles its predictions
  using a diffusion network
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:38+00:00'
  source_content_hash: 2b8f1834ba804101656c1cd7ffb8643b0a8938d0e7e12137fad90dee66919c3c
  reading_scope: full_text
---

# AlphaFold 3：预测多类生物分子的联合结构与相互作用

博客介绍发表于 Nature 的 AlphaFold 3：以分子列表为输入，结合改进的 Evoformer 与扩散网络，预测蛋白质、DNA、RNA、小分子及化学修饰的联合三维结构。官方报告称，其在 PoseBusters 基准上的准确度比最佳传统方法高50%，且无需输入结构信息。当时推出的 AlphaFold Server 面向非商业研究免费开放；2024年11月更新说明，模型代码与权重已发布供学术使用。

**阅读价值：**可为复合物结构、配体结合和抗体相互作用研究提供计算假设，辅助选择实验验证方向；药物设计用途属于研究参考。

**证据与限制：**准确度提升属于结构预测基准结果，并非药物疗效、临床成功或全面湿实验验证。服务器当时仅提供多数能力，配体、离子与修饰的支持范围有限；免费服务器与代码权重的用途条件分别为非商业研究和学术使用。

[原文](https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model)
