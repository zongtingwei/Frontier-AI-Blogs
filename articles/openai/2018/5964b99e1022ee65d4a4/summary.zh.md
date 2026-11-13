---
article_id: 5964b99e1022ee65d4a4
source_content_hash: 82a37287fc7bfb1df945ecf5f05de47cab692a5046b47cbc583d8e1a930dcc02
generated_at: '2026-11-13T15:46:02+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 82a37287fc7bfb1df945
source_anchor: The subjects given examples from the teacher had an average
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:02+00:00'
  source_content_hash: 82a37287fc7bfb1df945ecf5f05de47cab692a5046b47cbc583d8e1a930dcc02
---

# 通过分阶段训练学习可解释的教学示例

报告研究神经网络教师如何选择人类能够理解的教学示例，指出教师与学生联合优化可能形成任意编码，因此提出最佳响应训练：先让学生从随机抽取的概念示例中学习，再固定学生、训练教师选择或生成示例；双方使用循环神经网络处理示例序列，并从与人工直观策略的一致性及人类学习效果两个方面评估可解释性。实验覆盖矩形边界、双峰分布、布尔属性与层级概念，教师分别学会选择对角、两个峰值、仅共享必要属性的示例，以及最低共同祖先为目标概念的叶节点示例；布尔任务策略匹配率为87%，随机与联合训练分别为36%和0%，三个ImageNet子树的层级任务匹配率均为100%，联合训练最高为20%。在人类实验中，60名参与者的双峰分布概念识别平均准确率由随机示例组的8%提高至教师示例组的18%，80名参与者的布尔分类准确率由71%提高至76%，两项差异均报告为p<0.001，但前一任务绝对表现仍低，报告认为人类与网络对概念结构的先验差异可能限制教学迁移。

**阅读价值：**为教学示例选择和智能体通信研究提供可比较的训练基线，并展示如何同时用策略一致性与人类学习效果检验可解释性；可用于研究固定学习者假设对示例设计的影响。

**证据与限制：**证据来自四类受控概念任务，人类实验仅覆盖其中两类，且未比较联合训练示例对人类的教学效果；直观策略匹配不等于普遍可解释性。增加最佳响应轮次未进一步改善可解释性，更复杂教学与通信场景仍待验证。

[原文](https://arxiv.org/pdf/1711.00694)
