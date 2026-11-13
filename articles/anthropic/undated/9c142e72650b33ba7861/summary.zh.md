---
article_id: 9c142e72650b33ba7861
source_content_hash: b30e8b2cc102401b08aec4a6a45ebe1fc0f5d07b5d4ec170ceb4c38892db6427
generated_at: '2026-11-13T08:03:28+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3034a44291d4ea
source_anchor: Features produced by sparse autoencoders (SAEs) offer an alternative
  to behavior-specific dataset curation.
validation: schema, Chinese text, exact source anchor, source version
---

# 神经网络回路研究动态：2024年3月

文章汇集 Anthropic 可解释性团队的初步研究：在一个18层模型中，利用第9层稀疏自编码器特征，从单条运动员提示定位运动类别表征，再追踪提取这些属性的注意力头，为回路分析生成假设。团队同时修正此前的优化经验，指出在其他改进和错误修复后，Ghost Grads、特定 Adam 参数和特征剪枝已无明显收益。文章还评介黑白棋回路、叠加计算、AtP* 归因修补及消融后的自我修复研究。

**阅读价值：**为研究者提供从 SAE 特征归因启动回路定位的操作思路，并提醒在优化基线变化后重新验证技巧收益；对梯度近似失准及消融后补偿效应的讨论，有助于谨慎解释组件重要性。

**证据与限制：**作者明确将内容定位为实验室交流式的初步结果，而非成熟论文。自身回路示例限于特定模型和提示，优化结论依赖当时训练配置；外部工作的理论构造、近似方法和观察结果不能直接推广为所有模型的机制。

[原文](https://transformer-circuits.pub/2024/march-update/index.html)
