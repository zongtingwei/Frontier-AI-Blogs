---
article_id: 4f1e76d04dfc68cdcb7b
source_content_hash: 1c03df1f947fcf6a7823430cfd766201361f03e862d2f33310b0663c8c7cfff5
generated_at: '2026-12-11T03:18:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1c03df1f947fcf6a7823
source_anchor: a benchmark of 100 tasks spanning map reconstruction, atomic model
  building, and local resolution
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:47+00:00'
  source_content_hash: 1c03df1f947fcf6a7823430cfd766201361f03e862d2f33310b0663c8c7cfff5
  reading_scope: full_text
---

# CryoAnalysisBench 报告：GPT-6.2 Astra 自主完成冷冻电镜数据分析

该报告由 Ligo Biosciences 与 OpenAI 于 2026 年 12 月发布，介绍 CryoAnalysisBench——一个包含 100 项任务的基准，覆盖密度图重建、原子模型构建和局部分辨率提升，样本质量从 40 kDa 到 8 MDa，涵盖各类对称性。任务在隔离容器中运行，代理仅获原始电影数据和指令，输出与专家 deposited 图谱或模型比对打分（0–1 reward）。结果显示 GPT-6.2 Astra 在无 RELION/Coot 等专用软件、自行写代码的情况下，对 apoferritin、β-galactosidase、70S 核糖体、20S 蛋白酶体等样本达到与专家相差 0.1 Å 以内或更好的分辨率，例如 20S 蛋白酶体 3.5 小时内重建至 2.03 Å（专家 2.10 Å）；Astra 地图重建中位耗时 5.9 小时，模型构建中位 2.5 小时，主干放置中位 Cα lDDT 0.94；不使用 RELION 时 reward 高于 0.8 的结构数量是用 RELION 时的两倍，耗时约减半（平均 4.4 对 8.8 小时）。原子模型构建中 Astra 平均 reward 0.76，配 Coot 后升至 0.90。但报告也指出失败面：超过 60% 的地图重建任务中 Astra 输出与 deposited 图谱几乎无相似性，C1 不对称样本中位 reward 仅 0.37，100 kDa 以下样本全部 reward 低于 0.5；轨迹分析显示其常将垃圾粒子并入最终重建，并在 TRPV2 案例中因错误的模型比较逻辑放弃更好的初始模型。报告称这是首次完全自主的代理式冷冻电镜分析演示。

**阅读价值：**可用于了解 AI 代理在冷冻电镜单颗粒分析中的实际能力边界：高对称、大分子量复合物可接近专家水平，可作为实验室评估自动化 SPA 流程、设计代理基准任务与评分指标（FSC、Cα lDDT、Q-score、MolProbity 等）的参考；轨迹分析部分对理解代理在长时程科学任务中的典型失败模式（垃圾类别筛选、初始模型比较逻辑缺陷）有具体诊断价值。

**证据与限制：**结果限于报告所选的 100 项任务和 GPT-6.2 系列两个模型，评分为与 deposited 参考的比对，非独立湿实验验证；代理在小分子量（<100 kDa）和低对称（C1）样本上明显失败，且未测试存在显著构象异质性的样本；无 RELION 时更快更好的结论基于该基准内对比，报告自认在地图重建多数任务上代理仍落后于专家，结论属当时报告的自报评测，不等于实际结构生物学场景的通用可靠性。

[原文](https://cdn.openai.com/pdf/cryoanalysisbench.pdf)
