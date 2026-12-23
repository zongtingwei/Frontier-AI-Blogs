---
article_id: 80d88fd69c14083cdc14
source_content_hash: 643590255fecf42cbd3ca2e149b010c0f1a68c7b267c3e9cddeabd2c0ba9fccf
generated_at: '2026-12-23T01:39:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 643590255fecf42cbd3c
source_anchor: we give the dot a single tool, `message_agent`, that puts it in touch
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:14+00:00'
  source_content_hash: 643590255fecf42cbd3ca2e149b010c0f1a68c7b267c3e9cddeabd2c0ba9fccf
  reading_scope: full_text
---

# 基于 WebMCP 的网站代理与 dot 协作预约示例

博客介绍网站的代理如何与客户的 dot 跨两次访问协作完成预约：dot 记录客户条件（周四晚5点后且无收费），首次访问没空位时保存请求和 conversation ID，次日凭该 ID 恢复上下文并重新查询实时排期，有空位且条件匹配时完成预约，收费出现则需再次征得客户批准。文中给出 `message_agent` 工具的注册方式，并说明应在 robots.txt 中允许爬取营业时间页面。

**阅读价值：**为网站开发者演示如何设计代理保存首次请求、验证 dot 访问权限、避免重复预约与重复扣费，以及如何用 A/B 测试和对话记录评估完成率之外的成功质量。

**证据与限制：**内容基于博客中的脚本化浏览器测试演示（demo 中 conversation ID 为 c42），WebMCP 是提案中的浏览器 API；注册工具不保证助手一定会调用，文中指标分析属于作者建议，非实测结果。

[原文](https://developers.openai.com/blog/webmcp-with-dots)
