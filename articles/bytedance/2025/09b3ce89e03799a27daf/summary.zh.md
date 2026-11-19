---
article_id: 09b3ce89e03799a27daf
source_content_hash: 0b8325cff84051a8fde4ae8600b43a1e1226efbe135d94c5c3c630c56f15cf81
generated_at: '2026-11-19T05:31:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0b8325cff84051a8fde4
source_anchor: trained on trillions of tokens curated from large-scale interleaved
  text, image, video, and web data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:42+00:00'
  source_content_hash: 0b8325cff84051a8fde4ae8600b43a1e1226efbe135d94c5c3c630c56f15cf81
  reading_scope: full_text
---

# BAGEL 技术报告：统一多模态理解与生成的开源基础模型及涌现能力分析

报告介绍 ByteDance Seed 等机构发布的开源统一多模态基础模型 BAGEL，采用 Mixture-of-Transformer-Experts（MoT）架构，包含理解与生成两个 transformer 专家，共享自注意力且无瓶颈连接；文本用 Next-Token-Prediction，视觉生成用 Rectified Flow，理解侧初始化自 Qwen2.5 LLM 与 SigLIP2 ViT，生成侧用 FLUX 的 VAE。模型有 7B 激活参数（总参数 14B），在数万亿 token 的交错文本、图像、视频和网页数据上预训练，训练分 Alignment、PT、CT、SFT 四阶段（PT 约 2.5T token，CT 约 2.6T）。评测上，BAGEL 在 MME、MMMU 等理解基准上超过 Janus-Pro 等统一模型，GenEval 得 0.82（加 LLM 改写 0.88），GEdit-Bench 与 Step1X-Edit 相当；自建 IntelligentBench（350 例）上得 44.9，加 CoT 提升到 55.3，WISE 加 CoT 后从 0.52 升至 0.70。报告还观察到随训练规模扩大的涌现模式：理解与生成能力先收敛（约 0.18T 与 0.68T token 达峰值的 85%），基础编辑次之（2.64T），复杂智能编辑最晚（3.61T），且去除 ViT token 使智能编辑下降 16%。

**阅读价值：**为构建统一多模态模型提供了完整的开源参考：MoT 架构消融显示其优于 Dense 和 MoE 变体；数据构建协议（视频帧间描述蒸馏、网页 caption-first 策略、推理增强数据构造）和四阶段训练配方、数据采样比例与学习率权衡经验均可直接借鉴；IntelligentBench 可用于评估复杂多模态推理编辑能力。

**证据与限制：**主要结果基于自报评测，GenEval、IntelligentBench、RISEBench、KRIS-Bench 的编辑与推理评分依赖 GPT-4.1/GPT-4o 自动判分，存在评估器偏差；涌现结论以 85% 峰值性能所需 token 数为指标，报告自身承认指标可能非线性反映真实能力；架构消融仅在 1.5B 规模进行；失败案例显示 IP 生成、复杂文字渲染、物体换位等任务仍具挑战。报告日期为 2025 年 7 月，属当时状态的官方报告。

[原文](https://arxiv.org/pdf/2505.14683)
