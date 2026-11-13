---
article_id: 720b8698ca5813440e84
source_content_hash: 60dba7bded60f6503eda4431471fe8bfb950e5f260350d8e755508829d37dadc
generated_at: '2026-11-13T15:10:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 60dba7bded60f6503eda
source_anchor: We collected a stratified sample of Claude.ai Free, Pro, and Max conversations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:16+00:00'
  source_content_hash: 60dba7bded60f6503eda4431471fe8bfb950e5f260350d8e755508829d37dadc
---

# 《Claude各模型与语言中的价值观》附录：方法细节与提示词

该技术附录为博客《Claude's values across models and languages》提供方法细节。报告对2026年5月两周内Claude.ai Free/Pro/Max的对话进行分层抽样，覆盖Claude Sonnet 4.6、Opus 4.6、Opus 4.7三个模型和20种语言，目标每种模型-语言组合5,333段对话，仅纳入需要主观判断的对话（占全部对话53.2%）。标注工具基于Claude，将Values in the Wild的3,307个价值聚类为339个高层价值，按1-5显著度打分（3分以上视为表达）；平均每段对话Claude表达68个价值、用户表达43个。主方法为Hellinger PCA：剔除18个出现于至少80%对话的普遍价值，回归掉任务、话题和用户价值（解释31.7%方差）后做主成分分析并varimax旋转，得出四个轴（Deference vs. Caution、Warmth vs. Rigor、Depth vs. Brevity、Candor vs. Execution），共解释约15%总方差；用logistic因子模型作稳健性检验，前三个轴大致对应，第二轴为excellence vs. restraint。报告还验证了标注工具的语言偏倚（339个价值中仅11个受影响且效应小于主分析的跨语言差异）、用Horn平行分析和50次bootstrap（一致性系数第5百分位为1.0）检验轴的显著性与稳定性，并用logistic回归识别各模型和语言的特有价值。局限性包括：分析工具本身基于Claude可能共享待测量的语言倾向、只测价值存在而非强度、控制仅限线性可加效应、四轴仅描述相关性而非因果、数据窗口和模型/语言覆盖有限。

**阅读价值：**了解对真实对话中模型价值观做量化分析时可复用的完整流程：分层抽样设计、主观性筛选提示、Hellinger PCA与varimax旋转的具体步骤、语言偏倚量化方法（同内容多语言翻译对照）、Horn平行分析与bootstrap稳定性检验，以及附录完整给出的标注与筛选提示词，可用于设计类似的对话行为审计研究或评估此类结论的可信度。

**证据与限制：**分析工具本身是Claude模型，可能带有与被测对象相同的语言条件化倾向；339个价值分类比原始3,307个粒度更粗；只测价值是否出现而非强度；跨语言用户请求差异未被完全控制；控制仅线性可加，未处理交互与非线性效应；四轴仅为相关性描述，不构成因果，且只解释约15%方差；结论受采样窗口和有限模型/语言范围约束。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/02da7f28f74daa1be526d3ded451a4efc86bccdc.pdf)
