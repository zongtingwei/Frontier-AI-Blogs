# Claude Duet 支持通过 Link 支付经批准的购买

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-21

博客介绍，Claude Duet 当时可通过 Stripe 数字钱包 Link 支付用户批准的购买，入口为 Plugins、Payments、Link。用户提出购买需求后，Duet 会查找商品并请求批准；用户在 Link 移动应用或 app.link.com 批准金额后，Duet 使用仅限该金额的一次性卡付款。Duet 无法访问完整银行卡号或银行账户号码。

### 用途

适用于用户逐笔确认金额的商品购买流程，并用一次性限额卡约束支付金额。

### 证据与限制

当时仅在美国以研究预览向 Pro、Max 和 Ultra 套餐提供，并要求使用美国支付方式；购买仍需用户明确批准。

[原文](https://claude.com/changelog/claude-duet-pays-with-link)
