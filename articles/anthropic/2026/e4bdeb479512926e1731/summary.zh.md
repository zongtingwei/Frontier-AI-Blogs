---
article_id: e4bdeb479512926e1731
source_content_hash: b43443de761e1f51dd246c8bd135d9e6adf3167a00edd5d1833a09262be48e6d
generated_at: '2026-11-16T06:31:44+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: b43443de761e1f51dd24
source_anchor: The sandbox worked perfectly, and yet the data was exfiltrated.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:31:44+00:00'
  source_content_hash: b43443de761e1f51dd246c8bd135d9e6adf3167a00edd5d1833a09262be48e6d
  reading_scope: full_text
---

# Anthropic 如何在不同 Claude 产品中限制智能体的访问与损害范围

博客介绍三种隔离架构：claude.ai 使用临时容器，Claude Code 结合人工审批与操作系统沙箱，Cowork 将代码执行置于本地虚拟机，并限制文件和网络访问。官方报告，Claude Code 引入沙箱后权限提示减少84%；内部钓鱼演练中，恶意提示经用户转交后，25次重试有24次导致凭据外泄。文章还复盘了信任确认前执行配置、通过获准域名上传数据等漏洞，强调环境隔离须与模型防御及工具输出检查配合。

**阅读价值：**可用于审查智能体的配置加载时机、凭据隔离、文件挂载和网络出口策略；获准域名仍可能支持向攻击者账户上传文件的案例，提示应进一步校验请求身份与具体能力。

**证据与限制：**架构、使用数据与攻击结果均为官方披露，特定内部演练的成功率不能视为所有部署的风险概率。虚拟机仍允许智能体损害获准工作区内的数据，且文中事后日志导出不能替代实时终端监控；所述产品状态仅代表博客当时情况。

[原文](https://www.anthropic.com/research/how-we-contain-claude)
