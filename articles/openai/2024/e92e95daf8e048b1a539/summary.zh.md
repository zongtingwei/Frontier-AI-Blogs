---
article_id: e92e95daf8e048b1a539
source_content_hash: d990ad74c8775f797d82753571b5e657ea5cc63a6ec38019f4ae7968b7c82f8d
generated_at: '2026-11-13T07:34:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ddbfdad3331ee0
source_anchor: Only questions where both AI trainers’ answers agreed were included.
validation: schema, Chinese text, exact source anchor, source version
---

# 推出 SimpleQA：评估简短事实问答的基准

文章介绍开源事实性基准 SimpleQA，包含 4,326 道要求单一、可验证答案的简短问题，经两名独立标注人员答案一致后纳入。评测将回答分为正确、错误和未尝试，并比较模型在不联网条件下的事实表现及置信度校准。官方报告被测模型普遍高估自身置信度，同时通过抽样复核估计数据集本身约有 3% 的错误率。

**阅读价值：**适合评估短事实问答中的正确率、错误回答与弃答行为，并研究模型自报置信度或重复回答一致性是否对应真实准确率。

**证据与限制：**多数题目经过诱发特定模型幻觉的筛选，且数据集仍有歧义或来源冲突；短答案表现能否推广到包含大量事实的长文本，文章明确称尚无定论。

[原文](https://openai.com/index/introducing-simpleqa)
