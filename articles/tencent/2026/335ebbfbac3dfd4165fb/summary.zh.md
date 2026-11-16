---
article_id: 335ebbfbac3dfd4165fb
source_content_hash: f09e3a40d76ef6d18a320fa996030111acb6ee9a2c679b91fe49b30a1f61e11b
generated_at: '2026-11-16T07:27:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f09e3a40d76ef6d18a32
source_anchor: It is a 295B-parameter Mixture-of-Experts (MoE) model, with 21B active
  parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:04+00:00'
  source_content_hash: f09e3a40d76ef6d18a320fa996030111acb6ee9a2c679b91fe49b30a1f61e11b
  reading_scope: full_text
---

# Hy3 preview 发布：腾讯混元295B参数MoE模型

博客介绍腾讯发布并开源 Hy3 preview，为295B参数、21B激活参数的MoE模型，支持三种推理模式与256K上下文窗口，是在2026年2月重建预训练与强化学习基础设施后训练的首个模型。官方报告其在STEM推理、上下文学习、指令遵循、代码与Agent基准（如SWE-bench Verified、BrowseComp）上有竞争力提升，并通过URM用户反馈建模与RLHF优化对话体验，已接入元宝、CodeBuddy、腾讯文档等腾讯产品。开源权重支持vLLM和SGLang，腾讯云提供API与个人28元/月起的Token套餐。

**阅读价值：**可用于了解该开源模型的架构参数、评测覆盖范围、部署工具链支持及定价方案；开发者可下载权重自行验证其在编码Agent与长上下文任务上的实际表现。

**证据与限制：**评测分数、A/B测试与产品方自报效率（如CodeBuddy首字延迟降54%）均来自官方自报，未经第三方复现；博客承认存在工具调用错误恢复弱、对推理超参数敏感等已知局限。

[原文](https://hunyuan.tencent.com/hy3-preview)
