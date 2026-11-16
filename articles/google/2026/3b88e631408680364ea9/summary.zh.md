---
article_id: 3b88e631408680364ea9
source_content_hash: 67d65673b406ef932d7e49a1544260d3eaa5907e7eab766cd167884bf328a16b
generated_at: '2026-11-16T07:26:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 67d65673b406ef932d7e
source_anchor: uncover a novel antimicrobial peptide candidate which has predicted
  activity against the pathogens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:26:52+00:00'
  source_content_hash: 67d65673b406ef932d7e49a1544260d3eaa5907e7eab766cd167884bf328a16b
  reading_scope: full_text
---

# Google Antigravity 加速抗菌肽搜索：技术流程演示

博客介绍用 Google Antigravity 智能体开发平台辅助生物学家发现抗菌肽（AMP）：研究者设定在 Streptococcus pseudopneumoniae 中寻找候选 AMP 的目标，智能体负责跨数据库检索、用 ProtNLM 从氨基酸序列预测蛋白功能，并借助内置的 Biomolecular Structure Viewer 展示和标注 AlphaFold 预测的 3D 结构。该流程在单次交互会话中完成了过去需多工具、多数据库的碎片化搜索，找到一个对呼吸道感染病原体有预测活性的新候选肽。

**阅读价值：**展示智能体平台在蛋白功能注释、结构可视化和候选物优先级排序中的具体工作方式，可供需要大规模筛选 UniProt 未注释序列、缩短湿实验前候选筛选流程的生物学研究者参考。

**证据与限制：**文中候选肽仅有计算预测的结构和活性证据，博客明确说明仍需湿实验室验证；引用的抗药性死亡预估（2050 年全球每年约 1000 万）为引述数据；示例仅覆盖一个窄序列窗口和一种细菌，属于平台功能演示而非系统性评测。

[原文](https://deepmind.google/blog/accelerating-antimicrobial-discovery)
