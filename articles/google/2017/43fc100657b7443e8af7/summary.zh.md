---
article_id: 43fc100657b7443e8af7
source_content_hash: 90b8c82e21317435069aed34eeb7d91b15f53adcae04e6e268559f4c683f1bfb
generated_at: '2026-11-16T12:47:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 90b8c82e21317435069a
source_anchor: lets you scan for more than 40 sensitive data types so you can identify
  and redact sensitive data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:13+00:00'
  source_content_hash: 90b8c82e21317435069aed34eeb7d91b15f53adcae04e6e268559f4c683f1bfb
  reading_scope: full_text
---

# Google Cloud Next '17 发布多项安全功能

博客介绍在Google Cloud Next '17上发布的六项安全功能：GCP的Identity-Aware Proxy（beta）基于身份实现细粒度应用访问；DLP API（beta）可扫描40余种敏感数据类型并支持脱敏；Key Management Service正式可用，支持云端对称加密密钥管理；Security Key Enforcement正式可用，强制安全密钥作为两步验证因素；Google Vault扩展至Drive、Team Drives和Groups，支持留存策略与法律保全；Titan是用于硬件信任根的自研芯片。

**阅读价值：**提供这些安全功能发布时的可用阶段与功能边界，便于了解基于身份的访问控制、数据防泄漏与密钥管理的组合方案。

**证据与限制：**功能描述为发布时状态，beta与正式可用情况此后可能变化；文中未给出效果量化数据。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/bolstering-security-across-google-cloud)
