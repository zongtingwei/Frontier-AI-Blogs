# 基于 WebMCP 的网站代理与 dot 协作预约示例

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

博客介绍网站的代理如何与客户的 dot 跨两次访问协作完成预约：dot 记录客户条件（周四晚5点后且无收费），首次访问没空位时保存请求和 conversation ID，次日凭该 ID 恢复上下文并重新查询实时排期，有空位且条件匹配时完成预约，收费出现则需再次征得客户批准。文中给出 `message_agent` 工具的注册方式，并说明应在 robots.txt 中允许爬取营业时间页面。

### 用途

为网站开发者演示如何设计代理保存首次请求、验证 dot 访问权限、避免重复预约与重复扣费，以及如何用 A/B 测试和对话记录评估完成率之外的成功质量。

### 证据与限制

内容基于博客中的脚本化浏览器测试演示（demo 中 conversation ID 为 c42），WebMCP 是提案中的浏览器 API；注册工具不保证助手一定会调用，文中指标分析属于作者建议，非实测结果。

[原文](https://developers.openai.com/blog/webmcp-with-dots)
