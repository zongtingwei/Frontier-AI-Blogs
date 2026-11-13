---
article_id: 27d219dd79b5e1d1b433
source_content_hash: d048acc38d154f98aa02c88b3d625d8b64c9865d490654d47bfccf9165fa2c28
generated_at: '2026-11-13T07:08:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: They reconstructed pull requests that had contributed to incidents,
  ran Codex against each one
validation: schema, Chinese text, exact source anchor, source version
---

# Datadog 使用 Codex 开展系统级代码审查

文章介绍 Datadog 将 Codex 接入实际拉取请求审查，识别代码差异之外的跨模块依赖、跨服务测试缺口和 API 契约风险。团队重建曾引发事故的历史拉取请求进行回放，事故负责人认为，超过10起、约占所考察事故22%的案例中，Codex 的反馈本可产生帮助。文章称，当时已有超过1,000名工程师经常使用它，将其作为人工审查的补充。

**阅读价值：**提供用历史事故回放评估代码审查工具的具体方法，帮助团队把评估重点从评论数量和节省时间转向系统风险识别能力。

**证据与限制：**22%来自历史回放及工程师的反事实判断，并非上线后实际事故减少比例；文章未给出完整样本构成、对照设计或正式的长期效率统计。

[原文](https://openai.com/index/datadog)
