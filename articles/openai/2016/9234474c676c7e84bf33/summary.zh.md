---
article_id: 9234474c676c7e84bf33
source_content_hash: 8a1a0f9c87cbb90ef0e46d726514e54245b3c3d674ccb421f2ed5d3b4d9f5caf
generated_at: '2026-11-13T08:36:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 002ae0adcacf6e
source_anchor: by carefully designing a curriculum, and by increasing model size.
validation: schema, Chinese text, exact source anchor, source version
---

# Neural GPU 的扩展与局限

文章通过精心设计训练课程和扩大模型规模，扩展 Neural GPU 可学习的算法任务；扩大规模还需要节省内存的实现。作者报告，模型可学习十进制算术并泛化到更长数字，也能处理含运算优先级的长表达式，但后者仅在二进制表示下取得不完全准确的结果。即使常规长数乘法接近全对，模型仍会在大量前导零等高度对称的非典型输入上失败。

**阅读价值：**为算法学习研究提供训练策略，也提示评测应加入特殊结构输入，不能只检查随机样本上的长度泛化。

**证据与限制：**文中的任意长度泛化表述不等于所有输入均正确；摘要明确给出反例，且未提供完整测试分布和误差统计。

[原文](https://openai.com/index/extensions-and-limitations-of-the-neural-gpu)
