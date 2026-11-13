---
article_id: 32d654a60eb0624662af
source_content_hash: 7c9df53093015f5f1ce47fde8eaee519db636fe5e662eb6e982c32a2db18cbf9
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: Models perform better when they can share experience between learning
  to generate concepts
validation: schema, Chinese text, exact source anchor, source version
---

# 用能量函数学习概念

文章介绍用统一能量函数识别和生成概念的方法，以世界状态、注意力掩码及概念向量为输入，从通常五个示范中学习二维实体的空间、数量等关系。实验显示，联合训练识别与生成能改善两项任务表现，并观察到仅学习识别后向生成迁移的迹象；二维粒子环境学到的概念也被用于三维物理机器人环境中的任务，无需在新环境重训。

**阅读价值：**为少样本概念学习与跨环境迁移提供参考，尤其适合研究如何用同一状态偏好表示连接识别、生成和不同动作空间。

**证据与限制：**主要证据来自结构化二维任务及三维物理机器人环境，未报告实体机器人验证；丰富概念、主动决策整合和语言理解仍是未来方向。

[原文](https://openai.com/index/learning-concepts-with-energy-functions)
