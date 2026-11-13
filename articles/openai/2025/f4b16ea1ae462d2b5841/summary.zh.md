---
article_id: f4b16ea1ae462d2b5841
source_content_hash: 4fbdd6657fb0dbc762d1e81f80801237c18844ded3569aae18e5b3fa273558b0
generated_at: '2026-11-13T07:32:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 629771e6711d5d
source_anchor: We see that in many cases, this probability decays—often to near zero—as
  the inference-time compute grows
validation: schema, Chinese text, exact source anchor, source version
---

# 以推理时计算换取对抗鲁棒性

文章报告初步实验：让 o1‑preview 和 o1‑mini 在推理时使用更多计算，在多种数学、事实问答、图像和安全任务中能够降低攻击成功率，部分情形接近零。研究同时测试静态与自适应攻击，并指出这种改善并不普遍：某些攻击成功率先升后降，另一些不随计算增加而下降，攻击者还可能诱导模型停止或无效思考。

**阅读价值：**为将推理预算作为安全评测变量提供研究参考，提示应同时考察攻击者资源、任务能力和模型实际计算使用方式。

**证据与限制：**结论属于初步证据，未覆盖所有攻击与数据集组合；更多计算并非通用防御，StrongREJECT 与语言模型程序攻击等设置存在明显例外。

[原文](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness)
