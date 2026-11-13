---
article_id: 7eafeb0b80fa999167dc
source_content_hash: 012f3cee8b73d4116f9092018919a4a3bb91a4e37480b03be22d7ae4a763102c
generated_at: '2026-11-13T06:39:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 403cfbf3ca0ae7
source_anchor: The guiding principle behind Confidential Inference is that sensitive
  data should remain encrypted
validation: schema, Chinese text, exact source anchor, source version
---

# 通过可信虚拟机实现机密推理

文章介绍 Anthropic 与 Pattern Labs 探索的机密推理方案，目标是让用户数据和模型权重仅在必要的受限处理环节解密。设计将小型可信加载器与多数推理服务隔离，以签名程序、启动度量和密钥服务器验证控制解密权限，再加密返回结果。由于加速器与主机共享加密内存的支持尚不成熟，当时的方案仍依赖计算服务商保障物理设施和虚拟机监控器安全。

**阅读价值：**有助于理解推理系统中的信任边界、远程证明与密钥释放机制，为敏感数据处理和模型权重保护提供架构研究参考。

**证据与限制：**这是早期研究设计，未承诺具体产品或部署时间；正文主要讨论推理服务器，API 服务器安全未展开，不能据此认定完整服务已具备端到端机密保障。

[原文](https://www.anthropic.com/research/confidential-inference-trusted-vms)
