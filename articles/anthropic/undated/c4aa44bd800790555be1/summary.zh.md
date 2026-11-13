---
article_id: c4aa44bd800790555be1
source_content_hash: 416c63da6556bd1c7af00efdba0c1435e4fc291fee993e13629017bed6ad44bf
generated_at: '2026-11-13T07:59:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: baade22a62f817
source_anchor: we average the residual stream of all tokens in a single Human or Assistant
  turn
validation: schema, Chinese text, exact source anchor, source version
---

# 可解释性电路研究进展：2026 年 6 月

研究团队介绍轮次平均稀疏自编码器：先平均单轮对话各 token 的残差流，再训练 SAE，以减少需解释的激活并突出高层行为特征。在 Qwen-2.5-7B-Instruct 与 LMSYS-Chat-1M 上的实验中，以 Sonnet 4.6 为评判者，轮次平均特征的辨别率为 74%，低于逐 token 特征的 95%，但在完整描述轮次的覆盖评价中获得 77% 的偏好。

**阅读价值：**为长对话行为审计提供降低特征阅读负担的研究思路，并提示高层语义覆盖与具体文本辨别能力之间的取舍。

**证据与限制：**作者明确将更新定位为初步研究交流；评价依赖模型评判及特定实验设置，嵌套架构和因果干预的详细证据仅指向另文。

[原文](https://transformer-circuits.pub/2026/june-update/index.html)
