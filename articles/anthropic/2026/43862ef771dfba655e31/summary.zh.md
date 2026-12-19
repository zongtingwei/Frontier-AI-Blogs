---
article_id: 43862ef771dfba655e31
source_content_hash: ae08aa217ff1177fbf993788db74c818bbde2a639a6bf40407f0f4f55e68a1b0
generated_at: '2026-12-19T06:30:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ae08aa217ff1177fbf99
source_anchor: a single H100 GPU generates proofs at around 110 tokens/second, with
  a proof size
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:41+00:00'
  source_content_hash: ae08aa217ff1177fbf993788db74c818bbde2a639a6bf40407f0f4f55e68a1b0
  reading_scope: full_text
---

# FlashProve：大语言模型可证明推理的 zkSNARK 原型系统

Anthropic 发布开源系统 FlashProve，用 zkSNARK 让模型提供方在不泄露权重的前提下证明响应确实来自指定模型。在 4-bit 量化的 400B 参数 MoE 模型 Llama 4 Maverick 上，单张 H100 以约 110 tokens/秒生成证明，每个 1024-token 请求证明约 19 MB，GPU 开销约为 vLLM 原生推理的 70-95 倍；验证方只需 CPU 数秒至十几秒即可核验。系统分离线承诺与在线证明两阶段，并以 Lean 形式化验证完备性、可靠性与零知识三项性质，代码、Lean 证明与文档按 Apache 2.0 发布。

**阅读价值：**可用于评估证明推理（provable inference）在篡改检测、模型审批合规、文本出处认证等场景的可行性；开发者可基于开源代码、Lean 形式化证明和技术报告复现或改进该系统，形式化部分还可辅助审计密码学协议声明。

**证据与限制：**这是研究原型而非完整研究成果：快速执行代码无形式化保证；证明针对整数模型与贪心解码，浮点实现或采样解码可能偏离；仅支持 MoE 架构且不隐藏模型架构；上下文限于 1024 tokens；未考虑侧信道攻击。文中性能数据为官方自报的特定配置测量结果，早期原型基于 VerInf 项目构建，后续改用不同证明系统重写。

[原文](https://www.anthropic.com/research/provable-inference)
