# 利用私有训练数据进行深度学习的半监督知识迁移

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-10-18

文章摘要介绍教师集成私有聚合方法 PATE：多个教师模型分别使用互不重叠的敏感数据训练，再通过带噪声的投票结果指导学生模型，教师本身不公开。学生无法直接访问单个教师或底层数据，其隐私性质可用差分隐私形式化描述，即使攻击者能检查学生内部结构也成立。作者报告，结合改进的隐私分析与半监督学习，该方法在 MNIST 和 SVHN 上取得了当时领先的隐私与效用权衡。

### 用途

为敏感数据场景提供通过教师集成向可发布模型迁移知识的研究思路，并说明隐私保证可以覆盖模型内部可见的攻击情形。

### 证据与限制

页面仅提供摘要，未给出具体隐私预算、噪声设置或实验数值；结果限于所述图像数据集，医疗记录只是动机示例，并非临床验证。

[原文](https://openai.com/index/semi-supervised-knowledge-transfer-for-deep-learning-from-private-training-data)
