---
article_id: b6096c30c708aaa15494
source_content_hash: 88184cc6853ec4b02d52bc7e312038234c9e400dbddc8d722402bf6b4d69b5a4
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: These examples then help to bootstrap training a new conditional language
  model
validation: schema, Chinese text, exact source anchor, source version
---

# 借助大型模型进行程序进化

研究提出 Evolution through Large Models（ELM），利用代码语言模型生成类似人类修改的程序变异，以改进遗传编程。主要实验将 ELM 与 MAP-Elites 结合，在原模型预训练未见过的 Sodarace 领域生成数十万个可运行、能产生行走机器人的 Python 程序，再用这些样本启动条件语言模型训练，使其根据地形输出合适的行走机器人。

**阅读价值：**为缺少目标领域训练数据时，结合程序搜索、自动生成样本和条件模型训练提供研究参考。

**证据与限制：**所给摘要的主要证据来自 Sodarace 领域，未提供详细成功率或跨领域评测；不能据此推断已验证实体机器人部署能力。

[原文](https://openai.com/index/evolution-through-large-models)
