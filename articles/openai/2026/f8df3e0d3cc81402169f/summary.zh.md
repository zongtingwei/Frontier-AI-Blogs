---
article_id: f8df3e0d3cc81402169f
source_content_hash: 96cbba2543eed33ce86302f7273b9524aa361a5ea752abd6ef1b238021ceaac9
generated_at: '2026-12-17T05:39:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 96cbba2543eed33ce863
source_anchor: GPT‑Red achieves significantly higher attack success rates, finding
  success on 84% of scenarios compared to 13% for humans.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:22+00:00'
  source_content_hash: 96cbba2543eed33ce86302f7273b9524aa361a5ea752abd6ef1b238021ceaac9
  reading_scope: full_text
---

# GPT-Red：用自我博弈强化学习训练自动化安全红队模型提升模型稳健性

博客介绍 OpenAI 训练的自动化红队模型 GPT-Red，通过自我博弈强化学习与多样化防御模型同时训练：攻击方以诱出有效故障（如成功的提示注入）获得奖励，防御方以抵御攻击并完成原任务获得奖励。GPT-Red 能突破其对抗的几乎所有模型（含至 GPT-5.5 的内部与生产模型）；在复现 Dziemian et al. (2025) 间接提示注入竞技场的测试中，其对 GPT-5.1 的攻击成功率达 84%，人类红队为 13%。官方报告用其对抗训练 GPT-5.6 后，最难的直接提示注入基准上失败数较四个月前的最佳生产模型降低 6 倍，GPT-5.6 Sol 对 GPT-Red 直接提示注入的失败率仅 0.05%，且通用能力不受影响。

**阅读价值：**了解以自我博弈强化学习规模化生成对抗数据、并将红队模型直接纳入生产模型训练流程的具体做法，以及通过真实案例（Andon Labs 自动售货机代理、10 项数据外泄场景下的 Codex CLI 代理）验证攻击转移与效率的评测设计思路。

**证据与限制：**所有结果均为 OpenAI 自报，基于其内部环境、自建基准和特定版本模型（如 GPT-5.1 至 GPT-5.6）；售货机漏洞的修复措施当时仍在测试中；GPT-Red 仅内部使用不对外部署，泛化能力限于已训练的场景类型，实际效果可能随新威胁出现而变化。

[原文](https://openai.com/index/unlocking-self-improvement-gpt-red)
