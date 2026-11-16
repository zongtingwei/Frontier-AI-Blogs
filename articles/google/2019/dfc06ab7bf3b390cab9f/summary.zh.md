---
article_id: dfc06ab7bf3b390cab9f
source_content_hash: ea39359afceaf2544ebc7b8d23903968ef5de224cce294f76d986a7a59b090e2
generated_at: '2026-11-16T15:44:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ea39359afceaf2544ebc
source_anchor: we propose a dual pathway architecture that allows locale-specific
  features to be encapsulated, while still enabling transfer to multiple cities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:42+00:00'
  source_content_hash: ea39359afceaf2544ebc7b8d23903968ef5de224cce294f76d986a7a59b090e2
  reading_scope: full_text
---

# StreetLearn：基于街景图像的城市级无地图导航报告

报告介绍基于 Google Street View 的交互式导航环境 StreetLearn 及 courier 任务：智能体仅凭 RGB 图像与基于 644 个固定地标的相对距离目标描述，在纽约（5 个区域）、伦敦、巴黎的街景图上导航，区域含 7,000 至 65,500 个节点，覆盖范围最大 5 公里。方法上提出三种架构：基线 GoalNav（卷积编码器加策略 LSTM）、CityNav（增加目标 LSTM 与朝向预测辅助任务）、MultiCityNav（每城市一个区域专属目标 LSTM）。训练用 IMPALA 结合课程学习（目标距离从 500 米逐步扩大到 3.5/5 公里）与 200 米内的早期奖励。结果显示 CityNav 优于 GoalNav，达到目标所需步数随直线距离近似线性增长；对留出目标区域的泛化随留出面积增大而下降（coarse 网格失败率 38%）；多城市迁移实验中，在 4 个区域预训练后仅训练新目标 LSTM 即可接近联合训练的性能。

**阅读价值：**可用于了解如何将深度强化学习导航从迷宫规模扩展到真实城市尺度，包括基于地标的可扩展目标表示、课程学习与稀疏奖励处理、模块化架构实现跨城市快速迁移的具体设计；报告也详细给出环境构建、超参数与消融实验细节，适合作为大规模视觉导航研究的基线参考。

**证据与限制：**环境基于静态街景全景图，无动态元素，动作空间为全景图间的离散跳转，街道拓扑不可更改；迁移任务非零样本，需为新城市训练区域专属路径；泛化实验仅测试训练时经过但未采样目标的城市区域。结果均为报告作者在特定街景区域的强化学习训练评测，不代表真实机器人导航性能。

[原文](https://arxiv.org/pdf/1804.00168)
