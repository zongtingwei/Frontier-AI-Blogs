---
article_id: 4d1871c0e2f96e266ba7
source_content_hash: 98442d5672e0243eb3864629095a2e1401cca844e0af299b822d3fabbfb3eb66
generated_at: '2026-12-13T12:33:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 98442d5672e0243eb386
source_anchor: it was able to estimate the hidden data to within about 10% of the
  real UV measurements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:31+00:00'
  source_content_hash: 98442d5672e0243eb3864629095a2e1401cca844e0af299b822d3fabbfb3eb66
  reading_scope: full_text
---

# 用 Claude Science 补全天区紫外线地图

天体物理学家与 Claude Science 合作，收集 GALEX、Swift、FIMS/SPEAR 等公开 UV 巡天数据，经内部校准、交叉校准与坐标合并后，用基于可见光、红外、射电数据的 inpainting 方法预测约三分之一从未被 UV 观测的天区，并叠加由 Gaia 数据推断的逾一亿颗恒星的 UV 亮度。通过隐藏已知数据检验，预测值与真实 UV 测量相差约 10%。

**阅读价值：**完整 UV 全天地图已公开发布，可用于教学展示星尘、气体泡、麦哲伦云等结构，也展示了 AI 代理编排多步天文数据处理流程（含大气辉光残差修正）的可行做法。

**证据与限制：**文中结果为作者与 Anthropic 的自述，预测区域依赖跨波长统计关系而非直接观测，且经隐藏数据验证的部分仅约 10% 误差这一指标限于测试条件；校准与合成的准确性未经独立同行评审。

[原文](https://www.anthropic.com/research/the-missing-map-of-the-sky)
