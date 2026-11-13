---
article_id: 19b78ea11083222742b3
source_content_hash: e9077869837437aa620d6e566bf0a6962e0b1f84a341a226327816de877bad67
generated_at: '2026-11-13T08:35:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: The peak occurs predictably at a “critical regime,” where the models
  are barely able to fit
validation: schema, Chinese text, exact source anchor, source version
---

# 深度学习中的双重下降现象

文章报告 CNN、ResNet 和 Transformer 中的双重下降现象：随着模型规模或训练时间增加，测试误差可能先降、再升、再降，峰值通常出现在模型刚能拟合训练集的临界区域。增加数据会改变这一阈值，文中的翻译实验因此出现使用 4.5 倍样本反而降低部分中等规模模型测试表现的情况；作者指出，适当正则化往往能避免这种现象。

**阅读价值：**有助于解释扩大模型、增加数据或延长训练后出现的非单调表现，为联合检查模型容量、训练时长和正则化提供参考。

**证据与限制：**结果不意味着更多数据或更大模型普遍有害；效应依赖所处区域，标签噪声会放大峰值，文中关于插值阈值和 SGD 的机制解释仍属未充分验证的直觉。

[原文](https://openai.com/index/deep-double-descent)
