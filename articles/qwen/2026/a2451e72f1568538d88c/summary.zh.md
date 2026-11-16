---
article_id: a2451e72f1568538d88c
source_content_hash: fc3274f4ef3be3fc96b0ca67c6fc53ec5890e85947b441904893ae6941c185b1
generated_at: '2026-11-16T15:42:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc3274f4ef3be3fc96b0
source_anchor: "14 groups of SAEs across 7\n                                     \
  \            model variants from the Qwen3 and Qwen3.5 series, covering both dense\
  \ and mixture-\n                                                 of-expert"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:17+00:00'
  source_content_hash: fc3274f4ef3be3fc96b0ca67c6fc53ec5890e85947b441904893ae6941c185b1
  reading_scope: full_text
---

# Qwen-Scope：将稀疏自编码器特征转化为大模型开发工具的技术报告

报告介绍 Qwen-Scope，一套基于 Qwen 模型家族的开源稀疏自编码器（SAE）套件，共发布覆盖 Qwen3 与 Qwen3.5 系列 7 个模型变体（含 dense 与 MoE 架构）的 14 组 SAE 权重，对每个骨干模型的所有 transformer 层训练，宽度为隐层的 16 至 64 倍，采用 Top-k（50 或 100）激活规则与辅助损失减少死特征。报告展示 SAE 可超越事后分析、用于四类模型开发流程：（1）推理时 steering，无需改权重即可控制语言、概念与风格，如抑制中文特征消除英文回复中的语言混杂、激活文言特征实现文风转换；（2）评测分析，用特征覆盖率作为无需跑模型的基准冗余与相似度代理，17 个基准上与基于性能的冗余度 Spearman 相关约 0.85，并发现 MATH 覆盖 GSM8K 63% 特征；（3）数据中心工作流，少量毒性偏好特征即可做多语言毒性分类（英文 F1 超 0.90），且用 10% 发现数据可恢复约 99% 性能；特征驱动的安全数据合成在同等预算下达到 99.74% 目标特征覆盖，4k 真实+4k 合成安全数据的安全准确率（77.75）接近 120k 纯安全数据设置；（4）后训练优化，SASFT 通过辅助损失抑制语言特征，在多数设置下将代码切换率降低超 50%；在 DAPO 强化学习中用 SAE steering 合成稀有重复负样本，显著降低重复率。

**阅读价值：**可用于了解如何把 SAE 特征作为可复用的表示级接口，落地到模型调试、基准精简、多语言毒性检测、安全数据合成、SFT 抑制代码切换与 RL 减少重复等具体流程；开源的逐层 SAE 权重也可作为对 Qwen3/3.5 系列做机制可解释性研究的起点。

**证据与限制：**所有结果基于报告发布时的 Qwen3/Qwen3.5 系列模型与自建训练数据，其中 Qwen3.5-27B 的 SAE 基于 instruct 变体训练，其余基于 base 模型；特征冗余与覆盖率只是表示级代理，不必然等价于下游行为改善；跨语言毒性特征迁移随语言距离衰减（阿姆哈拉语、中文等较弱）；RL 中对重复特征的抑制会连带影响正常重复行为，故报告未采用训练期抑制；重复特征与良性重复共享，方法对通用能力的提升因任务而异，部分基准出现回退；企业自报的评测与效率结果未经第三方独立验证。

[原文](https://arxiv.org/pdf/2605.11887)
