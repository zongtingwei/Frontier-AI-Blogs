---
article_id: a6e9531697eed5e301ab
source_content_hash: 236020140ec341106c42cbac2dc4db80fbfc1b894e52efb7e3fe039734b7fa1e
generated_at: '2026-11-16T06:31:23+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 236020140ec341106c42
source_anchor: Opus 4.7 recovered all eight simpler structures on every attempt from
  spectra and formula alone.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:31:23+00:00'
  source_content_hash: 236020140ec341106c42cbac2dc4db80fbfc1b894e52efb7e3fe039734b7fa1e
  reading_scope: full_text
---

# 评估 Claude 的核磁共振预测与分子结构解析能力

博客介绍了三款 Claude 模型与 ChemDraw、MestReNova 的核磁共振（NMR）预测对比，使用训练截止后预印本中的20个化合物。官方报告，Opus 4.7 的氢化学位移平均误差为0.079 ppm，碳预测误差与 MestReNova 接近，裂分模式匹配也更好。在15道逆向结构解析题中，每次最多提出三个候选结构；8道简单题每次均找回正确结构，7道难题需额外提供起始原料结构，且部分重复尝试未成功。

**阅读价值：**为利用 Claude 辅助预测一维 NMR 化学位移、裂分模式和耦合间距，以及结合分子式生成候选结构提供评测参考；可用于设计人工复核流程及更大规模的化学软件对照测试。

**证据与限制：**这是官方小样本模型评测：正向任务仅20个化合物、四类骨架，逆向任务仅15题，并非新开展的湿实验验证或临床结果。复杂逆向题依赖起始原料提示，成功不等于首位候选必然正确；未评估二维 NMR、立体化学和复杂天然产物，溶剂仅覆盖 DMSO-d₆、CDCl₃、D₂O，不能直接推广至其他骨架或实验条件。

[原文](https://www.anthropic.com/research/making-claude-a-chemist)
