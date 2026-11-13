---
article_id: 7339e10bcdac8587fe3c
source_content_hash: b9b02850c28e027c5c5577ed4bcb68ccdb397715f17ead24ade0ff1ad1a3a7be
generated_at: '2026-11-13T07:08:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: Each context reconstruction pulls in a summary of recent messages,
  a persona card, vector-retrieved memories
validation: schema, Chinese text, exact source anchor, source version
---

# Tolan 如何用 GPT‑5.1 构建语音优先的 AI 伙伴

文章介绍 Tolan 在接入 GPT‑5.1 与 Responses API 后，将语音启动时间缩短超过0.7秒，并在每轮重新组合近期对话、角色设定、检索记忆和语气信号。其记忆系统结合向量检索与夜间压缩，清除冗余信息并处理矛盾，以支持话题跳转和角色一致性。团队报告，基于产品内挫败信号统计的记忆召回遗漏下降30%，新角色上线后次日留存提升超过20%。

**阅读价值：**为低延迟语音产品提供上下文与记忆工程参考，展示逐轮重建、快速检索、定期压缩和独立语气调节如何组合。

**证据与限制：**延迟和留存改善来自团队自报，未披露对照实验或样本细节；记忆遗漏使用产品信号作为代理指标，留存变化不能单独归因于模型升级，也不代表心理健康效果。

[原文](https://openai.com/index/tolan)
