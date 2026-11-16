---
article_id: 7d137d4be25d7c1d0f63
source_content_hash: 05ae112847eda199ac244b56572769f951ea78d734ec71f2a00c24358ca21463
generated_at: '2026-11-16T15:48:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 05ae112847eda199ac24
source_anchor: Neural Message Passing for Quantum Chemistry
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:37+00:00'
  source_content_hash: 05ae112847eda199ac244b56572769f951ea78d734ec71f2a00c24358ca21463
  reading_scope: full_text
---

# MPNN：用于量子化学分子性质预测的消息传递神经网络报告

报告提出 Message Passing Neural Networks（MPNN）统一框架，将 Duvenaud 分子卷积、GG-NN、Interaction Networks、Molecular Graph Convolutions、DTNN 及基于拉普拉斯的图卷积等八类图模型改写为消息函数、顶点更新函数与读出函数三个组件的组合。作者以 QM9 数据集（约134k个含H、C、O、N、F、最多9个重原子的小分子，13个DFT计算性质）为基准，在统一划分（10k验证、10k测试）下做了超参搜索（每模型-目标50次）、消息函数（边网络、配对消息）、虚拟边/master节点/set2set读出、多塔结构和输入表示等变体实验。最佳变体 enn-s2s 使用边网络消息函数、set2set 输出并将氢原子显式作为图节点，在全部13个目标上达到当时最先进水平，平均误差比为0.68（化学精度倍数），其中11个目标达到化学精度；五模型集成进一步降至0.52。不使用空间信息时，加入虚拟边、master节点或 set2set 输出可把平均误差比从3.47降至2.57-2.90，仅用拓扑即有5个目标达到化学精度。报告还提出多塔（towers）结构在相似计算量下扩展隐状态维度，并在12/13目标上优于基线。

**阅读价值：**为图神经网络用于分子性质预测提供了统一的MPNN概念框架和系统消融实验：读者可据此理解各类图模型间的等价关系，复现或设计化学预测模型时可参考其消息函数选择、显式氢节点、距离分箱、set2set读出等具体设计结论，以及报告的QM9标准化对比结果。

**证据与限制：**结果限于QM9中最多9个重原子的小分子和13个DFT近似目标；化学精度是相对DFT标签而非实验真值衡量，DFT本身相对真实物理量仍有系统与随机误差。模型推理比DFT快约30万倍，但训练使用DFT特征时（如部分电荷）不能用于实际应用，最先进结果未使用该特征。报告自述模型向更大图/更大分子的泛化仍是未解决问题，多塔与边网络函数的组合未能带来进一步改进。

[原文](https://arxiv.org/pdf/1704.01212)
