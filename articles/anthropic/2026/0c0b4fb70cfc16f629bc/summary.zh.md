---
article_id: 0c0b4fb70cfc16f629bc
source_content_hash: 870857e8510c92d1aa58422fcc32bcdcbadda26e7575c08eeb7611899ce87ff2
generated_at: '2026-12-13T12:33:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 870857e8510c92d1aa58
source_anchor: It can read your inbox, draft replies, book things, and run routines
  while you are away.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:09+00:00'
  source_content_hash: 870857e8510c92d1aa58422fcc32bcdcbadda26e7575c08eeb7611899ce87ff2
  reading_scope: full_text
---

# Claude Duet 安全、隐私与安全机制介绍

博客介绍 Claude Duet 作为主动式代理的安全与隐私设计：重要操作（发送敏感消息、付款、删除）需用户批准，敏感信息分为“永不分享”和“需同意分享”两级处理。密码、登录令牌和浏览器与模型隔离，凭证经由模型无法访问的独立机器传递；浏览器运行在专用虚拟机中，仅返回页面文本和截图。测试包括评估任务、红队测试、外部渗透测试和漏洞赏金计划。

**阅读价值：**了解该代理产品的审批流程、凭证隔离架构和敏感信息处理机制，可用于评估是否采用该产品或借鉴其代理安全设计思路；官方还在 HackerOne 公开漏洞赏金计划，可用于报告漏洞。

**证据与限制：**内容为官方自述产品机制，部分功能仍在调整（审批频率、登录方式、敏感信息分类器精度），博客也承认检查会漏报或误报；安全效果描述为设计目标而非经独立验证的结果。

[原文](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
