---
article_id: 7ad44f990f0c53ef2e2a
source_content_hash: 4ac6d46a15e9fc86b4613b21a96b1769fc1fd13bbfb48dfd2133882f2dd259d0
generated_at: '2026-11-21T03:16:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4ac6d46a15e9fc86b461
source_anchor: the average attack success rate fell from 54.0% against GPT‑6 Astra
  with its original safeguards to 0.2%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:29+00:00'
  source_content_hash: 4ac6d46a15e9fc86b4613b21a96b1769fc1fd13bbfb48dfd2133882f2dd259d0
  reading_scope: full_text
---

# OpenAI 介绍对抗对抗性蒸馏的安全防护措施

博客介绍对抗性蒸馏的风险：攻击者用前沿模型输出训练新模型并绕过原模型的安全护栏，尤其通过提取链式思考（protected reasoning）这一高价值训练数据。OpenAI 的防护包括请求层与行动层两级：对抗训练、输入/输出分类器、API 限制（将推理绑定到会话、改写消息后丢弃后续推理）、以及跨账户的调查与执法。内部自适应黑盒红队评测显示，GPT‑6.2 Astra 更新护栏后，从早前请求提取受保护推理的平均攻击成功率从 GPT‑6 Astra 的 54.0% 降至 0.2%，当前请求提取从 22.9% 降至 0.9%。内部蒸馏实验表明，用精确推理轨迹微调的学生模型在监督微调和大推理预算下优于用推理摘要训练的学生。

**阅读价值：**可用于了解蒸馏攻击的具体路径、推理轨迹保护的工程做法（分类器、API 会话绑定、改写丢弃策略），以及其他模型开发者可借鉴的四条防护建议（全程保护私有推理、把成功攻击存为回归测试、请求级与行动级结合、跨伙伴协调标准）。

**证据与限制：**所有评测数字来自 OpenAI 自报的内部红队与内部蒸馏实验，为博客当时发布的结果，不等于独立验证；蒸馏能力迁移结论基于特定学生模型和训练配方，博客本身注明仍需继续研究其他设置下的迁移幅度；执法与调查细节受披露限制，具体攻击样本未公开。

[原文](https://openai.com/index/combatting-adversarial-distillation)
