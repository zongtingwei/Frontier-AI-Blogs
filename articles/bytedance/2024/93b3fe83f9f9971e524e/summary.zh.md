---
article_id: 93b3fe83f9f9971e524e
source_content_hash: 09f050b0922de973a12b4c005013317e6d93601d6af773adfbeea9a6fec7df39
generated_at: '2026-11-16T15:43:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 09f050b0922de973a12b
source_anchor: we attribute this limitation to the left-skewed frequency distribution
  of rela- tive positions formed in LLMs pretraining
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:20+00:00'
  source_content_hash: 09f050b0922de973a12b4c005013317e6d93601d6af773adfbeea9a6fec7df39
  reading_scope: full_text
---

# STRING：左偏位置频率分布导致LLM有效上下文长度不足的分析与免训练修正方法

这份技术报告研究为什么开源LLM的有效上下文长度通常不到训练长度的一半。报告将原因归为预训练和后训练阶段相对位置频率分布左偏：远距离位置索引出现频率极低，如以SlimPajama-627B为语料、训练长度2048时，距离≥1024的位置频率不足20%，≥1536时低于5%。报告在SlimPajama上从零预训练两个1.3B模型（2K和4K窗口，各1T token），探针实验显示有效上下文长度与位置频率的增长趋势一致，与最大训练长度关系较弱。基于此提出免训练方法STRING：推断时丢弃训练长度尾部约1/3至1/2的低频位置索引，将高频位置左移覆盖它们，并用局部窗口W（默认128，要求W≥32）恢复相邻token的局部性；通过FlashAttention结合对角滑窗注意力和左下三角移位注意力实现，几乎无额外开销。在NIAH（4-needle）测试中，STRING在七个训练长度2K至128K的开源模型上平均85.7%，高于次优DCA的73.1%和原RoPE的67.8%；在RULER上Llama3.1 70B提升15分、Qwen2 72B提升超30分，两者有效长度均达100K并超过GPT-4-128K的平均分；InfiniteBench上Llama3.1 70B提升超10分，优于GPT-4-128K、Claude-2和Kimi-chat。

**阅读价值：**可用于理解长上下文性能瓶颈的位置频率成因，并在不训练的前提下提升RoPE类开源模型的长上下文表现；报告给出超参数建议（W≥32、S取L/3至L/2）、FlashAttention伪代码及效率测试（单张80G A100上较标准Flash Attention每token时间差0.3秒内、显存多不到5GB），可据此复现或评估该方法。

**证据与限制：**报告仅实验了训练长度不超过4K的预训练探针，未研究长上下文训练阶段的位置频率（如Llama3.1的多阶段训练数据分布未知）；STRING只改善训练长度内的表现而非外推；评测集中于RULER、InfiniteBench和NIAH等合成与检索类基准，对模型推理能力的影响未系统评估；从训练侧修正分布被留作未来工作。

[原文](https://arxiv.org/pdf/2410.18745)
