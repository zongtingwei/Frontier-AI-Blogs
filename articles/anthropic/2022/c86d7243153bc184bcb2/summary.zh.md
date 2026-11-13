---
article_id: c86d7243153bc184bcb2
source_content_hash: dd49db27863480f1a9ca4a6202763252e074817602e1ac1d1bed221670e957fd
generated_at: '2026-11-13T15:42:23+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: dd49db27863480f1a9ca
source_anchor: We find a strong double descent phenomenon, in which repeated data
  can lead test
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:23+00:00'
  source_content_hash: dd49db27863480f1a9ca4a6202763252e074817602e1ac1d1bed221670e957fd
---

# 重复数据学习的缩放规律与机制可解释性

报告结合缩放规律与机制可解释性研究重复数据的影响：将随机抽取的重复子集与其余不重复文本混合，改变模型规模、重复子集大小及其占训练词元的比例，以固定1000亿词元训练解码器式Transformer，并用独立测试集损失、段落复制和前缀匹配评估性能。实验发现损害集中在特定重复频率区间，伴随重复子集训练损失趋近零，测试损失出现双下降或长平台；约8亿参数模型将相当于训练词元总量0.1%的数据重复约100次、形成10%的重复词元时，表现可降至接近3.4亿参数对照模型，且仅3%的重复词元在最不利频率下就可使复制任务的等效模型规模降至约三分之一。前缀匹配与小型注意力模型检查显示，复制能力下降伴随归纳头相关指标受损，Python训练也观察到类似现象，重复预训练的负面影响在部分微调实验中仍然存在；但记忆占用容量、挤压泛化机制仍属解释假说，实验主要衡量损失，不能直接推定下游任务同幅度退化。

**阅读价值：**为训练语料去重、重复采样比例选择和异常学习曲线诊断提供研究参考：可同时监测重复子集损失、独立测试损失及复制能力，识别总体损失可能掩盖的特定能力退化。

**证据与限制：**所有模型采用固定训练词元预算，并非按计算最优配置比较；重复对象是随机子集，不能直接代表高质量语料的有意加权。退化区间拟合存在噪声，对超大模型的结论属于外推；未评估下游NLP任务或系统研究正则化，归纳头受损的具体因果机制也未得到明确验证。

[原文](https://arxiv.org/pdf/2205.10487)
