---
article_id: afb5a1baaaa7f765d3a2
source_content_hash: 724c19bc76f6e8fe381fd13f57cb2b8c53b1fc349cbab76a6e2866b1e73f322f
generated_at: '2026-11-13T06:15:59+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a0bb827ef9d01f
source_anchor: the updated computer use tool lets Claude take several actions per
  turn instead of one per model call
validation: schema, Chinese text, exact source anchor, source version
---

# 用电脑操作、Skills API 和 Files API 构建生产级智能体

文章宣布电脑操作工具、Skills API 与 Files API 当时在 Claude Platform 正式可用，并新增结合截图与页面结构定位元素的浏览器工具。电脑操作支持每轮执行多步；Skills API 管理并在沙箱运行版本化技能，Files API 支持文件复用、自动过期及每组织 1 TB 存储。文中以理赔流程说明三者如何协作，并引用用户反馈称最长流程由 32 分钟降至 13 分钟，所测试流程的单任务成本约降 30%。

**阅读价值：**为需要操作无 API 软件的业务流程提供组合设计参考：用文件保存输入输出、技能承载团队规范，再以浏览器操作完成外部系统步骤。

**证据与限制：**效率与完成率来自文中用户对特定流程的自报，不能推广为通用成功率；HIPAA 工作负载资格以 BAA 为条件，且各云平台当时的功能开放范围不同。

[原文](https://claude.com/resources/articles/computer-use-skills-api-files-api)
