---
article_id: fd797e93058cd1d0ca10
source_content_hash: 3c9b28204dfe2975bac24b95425569efd953f0160b17c92f597f4212cbe7dc6e
generated_at: '2026-11-13T06:57:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 981f46b368a80c
source_anchor: We judged and independently reproduced each submission on the record-track
  leaderboard
validation: schema, Chinese text, exact source anchor, source version
---

# Parameter Golf 挑战赛带来的经验

Parameter Golf 要求参赛者在模型权重与训练代码合计16 MB、8张 H100训练10分钟的限制下，降低固定 FineWeb 数据集的留出损失。官方回顾八周内逾千人提交的两千多份方案，展示训练调优、量化、测试时训练及新建模思路，并称已独立复现纪录榜提交。编码智能体降低了试验门槛，也带来微小改动泛滥、违规思路传播和审核负担，促使主办方引入 Codex 分流审查。

**阅读价值：**可用于研究受限算力与存储下的优化路线，也为设计可复现竞赛、区分技术创新与评分策略、处理智能体生成提交提供参考。

**证据与限制：**成绩限于指定数据、预算及竞赛规则，不能直接外推到通用模型能力；非纪录赛道部分推荐依据技术趣味而非排名，智能体降低门槛的判断不是受控实验结果。

[原文](https://openai.com/index/what-parameter-golf-taught-us)
