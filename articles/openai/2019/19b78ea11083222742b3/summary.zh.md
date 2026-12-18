---
article_id: 19b78ea11083222742b3
source_content_hash: fc237f7b78f1c8b52c9d021658fa2ff3a06df53bc4a7c15cd912e596381ccc3b
generated_at: '2026-12-18T01:57:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc237f7b78f1c8b52c9d
source_anchor: performance first improves, then gets worse, and then improves again
  with increasing model size, data size, or training time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:08+00:00'
  source_content_hash: fc237f7b78f1c8b52c9d021658fa2ff3a06df53bc4a7c15cd912e596381ccc3b
  reading_scope: full_text
---

# Deep double descent：模型、样本与训练轮数的三重双下降现象

博客介绍在 CNN、ResNets 和 transformers 中均观察到 double descent 现象：随模型规模、数据量或训练时间增加，测试误差先降后升再降，峰值出现在模型刚好能拟合训练集的“临界区域”。文章展示三种情形：模型规模双下降、样本非单调性（某个中间模型规模下，训练样本增至 4.5 倍反而损害测试性能）、以及训练更久可逆转过拟合的 epoch-wise 双下降。加入标签噪声会放大该现象，SGD 的隐式偏好被认为与过参数化区域出现良好模型有关。

**阅读价值：**帮助理解为何传统“模型越大越差”与“模型越大越好”两种观点都不完全成立；在训练大规模模型时可据此注意插值阈值附近的测试误差峰值，避免仅凭早期停止或正则化掩盖该现象，并据此解释更多数据反而变差的情形。

**证据与限制：**博客为 OpenAI 当时的研究性报告，属于实验观察与初步直觉解释，作者明确表示尚未完全理解其发生机制，将其列为重要开放问题；现象在不使用 early stopping 或正则化时最明显，样本非单调性结果基于语言翻译任务上的 transformers 实验，非普适结论。

[原文](https://openai.com/index/deep-double-descent)
