---
article_id: 8f3b4d3ac40612818178
source_content_hash: 460cf103847257cf861d969694c83af479acfbd0652203f01087ef425161f9c5
generated_at: '2026-11-16T11:31:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 460cf103847257cf861d
source_anchor: it also uses 30% fewer tokens on average than 2.5 Pro
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:38+00:00'
  source_content_hash: 460cf103847257cf861d969694c83af479acfbd0652203f01087ef425161f9c5
  reading_scope: full_text
---

# Gemini 3 Flash 发布：推理表现、速度与成本

博客发布 Gemini 3 Flash，官方报告其 GPQA Diamond 得分90.4%、Humanity’s Last Exam 无工具得分33.7%、MMMU Pro 得分81.2%，SWE-bench Verified 得分78%。文中称其典型流量平均 token 用量比2.5 Pro少30%，并据 Artificial Analysis 评测报告速度达其3倍；当时模型开始向开发者、企业和消费者推出，并替代 Gemini 应用中的2.5 Flash。

**阅读价值：**可据评测和当时价格初步筛选低延迟编程或多模态应用模型：每百万输入 token 为0.50美元、输出为3美元，音频输入为1美元。

**证据与限制：**基准成绩与典型流量统计不保证具体工作负载的表现，速度比较来自文中引用的 Artificial Analysis；价格和推出状态仅代表博客发布时，开发者及企业入口当时以预览形式提供，客户评价不构成独立效果验证。

[原文](https://blog.google/products-and-platforms/products/gemini/gemini-3-flash)
