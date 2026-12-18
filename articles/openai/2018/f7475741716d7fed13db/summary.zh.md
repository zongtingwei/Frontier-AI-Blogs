---
article_id: f7475741716d7fed13db
source_content_hash: acaf8abe948f91c4fdd92001ac113bf8eb4b601f5b43126e192e0d9377206112
generated_at: '2026-12-18T02:47:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: acaf8abe948f91c4fdd9
source_anchor: won a best-of-three against a team of 99.95th percentile Dota players
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:37+00:00'
  source_content_hash: acaf8abe948f91c4fdd92001ac113bf8eb4b601f5b43126e192e0d9377206112
  reading_scope: full_text
---

# OpenAI Five Benchmark 结果：2:1 战胜 99.95 分位 Dota 玩家队

博客报告 OpenAI Five 在三局两胜中击败由 Blitz、Cap、Fogged、Merlini、MoonMeander 组成的队伍（四位曾职业打 Dota，处 99.95 分位），现场直播约 10 万并发观众。第一局 Five 预测胜率 95%，21 分 37 秒获胜；第二局预测 76.2%，24 分 53 秒获胜；第三局观众为其选出对抗性阵容，Five 开局预测胜率仅 2.9%，中途一度升至 17%，35 分 47 秒后落败。当日还展示了对观众志愿队 14 分钟内取胜的公开首秀，以及基于胜率输出加树搜索、约一周实现的自动 BP 选人能力。该版本参数自 6 月 9 日起跨六次系统修订持续训练，团队开发了将旧参数映射到新架构的 surgery 工具，例如把移动与插眼共用一个 action head 拆分为两个同参初始化的克隆以缓解插眼偏向移动的问题；官方还公布了网络架构图和对各 Dota 系统训练算力用量的估算，以及模型对英雄未来位置、补刀数、防御塔数等量的预测输出。官方称下一步计划于当月晚些时候在 The International 与职业战队对战。

**阅读价值：**展示用胜率预测输出评估任意阵容并在 1100 万种对位中做树搜索选人的具体实现思路，以及跨架构迁移参数的 surgery 工具化做法；适合研究多智能体强化学习训练工程与模型可解释性输出设计的人参考。

**证据与限制：**结果基于单次表演赛，人类队伍非现役顶级职业阵容；胜率与算力用量均为 OpenAI 自报估算；博客介绍当时情况，未来对战计划未在文中给出已确认细节。

[原文](https://openai.com/index/openai-five-benchmark-results)
