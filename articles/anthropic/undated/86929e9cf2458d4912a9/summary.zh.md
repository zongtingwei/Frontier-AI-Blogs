---
article_id: 86929e9cf2458d4912a9
source_content_hash: 3d3973247880bb67e8cfd98ba874c9f779671c7d6157cac53ea0033cbc678dd3
generated_at: '2026-11-13T08:05:21+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 331f57ef9e3257
source_anchor: Dust redesigned its execution loop to support up to 24 tool calls per
  run.
validation: schema, Chinese text, exact source anchor, source version
---

# Dust 借助 Claude 降低成本并支持更深入的代理任务

案例介绍 Dust 围绕 Claude 构建企业代理编排，并将执行循环扩展至每次最多24次工具调用，支持跨数据仓库、网络与内部资料的长时研究任务。为控制重复上下文成本，团队采用全局、工作区和用户三级提示缓存；企业报告缓存读取占输入词元的比例从约30%升至65%，总体模型支出下降18%至19%，每天约节省一万美元。平台同时作为 MCP 客户端和服务器连接工具与代理。

**阅读价值：**为长流程代理的成本优化提供具体参考，尤其是分层缓存、工具调用上限调整，以及结合权限检索和审计的企业集成设计。

**证据与限制：**成本与使用数据来自企业自报，受流量及上下文复用结构影响；工具调用深度增加不等于任务正确率提高，文中未给出独立可靠性评测。

[原文](https://claude.com/customers/dust)
