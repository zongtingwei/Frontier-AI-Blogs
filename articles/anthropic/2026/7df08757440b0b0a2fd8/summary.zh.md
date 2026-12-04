---
article_id: 7df08757440b0b0a2fd8
source_content_hash: 586fe57580a8290186016086755e5b2f35e375e5e37e40cd3e82a506e647879f
generated_at: '2026-12-04T12:15:52+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 586fe57580a829018601
source_anchor: They send each governed prompt to an AI security server that you or
  your security vendor run
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:52+00:00'
  source_content_hash: 586fe57580a8290186016086755e5b2f35e375e5e37e40cd3e82a506e647879f
  reading_scope: full_text
---

# Claude Enterprise 推理前检查 hooks 结束公测

博客介绍，Inference hooks 当时已在 Claude Enterprise 组织结束 beta：每个受治理 prompt 会发往由组织或安全供应商运行的 AI 安全服务器，并等待 allow 或 deny 后才开始推理。被拒绝的请求不会到达模型，发送者可看到服务器给出的原因。hook 在 Anthropic 服务器运行，覆盖支持的 Claude 产品且无需终端安装；Shadow mode、rollout percentage 和 role exclusions 支持渐进执行，由 Owners 和 Primary Owners 配置。

**阅读价值：**帮助企业在模型推理前集中接入自有或供应商的内容检查，并按影子运行、比例和角色逐步上线。

**证据与限制：**仅限当时的企业组织和支持的产品，且需自行运行安全服务器；博客未验证拦截准确性、延迟或绕过风险。

[原文](https://claude.com/changelog/inference-hooks-out-of-beta)
