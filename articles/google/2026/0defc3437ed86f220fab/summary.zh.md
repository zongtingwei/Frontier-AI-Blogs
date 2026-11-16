---
article_id: 0defc3437ed86f220fab
source_content_hash: ed3d1f17e42f29ba3972704fe90d9da060d79f133d06a78fb6fa246a5bddf0ab
generated_at: '2026-11-16T15:42:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ed3d1f17e42f29ba3972
source_anchor: MKA contains 200 tasks across 10 economic sectors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:17+00:00'
  source_content_hash: ed3d1f17e42f29ba3972704fe90d9da060d79f133d06a78fb6fa246a5bddf0ab
  reading_scope: full_text
---

# MKA 基准：评测多模态知识代理在端到端专业任务上的表现（Google DeepMind 技术报告）

报告介绍 Multimodal Knowledge Agent（MKA）基准，包含 200 个由领域专家编写并复核的专业工作流任务，覆盖 10 个经济部门和 83 种职业，每个任务需从 2 至 45 个视觉密集文件（如 CAD 图纸、电路原理图、放射影像、地理空间地图）中提取信息并产出独立交付物（88% 的任务要求生成 .xlsx、.pptx、.pdf、.docx、.html 或 .png 文件）。评分使用 14,284 条带权重的专家评分标准（平均每任务 71.4 条），由沙盒化的 Agentic Autorater（以 OpenAI GPT-6 Luna 为判分模型）判分，其在 50 任务专家研究中与人类专家的逐条判定一致率达 96.2%（Cohen's κ = 0.91，任务级 Pearson r = 0.966）。在统一 Stirrup 框架下评测四个前沿模型：Claude Fable 5.2（Climb-WSR 56.6%，Overall WSR 73.3%）与 Gemini 4 Carbon（54.3%，71.9%）最高，两者差异在统计噪声内，而 Carbon 每任务仅用 7.05M token，为 Fable 5.2 的 1/5.74，API 成本 5.63 美元对 35.28 美元；GPT-6 Astra 得分最低（50.2%）。工具消融显示视觉能力是关键：移除 view_image 后 Gemini 4 Carbon 在 MKA 上 Climb-WSR 下降 5.94 个百分点且 token 与轮数膨胀，但在 GDPval 上得分几乎不变，说明现有基准未能检验视觉能力；在照片和医学影像任务上，代码 workaround 完全失效，单个案例 Climb-WSR 下降 72.4 个百分点。最强模型 Climb-WSR 仍低于 57%，留有较大提升空间。

**阅读价值：**可用于了解如何评测依赖视觉理解的多文件、多格式端到端专业智能体任务；基准设计与 Agentic Autorater 判分方法（渲染页面加程序检查公式与文件内部）可供构建类似评测借鉴；消融结果定量展示了视觉工具对质量与计算效率的影响，MKA-Showcase 的 10 个公开任务可用于独立复现。

**证据与限制：**每个模型每任务仅运行一次、单次判分，置信区间未覆盖运行间方差；人类一致性研究仅覆盖 50 个任务且限于权重 3–5 的标准，96.2% 的一致率未必适用于低权重格式检查；视觉消融仅在 Gemini 4 Carbon 上进行；沙盒有互联网访问，代理可能在线获取信息而非靠视觉提取；climb/regression 划分基于含两个早期 Gemini 模型的固定面板；API 成本按撰写时的牌价估算。评测结果反映报告发布时点的模型版本，不构成对疗效或业务成效的承诺。

[原文](https://storage.googleapis.com/deepmind-media/papers/mka_tech_paper.pdf)
