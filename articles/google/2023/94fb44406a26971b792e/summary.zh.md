---
article_id: 94fb44406a26971b792e
source_content_hash: 5b66ae7b316226705fdcf2510c9b988a3161a7da7b3ec1f2415b9b46e32b18ad
generated_at: '2026-11-16T15:44:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5b66ae7b316226705fdc
source_anchor: produce α values between 0.5 and 0.9. Interestingly, we also
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:20+00:00'
  source_content_hash: 5b66ae7b316226705fdcf2510c9b988a3161a7da7b3ec1f2415b9b46e32b18ad
  reading_scope: full_text
---

# Speculative Decoding：不改变输出分布的 Transformer 推理加速报告

该报告提出 speculative decoding（推测解码）：用更小的近似模型 Mq 自回归生成 γ 个候选 token，再由目标模型 Mp 并行验证，配合新提出的 speculative sampling（接受 q(x)≤p(x) 的样本，否则从 norm(max(0, p−q)) 调整分布中重采样），在数学上保证输出分布与仅用目标模型完全一致。报告推导了期望生成 token 数 (1−α^(γ+1))/(1−α)、墙钟加速因子 (1−α^(γ+1))/((1−α)(γc+1)) 及最优 γ 的选取，其中 α 为接受率，c 为近似模型相对成本。实验在 TPU-v4、batch size 1 下以 T5-XXL (11B) 为目标模型，用 T5-small (77M)、T5-base (250M)、T5-large (800M) 做近似模型：英德翻译任务在 temp=0/1 下分别实测 3.4X/2.6X 加速，CNN/DM 摘要任务为 3.1X/2.3X；α 值介于约 0.5 到 0.9，且用 T5-small 等约小两个数量级的近似模型通常最优。报告还测得 LaMDA 137B 搭配 100M/2B/8B 近似模型（α 0.57–0.75）、97M GPT-like 模型，以及连 bigram（英德翻译 α≈0.2，γ=3 时 1.25X 加速）等零成本近似模型也有非零收益；附录给出正确性证明、与拒绝采样对比、beam search 应用及宽松参数 l 的加速上界（如 l=0.1 时 5X）。

**阅读价值：**为 Transformer 自回归推理提供一种无需改动架构、无需重训练、且输出分布严格不变（含随机采样）的加速方案；文中公式可直接用于估算给定 α、c 下选择近似模型规模和 γ，附录的证明和工程对比可用于实现参考。

**证据与限制：**报告的加速以增加算术运算总量为代价，依赖内存带宽为瓶颈且有富余计算资源的场景；墙钟分析假设 β 独立同分布并假设可无额外代价地并行 γ+1 次 Mp 运行；实验仅覆盖文本模态、batch size 1、单 TPU-v4、T5/LaMDA/GPT-like 等模型，与 T5X 基线对比，beam search 场景仅给出未深入分析的应用方案；加速倍数为当时实现的实测值。

[原文](https://arxiv.org/pdf/2211.17192)
