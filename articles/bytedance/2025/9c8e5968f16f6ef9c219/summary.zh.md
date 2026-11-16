---
article_id: 9c8e5968f16f6ef9c219
source_content_hash: 2b050e55ed8d6830bcbc325d603611237747839b2b0c30d362ea7029838f85a6
generated_at: '2026-11-16T12:49:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2b050e55ed8d6830bcbc
source_anchor: the ByteDance Seed team had 25 papers accepted, 3 of which were selected
  as Spotlight papers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:49:00+00:00'
  source_content_hash: 2b050e55ed8d6830bcbc325d603611237747839b2b0c30d362ea7029838f85a6
  reading_scope: full_text
---

# ByteDance Seed 在 ICML 2025 录用 25 篇论文

博客介绍 ICML 2025（2025 年 7 月 13–19 日，温哥华）上 ByteDance Seed 团队录用 25 篇论文，其中 3 篇为 Spotlight，覆盖 LLM 推理优化、语音、图像与视频生成、世界模型及 AI for Science，并详细解读 6 篇：DPLM-2 多模态扩散蛋白质语言模型（折叠 RMSD 从 5.52 降至 2.36、参数 0.65B 对比 ESMFold 3B，无条件生成多样性提升约 30%）；ShadowKV 长上下文推理系统（A100 上吞吐提升最高 3.04 倍、批大小扩大至 6 倍）；视频生成与物理定律的评测研究（发现分布外场景失败、模型呈案例式泛化）；FlowAR 次尺度自回归图像生成；APT 对抗后训练实现一步生成 2 秒 1280×720 24fps 视频（官方称最大 16B GAN）；DiTAR 扩散 Transformer 自回归语音生成。会期在 321 号展位展示 verl、BAGEL、DPLM 系列，并于 7 月 16 日举办 verl Happy Hour。

**阅读价值：**读者可按论文方向快速定位蛋白质建模、长上下文推理、视频世界模型、图像/语音生成等研究的核心方法与官方报告的关键数据，并获取 arXiv 与项目页链接。

**证据与限制：**各论文结论为作者自报的评测结果，未附复现细节；论文解读为博客摘要性质，细节需查阅原文。

[原文](https://seed.bytedance.com/en/blog/meet-seed-at-icml-2025-25-papers-accepted)
