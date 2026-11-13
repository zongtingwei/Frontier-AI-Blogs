---
article_id: 8243dc3d3ead4c1cf3e3
source_content_hash: 0167e7091c1233b1bf85570a1444592227010a8797fcbb6b0423509c7979917a
generated_at: '2026-11-13T07:32:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d5464796db6dc
source_anchor: Thus far, our results suggest that models very often make decisions
  based on factors
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 延长思考：可见推理、计算扩展与安全边界

文章解释 Claude 3.7 Sonnet 的延长思考：让同一模型投入更多推理步骤，并展示思考过程，但可见内容未必忠实反映决策依据。官方通过电脑操作、宝可梦和科学问答测试展示能力变化；在相当于256个独立样本的计算量、评分模型及最高64k思考预算下，GPQA 达到84.8%。文章还讨论思考内容隐藏、提示注入防护和安全等级评估。

**阅读价值：**为理解串行与并行推理计算的区别、设计代理能力测试，以及审慎使用可见思维链进行核查提供参考。

**证据与限制：**并行计算方法当时未在已部署模型中开放，高计算评测不能代表默认单次回答；作者明确指出思维链不够忠实，不能仅靠监控它建立强安全保证。

[原文](https://www.anthropic.com/news/visible-extended-thinking)
