---
article_id: dd659f011024f04f24b0
source_content_hash: a79b4ff99fd12ec9e4aa32d34225aed57934ab6e3fabe6839ba5cbd518550553
generated_at: '2026-11-19T03:45:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a79b4ff99fd12ec9e4aa
source_anchor: It returns scores that help reviewers decide which images may need
  attention first
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:20+00:00'
  source_content_hash: a79b4ff99fd12ec9e4aa32d34225aed57934ab6e3fabe6839ba5cbd518550553
  reading_scope: full_text
---

# OpenAI 发布 CSAM 检测分类器与儿童安全新举措

博客介绍 OpenAI 发布可检测儿童性虐待材料（CSAM，含 AI 生成内容）的图像分类器，经 NCMEC 协助训练，通过 API 免费向经审核的组织提供。内部与早期伙伴测试显示，较现有工具可减少约 48% 的需复核图像，且标记图像含虐待内容的概率约高一倍；fal 测试中 72% 高置信标记被确认为新 CSAM，SafetyKit 在绘画动画场景检出 90%。同时推出 ChatGPT 拦截警告与 24 小时暂停、开发者 CSAM 指南，以及对儿童安全执法调查人员的工具与培训。

**阅读价值：**儿童安全组织和开发者可了解如何免费申请该分类器及配套的审核流程、报告机制与指导文档；调查人员培训与 Lantern 跨平台信号共享机制说明了行业协作的具体形式。

**证据与限制：**检测数据来自 OpenAI 内部测试和少数伙伴（fal、invideo AI、SafetyKit）自报评估，适用范围与误报率随场景可能不同；ChatGPT 警告干预与执法工具的实际效果尚缺独立验证；分类器访问需经审核申请。

[原文](https://openai.com/index/strengthening-online-child-safety)
