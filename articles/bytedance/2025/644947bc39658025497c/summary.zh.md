---
article_id: 644947bc39658025497c
source_content_hash: 964a5b8bf23150ce685877ebc41a08d9b8b185bb445eebdba39bfe97c85c01af
generated_at: '2026-12-16T12:54:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 964a5b8bf23150ce6858
source_anchor: The dataset is entirely sourced from GitHub issue, which took nearly
  a year to build
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:16+00:00'
  source_content_hash: 964a5b8bf23150ce685877ebc41a08d9b8b185bb445eebdba39bfe97c85c01af
  reading_scope: full_text
---

# Multi-SWE-bench 多语言代码修复基准

Multi-SWE-bench 将真实 GitHub issue 修复扩展到 Java、TypeScript、JavaScript、Go、Rust、C、C++，含 1,632 个分级样本，均附修复补丁与可复现 Docker 测试环境；构建历经五阶段筛选、测试和 68 名标注者双人复核。团队实验中，模型在其他语言的平均修复成功率普遍低于 10%；同时开放的 Multi-SWE-RL 提供 4,723 个可复现实例。

**阅读价值：**可用于比较模型跨语言定位与修复真实缺陷的能力，并为代码智能体强化学习提供带环境、自动评测和工具链的数据基础。

**证据与限制：**成功率来自团队实验，不能外推至所有模型；七种语言和 GitHub PR 筛选范围无法覆盖全部软件工程场景，新增语言及社区扩展当时属于后续计划。

[原文](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
