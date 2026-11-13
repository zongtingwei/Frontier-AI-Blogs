---
article_id: 0c72b1da11988a216fdc
source_content_hash: df3ff43011eb6871f3f6e83a0941d707ca26e65e4750e6aa97a791dd91701235
generated_at: '2026-11-13T06:26:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e03f6cbadfb298
source_anchor: the agent loop that handles orchestration, context management, and
  error recovery stays on Anthropic's infrastructure
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Managed Agents 与 NVIDIA 的智能体安全新方案

文章介绍 Claude Managed Agents 与 NVIDIA OpenShell 的分层安全方案：将编排、会话状态和凭据置于沙箱之外，工具执行则可部署在企业控制的自托管环境中。OpenShell 采用默认拒绝策略，在智能体之外约束文件、网络和数据访问，记录决策，并通过策略证明器确认规则下的可达范围。文章还列举 Clay 与 Rogo 的应用，并说明 Managed Agents 当时处于公开测试阶段。

**阅读价值：**为企业划分智能体控制层与执行层、部署自托管沙箱以及审计最小权限策略提供架构参考。

**证据与限制：**编排循环仍运行在 Anthropic 基础设施上，不能将自托管执行理解为全栈本地运行；策略可达性证明不等于整体系统无漏洞，文中也未提供独立攻防测试结果。

[原文](https://claude.com/resources/articles/giving-companies-more-control-over-their-ai-agents-with-nvidia)
