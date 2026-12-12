---
article_id: f77cad6a746f54dd9578
source_content_hash: cafd76acb719bab8ba49082f88417cd880f0066256cb32ecc20a93d8d2c6c20f
generated_at: '2026-12-12T02:55:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cafd76acb719bab8ba49
source_anchor: Fast, Data-driven Congestion Management using
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:55:18+00:00'
  source_content_hash: cafd76acb719bab8ba49082f88417cd880f0066256cb32ecc20a93d8d2c6c20f
  reading_scope: full_text
---

# CANOS-PST：用图神经网络快速优化移相变压器档位缓解电网拥塞

报告介绍Google DeepMind提出的CANOS-PST，一个在市场出清后、发电机出力固定的场景下，通过优化移相变压器（PST）离散档位来缓解输电线路过载的图神经网络方法。模型采用encode-process-decode架构，在训练中嵌入可微Newton–Raphson潮流求解层，由构造保证AC功率平衡，并以无监督约束惩罚损失（含Lagrangian对偶加权电压约束）训练。数据集基于GOC3的37、617、1576节点网络，通过多轴随机扰动加AC OPF求解生成拥塞场景，每个网格含27,000条训练样本。结果：在1576节点网络上，CANOS-PST将总过载降低31%，比初始状态的最大线路负载率降低5.1%、过载线路数降低21%，与Relax-then-Round数值基线的拥塞缓解差距在7.6个百分点以内；单实例求解毫秒级，比IPOPT基线快76倍，批量256时可快2,456倍。电压违反很小（37节点上最大约5.65×10⁻³ pu）。

**阅读价值：**用于了解图神经网络结合可微潮流求解器求解含离散控制的AC约束优化问题的完整设计：包括混合整数问题的无监督训练策略、隐式梯度实现、拥塞场景数据生成流程，以及与Relax-then-Round、Fixed-PSTs基线的评测协议和指标（总过载、最大线路负载率、过载线路数、电压违反）。

**证据与限制：**结果基于GOC3合成网格与随机扰动生成的场景，非实际电网运行数据；仅考虑静态基态快照，未涉及N-1 contingency分析或多周期优化；PST单独无法消除全部拥塞，残余过载需配合拓扑重构、母线开关和再调度等手段；报告自称CANOS-PST在全部测试样本上收敛，而IPOPT数值基线在1576节点上收敛率较低（Fixed-PSTs约79.4%、两阶段Relax-then-Round约59.7%），部分指标在方法均收敛的交集子集上报告；结果按10个随机种子平均，为研究报告结论，不代表已部署系统。

[原文](https://arxiv.org/pdf/2612.08029)
