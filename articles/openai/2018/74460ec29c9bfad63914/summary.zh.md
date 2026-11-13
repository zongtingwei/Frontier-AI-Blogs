---
article_id: 74460ec29c9bfad63914
source_content_hash: 755cf35ed230105ca88179203351a5195092dcbdda2f90e37b11efafe959629d
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: We also evaluated our approach on humans by giving them examples generated
  by the teacher network.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过教学实现可解释机器学习

文章提出一种两阶段机器教学方法：先用随机示例监督训练学生网络，再训练教师网络挑选少量、最能说明目标概念的示例，从而让机器间的交流仍与人类理解的概念对应。研究覆盖布尔、层级、概率及规则类概念，教师常通过改变无关属性、保留共同属性来帮助学生判断。官方报告，人类受试者使用教师选出的示例时，概念判断正确率高于使用随机示例时。

**阅读价值：**为教学样例选择及可解释的智能体交流提供方法参考，尤其说明了为何分阶段训练有助于避免双方形成难以理解的任意编码。

**证据与限制：**研究仅考察通过示例进行教学；文章未给出人类实验样本量、具体提升幅度，也未验证更广泛的交流形式。

[原文](https://openai.com/index/interpretable-machine-learning-through-teaching)
