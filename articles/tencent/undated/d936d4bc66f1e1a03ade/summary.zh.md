---
article_id: d936d4bc66f1e1a03ade
source_content_hash: 503ed868ad53b15c20dabbf6e05265c5a2e879d781c56c338334627a89a400df
generated_at: '2026-12-11T03:19:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 503ed868ad53b15c20da
source_anchor: a video world model with an 8B diffusion backbone that supports free-form
  text
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:11+00:00'
  source_content_hash: 503ed868ad53b15c20dabbf6e05265c5a2e879d781c56c338334627a89a400df
  reading_scope: full_text
---

# Hy-Nomas 技术报告：8B 交互式世界生成模型

腾讯 Hy 团队的报告介绍 Hy-Nomas，一个基于 HunyuanVideo 1.5 的 8B 参数视频世界模型，支持多轮自由文本指令与连续相机控制的交替交互，并以自回归 DiT 分段生成变长片段，历史上下文通过 KV 缓存传递。核心设计包括：结构化 JSON 视频（含主题 ID、时间戳动作、相机运动标签）与动作感知因果注意力对齐，使描述性上下文跨段可见而动作指令限制在其时间段内；ViPE 相机轨迹经每块 MMDiT 的交叉注意力注入；VLM Prompt Enhancer（基于 Qwen3.8-27B 微调）将用户输入和历史转为下一分段的结构化提示。训练分五阶段：潜空间适配（DCAE-V，空间压缩 32×）、分段因果与动作感知 CPT（上下文从 180K 扩至 360K tokens）、相机条件 CPT、高质量退火（Kimi K3 标注）、Segment Forcing 与蒸馏至每段 4 NFE。评测用 Hy-Nomas-Bench（280 个用例，含多轮文本、相机导航、混合控制、空间记忆四项），人工成对评估显示其在文本交互与混合控制上优于 Happy Oyster 与 LingBot-World v2，相机控制优势较小，空间记忆与 Happy Oyster 相当但落后于 Genie 3（对 Genie 3 净胜率 13.3% 胜 / 30.0% 负）。

**阅读价值：**了解交互式世界模型在数据标注、因果注意力设计、训练课程、长序列训练基础设施（360K tokens 序列并行与 FLOPs 均衡打包）和单卡 4090 推理优化（INT8、SWA、CPU offload）方面的完整工程方案；报告开放权重、代码与基准，并给出 LoRA 下游适配流程（先在非蒸馏基模型上训练再合并入蒸馏模型），可复用于世界模型研究与应用定制。

**证据与限制：**评测结果来自团队自建 Hy-Nomas-Bench 与人工成对评估（每组 3 名标注者），部分基准因其他模型接口限制未覆盖全部能力；空间记忆仍落后 Genie 3；稀疏注意力等推理优化可能在多段生成中引入渐显差异；LoRA 微调示例显示相机控制可能因 SFT 数据多样性不足而回退；文中部分引用文献日期标注为 2026 年，属报告自身表述。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/Hy-Nomas/main/Hy_Nomas_Tech_Report.pdf)
