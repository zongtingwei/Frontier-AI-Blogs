---
article_id: 7c84c91b189d41d6a874
source_content_hash: 608de70d77e8702a18d6626be1cd6a93706eaf3cb5b65180961ba95b6162c65d
generated_at: '2026-12-11T03:19:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 608de70d77e8702a18d6
source_anchor: "we build our model\n     on the Hy3-A3B language backbone and the\
  \ Hy-ViT2 vision encoder"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:24+00:00'
  source_content_hash: 608de70d77e8702a18d6626be1cd6a93706eaf3cb5b65180961ba95b6162c65d
  reading_scope: full_text
---

# Hy-Embodied-VLM-1.0 技术报告：3B激活参数的具身基础模型

报告介绍腾讯 Robotics X 等团队的具身基础模型 Hy-Embodied-VLM-1.0。模型基于 Hy3-A3B MoE 语言骨干（约30B总参数、每token激活约3B）与 Hy-ViT2 原生分辨率视觉编码器，提出以动作为中心的三层能力分类：动作相关状态理解、动作-转移推理、序列与自适应推理，并据此构建预训练、SFT 与 RL 数据管线。训练采用 GRPO 两阶段强化学习（推理引导 RL 与奖励特化 RL），中间通过拒绝采样微调（RFT）合成约1M条高质量长思维链数据并从预训练检查点重训。评测覆盖38个基准：模型在19个基准排名第一、11个第二，总体平均65.6，超过 Qwen3.6-A3B 4.4分，比上代 Hy-Embodied-0.5 MoT-2B 提升8.4%，以约3B激活参数接近上代32B激活模型的表现。闭环部署方面，R2R-CE val-unseen（RGB-only）取得 SR 57.9%、SPL 54.2%、NE 4.5m；MP3D 零样本目标导航取得 SR 38.3%、SPL 11.2%。

**阅读价值：**可用于了解具身 VLM 的能力分类设计、以可验证奖励驱动的 RL/RFT 自演化训练流程（含按任务结构设计的结构化奖励与连续/离散奖励分治 specialists 融合策略），以及参数可比模型的系统性评测协议；模型与代码已在 GitHub 和 Hugging Face 公开，适合作为低激活参数具身智能体的构建与评测参考。

**证据与限制：**评测对比仅限激活参数规模相近的模型，且由作者团队用统一管线独立复评，Qwen3.6-A3B、Embodied-R1.5、Cosmos3-Nano 的分数可能与各论文原报告不同；不同模型推理模式不一致（Cosmos3-Nano 用非思考模式、Embodied-R1.5 仅 Instruct 配置）；Depth-InHouse 为自建内部基准；各项结果均为静态基准与仿真/闭环导航评测，报告未包含真实机器人部署或湿实验验证。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/HY-Embodied/master/hy_embodied_vlm_1_0_tech_report.pdf)
