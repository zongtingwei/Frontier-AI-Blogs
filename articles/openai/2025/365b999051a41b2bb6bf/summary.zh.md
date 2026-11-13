---
article_id: 365b999051a41b2bb6bf
source_content_hash: f76cdf00c05c328f2f5b6f7f8d4361ff6ef61a808616343fc6686f9e19382fff
generated_at: '2026-11-13T07:30:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a9e15ea3aff9fd
source_anchor: these capabilities come natively, without relying on separate specialized
  models.
validation: schema, Chinese text, exact source anchor, source version
---

# 用图像思考：o3 与 o4-mini 的视觉推理

文章介绍 o3 与 o4-mini 如何在推理中调用工具裁剪、缩放、旋转或处理输入图像，从而结合视觉和文本信息解决问题，而无需依赖独立专用模型。官方报告它们在所测多模态任务上优于前代，并在 V* 视觉搜索基准达到 95.7% 准确率；同时指出冗余处理、基础感知错误及多次尝试结果不一致等局限。

**阅读价值：**有助于理解图像操作如何成为推理过程的一部分，为设计图表分析、拍照解题和截图排障的评估任务提供参考。

**证据与限制：**结果来自指定基准和高推理强度设置，示例均由 o3 完成，部分指标因系统提示变化而更新；基准高分不保证任意图片可靠，页面也注明两款模型的历史访问安排已经失效。

[原文](https://openai.com/index/thinking-with-images)
