---
article_id: b0689cf87ab570a441c8
source_content_hash: 54eb3789af64bc45df644ca51ee21473b8a7f0fce0e31896156f1e3df5dd7261
generated_at: '2026-11-24T06:03:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 54eb3789af64bc45df64
source_anchor: blocked a Java4Shell exploit attempt against a running Elasticsearch
  service
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:03:40+00:00'
  source_content_hash: 54eb3789af64bc45df644ca51ee21473b8a7f0fce0e31896156f1e3df5dd7261
  reading_scope: full_text
---

# OpenAI 与 Cisco 发布开源运行时防护工具 Shirudo

OpenAI 与 Cisco 联合推出开源运行时工具 Shirudo，基于 eBPF 在 Linux 系统上部署称为 shield 的临时防护，可在不打补丁、不重启的情况下阻断漏洞利用路径。官方报告中，团队用 Codex 生成了一个针对 Java4Shell 漏洞的 shield，向 Java Base64 解码器添加输入检查并附加到运行中的 Elasticsearch 进程，在受控测试中拒绝了恶意输入且服务未中断。该工具包含加密签名验证、eBPF verifier 检查和 TPM 硬件级记录等机制，代码以 BSD 2-Clause 许可开源。

**阅读价值：**可用于了解在不重启服务的情况下临时缓解 Linux 漏洞的 eBPF 方案；运维和安全团队可按官方提供的 VM quickstart 与 Isovalent 自助实验环境实测 shield 的签署、加载与验证流程，或查看 GitHub 代码参与开发。

**证据与限制：**Java4Shell 拦截结果来自厂商在受控测试中的自报，不代表对所有漏洞或生产环境的通用有效性；shield 只能作为等待永久补丁期间的临时措施，且部分能力（如 agent 自动生成防护）仍处于设计阶段。

[原文](https://openai.com/index/introducing-shirudo)
