---
article_id: 12f0f22c475f3d53f351
source_content_hash: 80f1772c93bce2463bec79141947c55ef2b06c1f9ae65e20fd8234696eac486a
generated_at: '2026-11-16T12:42:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 80f1772c93bce2463bec
source_anchor: click directly on data labels, chart titles or legends and drag to
  reposition them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:38+00:00'
  source_content_hash: 80f1772c93bce2463bec79141947c55ef2b06c1f9ae65e20fd8234696eac486a
  reading_scope: full_text
---

# Google Sheets图表元素支持点击拖动移动和删除

博客介绍Google Sheets新增图表自定义功能：用户可直接点击数据标签、图表标题或图例并拖动以重新定位，也可用Delete或Backspace键删除这些元素。点击一组元素（如多个数据标签）时先选中整组，再次点击可选中单个元素。位置由数据决定的元素（如数据点）不能移动。同时新增键盘操作：Tab在元素间移动、Enter选中单个元素、Escape返回组、方向键重新定位；使用屏幕阅读器时元素将被朗读。面向所有G Suite版本，默认开启，2019年10月15日起逐步发布。

**阅读价值：**用户可重新定位重叠的数据标签、移动图例以优化图表布局，并借助键盘导航和屏幕阅读器支持提升可访问性。

**证据与限制：**仅图表标题、图例、数据标签等元素可移动和删除，数据点位置固定；信息为2019年发布时的说明。

[原文](https://workspaceupdates.googleblog.com/2019/10/positionable-selectable-charts.html)
