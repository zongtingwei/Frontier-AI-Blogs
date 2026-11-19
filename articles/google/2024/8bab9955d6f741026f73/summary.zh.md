---
article_id: 8bab9955d6f741026f73
source_content_hash: 23744acd3d6c41c0aec92d8718b45b06ebe9aed0f86d6f23ca46c45b3bda8083
generated_at: '2026-11-19T05:32:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 23744acd3d6c41c0aec9
source_anchor: 'AUTO RT: E MBODIED F OUNDATION M ODELS FOR'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:15+00:00'
  source_content_hash: 23744acd3d6c41c0aec92d8718b45b06ebe9aed0f86d6f23ca46c45b3bda8083
  reading_scope: full_text
---

# AutoRT：用于大规模机器人智能体编排的具身基础模型技术报告

该报告来自 Google DeepMind，提出 AutoRT 系统，利用视觉语言模型（VLM）做场景理解、大语言模型（LLM）生成并过滤任务指令，指挥真实世界中的移动机械臂机队自主采集数据。系统流程包括导航探索、VLM 场景描述、LLM 任务生成、基于“机器人宪法”（涵盖基础规则、安全规则、载体规则和可选引导规则）的可供性过滤，以及在遥操作、脚本抓取策略和 RT-2 之间按人类监督带宽采样执行。7 个月内在 4 栋办公楼共部署 53 台机器人（峰值同时超过 20 台），收集 77,000 条真实机器人回合、超过 6,650 条唯一指令，1 人可监督 3-5 台机器人。评测显示 AutoRT 收集数据的语言嵌入 L2 距离和视觉多样性均高于 Language Table、BC-Z、RT-1 等基线；LLM 生成的任务可行性约为模板语言的 1.5 倍（引导式可行性 58/75、相关性 46/75）。对抗测试表明，宪法提示同时用于生成与过滤时安全任务比例为 83%（25/30）；不安全生成提示配合宪法过滤可达 87%（13/15），拒绝召回率 94%（34/36），而宪法生成加宪法过滤组合的召回率为 67%（26/39）。将 AutoRT 数据与原预训练数据 50-50 混合共同微调 RT-1，在高度泛化抓取上从 0% 提升到 12.5%，擦拭任务从 10% 提升到 30%。

**阅读价值：**可用于了解用基础模型编排机器人机队进行大规模真实环境数据采集的系统设计，包括宪法提示的安全过滤机制、多样性的量化评估方法（语言嵌入距离与 k-means 视觉聚类得分），以及人机监督比例与采集策略采样的权衡思路。附录中的完整 prompt、脚本抓取伪代码和对抗实验设置可直接供机器人数据采集系统设计者参考。

**证据与限制：**RT-2 在采集期间成功率仅 4.7%，脚本策略成功率 21%，自动策略质量有限；宪法提示不能保证 LLM 完全遵循规则，仍有少量不安全任务通过过滤，需保留人工监督；采集数据高度稀疏多样，每任务样本少，训练难度大；RT-1 共同微调的提升幅度较小，报告自述仅为初步验证；场景描述与 LLM 之间存在信息瓶颈，感知幻觉等错误会传播。所有结果基于当时 Google 办公环境部署，属报告自报数据。

[原文](https://auto-rt.github.io/static/pdf/AutoRT.pdf)
