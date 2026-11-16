---
article_id: ec1ba8189f622f325bbe
source_content_hash: 69d1286adeee75f15b7cbc3ba42986e0a00e256849f2a5187bec371ad6df08c4
generated_at: '2026-11-16T11:05:53+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 69d1286adeee75f15b7c
source_anchor: the path G→D→A is causal, whilst the path G→D→A←Q is non causal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:53+00:00'
  source_content_hash: 69d1286adeee75f15b7cbc3ba42986e0a00e256849f2a5187bec371ad6df08c4
  reading_scope: full_text
---

# 因果贝叶斯网络：实现更公平机器学习的灵活工具

博客介绍如何用因果贝叶斯网络（CBN）分析机器学习系统中的不公平问题。通过大学录取示例，CBN 作为可视化工具刻画敏感属性（如性别）影响决策的直接与间接因果路径，并区分不同不公平场景；作为定量工具，路径特定（反事实）推断可估计特定因果路径上的不公平程度，并用于后处理训练好的模型的决策，使其满足路径特定反事实公平。博客基于两篇相关论文，并提及 COMPAS 风险评估工具的公平性争议。

**阅读价值：**帮助研究者和监管者理解现有公平性准则（如统计均等、错误率均等）在哪些因果路径情形下会误判模型公平或不公平，为设计、审计决策系统提供分析框架。

**证据与限制：**博客指出判断数据中隐含的不公平场景可能困难甚至不可行，需专家知识与技术与社会学分析；还受限于准确识别 CBN 结构、混淆变量处理及复杂场景下的反事实推断。录取示例为假设性简化案例，结果属研究参考价值。

[原文](https://deepmind.google/blog/causal-bayesian-networks-a-flexible-tool-to-enable-fairer-machine-learning)
