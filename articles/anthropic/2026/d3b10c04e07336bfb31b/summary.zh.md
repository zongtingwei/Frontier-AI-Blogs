---
article_id: d3b10c04e07336bfb31b
source_content_hash: 412db777b6c3f0aab9e47ebc6445b8e9c5275b0d5f3fed2f8e80c118f9cd7757
generated_at: '2026-11-13T06:37:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5deb9838e97f19
source_anchor: AUROC on lie types included in training improved from 0.60 to 0.95
validation: schema, Chinese text, exact source anchor, source version
---

# 微调测谎器未能有效泛化

研究在十二类受控情境中诱发开放权重模型的谎言，收集约二十万条标注样本，并以一半类别训练、一半类别留出测试检测器。Gemma 系列经 LoRA 微调后，同分布 AUROC 从 0.60 升至 0.95，但跨类别仅约 0.70–0.75，较大模型直接提示往往更优。迁移表现更符合表面特征相似性，未显示检测器学会了通用的欺骗识别能力。

**阅读价值：**为安全分类器研究提供负面结果、公开数据及跨类别评测思路，提示应同时报告分布外表现并比较强提示基线。

**证据与限制：**约四分之一标签经模型裁判复核后改变，欺骗与混淆的界限仍不可靠；结果限于所测模型、LoRA 和受控情境，未直接验证真实部署中的策略性欺骗或内部机制。

[原文](https://alignment.anthropic.com/2026/lie-detectors)
