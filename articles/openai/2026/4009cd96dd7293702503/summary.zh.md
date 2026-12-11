---
article_id: 4009cd96dd7293702503
source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
generated_at: '2026-12-11T03:01:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9f6cdaf071f409ac266c
source_anchor: a benchmark of 100 tasks that span map reconstruction, atomic model
  building
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:01:56+00:00'
  source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
  reading_scope: full_text
---

# GPT‑6.2 Astra 用 AI 重建冷冻电镜分子结构：CryoAnalysisBench 基准介绍

博客介绍 OpenAI 与 Ligo Biosciences 联合构建的 CryoAnalysisBench，共 100 个任务，覆盖密度图重建、原子模型构建、局部分辨率提升及从原始电影到模型的全流程。GPT‑6.2 Astra 在不使用 RELION、Coot 等专业软件时自行编写 GPU 加速代码，在部分数据集上数小时内完成分析：apoferritin 达 1.50 Å、β-半乳糖苷酶 1.76 Å、20S 蛋白酶体 2.03 Å，超过 80% 复合物的骨架 Cα lDDT 达到至少 0.85。

**阅读价值：**了解该基准的任务构成、评分方式及 AI 智能体在冷冻电镜分析中的具体表现数据，可用于评估此类智能体在结构生物学流程中的参考能力，以及判断哪些复杂度较高的样品仍需专家处理。

**证据与限制：**结果为模型厂商自报的基准评测，智能体主要在较简单复合物上达到专家级表现；部分失败案例中早期决策错误会影响后续分析，性能可靠性仍待提升。博客结论属参考价值，不代表实际科研环境下的通用替代。

[原文](https://openai.com/index/reconstructing-molecular-structures-with-ai)
