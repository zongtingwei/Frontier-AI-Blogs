---
article_id: 7160cfc6b1914a7ee326
source_content_hash: 31804a03d9987f2dfcd25c8be4c60bd8606da74b868800d7b4e9b3b298eba5f3
generated_at: '2026-12-13T12:34:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 31804a03d9987f2dfcd2
source_anchor: tactical intelligence targeting (like finding where people are based
  on fragmentary information)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:05+00:00'
  source_content_hash: 31804a03d9987f2dfcd25c8be4c60bd8606da74b868800d7b4e9b3b298eba5f3
  reading_scope: full_text
---

# Anthropic 发布测量 AI 战术情报定位与常规武器能力的新评测

Anthropic Frontier Red Team 构建了多组评测，衡量模型在战术情报定位（跨平台账号关联、照片和文本地理定位）与常规武器开发（模拟四旋翼无人机的末段制导、载荷投放、无 GPS 导航软件编写）方面的能力。结果显示前沿模型（Opus 5、Mythos 系列）在模拟任务上表现最强：照片定位中位误差 37 公里、对停放的显眼车辆模拟打击率 80%，并能写出可用的制导、导航与控制代码；被测的中国开源权重模型介于 Sonnet 与前沿之间，但也展现出令人担忧的定位与武器改进能力。Anthropic 威胁情报团队同时报告了情报收集与武器开发领域的真实滥用案例，并已部署分类器拦截相关请求。

**阅读价值：**了解 AI 在情报定位和武器软件工程任务上的能力梯度与评测设计方法，包括身份关联、地理定位、无人机 GNC 软件迭代等具体任务构造和评分指标；对模型安全防护、开源权重风险讨论和国家安全政策研究有直接参考意义。

**证据与限制：**评测基于合成社交媒体数据和模拟环境，未直接测量现实增益；武器相关评测仅限仿真，无硬件测试；地理定位评测设置了隐私保护约束，可能人为限制了性能上限；结果反映博客发布时的模型能力，为参考性能力评估而非实际攻击效果的证明。

[原文](https://www.anthropic.com/research/intelligence-targeting-conventional-weapons-capabilities)
