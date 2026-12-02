---
article_id: 8a3a6b050a30c2ccbf1c
source_content_hash: 80e2ef5a7448eac17db664d5a5f0df7b1194c3b44017dab65aec8f2b747663ea
generated_at: '2026-12-02T01:35:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 80e2ef5a7448eac17db6
source_anchor: Dataset Curator and Citation Checker bring rigorous literature workflows
  to Google Antigravity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:35:22+00:00'
  source_content_hash: 80e2ef5a7448eac17db664d5a5f0df7b1194c3b44017dab65aec8f2b747663ea
  reading_scope: full_text
---

# Google Antigravity 新增 Scientific Literature 定制化功能：Dataset Curator 与 Citation Checker

Google Antigravity 科学工作台推出 Scientific Literature 插件，包含 Dataset Curator（从 PDF、图表和补充材料中提取并结构化定量与定性数据，并链接原始出处）和 Citation Checker（用 CrossRef、OpenAlex 等核查参考文献存在性并检验引用是否支持文中论断）。官方基准显示 Gemini 4 Carbon 批量数据整理平均 F1 为 0.65（约 $1.05/篇），Neon 为 0.63（约 $0.38/篇）；Citation Checker 用 Gemini 4 Argon 在 969 条参考文献上取得 90.2% 精确率和 70.1% 召回率。配套的 Paper Finder 技能以脚本化管线负责任地检索开放获取文献。

**阅读价值：**可用于评估 AI 辅助文献数据整理与引用核查的实际能力：基准数字为选择模型与工具提供参考；Curated Dataset Viewer 和 Citation Check Viewer 的出处追踪与交互核查流程可供科研人员设计类似工作流时借鉴；用户案例（如 RefPlantNLR 数据库一周扩充 410 条记录）说明典型使用场景与工作量。

**证据与限制：**数据整理 F1 为官方自报基准结果，0.65 的总体准确率意味着约三分之一提取项仍有错误，需逐条人工核验；引用核查中存在性检查召回率仅 70.1%，论断支持性检验依赖开放获取全文且标记为'Inconclusive'的条目需人工判断；用户引述为个案自述，未独立验证；定价为博客截至 2026 年 12 月 1 日的标准公开价，且不含 Antigravity 等工具的 harness 费用。

[原文](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity)
