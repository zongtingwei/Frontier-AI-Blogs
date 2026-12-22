---
article_id: 4e3ca8a95d36633072bd
source_content_hash: 7da00bd6bd488b0d7dae2de4965b89100e267a2aa11dff22875938ebb538c982
generated_at: '2026-12-22T07:17:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7da00bd6bd488b0d7dae
source_anchor: runs 30%+ faster, and costs up to 30% less for most work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:17:11+00:00'
  source_content_hash: 7da00bd6bd488b0d7dae2de4965b89100e267a2aa11dff22875938ebb538c982
  reading_scope: full_text
---

# Claude Sonnet 5.5 发布：更快、更低成本的中端模型

博客介绍 Claude Sonnet 5.5，为 Claude 5.5 家族第二款模型，定位为 Opus 5.5 的快速低价补充，擅长范围明确的日常任务、修 bug、制作文档幻灯片和表格。官方报告其比 Sonnet 5 生成速度快 30% 以上，多数工作成本最多低 30%；Terminal-Bench 4.0 得分 70.6%（Sonnet 5 为 10.3%），GDPval-AA 得分仅比 Opus 5.5 低两分。定价与 Sonnet 5 相同（每百万输入 token 2 美元、输出 10 美元），缓存读取降至 0.10 美元。安全方面因网络安全能力提升，首次为 Sonnet 系列配备网络安全防护与回退机制，并新增防蒸馏分类器；生物安全防护与 Sonnet 5 相同。

**阅读价值：**可用于了解 Sonnet 5.5 的基准成绩、各 effort 档位的成本-质量权衡（低档在部分基准上以约十分之一成本超过 Sonnet 5 最佳分）、客户实测引用，以及从 Sonnet 5 迁移时的 thinking 设置变更（需改用 between_tools）与各平台可用性。

**证据与限制：**所有性能与成本数据来自 Anthropic 官方报告和部分客户自述，基准分数只反映模型能力的一个侧面，官方承认在需要持续判断的复杂开放式工作上 Opus 5.5 仍明显更强。部分第三方分数（GDPval-AA、AA-Briefcase、Chartography）在预发布版本或有 bug 影响下测得，可能低估成绩；GPT-6 Sol 未公开部分基准成绩时以 GPT-5.6 Sol 数据代替。安全评测也注明无法覆盖所有潜在风险。

[原文](https://www.anthropic.com/claude-sonnet-5-5)
