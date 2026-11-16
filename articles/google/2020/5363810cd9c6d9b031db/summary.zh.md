---
article_id: 5363810cd9c6d9b031db
source_content_hash: f303bffbd4b192230d4ef7982781cdf05bd282492d0e14116edf2bbc9fdc5445
generated_at: '2026-11-16T11:12:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f303bffbd4b192230d4e
source_anchor: Rewarding an agent for deliberately changing these statistics, leads
  to diverse exploration
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:40+00:00'
  source_content_hash: f303bffbd4b192230d4ef7982781cdf05bd282492d0e14116edf2bbc9fdc5445
  reading_scope: full_text
---

# Simple Sensor Intentions通过颜色统计奖励促进探索

这篇2020年5月12日的简短介绍称，Simple Sensor Intentions（SSIs）通过颜色掩码提取高层图像统计，并奖励智能体有意改变这些统计，从而产生多样探索及抓取、抬升物体等行为。示例技能仅从像素和本体感觉从零学习，外部奖励稀疏，SSIs是唯一辅助任务；演示包括机器人抓取变化物体和用大杯接住黄球。

**阅读价值：**为稀疏奖励、视觉输入下的探索提供一种简单辅助任务思路，可用来观察统计变化奖励能否诱发操作行为。

**证据与限制：**原文是很短的介绍页，没有训练细节、定量比较或消融证据；示例视频不能证明技能成功率、泛化范围或相对其他探索方法的优势。

[原文](https://deepmind.google/blog/simple-sensor-intentions-for-exploration)
