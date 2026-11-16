---
article_id: 6cb4e633396d6f049c66
source_content_hash: 0129190b675685430aec7c971b55defaf1c476b21052e46365de0fa7cc2c837d
generated_at: '2026-11-16T15:43:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0129190b675685430aec
source_anchor: reducing expert review and model update times from weeks to under an
  hour
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:02+00:00'
  source_content_hash: 0129190b675685430aec7c971b55defaf1c476b21052e46365de0fa7cc2c837d
  reading_scope: full_text
---

# Agile Modeling：基于预训练嵌入的快速生物声学分类器构建报告

报告介绍一套面向被动声学监测（PAM）的 agile modeling 工作流：用固定的鸟类声学基础模型（Perch 或面向珊瑚礁的 SurfPerch，输入5秒32kHz音频，输出1280维嵌入）预计算全部音频嵌入，通过向量搜索快速生成训练样本，再训练线性分类器并用 top 10 + quantile 主动学习策略迭代标注，将专家评审和模型更新时间从数周缩短至一小时以内。三个真实案例：夏威夷 Hakalau 保护区的‘Akikōlea（‘Akiapōla‘au）与‘Alawī 成鸟/幼鸟分类（向量搜索比人工线性扫描快约43倍，平均每样本评审2.5秒，幼鸟监测用于评估繁育成功率）；印度尼西亚 Mars 珊瑚礁修复项目用 SurfPerch 为9个鱼类声音类型建模，累计人工标注3.09小时，分类器 ROC-AUC 最低0.98，健康站点日均检测数（483±342）高于修复站点（369±143）和退化站点（72±67）；圣诞岛对三种近乎无训练数据的特有鸟类建模，26.8万小时音频嵌入用 HPC 不到一天完成，ROC-AUC 均大于0.95。模拟实验（Hawai‘i、Anuraset、Weldy 数据集，1200次仿真）表明鸟声训练的嵌入优于通用音频嵌入（AudioMAE、VGGish、YAMNet），top 10 + quantile 主动学习策略跨数据丰度表现稳健，搜索评分函数选择影响不大，均衡搜索查询有利少见鸣声类型检索。

**阅读价值：**为生态学和保护研究者提供可复用的工作流设计与实践建议：嵌入模型选择（BirdNet v2.3、Perch、SurfPerch 等鸟声训练模型优于通用音频模型）、主动学习策略（top 10 + quantile）、多鸣声类型处理（均衡查询）和大数据规模下的采样做法；案例中的时间开销与分类器质量数据可用于估算自己项目的标注与算力成本。

**证据与限制：**三个案例研究的分类器质量由现场验证数据估计，模型评测结果依赖各站点数据和嵌入模型质量；珊瑚礁声音类型（sonotype）大多未在野外核实到具体物种，'croak' 的生物来源不明；夏威夷案例设计无法区分海拔与生态型效应，幼鸟鸣声密度可能受录音器与巢位距离影响；主动学习结论来自对已标注数据集的模拟实验，非真人标注全流程验证；报告描述的是2025年6月版本的方法与结果，ANN 搜索等扩展尚未实证。

[原文](https://arxiv.org/pdf/2505.03071)
