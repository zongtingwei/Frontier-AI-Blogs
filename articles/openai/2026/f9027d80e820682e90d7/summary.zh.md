---
article_id: f9027d80e820682e90d7
source_content_hash: e4fa9797c0560b5d59a5adab99eafa94c1b5851d97ec471ea0225a2ea89a7188
generated_at: '2026-11-13T06:28:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 04cc55a7688e7c
source_anchor: We now give cache discounts for eligible shared prefixes reused within
  a 30-minute window.
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑6提示缓存改进

文章介绍GPT‑6系列当时的提示缓存更新：符合条件的共享前缀在30分钟内复用可获得缓存折扣，并新增命中率仪表盘、未命中诊断和显式缓存断点。针对持续运行的智能体，文章建议稳定工具定义及顺序、追加指令，并通过configuration_update调整推理投入而保持请求级设置不变。预热机制则可提前处理已知上下文，将部分计算移出用户等待时间。

**阅读价值：**为多轮智能体优化输入成本和响应延迟提供具体检查项，可从监测命中率、定位工具或输入变化，到调整上下文组织逐步排查。

**证据与限制：**所述为当时GPT‑6系列的产品机制，不应外推至其他模型或当前服务；最高90%的折扣针对缓存输入token，并不代表总费用同幅下降，文章未给出各工作负载的实测收益。

[原文](https://openai.com/index/better-prompt-caching-for-gpt-6)
