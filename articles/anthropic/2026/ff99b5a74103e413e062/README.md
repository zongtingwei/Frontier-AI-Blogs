# FlashProve 更新：架构隐藏、安全防护证明与效率提升

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-17

Anthropic 发布开源研究原型 FlashProve 的更新版本，为推理附加密证明，证明回复与预先承诺的模型一致且不泄露权重。新版本新增架构隐藏（通过 FlashCard DSL 只公布一类架构）和安全防护证明，证明吞吐量最高升至上一版的 30 倍（1k token 请求下每块 H100 最高 3,680 token/秒），支持最长达 256k token 的上下文，并加入 bf16 权重承诺的研究概念验证。协议仅依赖 BLAKE2b 哈希的随机预言机模型，形式化验证由 Lean 保证核心性质。

### 用途

了解零知识可证明推理的技术路径与性能数据，可用于评估提供商侧验证推理、限制数据外泄、检测模型替换及证明安全防护已运行的可行性与开销。

### 证据与限制

仍是研究原型，未经独立安全审计。证明只表示回复与承诺模型接近而非逐 token 一致，留有细微操纵空间；4-bit 量化版模型在英文测试中可通过验证。GPU 代码的隐藏性仅经测试未作 Lean 证明，回复和时间信息仍可能识别模型；Fiat–Shamir 安全性条件仍是开放研究方向。

[原文](https://www.anthropic.com/research/progress-on-flashprove)
