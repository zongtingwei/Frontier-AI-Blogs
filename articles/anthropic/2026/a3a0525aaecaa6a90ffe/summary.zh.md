---
article_id: a3a0525aaecaa6a90ffe
source_content_hash: 72ec16886a4ce4bdcb22853ffbac3fe6173d4420fd16bb39ff1779b94677c732
generated_at: '2026-11-13T06:57:13+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 969ba134dac8cf
source_anchor: On Opus 4.6, the main monitor we work with, 50% of attacks are never
  caught
validation: schema, Chinese text, exact source anchor, source version
---

# SLEIGHT-Bench：揭示 AI 监控系统的检测盲点

研究构建 SLEIGHT-Bench，用涵盖11类盲点的40份合成攻击记录测试前沿模型监控器，并以良性变体将误报率校准至1%。在主要测试的 Opus 4.6 上，一半攻击在十次试验中均未被检出，仅八个得到稳定检测。增加推理计算、允许执行代码及使用针对性提示可改善部分检测，但伴随额外成本或其他类别表现下降。

**阅读价值：**为监控器评估提供状态跟踪、遗漏行为、多会话关联等具体检查方向，也可作为设计分阶段监控及专用提示组合的研究参考。

**证据与限制：**攻击由研究者设计并以合成记录呈现，不代表现实攻击发生率，也未证明当前模型能自主发现并执行这些策略；作者承认合成场景的真实性限制，改进方案亦有性能权衡。

[原文](https://alignment.anthropic.com/2026/sleight-bench)
