---
article_id: 103fdba8be0188a7464b
source_content_hash: 9979b5c1224b888490e881cd75377f45aaa58b683d8de01e69c5506ec0ec558f
generated_at: '2026-12-17T05:36:49+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9979b5c1224b888490e8
source_anchor: the ByteDance Seed team had 12 papers accepted, 4 of which are highlight
  papers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:49+00:00'
  source_content_hash: 9979b5c1224b888490e881cd75377f45aaa58b683d8de01e69c5506ec0ec558f
  reading_scope: full_text
---

# Seed团队CVPR 2025入选论文与六项研究概览

博客介绍，CVPR 2025于6月11日至15日在美国纳什维尔举行，Seed团队有12篇论文入选，其中4篇为Highlight，并安排Seed1.5-VL和BAGEL两场展位报告。文章详解六项研究：PAR并行加速自回归视觉生成，VDA估计超长视频的一致深度，SeedVR用扩散Transformer做通用视频修复，X-Dyna生成单图人物动画，DiG以门控线性注意力降低高分辨率扩散成本，Dora结合锐边采样、双交叉注意力和Dora-Bench改进3D VAE。

**阅读价值：**可按任务定位视觉生成加速、视频深度与修复、人物动画、高分辨率扩散和3D形状表示的方法、代码或项目入口，并用文中实验指标比较技术路线。

**证据与限制：**各项加速倍数、质量指标、显存节省和重建结果均为官方报告的特定实验结果，受数据集、硬件和设置限制；文章仅展开12篇中的6篇，未提供独立复现或普遍适用性证明。

[原文](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks)
