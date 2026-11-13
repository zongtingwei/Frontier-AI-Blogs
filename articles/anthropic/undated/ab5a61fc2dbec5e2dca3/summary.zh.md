---
article_id: ab5a61fc2dbec5e2dca3
source_content_hash: 357c62f69d0d2fe21c83084abebca949743affee34a6d810d66dac5f1699e2f4
generated_at: '2026-11-13T15:09:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 357c62f69d0d2fe21c83
source_anchor: a system that securely uses confidential computing technologies to
  implement an AI model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:42+00:00'
  source_content_hash: 357c62f69d0d2fe21c83084abebca949743affee34a6d810d66dac5f1699e2f4
---

# 机密推理系统设计原则与安全风险技术报告（Anthropic 与 Pattern Labs）

该技术报告（Version 1.0，2025年6月，由 Pattern Labs 与 Anthropic 发布）阐述如何用机密计算构建 AI 推理服务，同时保护用户数据（输入输出）和模型本身（权重与架构）。核心方法是让各方在不信任彼此的前提下，通过硬件级可信执行环境（TEE）完成推理：TEE 提供内存隔离与加密、禁用调试功能，并生成密码学签名的远程证明文档。报告给出参考设计，包含三个组件：机密推理服务（enclave 程序负责加载与解密模型、调用推理）、模型供给流程（用 KMS 加密权重，密钥只在 TEE 内解密）以及 enclave 开发构建环境（要求可复现构建或二进制分析以保证二进制与源码一致）。报告还区分系统性风险（TEE 硬件/驱动/密码学缺陷、供应商供应链攻击）与引入风险（KMS 策略配置错误、MITM、被弃用脆弱 enclave 遭 BYOVE 攻击等）。对于需要 SL4/SL5 安全等级的危险能力模型，报告引用 RAND《Securing AI Model Weights》建议密钥在 TEE 内生成且不从边界离开。

**阅读价值：**为模型所有者、数据所有者和云服务商设计机密推理系统提供了具体的架构蓝图与威胁清单，可用于评估 TEE 方案（如 AWS Nitro Enclaves、GCP Confidential Space、NVIDIA H100 机密计算）的适用性与安全缺口。

**证据与限制：**报告只覆盖推理阶段的机密性，训练、微调、备份等环节的泄露风险不在范围内；桥接 CPU enclave 与加速器的方案不加密传输路径，可能受侧信道攻击；威胁模型假设 TEE 外的一切均被攻击者控制，但 TEE 自身的硬件与密码学缺陷属于系统性风险，无法由该设计消除。

[原文](https://www-cdn.anthropic.com/8bdb51c584ff7c2eaa286e44311b0a45b57c3ec4.pdf)
