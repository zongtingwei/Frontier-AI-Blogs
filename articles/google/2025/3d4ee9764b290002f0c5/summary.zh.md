---
article_id: 3d4ee9764b290002f0c5
source_content_hash: af0f803ee90ef5360b46e85493d80b6002c9e2d81f51aded28cebb6ba67b95e4
generated_at: '2026-11-16T11:34:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: af0f803ee90ef5360b46
source_anchor: the first rule matching any detected private IP addresses will be used.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:37+00:00'
  source_content_hash: af0f803ee90ef5360b46e85493d80b6002c9e2d81f51aded28cebb6ba67b95e4
  reading_scope: full_text
---

# Google Meet eCDN 调整自定义规则匹配与网络显示

博客介绍 Meet eCDN 自定义规则改为从上到下采用首个匹配项，取消重叠 IP 范围中阻止规则优先的机制，并建议将较小范围放在包含它的大范围之前。客户端改用设备接口上的全部私有 IP 匹配，采用首条匹配任一地址的规则，不再仅选一个地址并优先 IPv4。Random 策略更名为 Testing，使用该策略的观看者也将显示在 Meet Quality Tool 的 eCDN 表中。

**阅读价值：**管理员可据此检查重叠网段的规则顺序及多地址设备的匹配结果，并通过质量工具查看测试策略下的观看者。

**证据与限制：**规则优先级变化仅影响重叠 IP 范围，多地址变化仅影响配置多个私有 IP 的设备。Testing 策略主要用于测试，不以生产环境完整性能为设计目标；当时计划分别于2025年10月6日和28日向快速发布与定期发布域逐步推出，各最多15天。

[原文](https://workspaceupdates.googleblog.com/2025/09/blog-post.html)
