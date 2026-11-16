---
article_id: 244ccad8664efd18e77c
source_content_hash: 202e40bc35847641d3185802b65700d1529cb968bd84b4cb33eef51e280b7670
generated_at: '2026-11-16T15:44:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 202e40bc35847641d318
source_anchor: The key principle of the Compressive Transformer is to compress these
  old memories, instead of discarding them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:35+00:00'
  source_content_hash: 202e40bc35847641d3185802b65700d1529cb968bd84b4cb33eef51e280b7670
  reading_scope: full_text
---

# Compressive Transformer：用于长程序列建模的压缩记忆Transformer技术报告

报告由DeepMind团队提出Compressive Transformer，在TransformerXL基础上将旧记忆不直接丢弃，而是按压缩率c经压缩函数（如1D卷积、池化、most-used）映射到更小的压缩记忆中，并探索BPTT、自编码与注意力重构等辅助压缩损失，其中注意力重构损失效果最好。评测方面：Enwik8字符级语言建模达0.97 bpc，WikiText-103达17.1困惑度（较TransformerXL提升1.2点，其中罕见词改进约20%）；自建书籍级长文本基准PG-19（28,752本书、约11GB文本）上36层模型测试困惑度33.6优于TransformerXL的36.3；在24kHz语音建模中略优于WaveNet与TransformerXL，并在IMPALA强化学习智能体的物体匹配记忆任务中达到人类水平。报告还发现降低优化更新频率可改善长上下文训练的泛化。

**阅读价值：**了解通过压缩旧激活扩展注意力时间范围的具体方法与消融结论，包括压缩函数与辅助损失的选择依据；PG-19基准的构建细节与统计量可用于长上下文语言模型对比；更新频率、记忆大小扫描（如Enwik8最佳压缩记忆3072）等训练经验可直接用于复现长序列模型实验。

**证据与限制：**结果基于报告发布时的训练设置与硬件（TPUv3、V100），语音实验仅训练约一周、未至完全收敛，作者称结论有待进一步训练确认；RL实验仅限单一DMLab-30记忆任务、3个种子；作者指出任务若不含长程推理则该方法收益有限；PG-19结果仅作为该基准的初步基线。

[原文](https://arxiv.org/pdf/1911.05507)
