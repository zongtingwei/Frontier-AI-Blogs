---
article_id: d5060477c1f25d3114b2
source_content_hash: 3d9f9892f9e2929c67ddaf034dfa73ba7de3640866aed30b33d97da2ee5f5be7
generated_at: '2026-12-04T12:16:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3d9f9892f9e2929c67dd
source_anchor: Each report brings a self-contained reproducer, an explanation of the
  vulnerability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  source_content_hash: 3d9f9892f9e2929c67ddaf034dfa73ba7de3640866aed30b33d97da2ee5f5be7
  reading_scope: full_text
---

# OSS Scanner 面向开源项目推出

博客介绍，OSS Scanner 当时是面向开源维护者的免费、选择性加入服务。加入项目会由包括 Claude Mythos 在内的 Anthropic 最强模型定期深入扫描；每份报告包含独立复现程序、漏洞解释，以及存在时的候选补丁。报告直接由模型生成，没有人工审核或分诊，因此扫描更快、更频繁，但报告可能出错。符合条件项目的核心维护者通过向 GitHub 的 OSS Scanner 仓库提交 pull request 报名，资格按项目对基础设施和用户安全的关键影响逐案决定。

**阅读价值：**维护者可将复现程序、漏洞说明和候选补丁作为排查输入，但应先独立验证并审查补丁，再决定披露或修复。

**证据与限制：**并非所有开源项目都符合资格，加入需主动申请；模型报告未经人工审核或分诊，可能错误，候选补丁也不保证存在或正确。

[原文](https://claude.com/changelog/oss-scanner)
