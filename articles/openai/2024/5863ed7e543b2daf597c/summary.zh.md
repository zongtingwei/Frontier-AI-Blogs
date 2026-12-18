---
article_id: 5863ed7e543b2daf597c
source_content_hash: ebc4ff748f21912bcfe27b742b4fd47ae496120475acc895333482805304043e
generated_at: '2026-12-18T01:56:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ebc4ff748f21912bcfe2
source_anchor: Using only 100 sample cases, combining street-level imagery and map
  tiles
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:19+00:00'
  source_content_hash: ebc4ff748f21912bcfe27b742b4fd47ae496120475acc895333482805304043e
  reading_scope: full_text
---

# Grab 用 GPT-4o 视觉微调改进东南亚地图制作

博客介绍 Grab 基于 360 度相机收集的街景图像，用 GPT-4o 视觉微调自动定位限速标志、转向限制和车道数等地图要素。仅用 100 个样本微调后，限速标志匹配准确率从基线 67% 提升到 80%，车道计数准确率提升 20%，并减少高架道路和遮挡等复杂场景的人工干预。GrabMaps 当时的地图服务用于支持 Grab 在东南亚八个国家的运营，并向企业提供位置智能能力。

**阅读价值：**展示视觉微调在少样本（100 例）条件下的具体收益数据，可为地图要素提取、街景图像自动化标注等类似流程的成本与方法设计提供参考。

**证据与限制：**数据来自 Grab 自报的实验结果，仅针对限速标志匹配和车道计数等特定任务，未给出完整地图生产流程或第三方验证；文中提到的语音助手与客服聊天机器人尚在开发阶段。

[原文](https://openai.com/index/grab)
