---
article_id: e49faaf95243e18293da
source_content_hash: ebd6b9de695424b5b7b6ea633c736866b6bb002ccac132cd2575075f3b6b51c7
generated_at: '2026-12-13T12:33:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ebd6b9de695424b5b7b6
source_anchor: keep working on this until I tell you to stop
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:45+00:00'
  source_content_hash: ebd6b9de695424b5b7b6ea633c736866b6bb002ccac132cd2575075f3b6b51c7
  reading_scope: full_text
---

# Claude 完成九圈散射振幅计算：博主挑战被一个月内攻克

物理博主 Matt von Hippel 曾发起挑战，希望 AI 在仅用学术级算力的前提下解决散射振幅领域的前沿问题，如把 N=4 超级 Yang-Mills 算到九圈。Anthropic 的物理学家 Liam Fitzpatrick 和 Siddharth Mishra-Sharma 用 Claude Science（Fable 5.1）以“继续做”的简单指令一次性完成平面 N=4 SYM 六粒子九圈振幅，bootstrap 计算约花 100 美元（相当于 96 个 CPU 运行一周），总成本一两千美元；Claude 同时用 bootstrap 和 form-factor 两条路线算出结果。SLAC 的 Lance Dixon 独立验证了结果，随后中科院宋贺小组也用 GPT-6 辅助完成了大部分九圈结果。

**阅读价值：**展示了 Claude Science 在无人监督、仅靠简单提示下可靠完成脆弱的长链条物理计算的能力，说明专家眼中“看似不可行”的计算瓶颈可能只是缺乏足够计算资源与软件工程实践；对评估 AI 在理论物理中的当前水平提供了具体案例和成本数据。

**证据与限制：**结果由 Lance Dixon 验证，但该工作是玩具模型理论，非真实世界的振幅计算；作者指出 Claude 使用的是人类已发展的已知方法，而非新物理思路，不能由此推断 AI 能提出新物理原理。博客由 Anthropic 邀请撰写并支付报酬，Dixon 获得了 Claude 使用额度；文中的月份引用（如 GPT-6、Fable 5.1）均为原文当时的表述。

[原文](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)
