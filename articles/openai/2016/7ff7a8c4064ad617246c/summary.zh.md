---
article_id: 7ff7a8c4064ad617246c
source_content_hash: 8bcda86f414b7fac44d8f38397ecc80ab990647632e9ff2684e0084830efbbe9
generated_at: '2026-11-13T06:43:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b6bdb6cea6f78a
source_anchor: The student learns to predict an output chosen by noisy voting among
  all of the teachers
validation: schema, Chinese text, exact source anchor, source version
---

# 利用私有训练数据进行深度学习的半监督知识迁移

文章摘要介绍教师集成私有聚合方法 PATE：多个教师模型分别使用互不重叠的敏感数据训练，再通过带噪声的投票结果指导学生模型，教师本身不公开。学生无法直接访问单个教师或底层数据，其隐私性质可用差分隐私形式化描述，即使攻击者能检查学生内部结构也成立。作者报告，结合改进的隐私分析与半监督学习，该方法在 MNIST 和 SVHN 上取得了当时领先的隐私与效用权衡。

**阅读价值：**为敏感数据场景提供通过教师集成向可发布模型迁移知识的研究思路，并说明隐私保证可以覆盖模型内部可见的攻击情形。

**证据与限制：**页面仅提供摘要，未给出具体隐私预算、噪声设置或实验数值；结果限于所述图像数据集，医疗记录只是动机示例，并非临床验证。

[原文](https://openai.com/index/semi-supervised-knowledge-transfer-for-deep-learning-from-private-training-data)
