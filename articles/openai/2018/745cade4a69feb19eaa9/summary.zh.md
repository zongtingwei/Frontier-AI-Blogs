---
article_id: 745cade4a69feb19eaa9
source_content_hash: 9f56fecf14670e41b9606d10332295347dbc23de922903ff69a5ea18b1bcefd5
generated_at: '2026-11-13T08:35:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: Our main contribution, invertible 1x1 convolutions, leads to significant
  modeling improvements.
validation: schema, Chinese text, exact source anchor, source version
---

# Glow：改进的可逆生成模型

文章介绍流式生成模型 Glow，以可逆 1×1 卷积替代固定通道置换，并通过简化结构和激活归一化支持更大规模训练。模型可进行精确潜变量推断与对数似然计算，并展示高分辨率人脸生成、插值和利用少量属性标签编辑输入的能力；官方报告，在 NVIDIA 1080 Ti 上生成一张 256×256 图像约需 130 毫秒，同时发布了代码与在线演示工具。

**阅读价值：**适合学习可逆卷积、耦合层和潜空间编辑，并比较精确推断、高效采样与模型规模之间的取舍。

**证据与限制：**相较 RealNVP 的改善并非覆盖表中所有基准，CIFAR-10 是例外；文章也承认似然表现仍落后于部分其他模型，人脸模型约两亿参数、六百层卷积，训练成本较高。

[原文](https://openai.com/index/glow)
