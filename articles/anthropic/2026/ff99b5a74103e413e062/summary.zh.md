---
article_id: ff99b5a74103e413e062
source_content_hash: cb213af31afcd9ea91b983dbe2c7a4ff53c3edd3b8687d405fdcd0905fab754a
generated_at: '2026-12-19T06:30:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cb213af31afcd9ea91b9
source_anchor: lets a provider attach a cryptographic proof that its replies are consistent
  with the model it committed to in advance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:28+00:00'
  source_content_hash: cb213af31afcd9ea91b983dbe2c7a4ff53c3edd3b8687d405fdcd0905fab754a
  reading_scope: full_text
---

# FlashProve 更新：架构隐藏、安全防护证明与效率提升

博客介绍 Anthropic 开源的零知识可证明推理研究原型 FlashProve 的新版本。新增架构隐藏：提供方用领域特定语言 FlashCard 公布一类模型架构，证明不泄露具体使用哪个架构，概念验证中隐藏了 Llama 4 Maverick 和 NVIDIA Nemotron 3 Super；还支持对安全防护机制（线性探测和 LLM 类防护）运行的证明。效率方面，证明吞吐量较上一版提升至多 30 倍，在 1k token 请求下达每 H100 每秒 3,680 个 token（架构隐藏时 2,900），支持最长 8k（短上下文）和 256k（长上下文，快速变体）token 的请求证明，并新增 bf16 权重承诺的研究概念验证和经 Aeneas 形式化验证核心逻辑的 Rust 快速验证器。

**阅读价值：**了解当前零知识推理证明的技术路线、性能量级（如验证在 1k token 时单 CPU 核 0.3–0.6 秒）与实际成本（合成负载下为 vLLM 服务的 6–16 倍到 160–190 倍），以及架构隐藏和防护证明的实现方式，适合评估可证明推理在审计、限制数据外传、验证服务模型等场景的可行性。

**证据与限制：**该协议仍是研究原型，未经独立安全审计；证明只保证回复与承诺模型接近而非逐 token 一致，攻击者仍可在接近范围内操纵输出，且 4-bit 量化版模型在英文测试中通常可通过验证，即证明无法区分是否被量化；GPU 证明器的隐藏性仅经测试未经 Lean 证明，回复和计时信息仍可能识别模型；bf16 变体采用自定的舍入规则，不复现 GPU 浮点运算；实测偏差数据来自单一模型的一次运行，代码等文本类型可能更差；架构隐藏使证明速度下降约 21%。

[原文](https://www.anthropic.com/research/progress-on-flashprove)
