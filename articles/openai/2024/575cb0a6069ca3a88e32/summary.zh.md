---
article_id: 575cb0a6069ca3a88e32
source_content_hash: ac291345f6d448ca374d881f9012b8fc3a6af18857f1be319573235d300d2b72
generated_at: '2026-11-13T07:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31896840c801d0
source_anchor: We asked AI trainers to manually insert these mistakes into code written
  by ChatGPT
validation: schema, Chinese text, exact source anchor, source version
---

# 用 GPT‑4 找出 GPT‑4 的错误

文章介绍基于 GPT‑4 训练的 CriticGPT，通过批评代码回答来帮助人类发现错误，训练材料包含人工植入缺陷及对应反馈。官方实验中，人机合作产生的批评在超过 60% 的比较中胜过纯人工批评；针对自然出现的缺陷，CriticGPT 的批评有 63% 获得优于 ChatGPT 的偏好评价。研究还利用推理时搜索调节问题检出与幻觉之间的权衡。

**阅读价值：**为 RLHF 标注和代码审查设计辅助批评工具提供参考，尤其适合比较纯人工、纯模型与人机协作的质量差异。

**证据与限制：**偏好比例不是缺陷检出准确率；实验主要处理短回答和可局部定位的错误，模型仍会幻觉并误导标注者，复杂任务的可靠监督尚未解决。

[原文](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
