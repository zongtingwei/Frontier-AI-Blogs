---
article_id: c4a45eed67ee9087aae3
source_content_hash: aff73f4351ae279e05744f6a4290cd475a840f358782c2933e801ecb02f06657
generated_at: '2027-01-02T14:28:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aff73f4351ae279e0574
source_anchor: Claude Sonnet 4.6 is our most capable Sonnet model yet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:28:01+00:00'
  source_content_hash: aff73f4351ae279e05744f6a4290cd475a840f358782c2933e801ecb02f06657
  reading_scope: full_text
---

# Claude Sonnet 4.6 发布：编程、计算机操作与长上下文能力升级

Anthropic 发布 Claude Sonnet 4.6，官方称其在编程、计算机操作、长上下文推理、代理规划、知识工作与设计方面全面升级，并提供 beta 版 1M token 上下文窗口。Claude Code 早期测试中，用户约 70% 的情况更偏好 Sonnet 4.6 而非 Sonnet 4.5，约 59% 的情况甚至偏好它胜过 Opus 4.5，报告的改进包括更少过度工程、更少虚报成功与幻觉。该模型在 OSWorld 计算机操作基准上较前代稳步提升，抗提示注入能力较 Sonnet 4.5 显著改善，定价保持与 Sonnet 4.5 相同（每百万 token 起价 $3/$15）。

**阅读价值：**开发者可据官方基准与用户偏好数据判断是否将应用从 Sonnet 4.5 迁移至 Sonnet 4.6；需要处理整代码库、长合同等超长上下文的团队可关注其 1M 上下文与 compaction 功能；需要在无 API 的旧软件上自动化操作的用户可评估其计算机操作能力；免费与 Pro 用户可直接在 claude.ai 等平台使用。

**证据与限制：**性能数据主要来自 Anthropic 自报的基准结果、早期用户测试偏好和 OSWorld 等第三方基准，模型在计算机操作上仍落后于最熟练的人类；Vending-Bench Arena 为模拟商业环境评测，不代表真实经营结果；1M 上下文与 compaction 属 beta 功能。

[原文](https://www.anthropic.com/news/claude-sonnet-4-6)
