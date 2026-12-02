---
article_id: aefb1c9234289f7ff7c5
source_content_hash: 5d3481a21ad9a13266bc98fd6bf3bc7167245e711bc7200441a4c66397791b1e
generated_at: '2026-12-02T01:35:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5d3481a21ad9a13266bc
source_anchor: Trained on more than 564 million cell states, CellGemma predicts how
  cells react across four major types of biological interventions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:35:19+00:00'
  source_content_hash: 5d3481a21ad9a13266bc98fd6bf3bc7167245e711bc7200441a4c66397791b1e
  reading_scope: full_text
---

# CellGemma：预测细胞对候选治疗的反应以加速癌症研究

博客介绍 Google DeepMind 的开源基础模型 CellGemma，基于 Gemma 4 E4B 架构，在超过5.64亿细胞状态上训练，可预测细胞对化学药物、细胞因子、CRISPR基因扰动和真实治疗四类干预的反应。模型为每个基因分配约2万个专用token，将细胞表示为“细胞句子”，只输出相对平均反应的基因变化；体积为去年27B模型的六分之一，可在单张工作站GPU上本地运行。与学术伙伴合作中，模型对近2万基因和1.5万药物做了超过百万次虚拟筛选，优先候选药物在甲状腺癌细胞系中验证可提高GPNMB蛋白表达，预处理后与GPNMB CAR T细胞共培养可清除原本CAR T单独无法清除的肿瘤细胞。

**阅读价值：**研究人员可在本地工作站低成本运行大规模虚拟筛选，参考模型给出的药物与基因靶点优先级，再进入湿实验验证；模型权重以 Apache 2.0 许可在 Hugging Face 等平台提供。

**证据与限制：**湿实验验证仅限甲状腺癌细胞系的CAR T共培养概念验证，未涉及体内或临床结果；模型预测针对转录层面的基因活动变化，博客称其在32项基准评测中为唯一超过人群平均的模型，但实际疗效因细胞类型和情境而异，筛选结果仅具参考价值。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma)
