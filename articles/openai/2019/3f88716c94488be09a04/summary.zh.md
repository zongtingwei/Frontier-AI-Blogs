---
article_id: 3f88716c94488be09a04
source_content_hash: 2eb24c2f857e606bebe71adb4eac2bb8309b36ef298cbbba4d2d72a3c5402e2a
generated_at: '2026-11-13T15:44:41+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 2eb24c2f857e606bebe7
source_anchor: larger perturbation sizes of a given type can hurt robustness
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:41+00:00'
  source_content_hash: 2eb24c2f857e606bebe71adb4eac2bb8309b36ef298cbbba4d2d72a3c5402e2a
---

# 不同扰动类型之间的对抗鲁棒性迁移

报告在 ImageNet 的100类子集上，以224×224图像训练 ResNet-50，系统比较 L∞、L2、L1、JPEG 与弹性形变五类扰动、共32种攻击配置下的鲁棒性迁移；研究针对不同类型和强度分别进行对抗训练，再交叉评估全部配置，且评估采用比训练更多的优化步数。结果显示，弹性形变防御向其他类型的迁移较差，增大训练形变强度虽能提高对较强同类扰动的抵抗力，却可能降低对其他攻击的准确率；在报告选取的对应强度下，L2训练对 L∞攻击的准确率略低，但对其余类型更高，为其可能优于常用 L∞训练提供有限证据。报告还通过刻意截断扰动强度范围，展示攻击强弱与迁移能力的表观结论如何被评估设置扭曲，因此建议同时覆盖多类扰动和由弱到强的可比区间，而不能凭单一强度判断通用鲁棒性，这些结论仍限于所测试的数据、模型与定向攻击。

**阅读价值：**可用于设计图像分类防御的交叉评估矩阵，同时检查同类防御收益、跨类型退化及扰动强度选择造成的偏差；也为比较 L2与 L∞对抗训练提供实验参考。

**证据与限制：**实验仅覆盖一个 ImageNet 子集、ResNet-50及五类扰动，采用随机选择错误目标类别的定向攻击，不能证明现实环境中的全面安全性；作者也不确定弹性形变的优化是否充分求解，L2训练的相对优势并非普遍保证。

[原文](https://arxiv.org/pdf/1905.01034)
