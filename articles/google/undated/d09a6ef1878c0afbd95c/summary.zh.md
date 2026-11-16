---
article_id: d09a6ef1878c0afbd95c
source_content_hash: 781d27699911eb319a6e0c899ccd38697335c7c0b45b696c823f2590e4865846
generated_at: '2026-11-16T15:47:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 781d27699911eb319a6e
source_anchor: A7D CASP13 submissions were produced by three variants of an automatic
  free­modelling structure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:26+00:00'
  source_content_hash: 781d27699911eb319a6e0c899ccd38697335c7c0b45b696c823f2590e4865846
  reading_scope: full_text
---

# A7D CASP13 技术报告：基于深度学习打分的从头蛋白质结构预测

报告介绍 DeepMind 与 UCL 团队提交 CASP13 的 A7D 自由建模结构预测系统，由三个变体组成，均使用 HHBlits 和 PSI-BLAST 生成的 MSA 与 profile，不使用模板和服务器预测，除少数情况外无人工干预。打分依赖两个深度残差卷积神经网络：一个基于 PDB 非冗余子集训练，用 MSA 特征预测残基间 C-beta 原子距离并计算似然得分；另一个直接输出综合结构几何、MSA 特征和接触预测的得分。结构建模有两种路径：其一是用 DRAW 模型采样 9 残基骨架片段，在记忆增强的模拟退火中做片段组装（Variant 1 加 Rosetta score2，Variant 2 不用 Rosetta），多轮退火使用前轮生成的结构片段，再做 Rosetta fast relax 松弛和结构域组装；其二是 Variant 3，不做结构域切分，用梯度下降直接优化由距离得分、扭转角预测似然和 score2 组合的全链打分。每个目标提交 5 个排名预测，T0975 起并行使用变体 1 和 3，候选结构偏向从变体 2 或 3 中选取，少数情况手动排名。

**阅读价值：**了解 AlphaFold 前身在 CASP13 的具体方法设计：双网络打分（残基距离预测与直接打分）、片段组装模拟退火与梯度下降全链优化三条流水线，以及无模板自由建模时的结构域切分和诱饵选择策略，对理解深度学习打分如何接入传统结构预测流程有直接参考价值。

**证据与限制：**这是 CASP13 时期的方法报告，描述的是当时的系统实现，不代表后续版本。结果依赖 MSA 质量，蛋白复合物中每条链独立处理，未评估复合物界面；部分诱饵选择和 T0999 域切分含人工干预；报告未给出系统性的精度数值或与其它参赛组的对比。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-using-ai-for-scientific-discovery/A7D_AlphaFold.pdf)
