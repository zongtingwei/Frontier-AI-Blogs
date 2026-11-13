---
article_id: b20b3e8f92bfa6d99c9d
source_content_hash: ebf49397eadb2b2053e6242427fa98028f7804c99405c2d37645d4c0e5754c7f
generated_at: '2026-11-13T15:44:41+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ebf49397eadb2b2053e6
source_anchor: Sparse patterns showed increased speed and also better
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:41+00:00'
  source_content_hash: ebf49397eadb2b2053e6242427fa98028f7804c99405c2d37645d4c0e5754c7f
---

# Sparse Transformer：通过稀疏注意力生成长序列

报告提出 Sparse Transformer，以跨步式和固定式稀疏连接分解完整注意力，使位置间信息通过多步传播，将所研究二维分解的注意力复杂度从 O(n²)降至 O(n√n)，并结合预激活残差结构、随深度缩放的初始化、反向传播重计算及专用稀疏计算核，支持更深网络和更长序列。研究将图像、文本与原始音频表示为离散序列，报告 CIFAR-10和 ImageNet 64×64的密度建模结果分别为2.80和3.44比特/维，优于所列既有结果，Enwik8达到0.99比特/字节，与更大 Transformer-XL持平；注意力模式的效果依赖数据，固定式适合该文本实验，跨步式在文本上明显较差。音频实验覆盖65,536至1,048,576步，但受显存约束，模型参数量从1.52亿降至300万，比特/字节从1.97恶化至2.99，作者也观察到长序列样本质量下降，因此百万步结果体现可扩展性，不能等同于百万步高质量生成。

**阅读价值：**为长序列自回归模型提供注意力稀疏化、深层训练和显存优化的组合参考，并通过跨模态对照说明应按数据结构选择连接模式，同时分别评估似然、计算成本和生成质量。

**证据与限制：**密度建模指标不等同于生成内容的语义质量，样本连贯性的判断主要来自作者观察；ImageNet主要指标仅报告一次运行，音频因数据处理细节不明未与既有工作直接比较，超长序列还伴随模型容量显著缩减。

[原文](https://arxiv.org/pdf/1904.10509)
