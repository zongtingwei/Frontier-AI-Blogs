---
article_id: 6e2ed369e6496bb05919
source_content_hash: 8223c93b10432d46d48190185d929265e9f925a2bfac92750af2a5ed757ba901
generated_at: '2026-11-16T15:42:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8223c93b10432d46d481
source_anchor: We release 14 groups of SAEs covering 7 model variants from the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:16+00:00'
  source_content_hash: 8223c93b10432d46d48190185d929265e9f925a2bfac92750af2a5ed757ba901
  reading_scope: full_text
---

# Qwen-Scope：将稀疏自编码器特征转化为大模型开发工具的技术报告

Qwen团队发布开源SAE套件Qwen-Scope，覆盖Qwen3与Qwen3.5系列7个模型变体（含稠密与MoE架构）的全部transformer层，共14组SAE权重，扩展倍数为16或64倍隐藏维度，Top-k为50或100，训练时使用辅助损失减少死特征。报告演示四类应用：(1) 推理时特征转向，如抑制中文特征修复英文回答中的意外语言混入，或激活文言文特征实现风格迁移；(2) 评测分析，用特征覆盖率作为基准冗余与相似度的免评测代理，在17个基准上与基于性能的冗余度Spearman相关约0.85；(3) 数据工作流，少量SAE特征即可构建多语言毒性分类器（英文F1超0.90，仅需10%发现数据即可保留约99%性能），特征驱动的安全数据合成在匹配预算下达到99.74%目标特征覆盖，4k特征驱动合成+4k真实安全数据的安全准确率77.75接近120k纯安全数据设置；(4) 后训练优化，SASFT通过辅助损失抑制语言特征，在Gemma-2、Llama-3.1、Qwen3上多数设置将代码切换率降低超50%；RL中用SAE转向合成稀有负样本，在Qwen3-1.7B/8B/30B-A3上显著更快降低重复率。

**阅读价值：**为Qwen系列模型的可解释性研究与工程实践提供开源SAE权重及四类可复用流程：诊断与修复生成坏例、无评测地分析基准冗余与重叠以精简评测集、低成本构建多语言毒性分类器与定向安全数据合成、以及在SFT和RL中针对语言混入和无限重复等罕见失败模式提供显式训练信号。

**证据与限制：**结果基于Qwen系列模型与特定基准/数据集（如WildJailbreak、多语言毒性语料）的自报实验；特征覆盖率仅是表示层面的代理指标，不保证下游行为改善；RL方法的下游基准变化有涨有跌，主要收益限于降低重复；跨语言毒性特征迁移随语言距离衰减（阿拉伯语、中文、阿姆哈拉语较弱）；报告日期标注为2026-04-30，具体能力以当时发布版本为准。

[原文](https://qianwen-res.oss-accelerate.aliyuncs.com/qwen-scope/Qwen_Scope.pdf)
