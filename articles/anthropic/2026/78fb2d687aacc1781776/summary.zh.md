---
article_id: 78fb2d687aacc1781776
source_content_hash: f6f6913648b148d8ecd8e66a97047d452c8be0204f78f7b27650d5752cab8f58
generated_at: '2026-12-13T12:34:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f6f6913648b148d8ecd8
source_anchor: Claude in Chrome is now generally available on every paid Claude plan
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:09+00:00'
  source_content_hash: f6f6913648b148d8ecd8e66a97047d452c8be0204f78f7b27650d5752cab8f58
  reading_scope: full_text
---

# Claude in Chrome 正式发布：浏览器内自动操作与提示注入防护

博客宣布 Claude in Chrome 从试点转为正式可用，覆盖所有付费 Claude 计划，可跨标签页查看网页、读写文本、点击链接和填写表单，并支持自主执行操作。安全机制包括针对提示注入攻击的对抗训练、扫描工具结果的 probes 分类器，以及在执行前校验操作与用户请求是否一致的安全分类器。官方评测显示，在使用 probes 和安全分类器的条件下，对 Sonnet 5、Opus 5 和 Mythos 5 的攻击成功率降为 0%，对 Fable 5 为 0.3%，Opus 4.5 为 16.7%。

**阅读价值：**了解该浏览器扩展的功能范围、自主操作模式与企业域名管控配置方式，以及 Anthropic 对提示注入防护机制和攻击成功率评测数据的具体说明。

**证据与限制：**评测数据为 Anthropic 自报结果，来自其内部 harness 与红队攻击库；攻击成功率基于当时模型版本（截至 2025 年 11 月），博客也承认提示注入仍是持续演变的威胁，所有成功攻击均为人工确认的低严重度场景。该工具当时不支持其他 Chromium 浏览器和移动端。

[原文](https://claude.com/resources/articles/claude-in-chrome-generally-available)
