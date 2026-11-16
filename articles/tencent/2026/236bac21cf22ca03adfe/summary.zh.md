---
article_id: 236bac21cf22ca03adfe
source_content_hash: c2b63087dd3d4c99e2d5b08127e7646c0631cfaecd8a00a27517b61cc7550b85
generated_at: '2026-11-16T07:17:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c2b63087dd3d4c99e2d5
source_anchor: Hyra 2.0 aims to take this one step further by
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:35+00:00'
  source_content_hash: c2b63087dd3d4c99e2d5b08127e7646c0631cfaecd8a00a27517b61cc7550b85
  reading_scope: full_text
---

# Hyra 2.0：从解题到造工具的自动化研究系统

博客介绍腾讯混元发布的 Hyra 2.0，将通用科研代理的方向从直接解题转向开发和改进可复用的科学工具。系统采用 Overall/Mission/Worker 三层架构，接入真实研发环境，配合持久任务队列、Research Board、独立评审和共享知识库 Books。官方报告的初步成果包括：HyInv 逆折叠模型（196 万参数，生成速度为 ProteinMPNN 的 57 倍）、HyPLM-Flash 蛋白语言模型（6.5 亿参数，35 项评测平均第三）、分子力场基础模型 HyFF（五个规格均处于精度–速度 Pareto 前沿）、数学证明工作流 HyProver、量子码构造系统 HyQEC（构造 [488,123,22] 码，kd²/n 较此前纪录提升约 48%）、自主设计的“螺旋楼梯手”机械结构，以及对 XiangShan 处理器的性能优化（每 GHz 得分几何均值提升 5.79%）和 10 个 bug 的发现。

**阅读价值：**了解自动化研究从单次求解转向工具建设的具体系统设计与结果；GitHub 仓库将公开 HyInv、HyPLM 等成果，可用于蛋白设计、分子模拟、量子纠错码比较和处理器开发等研究场景的参考或复用。

**证据与限制：**各成果数据均为官方自报，部分尚待独立验证；技术报告声称将另行发布但文中未附。Spiral Staircase Hand 结果仅限仿真，未在物理硬件上验证；HyPLM 与 HyFF 的对比限于文中列出的公开模型；HyQEC 的新纪录仅在特定约束（校验重不超过 8 的非 CSS 码）下成立。

[原文](https://hunyuan.tencent.com/hyra2)
