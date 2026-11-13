# 用电脑操作、Skills API 和 Files API 构建生产级智能体

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-20

文章宣布电脑操作工具、Skills API 与 Files API 当时在 Claude Platform 正式可用，并新增结合截图与页面结构定位元素的浏览器工具。电脑操作支持每轮执行多步；Skills API 管理并在沙箱运行版本化技能，Files API 支持文件复用、自动过期及每组织 1 TB 存储。文中以理赔流程说明三者如何协作，并引用用户反馈称最长流程由 32 分钟降至 13 分钟，所测试流程的单任务成本约降 30%。

### 用途

为需要操作无 API 软件的业务流程提供组合设计参考：用文件保存输入输出、技能承载团队规范，再以浏览器操作完成外部系统步骤。

### 证据与限制

效率与完成率来自文中用户对特定流程的自报，不能推广为通用成功率；HIPAA 工作负载资格以 BAA 为条件，且各云平台当时的功能开放范围不同。

[原文](https://claude.com/resources/articles/computer-use-skills-api-files-api)
