# Claude Enterprise 推理前检查 hooks 结束公测

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-20

博客介绍，Inference hooks 当时已在 Claude Enterprise 组织结束 beta：每个受治理 prompt 会发往由组织或安全供应商运行的 AI 安全服务器，并等待 allow 或 deny 后才开始推理。被拒绝的请求不会到达模型，发送者可看到服务器给出的原因。hook 在 Anthropic 服务器运行，覆盖支持的 Claude 产品且无需终端安装；Shadow mode、rollout percentage 和 role exclusions 支持渐进执行，由 Owners 和 Primary Owners 配置。

### 用途

帮助企业在模型推理前集中接入自有或供应商的内容检查，并按影子运行、比例和角色逐步上线。

### 证据与限制

仅限当时的企业组织和支持的产品，且需自行运行安全服务器；博客未验证拦截准确性、延迟或绕过风险。

[原文](https://claude.com/changelog/inference-hooks-out-of-beta)
