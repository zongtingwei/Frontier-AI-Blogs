---
article_id: 49090b5da7f8294943b4
source_content_hash: bcd921634124af3f91ec69be2c26db1b059db112bb18933447fbf88d76114795
generated_at: '2026-11-13T07:47:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 650c41e2d875e5
source_anchor: We crafted a values-targeted dataset of 80 text samples; each sample
  was in a question-answer format
validation: schema, Chinese text, exact source anchor, source version
---

# 用精选数据集训练，改善语言模型行为

文章介绍用80条围绕特定价值取向编写的问答样本，对不同规模的GPT‑3进行微调，并与基础模型及相似规模数据微调的对照模型比较。官方报告，人工评价显示目标行为符合度显著改善，且模型越大效果越明显，所测下游任务表现未受损。研究同时强调，理想行为依赖应用和社会语境，价值标准的制定需要不同群体参与。

**阅读价值：**为小样本行为微调提供研究参考：明确行为类别、编写示例，再结合人工评价、毒性评分及群体关联分析迭代数据。

**证据与限制：**实验采用英语问答和有限提示；跨语言、其他生成模态及真实提示分布下的稳健性尚未明确。价值类别并不穷尽，毒性评分也可能带有偏差。

[原文](https://openai.com/index/improving-language-model-behavior)
