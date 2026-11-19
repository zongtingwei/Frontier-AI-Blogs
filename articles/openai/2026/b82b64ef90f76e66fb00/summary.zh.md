---
article_id: b82b64ef90f76e66fb00
source_content_hash: dd4a3b1e08308b3a5fe6cb35d748d0052184fa7727c0f3d490b5d99070365041
generated_at: '2026-11-19T03:45:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dd4a3b1e08308b3a5fe6
source_anchor: Codex has delivered a 30-60% reduction in coding time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:36+00:00'
  source_content_hash: dd4a3b1e08308b3a5fe6cb35d748d0052184fa7727c0f3d490b5d99070365041
  reading_scope: full_text
---

# Revolut 应用 OpenAI 模型与 Codex 提升工程与金融犯罪调查效率的实践

博客介绍金融科技公司 Revolut 使用 OpenAI 模型与 Codex 的官方客户案例。据当时报告，Codex 使从任务开始到功能合并的编码时间减少 30–60%，一名平台工程师通过给多个 Codex 代理分配任务独立建成内部代码评审服务；团队一天内将约七年积累的设计文档转为 AI 可读上下文；一次大型安全代码评审节省一至两天。其 FinCrime 代理在 GPT‑5.5（博客原文表述）发布后可自动完成筛查和调查流程，在不按比例增加调查人员的情况下处理更多交易。

**阅读价值：**了解企业如何在金融犯罪筛查、钓鱼邮件调查、代码评审等场景部署 AI 代理，并参考其配套做法：统一开发与 A/B 测试标准、保留人工对代码和调查结论的审查与问责、先明确系统权限与失败处理再扩展。

**证据与限制：**编码时间缩减、节省天数等均为 Revolut 自报数据，无独立验证；FinCrime 代理为内部流程自动化描述，未披露具体检测准确率或误报率；案例由 OpenAI 官方发布，属企业自述。

[原文](https://openai.com/business/customer-stories/revolut)
