---
article_id: c105ed6e84d9a38bccbc
source_content_hash: 99db126c894cb259231afcad872c6e1c0830e595a52676fd7bddd462c352ebe4
generated_at: '2026-12-19T06:33:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 99db126c894cb259231a
source_anchor: We’re releasing a new batch of seven unsolved problems which have come
  up in the course
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:38+00:00'
  source_content_hash: 99db126c894cb259231afcad872c6e1c0830e595a52676fd7bddd462c352ebe4
  reading_scope: full_text
---

# Requests for Research 2.0：OpenAI 发布七道未解研究题

OpenAI 官方介绍页发布了七个未解研究问题及两道已解热身题。热身题包括用 LSTM 判定比特序列奇偶性、用 Gym 环境实现并求解贪吃蛇游戏。正式题目按难度从二星到五星标注，涉及多人贪吃蛇自我博弈、分布式强化学习的参数平均、通过生成模型在 Atari 游戏间迁移学习、线性注意力 Transformer、学习式数据增强、强化学习中的正则化，以及自动求解奥赛不等式问题。官方说明这些问题源自其研究过程中产生，解答可通过邮件提交以供公开。

**阅读价值：**可直接查看各题的具体目标、实验设定（如固定 100,000 条随机二进制串训练 LSTM、在 10 个 Atari 游戏上预训练后在第 11 个游戏上微调并量化收益）和难度星级，用于选题练手或教学。

**证据与限制：**该页面仅为研究问题清单与提示，不含解答或实验结果；官方明确指出部分题目（如线性注意力题）可能无法实现，奥赛不等式题中机器学习是否有用也不确定。

[原文](https://openai.com/index/requests-for-research-2)
