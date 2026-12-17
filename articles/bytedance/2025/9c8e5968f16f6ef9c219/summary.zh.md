---
article_id: 9c8e5968f16f6ef9c219
source_content_hash: 7c652e79bf075c20b7225ec54edc85d7221966baa4caf221fe09364a77154736
generated_at: '2026-12-17T05:37:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7c652e79bf075c20b722
source_anchor: the ByteDance Seed team had 25 papers accepted, 3 of which were selected
  as Spotlight papers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:36+00:00'
  source_content_hash: 7c652e79bf075c20b7225ec54edc85d7221966baa4caf221fe09364a77154736
  reading_scope: full_text
---

# Seed 在 ICML 2025 入选 25 篇论文并介绍六项研究

博客介绍 ICML 2025 于 7 月 13 日至 19 日在温哥华举行，Seed 当时有 25 篇论文入选、3 篇 Spotlight，并详述其中六项：DPLM-2 改进蛋白结构生成，ShadowKV 压缩长上下文 KV 缓存，Phyworld 检验视频模型物理泛化，FlowAR 简化逐尺度图像生成，APT 探索一步视频生成，DiTAR 结合语言模型与扩散解码器生成语音。官方结果包括 DPLM-2 将折叠 RMSD 从 5.52 降至 2.36，以及 ShadowKV 在 A100 上最高支持 6 倍批量、吞吐提升 3.04 倍。

**阅读价值：**各论文的 arXiv、项目页和当时展位信息可用于进一步核查方法：Phyworld 发现分布外泛化失败，FlowAR 可搭配现成 VAE，APT1 报告 8×H100 上实时生成两秒 720p 视频，DiTAR 报告语音克隆的鲁棒性、说话人相似度和自然度达到当时最佳。

**证据与限制：**这只是六篇入选论文的团队摘要，不代表全部 25 篇，也不构成独立复现。蛋白指标属于计算模型结果而非湿实验或临床验证；视频实时性、图像质量和语音结论受各自模型、数据与硬件设置限制，APT 的一步生成还观察到质量下降。verl 展位和 7 月 16 日活动均为历史安排。

[原文](https://seed.bytedance.com/en/blog/meet-seed-at-icml-2025-25-papers-accepted)
