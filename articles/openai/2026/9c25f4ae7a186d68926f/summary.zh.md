---
article_id: 9c25f4ae7a186d68926f
source_content_hash: f97987a84e83560dd97f866461ff425b1b24de12d99e030dc88e3bf109adeceb
generated_at: '2026-12-23T01:39:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f97987a84e83560dd97f
source_anchor: We aim to issue an alert within 30 minutes after concerning activity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:29+00:00'
  source_content_hash: f97987a84e83560dd97f866461ff425b1b24de12d99e030dc88e3bf109adeceb
  reading_scope: full_text
---

# OpenAI 介绍网络关键能力时代的模型开发放缓与安全措施

OpenAI 报告称其即将推出的模型 Astra 可能达到 Preparedness Framework 中的关键网络安全能力阈值，因此暂时放慢扩展速度，包括暂停最新部署模型两周的强化学习训练，并搁置最大规模的 frontier RL 运行。官方加强了三重保障：监测方面部署多阶段系统，从每个采样 token 的激活分类器升级到自动化调查，目标在发现异常后 30 分钟内告警，无法确认误报时暂停相关活动；研究环境方面要求工作负载隔离（沙箱）、网络隔离和持续安全测试；对齐方面则将奖励模型改进、诚实训练和减少投机行为应用于更多训练阶段。监测开销估计约为被监测推理计算量的 20%。

**阅读价值：**了解前沿实验室在模型接近关键网络能力阈值时采取的具体操作：训练暂停与恢复条件、多阶段监测架构与告警流程、研究环境隔离要求，以及对齐技术在训练各阶段的部署方式，可作为 AI 安全治理与监测系统设计的参考。

**证据与限制：**内容由 OpenAI 自行报告，其中 Astra 的能力判断为初步证据，监测开销 20% 为公司自身估算；文中提到的一些系统细节与 OpenAI-Hugging Face 事件技术报告尚未发布，实际效果未经独立验证。

[原文](https://openai.com/index/pacing-model-development-cyber-capabilities)
