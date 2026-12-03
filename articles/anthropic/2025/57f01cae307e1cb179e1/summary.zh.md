---
article_id: 57f01cae307e1cb179e1
source_content_hash: 8771103f3a3beabc941cd96307a9beb27de46e24b83ffff1b1604f591aba78ca
generated_at: '2026-12-03T01:53:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8771103f3a3beabc941c
source_anchor: simply use `claude-opus-4-5-20251101` via the [Claude API](https://platform.claude.com/docs/en/about-claude/models/overview)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:37+00:00'
  source_content_hash: 8771103f3a3beabc941cd96307a9beb27de46e24b83ffff1b1604f591aba78ca
  reading_scope: full_text
---

# Claude Opus 4.5 发布：编程、代理与效率更新

博客介绍 Claude Opus 4.5 发布，称其在 SWE-bench Verified 等真实软件工程测试上达到先进水平，并在视觉、推理和数学方面优于前代。定价为每百万 tokens 5/25 美元，API 模型名为 claude-opus-4-5-20251101。新 API 提供 effort 参数：中等 effort 下匹配 Sonnet 4.5 在 SWE-bench Verified 的最佳成绩但输出 tokens 少 76%，最高 effort 下超出 4.3 个百分点且少用 48% tokens。博客还报告模型在内部工程考题上超过所有人类候选人、抗提示注入能力提升，并发布 Claude Code 桌面版、Plan Mode、Claude for Chrome 与 Excel 扩测等产品更新。

**阅读价值：**开发者可据此了解 Opus 4.5 的定价、API 用法、effort 参数与上下文管理等新能力，以权衡成本与性能；企业用户可了解 Excel、Chrome 和桌面端集成及放宽的用量限制。

**证据与限制：**评测数据与内部考题结果均为 Anthropic 自报，未含第三方复现；“最佳模型”“最强对齐”等为官方表述。τ2-bench 创意解题示例被基准判为失败，官方解读为优势。产品功能与用量限制属当时发布信息，可能随后调整。

[原文](https://www.anthropic.com/news/claude-opus-4-5)
