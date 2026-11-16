---
article_id: 0e9fb0eb84f13acffdc5
source_content_hash: 96989ed54113c27953edaea9d694c4562dea43493f581ac14dc7abfdac43393c
generated_at: '2026-11-16T07:17:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 96989ed54113c27953ed
source_anchor: a novel agentic framework for formal verification at unprecedented
  depth
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:15+00:00'
  source_content_hash: 96989ed54113c27953edaea9d694c4562dea43493f581ac14dc7abfdac43393c
  reading_scope: full_text
---

# AlphaProof Code：对 Signal 密码协议代码的深度形式化验证

博客介绍 Google DeepMind 的 AlphaProof Code，一个多 LLM 智能体框架，结合人类专家与 AI 完成形式化验证。流程为：专家与模型协作将 Signal 的安全目标转化为数学规范并逐条审核，Gemini Carbon 驱动的智能体生成超过六百万行 Lean 证明代码，Lean 自动机器检查证明，人工仅需复核约百分之一的标记区域。官方报告称整个验证耗时四周，首次在实现层面形式化验证了广泛部署的密码协议，并通过向隔离版本重新注入两个已知真实漏洞来验证系统能证明含漏洞代码不安全。

**阅读价值：**了解如何用 AI 智能体将生产级密码协议实现编译为 Lean 定理并自动证明安全属性，包括规范制定、证明生成、人工复核范围压缩到约 1% 的具体分工模式，可参考其开源的形式化验证工件与技术论文复用该方法。

**证据与限制：**验证结果为官方自述，针对 Signal 协议特定代码与预先设定的安全属性；漏洞检测测试仅覆盖两个已知已修复的漏洞且在隔离环境中进行；扩展到医疗设备固件、电网软件等其他系统仍是未来方向，尚未被证明可行。

[原文](https://deepmind.google/blog/introducing-alphaproof-code)
