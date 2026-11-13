---
article_id: ecc92e0fdf9c5acfb110
source_content_hash: 270f2676b836d8cbfa0e80aaca1a67766e2c3d2f930c4465bc7752136afab407
generated_at: '2026-11-13T07:13:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aace1012931979
source_anchor: Applying this to more than 300,000 generated scenarios, we find meaningful
  behavioral differences
validation: schema, Chinese text, exact source anchor, source version
---

# 模型规范压力测试揭示语言模型的行为差异

研究构造超过30万个价值冲突场景，比较四家提供商的12款模型，发现超过22万个场景中至少一对模型存在明显行为差异，并呈现不同价值取舍与拒答模式。针对五款 OpenAI 模型的规范检查发现，所有模型同时违规的情况在高分歧场景中出现频率高出5至13倍，提示这些场景可用于定位规范矛盾与解释歧义。

**阅读价值：**提供以模型间分歧筛选难例的方法，可用于规范调试、误拒校准和行为一致性研究，公开场景数据也可作为评测参考。

**证据与限制：**场景与价值分类源自合成生成及 Claude 使用数据，评判主要依赖模型；不同评判模型仅中度一致，观察到的相关性不能证明规范缺陷是行为差异的唯一原因。

[原文](https://alignment.anthropic.com/2025/stress-testing-model-specs)
