---
article_id: 4009cd96dd7293702503
source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
generated_at: '2026-12-16T03:45:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9f6cdaf071f409ac266c
source_anchor: reconstruct density maps from raw microscope movies and build atomic
  models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:27+00:00'
  source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
  reading_scope: full_text
---

# GPT‑6.2 Astra 用 AI 重构分子结构：CryoAnalysisBench 冷冻电镜基准介绍

博客介绍 OpenAI 与 Ligo Biosciences 合建的 CryoAnalysisBench，包含 100 个任务，覆盖密度图重构、原子模型搭建、局部分辨率提升及从原始电影到模型的全流程。基准测试显示 GPT‑6.2 Astra 可在无 RELION、Coot 等专用软件、无网络访问的隔离容器中自主编写 GPU 代码完成冷冻电镜分析：三个标准样品的半图分辨率与已发布结果差距在 0.1 Å 内（apoferritin 1.50 Å、β-galactosidase 1.76 Å、20S 蛋白酶体 2.03 Å），部分数据集几小时内完成；模型搭建方面超过 80% 的复合物主链 Cα lDDT 达 0.85 以上。

**阅读价值：**了解该基准的任务构成（50 个密度图重构、30 个模型搭建、10 个全流程、10 个局部分辨率）、评估方式（与专家已发布结构对比）及 Astra 的具体成绩，可用于评估 AI 智能体在冷冻电镜数据分析中的实际能力边界。

**证据与限制：**结果来自 OpenAI 自建基准和自报评测，主要在较易复合物上达到专家水平；部分失败案例中 Astra 的早期决策影响后续分析，可靠性仍需改进。博客结论属于基准测试表现，不等于未经独立的湿实验或临床验证。

[原文](https://openai.com/index/reconstructing-molecular-structures-with-ai)
