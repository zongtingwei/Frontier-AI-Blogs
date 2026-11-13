---
article_id: 2bccfcbede8845ca6d35
source_content_hash: 0a363fb403b05e6d33affcea8f4aff9cdcd81e8595c871f38a6d28dd8d48175d
generated_at: '2026-11-13T06:28:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 04cc55a7688e7c
source_anchor: We steered by setting goals, making tradeoffs, and approving every
  change.
validation: schema, Chinese text, exact source anchor, source version
---

# 我们如何在两周内让claude.ai的核心体验提速至约三倍

文章复盘Anthropic两周性能冲刺：官方报告称，网页和桌面端核心体验速度提升至约三倍，其中网页首次加载至可输入的第75百分位耗时由3.1秒降至0.55秒。团队让Claude定位瓶颈、构建基准、提交优化并监测部署，人类负责目标、体验取舍和逐项批准。关键方法是验证实验室指标与真实延迟的关系，再用CI性能门槛、功能开关、灰度发布及线上监测保持收益。

**阅读价值：**为AI参与性能工程提供可借鉴流程：先建立用户旅程指标，再验证代理指标，最后把已确认的优化固化为自动回归检查。

**证据与限制：**结果为内部工程报告，使用当时的研究模型和特定工具链；约三倍提速针对选定核心体验，不代表所有请求或模型生成速度。文章明确第95百分位、其他旅程及超长对话仍有改进空间。

[原文](https://claude.dev/blog/how-we-made-claude-ai-faster)
