---
article_id: 4262bcfb255e79329966
source_content_hash: 6072bade27a373d79494b128ce430a50fe54ae2b30b40af85d844a8ac1168810
generated_at: '2026-11-16T15:49:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6072bade27a373d79494
source_anchor: we developed and validated a DL algorithm using CFP from the AREDS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:07+00:00'
  source_content_hash: 6072bade27a373d79494b128ce430a50fe54ae2b30b40af85d844a8ac1168810
  reading_scope: full_text
---

# 用深度学习从眼底彩色照片预测1年内进展为新生血管性AMD的研究报告

该报告来自 Google AI Healthcare，开发并验证了一个基于 Inception-v3（late fusion 处理立体对眼底照片，约2200万参数，ImageNet 预训练初始化）的深度学习算法，使用 AREDS 数据库（4,628名患者、9,221只眼、71,772对立体眼底照片）预测1年内进展为新生血管性年龄相关性黄斑变性（nvAMD），并通过10折交叉验证与人工4类别和9步分级比较。在无/早期/中期AMD组，算法在80%特异度下灵敏度为78±6%（AUC 0.88±0.02），高于9步分级的67±8%和4类别分级的48±3%；在中期AMD组，算法灵敏度57±6%（AUC 0.77±0.04），高于9步分级的36±8%，4类别分级表现为随机水平。预测风险最高四分位的实际进展率为12.4%（无/早/中期组，基线3.7%）和17.2%（中期组，基线7.2%），最低四分位低于1%。附录中的两阶段模型实验表明算法优势部分来自人工分级的不一致性，部分来自识别现有分级未覆盖的特征。

**阅读价值：**可用于了解基于眼底照片直接进行nvAMD短期进展预测的建模方法（二元分类而非复现分级），包括交叉验证设计、避免就诊次数偏差的采样策略，以及分级尺度粒度对进展预测影响的消融分析；对 AMD 风险分层和临床试验人群富集的研究设计有参考价值。

**证据与限制：**这是回顾性研究报告结果，尚未在真实临床环境中验证。地面真值仅基于眼底照片分级，未用荧光素血管造影确认 nvAMD。模型使用立体眼底照片输入，可能不适用于筛查项目中的二维图像。AREDS 队列以高加索人为主，缺乏族群多样性。灵敏度为80%特异度设定点下的交叉验证均值，不构成临床诊断或疗效证据。

[原文](https://arxiv.org/pdf/1904.05478)
