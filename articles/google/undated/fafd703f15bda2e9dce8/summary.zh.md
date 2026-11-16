---
article_id: fafd703f15bda2e9dce8
source_content_hash: 2b39fa7dc7d36a11db5757971f34e32792da8d9ef3327332778eaba3d39a154b
generated_at: '2026-11-16T15:47:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b39fa7dc7d36a11db57
source_anchor: Gemini 2.5 Pro is our most capable model yet, achieving SoTA performance
  on frontier coding and reasoning benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:22+00:00'
  source_content_hash: 2b39fa7dc7d36a11db5757971f34e32792da8d9ef3327332778eaba3d39a154b
  reading_scope: full_text
---

# Gemini 2.5 技术报告：Gemini 2.X 模型家族的架构、评测与安全分析

该报告介绍 Gemini 2.X 模型家族（2.5 Pro、2.5 Flash、2.0 Flash 与 2.0 Flash-Lite）。模型为稀疏 MoE Transformer，原生支持文本、图像、音频和视频输入，支持 1M 以上 token 上下文和原生工具调用，2.5 系列通过强化学习引入 Thinking（推理时思考，可设思考预算），较小模型采用蒸馏训练。报告称该家族为首个在 TPUv5p 上训练的模型，采用切片级弹性容错和 SDC 检测。评测方面，Gemini 2.5 Pro 在 AIME 2025 达 88.0%（1.5 Pro 为 17.5%）、GPQA (diamond) 86.4%、LiveCodeBench 74.2%、Aider Polyglot 82.2%、SWE-bench Verified 67.2%（多次尝试），并支持最多约 3 小时视频；与 o3、Claude 4 等模型对比，在 Aider Polyglot、HLE、GPQA、SimpleQA、FACTS Grounding 等基准上得分最高。安全部分报告了自动化红队、间接提示注入攻击成功率下降、记忆化率降低，以及 Frontier Safety Framework 评估：Gemini 2.5 Pro 在 CBRN、网络安全、ML R&D 和欺骗性对齐四个领域均未达到关键能力级别（CCL），但 Cyber Uplift 1 已触发预警阈值。报告还包含 Gemini Plays Pokémon 智能体案例（第二次自主运行 406.5 小时通关）。

**阅读价值：**可用于了解 Gemini 2.X 各型号的能力边界与成本定位差异、Thinking 机制与思考预算的实测影响、长上下文和视频理解基准细节，以及前沿模型危险能力评估（CCL）的方法论和结果，适合做模型选型和评测方法参考。

**证据与限制：**报告由 Google 官方发布，性能数字以自报评测为主，非 Gemini 模型的分数多来自厂商自报，SWE-bench Verified 各家使用不同脚手架不直接可比；长上下文 1M 情形下 MRCR-V2 得分明显低于 128k 情形；Pokémon 智能体依赖大量专门脚手架，且模型难以直接读取屏幕像素；外部安全测试基于早期预览版本（Preview 05-06）而非最终 GA 版本。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf)
