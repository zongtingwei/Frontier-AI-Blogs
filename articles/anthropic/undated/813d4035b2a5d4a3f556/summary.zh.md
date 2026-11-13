---
article_id: 813d4035b2a5d4a3f556
source_content_hash: 9380eff29d3a55c783a5584de175ab2a93f546adb5dfea8778725056061280cb
generated_at: '2026-11-13T08:07:26+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9ac00a1ed1a520
source_anchor: We treat PCA as a hypothesis-generation tool rather than a test
validation: schema, Chinese text, exact source anchor, source version
---

# HeadVis：交互式探索注意力头的研究工具

文章介绍 HeadVis，通过跨数据集的注意力模式、输出、统计指标、PCA投影及QK/OV特征归因研究注意力头。Claude Haiku 3.5 的案例揭示模糊归纳、同一头的多种行为、更广泛的内容选择机制，以及相关实体间的注意力抑制。作者强调狭窄任务可能掩盖注意力头的其他功能，并开源前端及后端接口规范，提供 Haiku 3.5 和 Gemma 3 的演示。

**阅读价值：**为机制可解释性研究提供从指标筛选、样本浏览到特征归因和受控输入验证的工作流，也为注意力分解方法提供具体研究案例。

**证据与限制：**部分机制仅获局部解释，PCA用于生成假设而非证明；98%的抑制结果限于185个构造句。开源版本不含完整后端和部分内部功能，尚未解决注意力叠加及高秩特征解释问题。

[原文](https://transformer-circuits.pub/2026/headvis/index.html)
