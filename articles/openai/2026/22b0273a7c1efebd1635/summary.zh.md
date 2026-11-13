---
article_id: 22b0273a7c1efebd1635
source_content_hash: bac4756e15248d50158a7f9fc629f73ce7c375fa1d68f59587fc76bcd666fefa
generated_at: '2026-11-13T07:07:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 91aca95b5656c4
source_anchor: In practice, evals for agent skills look a lot like lightweight end-to-end
  tests
validation: schema, Chinese text, exact source anchor, source version
---

# 用评测系统化测试智能体技能

文章以搭建 React 演示应用的技能为例，介绍如何将技能迭代转化为可重复评测：先定义结果、过程、风格与效率目标，再建立包含显式调用、隐式触发和负例的小型提示集。随后通过 codex exec 捕获 JSONL 运行轨迹，以确定性规则检查命令和文件，并用结构化评分量表补充风格审查，逐步加入构建、运行和权限检查。

**阅读价值：**可据此搭建技能回归测试流程，分别定位触发错误、执行步骤缺失、输出不合规与资源消耗增加，而非仅凭最终回答判断改进。

**证据与限制：**这是单个示例技能的实践教程，没有跨技能有效性实验；文件存在或命令匹配只能覆盖有限行为，模型评分也不等同于客观正确性验证。

[原文](https://developers.openai.com/blog/eval-skills)
