---
article_id: a6e9531697eed5e301ab
source_content_hash: 90ece147f276f99ce697630427c8ffb757aec13a91c72e9c4c344acfd1cedadd
generated_at: '2026-12-14T12:40:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 90ece147f276f99ce697
source_anchor: We measured three Claude models (Opus 4.7, Opus 4.6, Sonnet 4.6) against
  ChemDraw
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:26+00:00'
  source_content_hash: 90ece147f276f99ce697630427c8ffb757aec13a91c72e9c4c344acfd1cedadd
  reading_scope: full_text
---

# 让 Claude 成为化学家：NMR 谱图预测与结构解析评测

Anthropic 发布化学方向首篇白皮书，由化学家 David Kamber 测试 Claude 在 NMR 谱图上的表现。正向预测任务中，Opus 4.7、Opus 4.6、Sonnet 4.6 与 ChemDraw、MestReNova 在取自模型训练截止后 ChemRxiv 预印本的 20 个化合物上对比：Opus 4.7 氢谱平均误差 ±0.079 ppm，碳谱 ±1.37 ppm 与 MestReNova（±1.48 ppm）基本持平，且在峰形裂分与亚峰间距（约 80% 次数误差在 0.5 Hz 内，对手工具为 26–35%）上更好。逆向解析任务中，Opus 4.7 在 15 个问题上仅凭分子式与 1D NMR 谱图复原全部 8 个较简单结构，7 个更难目标在提供起始原料提示下多数尝试给出正确结构。

**阅读价值：**化学工作者可据此判断通用模型在 1D NMR 峰位预测和谱图到结构解析上的实际准确度，评估是否可用其替代或补充 ChemDraw、MestReNova 的常规预测流程；评测协议（训练截止后选样、多次运行取平均、ppm 容差）也可作为类似评测的参考。

**证据与限制：**这是 Anthropic 官方自报的评测结果，样本很小（正向 20 个化合物、4 类骨架，逆向 15 个问题），作者明示结论只具指示性而非精确；最难的逆向目标需提供起始原料提示，否则模型可能无法收敛；未覆盖 2D 实验（COSY、HSQC、HMBC）、立体化学、复杂天然产物，NH 活性杂芳环仅测试了氯哒嗪类，溶剂仅限 DMSO-d₆、CDCl₃ 和 D₂O。结果不构成化学结构确认的充分依据。

[原文](https://www.anthropic.com/research/making-claude-a-chemist)
