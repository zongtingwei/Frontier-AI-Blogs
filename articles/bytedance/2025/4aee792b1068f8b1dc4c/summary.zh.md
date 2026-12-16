---
article_id: 4aee792b1068f8b1dc4c
source_content_hash: 5ff17df79809c2c0a00d3faa968dee2a2dd03b7df56cea71b8d36242689e4646
generated_at: '2026-12-16T04:23:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5ff17df79809c2c0a00d
source_anchor: Seedream 3.0 ranks first at Artificial Analysis Text to Image Model
  Leaderboard with an Arena ELO
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:32+00:00'
  source_content_hash: 5ff17df79809c2c0a00d3faa968dee2a2dd03b7df56cea71b8d36242689e4646
  reading_scope: full_text
---

# Seedream 3.0 技术报告：中英双语图像生成基础模型

报告介绍字节跳动 Seed 团队的 Seedream 3.0，一个中英双语文生图基础模型。数据层面采用缺陷感知训练范式（用 15,000 条人工标注样本训练缺陷检测器，屏蔽缺陷区域梯度），使有效训练数据扩大 21.7%，并通过双轴协同采样框架优化视觉与语义分布；预训练引入混合分辨率训练（256² 至 2048²）、跨模态 RoPE、表征对齐损失（REPA，λ=0.5）和分辨率感知时间步采样；后训练使用美学描述 SFT 与基于 VLM 的奖励模型（从 1B 扩展至超 20B 参数）；加速方面通过一致噪声期望和重要性时间步采样实现 4 至 8 倍提速，1K 分辨率图像生成约 3.0 秒。评测显示：在 Artificial Analysis 竞技场以 Arena ELO 1158 排名第一；自建 Bench-377 人评、EvalMuse（0.694）、HPSv2（0.3011）等自动指标上全面领先 Seedream 2.0 及 GPT-4o、Imagen 3、Midjourney v6.1、FLUX1.1 Pro 等模型；中英文文本渲染可用率均达 94%（中文较 Seedream 2.0 提升 16%）；肖像 Elo 评测（超 5 万轮对战，1193±11.1）与 Midjourney v6.1 并列第一；支持原生 2K（2048×2048）分辨率输出。与 GPT-4o 对比显示 Seedream 3.0 在中文密集文本和排版上更优，GPT-4o 在小号英文字符和 LaTeX 符号渲染上更强；SeedEdit 1.6 在图像编辑中 ID 保持和指令遵循优于 GPT-4o 与 Gemini-2.0，但多图参考和多轮编辑仍有局限。

**阅读价值：**了解当时文生图模型在数据构建、预训练、后训练与推理加速全链路的工程实践细节，可用于研究缺陷感知数据过滤、跨模态位置编码、VLM 奖励模型扩展规律与少步采样加速等具体技术方案的参考；其文本渲染与肖像评测基准设计（Bench-377、180+180 文本 prompt、100 条肖像 prompt、Elo 对战）也可作为评测方法参考。

**证据与限制：**本报告为厂商自报结果，评测基准（Bench-377、Internal-Align、Internal-Aes 等内部指标）与竞品对比设置由官方自行设计，Arena ELO 为发布时点的快照数据，时效性有限；部分图示结果（如图 1 中 Seedream 2.0 整体和 Imagen 3 肖像项）因缺数据采用其他模型均值替代；与 GPT-4o 的对比为选定案例分析而非大规模系统评测（因 GPT-4o 当时无大规模生成 API）；加速与质量结论基于报告所述设置，未含第三方独立复现验证。

[原文](https://arxiv.org/pdf/2504.11346)
