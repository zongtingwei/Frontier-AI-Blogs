---
article_id: 42f70febe1cfe6f7f45f
source_content_hash: da7a967a9d0ee90b54d637a6619b5635e12015992ec75b949e8de76b20735fb3
generated_at: '2026-12-18T02:34:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: da7a967a9d0ee90b54d6
source_anchor: the first security proofs for the unmodified compiled code of a widely
  deployed cryptographic implementation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:34:56+00:00'
  source_content_hash: da7a967a9d0ee90b54d637a6619b5635e12015992ec75b949e8de76b20735fb3
  reading_scope: full_text
---

# AlphaProof Code 技术报告：在机器码层面形式化验证 Signal 协议安全性

报告介绍 Google DeepMind 的 AlphaProof Code 框架：人类与 AI 智能体协作在 Lean 中撰写安全规范，再由自主智能体团队写出机器-checked 证明，并用 gatekeeper 智能体与 comparator 工具确保证明与冻结的规范一致、仅使用标准公理。团队用该框架验证了未修改的 libsignal（v0.105.4，含 spqr v1.6.0）经 rustc 编译的 AArch64 可执行文件（约246,000条指令），在计算模型与符号（Dolev–Yao）模型下证明机密性、真实性、前向保密、后攻陷安全及防“先收集后解密”等性质，证明约400万行 Lean，信任基础为约1.5万行 Signal 规范加约1.5万行 Arm/Linux 语义。人类投入约20人周，仅用于指导智能体与撰写审阅规范。规范有效性通过回归4个历史漏洞并注入17个合成与46个独立编写的真实漏洞验证：在范围内可触发的功能缺陷中，计算细化证明反驳了42个，整体捕获率21/23（91%）。

**阅读价值：**了解如何用 AI 智能体对未修改的生产级编译代码做机器码级安全证明的完整工作流：规范撰写与审查、AArch64 语义建模、基于分离逻辑的 ProofLib 证明工具、gatekeeper 防规范作弊机制，以及通过历史与注入漏洞评估规范保真度的方法；规范与证明已在 GitHub 开源，可复用于类似验证项目。

**证据与限制：**证明仅覆盖 libsignal v0.105.4 一对一会话的可执行文件，不含群聊、多设备、归档会话与时序侧信道；未证明后量子的后攻陷安全；假设硬件与 Linux 行为符合语义模型；计算模型要求攻击者受 word-RAM 资源预算约束且依赖 Curve25519 Gap-DH、XEdDSA、Kyber1024 等硬度假设（第二版定理还理想化 HKDF 为随机预言机）；符号模型将密码原语理想化且不量化碰撞概率；固定 device=1、不含 ASLR 等条件为验证环境设定。规范正确性仍需人工判断，报告指出瓶颈已从证明转向规范。

[原文](https://deepmind.google/documents/36/Formal_Verification_of_Signal_6_1.pdf)
