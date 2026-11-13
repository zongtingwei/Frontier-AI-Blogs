---
article_id: 47d0c87b08f0e1f11715
source_content_hash: 2f6961d92ddcdf3cca27f04f5efe7ff627b78008030076c015ed5c7dcf48bdd1
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: Using this method, we solve 70.2% of our problems with 100 samples
  per problem.
validation: schema, Chinese text, exact source anchor, source version
---

# 评估使用代码训练的大型语言模型

研究介绍在 GitHub 公开代码上微调的 Codex，并发布 HumanEval，通过从文档字符串生成程序来评估功能正确性。官方报告，模型解题率为 28.8%，对照 GPT‑3 为 0%、GPT‑J 为 11.4%；每题采样 100 次时覆盖到正确解的题目比例达到 70.2%，同时发现模型处理长操作链和操作与变量绑定仍存在困难。

**阅读价值：**为代码生成评测提供功能测试基准，并说明多次采样能够扩大正确解覆盖范围，适合比较不同推理预算下的效果。

**证据与限制：**100 次采样下的覆盖率不等于单次生成成功率，也不证明系统可自动选出正确答案；评估集中于 Python，研究模型与当时支持 Copilot 的生产版本不同。

[原文](https://openai.com/index/evaluating-large-language-models-trained-on-code)
