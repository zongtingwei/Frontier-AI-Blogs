---
article_id: 95f74aeac90a93bb12ce
source_content_hash: afa9f7c5c34ee1bcd21bead7c34b93cf91fd435e1da121e7d3ed6b681d97cf07
generated_at: '2026-12-31T05:26:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: afa9f7c5c34ee1bcd21b
source_anchor: GPT‑5.6 Sol used 36% fewer tokens per workbook than Opus 5
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:23+00:00'
  source_content_hash: afa9f7c5c34ee1bcd21bead7c34b93cf91fd435e1da121e7d3ed6b681d97cf07
  reading_scope: full_text
---

# Model ML 使用 GPT‑5.6 Sol 提升金融文档生成效率

博客介绍 Model ML 在其金融工作流 agent 中使用 GPT‑5.6 Sol，生成可编辑的 PowerPoint 和 Excel 文件。官方报告称 PowerPoint 每份幻灯片比 Fable 5 少用 21% tokens，Excel 每个工作簿比 Opus 5 少用 36% tokens，专业就绪率高出 Opus 5 16.6 个百分点；一家全球资管公司的定制 tearsheet 从约一小时缩短到约五分钟。其 Composite 评测覆盖从金融简报、研究计算到成品的完整流程，检查数字、来源、公式和结构。

**阅读价值：**了解金融团队如何用 agent 自动化从简报到可审查的幻灯片或财务模型的全流程，以及基于真实工作流的模型评测指标（完成率、就绪率、token 效率）的对比方法。

**证据与限制：**数据来自 OpenAI 官方博客与 Model ML 自建 Composite 评测基准及企业自报效率，样本为其特定金融工作流，结果不必然泛化到其他场景；表格中部分单项指标（如数据可视化、布局）GPT‑5.6 Sol 并未领先 Opus 5。

[原文](https://openai.com/index/model-ml)
