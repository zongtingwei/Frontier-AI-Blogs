# Many-shot jailbreaking：利用长上下文窗口的越狱攻击研究

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-02

Anthropic 研究了一种名为 many-shot jailbreaking 的越狱技术：在单个提示中加入大量虚构的人机对话（研究测试最多 256 个），诱导模型回答有害问题。该技术利用上下文内学习（in-context learning）能力，攻击效果随示例数量增加而提升，且对更大的模型更有效。Anthropic 已提前告知其他 AI 开发者并在自身系统实施缓解措施，其中一种基于提示分类的方法曾将攻击成功率从 61% 降到 2%。

### 用途

帮助 LLM 开发者和安全研究者理解长上下文窗口带来的新型越狱风险及攻击随示例数和模型规模扩大的规律，可据此设计提示检测与改写类防御，并参考其缓解思路评估自身系统的鲁棒性。

### 证据与限制

研究基于 Anthropic 自有模型及其他公司的模型，具体成功率数字来自 Anthropic 的报告；微调防御仅能延迟而非完全阻止攻击，缓解措施需权衡模型实用性，且攻击变体可能绕过检测。

[原文](https://www.anthropic.com/research/many-shot-jailbreaking)
