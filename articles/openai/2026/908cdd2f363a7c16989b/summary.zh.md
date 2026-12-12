---
article_id: 908cdd2f363a7c16989b
source_content_hash: bb6149c2daca563c8938195bc9ccd6a080b6b292fcdad4916983c1d1ac98b99e
generated_at: '2026-12-11T03:18:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb6149c2daca563c8938
source_anchor: Flare’s rate increased from 1.49% (46 of 3,077 requests) to 2.14% (66
  of
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:36+00:00'
  source_content_hash: bb6149c2daca563c8938195bc9ccd6a080b6b292fcdad4916983c1d1ac98b99e
  reading_scope: full_text
---

# ChatGPT Images 2.6 System Card：Sunburst 与 Flare 图像模型安全评估报告

报告介绍 GPT-Image-2.6 Sunburst 与 Flare 两个图像生成与编辑模型：Sunburst 侧重编辑一致性、细节保留及对草图和图像标注的响应，Flare 针对更快生成，二者支持可配置推理速度，并新增 GIF 生成、照片标注（ChatGPT 与 API）和 API 端 SVG 输出。安全栈沿用 Images 2.5 基础，包括上游 LLM 策略检查、下游安全推理模型对输入和输出的拦截、同步 CSAM 分类，并针对 GIF 新增防护（如跨帧有害含义检测）。自动化评测使用固定的 3,077 个对抗性提示，与 2.5 基线对比：Sunburst 未经拦截的不安全输出率从 1.92% 降至 1.72%；Flare 从 1.49% 升至 2.14%（66 例），总体差异无统计显著性，但 Flare 审查前非违规比例从 78.36% 显著降至 75.04%，主要来自 'Other'（14 例）和性内容类别。GIF 防护的违规召回率整体为 77.7%，性内容 77.8%，极端主义 92.9%。Preparedness 评估显示两模型均未越过 Bio High 或 Cyber High 阈值，但按预防原则仍对生物风险实施 High 级别缓解。溯源方面延续 C2PA 元数据并新增 Google DeepMind SynthID 不可见水印。

**阅读价值：**可了解 2.6 两个模型的功能差异（Sunburst 重编辑质量、Flare 重速度）、新增 GIF 与 SVG 能力，以及各安全类别的拦截率数据和 GIF 防护的召回率；对评估图像模型安全栈设计（上游拒绝、输入/输出拦截、CSAM 分类）和 GIF 特有风险（跨帧有害含义）有具体参考价值。

**证据与限制：**安全评测基于固定的对抗性提示集与自动评分，不代表真实生产流量中违规请求或输出的频率；'Unsafe Generation Not Blocked' 是离线评估结果，非实际送达用户的数据；GIF 动作相关违规检测仍有难度，防护可能漏检；评测结果仅适用于所测模型与防护配置，不反映完整部署安全系统；报告日期为 2026-11-04，为当时的官方报告。

[原文](https://deploymentsafety.openai.com/chatgpt-images-2-6/chatgpt-images-2-6.pdf)
