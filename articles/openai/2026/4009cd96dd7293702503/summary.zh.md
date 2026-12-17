---
article_id: 4009cd96dd7293702503
source_content_hash: 2d2155cc442932e01cac69eca377611734da28728bde40396876c2275c4703f0
generated_at: '2026-12-17T05:38:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2d2155cc442932e01cac
source_anchor: a benchmark of 100 tasks that span map reconstruction, atomic model
  building
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:38:52+00:00'
  source_content_hash: 2d2155cc442932e01cac69eca377611734da28728bde40396876c2275c4703f0
  reading_scope: full_text
---

# GPT‑6.2 Astra 用 AI 重建冷冻电镜分子结构并发布 CryoAnalysisBench

博客介绍 OpenAI 与 Ligo Biosciences 合作构建的 CryoAnalysisBench，包含 100 项任务（50 项密度图重建、30 项原子模型搭建、10 项从原始电影到模型的全流程、10 项局部分辨率提升），覆盖 40 kDa 至 3.4 MDa 的多种复合物及腺病毒颗粒。评测显示 GPT‑6.2 Astra 在无 RELION、Coot 等专用软件、无网络访问的隔离容器中自主编写 GPU 加速代码，完成运动校正、粒子挑选分类与精修；在三个标准样品上校正半图分辨率与 deposited 分辨率差距在 0.1 Å 内（apoferritin 1.50 Å、β-galactosidase 1.76 Å、20S 蛋白酶体 2.03 Å），部分数据集在数小时内完成分析。原子模型搭建方面，超过 80% 复合物的骨架 Cα lDDT 达 0.85 以上，有些模型的几何指标优于 deposited 结构。

**阅读价值：**了解该基准的任务构成、评分方式与 Astra 在有/无专用软件两种条件下的具体分辨率和模型质量数据，可据此判断 AI agent 在冷冻电镜分析流程各环节的当前能力与短板，例如早期决策失误对后续分析的影响。

**证据与限制：**结果来自厂商自建的基准评测，非独立验证或实际结构生物学产出；博客官方报告承认 Astra 主要在较简单复合物上达到专家级表现，较难案例中早期错误决策会损害整体性能，结论仅表明前沿 AI agent 正接近实用。

[原文](https://openai.com/index/reconstructing-molecular-structures-with-ai)
