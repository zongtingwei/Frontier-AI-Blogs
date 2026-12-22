---
article_id: dddb47cfb9befdde0670
source_content_hash: 27c1369258d0d9f208dd635d79c9a8eca307fe56d20bbd9b7b846a52d6cb5bf9
generated_at: '2026-12-22T05:56:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 27c1369258d0d9f208dd
source_anchor: 0.3% of the new model’s usage went directly to the types of capabilities
  research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:58+00:00'
  source_content_hash: 27c1369258d0d9f208dd635d79c9a8eca307fe56d20bbd9b7b846a52d6cb5bf9
  reading_scope: full_text
---

# Anthropic 试点 AI 自我改进“限速”：新前沿模型 14 天等待期实践报告

Anthropic 在完成训练内部模型 Model 8 后启动试点，对推进能力前沿的新前沿模型实行 14 天等待期：期间该模型可用于安全工作，但不得用于能力研究，包括寻找计算乘数、加速训练、编写内核、构建能力导向的 RL 环境和数据等。执行方式包括员工承诺、小型团队在 24 小时内答复 95% 以上的规则咨询、用 AI 代理检查合规。初步结果显示按计算量衡量，Model 8 使用量的 0.3% 流向能力研究，而上一个模型 Model 7 前 14 天该比例约为 12%，约降低 98%；发现的违规多为轻微且非故意。

**阅读价值：**为 AI 实验室设计内部等待期政策提供了可复用的具体做法：如何按任务主要目标区分能力研究与安全工作、处理奖励修复和代码审查等灰色地带、以及如何组织团队与代理执行规则；官方还发布了删改版内部政策文本，政策制定者可据此评估立法可行性。

**证据与限制：**该试点仅覆盖一个模型、14 天，规则由 Anthropic 自己制定和解释，且明确其设计不针对刻意绕过规则者。0.3% 的估算未计入数学与科学等允许工作成果后续可能用于训练的间接影响；追踪 Model 8 产出的规则因难以可靠执行而在等待期后已撤销。文中亦指出立法仍需解决哪些模型触发等待期及如何划定允许与禁止用途的边界。

[原文](https://www.anthropic.com/news/piloting-a-speed-limit)
