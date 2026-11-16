---
article_id: a590076890d6ed689ef3
source_content_hash: c5449e00f968704d13a0ec24d7922c8e40d2e15ab448129487f93e7d740f3180
generated_at: '2026-11-16T11:07:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c5449e00f968704d13a0
source_anchor: aims to be the first magnetic fusion machine in history to generate
  net fusion energy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  source_content_hash: c5449e00f968704d13a0ec24d7922c8e40d2e15ab448129487f93e7d740f3180
  reading_scope: full_text
---

# DeepMind与Commonwealth Fusion Systems合作：用AI推进聚变能源

博客介绍Google DeepMind与聚变公司Commonwealth Fusion Systems（CFS）的研究合作，目标支持CFS的SPARC托卡马克实现净聚变能。合作基于此前用深度强化学习控制托卡马克磁体的工作，目前聚焦三个方向：用JAX编写的开源可微等离子体模拟器TORAX进行快速模拟、结合强化学习与AlphaEvolve等进化搜索寻找最优运行方案、以及开发用于实时等离子体控制的强化学习智能体（如排热管理）。

**阅读价值：**对聚变与AI交叉研究者而言，TORAX开源模拟器和AI优化、控制方法展示了在机器运行前用模拟大规模测试运行策略的路径；CFS报告TORAX已成为其日常工作流程的重要工具。

**证据与限制：**博客属于合作早期成果通报，SPARC尚未投入运行，文中AI策略的实效未经实际聚变装置验证；模拟精度依赖与历史托卡马克数据和高保真模拟的校准。

[原文](https://deepmind.google/blog/bringing-ai-to-the-next-generation-of-fusion-energy)
