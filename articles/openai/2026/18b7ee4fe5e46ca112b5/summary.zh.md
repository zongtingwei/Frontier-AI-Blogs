---
article_id: 18b7ee4fe5e46ca112b5
source_content_hash: c4ed2158602f4aaf33b0a377aa3d8eb1eaf58280423154e7243e1f3a6e8b30e8
generated_at: '2026-11-13T07:03:48+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ff9f85c5627dc2
source_anchor: We train a model on IH‑Challenge and produce an internal model
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 IH-Challenge 改进前沿大模型的指令层级遵循

文章介绍强化学习训练集 IH-Challenge，以简单、可由程序客观评分且难以靠一律拒绝取巧的冲突任务，训练模型按可信层级处理指令。官方报告，训练得到的内部模型 GPT‑5 Mini-R 在多项指令层级测试、安全规则遵循及工具输出提示注入测试上优于基线，并能泛化到留出攻击。通用能力指标并非全部改善，表中的聊天胜率和偏好分数有所下降。

**阅读价值：**为构造指令冲突训练任务提供参考，尤其适合研究如何分离任务复杂度、评分误差与过度拒绝，并检查训练收益能否迁移到提示注入防御。

**证据与限制：**结果来自内部模型及所列评测，部分指标持平或下降，不能概括为所有能力均无退化；静态攻击测试上的改善也不等于部署后能抵御所有提示注入。

[原文](https://openai.com/index/instruction-hierarchy-challenge)
