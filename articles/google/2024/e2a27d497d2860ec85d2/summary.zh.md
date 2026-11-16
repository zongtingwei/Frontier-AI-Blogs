---
article_id: e2a27d497d2860ec85d2
source_content_hash: adbb4bd72abc0803db05d3127caab6054bc9e23b387ffab263883a26dff9e1ba
generated_at: '2026-11-16T11:11:55+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: adbb4bd72abc0803db05
source_anchor: we found evidence that human judgments are indeed systematically influenced
  by adversarial perturbations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:55+00:00'
  source_content_hash: adbb4bd72abc0803db05d3127caab6054bc9e23b387ffab263883a26dff9e1ba
  reading_scope: full_text
---

# 对抗图像也会系统性影响人类判断

发表于 Nature Communications 的受控行为实验将同一原图制成两张对抗扰动图，再要求参与者回答哪张更像指定目标。尽管两张图几乎相同且参与者常觉得在选择上很随意，其选择率仍可靠高于50%，即使每个像素在0至255尺度上的调整不超过2级；这表明扰动可使人偏向机器的目标类别，但人仍能看清原类别。

**阅读价值：**实验提供了用人感知偏差衡量计算机视觉模型与人类视觉表征对齐程度的思路，可用于对抗鲁棒性和 AI 安全研究设计。

**证据与限制：**结果来自二选一、指定问题等受控条件，影响细微，不等于日常观看会被明显操控；研究未证明机器与人类机制相同，广泛现实影响仍需进一步研究。

[原文](https://deepmind.google/blog/images-altered-to-trick-machine-vision-can-influence-humans-too)
