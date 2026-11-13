---
article_id: 018fb3abd44d6fe71e6b
source_content_hash: 73ece3665054246083be305bbc87bf3c57577d18175d5f167c77e24e0411bc46
generated_at: '2026-11-13T07:40:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5ff1465f4e18e2
source_anchor: We had more success with methods that involve classification and modification
  of the prompt
validation: schema, Chinese text, exact source anchor, source version
---

# 多样例越狱：长上下文带来的安全挑战

研究发现，在单个提示中放入大量虚构的不安全问答示范，可能使模型绕过安全训练，且效果随示范数量增加而增强。作者观察到这种变化与正常上下文学习具有相似的幂律模式，并报告拒答微调只能延迟攻击奏效；对输入进行分类和修改的措施在一个测试案例中将成功率从61%降至2%，但仍需研究变体攻击与实用性权衡。

**阅读价值：**提醒长上下文产品将示范数量、输入长度和组合攻击纳入安全测试，并为评估输入侧防护提供研究参考。

**证据与限制：**单个缓解案例的成功率不能推广至所有模型或攻击；上下文学习机制属于解释线索，文章未证明相关防护能彻底消除漏洞。

[原文](https://www.anthropic.com/research/many-shot-jailbreaking)
