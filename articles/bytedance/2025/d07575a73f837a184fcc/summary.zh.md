---
article_id: d07575a73f837a184fcc
source_content_hash: 2601f2099e98b7997e659acbfd5cad7d701bee009df459eccede125d598370b2
generated_at: '2026-12-16T04:23:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2601f2099e98b7997e65
source_anchor: stores the low-rank key cache and offloads the value cache to reduce
  the memory
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:32+00:00'
  source_content_hash: 2601f2099e98b7997e659acbfd5cad7d701bee009df459eccede125d598370b2
  reading_scope: full_text
---

# ShadowKV：面向高吞吐长上下文 LLM 推理的低秩键缓存与稀疏注意力系统报告

报告提出 ShadowKV，一种长上下文 LLM 高吞吐推理系统。基于两项观察：pre-RoPE 键缓存具有极低秩特性（rank 160 即可压缩 6 倍以上而不掉精度），且低秩子空间在同序列及其续写内共享、跨序列不共享；多数 post-RoPE 键与相邻 token 高余弦相似，可用 chunk 均值作 landmark 选择重要 KV 对（稀疏预算 1.56%），并保留 0.2–0.3% 难以近似的外例 chunk 于 GPU。系统在预填充阶段对 pre-RoPE 键做 SVD 低秩压缩并将 value 缓存卸载至 CPU，解码阶段用 landmark 选块、从低秩投影在线重建键缓存、用多流重叠键重建与 value 拉取。评测覆盖 RULER、LongBench、NIAH、InfiniteBench 及 Llama-3.1-8B、Llama-3-8B-1M、GLM-4-9B-1M、Yi-9B-200K 等模型，报告称在 A100 上可支持最高 6 倍批大小、吞吐提升最高 3.04×（Llama-3-8B-1M 为 2.97×、GLM-4-9B-1M 为 2.56×、Yi-9B-200K 为 2.66×），超过假设无限 GPU 显存下的无限批大小基线；理论上等效带宽约 7.2 TB/s，显存节省约 7.08×。与 Quest、Loki、InfiniGen 基线相比在相同稀疏预算下精度更高，多轮对话（Multi-NIAH）中优于 SnapKV 和 StreamingLLM，FP8 精度下仍保持精度。

**阅读价值：**可用于了解长上下文 LLM 推理中 KV 缓存压缩与 CPU 卸载的系统设计思路：低秩键缓存加 value 卸载、chunk landmark 稀疏选择、外例保留、时间局部性缓存策略及 CUDA 内核重叠。部署或复现时可参考其具体超参（rank 160、chunk size 8、稀疏预算 1.56%、外例 48）与消融结果（外例数量、chunk 大小、秩的选择），代码见 github.com/ByteDance-Seed/ShadowKV。

**证据与限制：**结果为报告自报的 A100 单卡评测，针对 7B–9B 级模型及最长 1M 上下文；吞吐对比的“无限批大小”基线基于理论内存带宽推算而非实测。精度结论限于所测基准与模型，未验证其他架构或硬件；系统依赖 pre-RoPE 键低秩假设，对不同模型是否成立需单独验证。报告为 arXiv 预印本（v3，2025 年 4 月 25 日），非同行评审结论。

[原文](https://arxiv.org/pdf/2410.21465)
