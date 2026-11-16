# ChatGPT Wallet：通过支付令牌与逐笔授权支持智能体购物

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-13

博客介绍了与 American Express、Mastercard 和 Visa 合作构建的 ChatGPT Wallet：用户逐笔核对商品、总额和卡片并通过安全检查后，支付网络提供令牌，使智能体和商家无需接触真实卡片信息。文章发布时已开始通过 dots 逐步推出，初期限于美国年满18岁、持有符合条件的美国发行卡片的 ChatGPT Pro 订阅用户。配套商家指南涵盖商品信息、智能体网站访问及支付风控适配。

### 用途

可供商家梳理智能体购物的接入要求，包括通过 Web Bot Auth 识别签名请求、检查 CDN 或防火墙拦截，以及与支付和风控服务商排查合法交易被拒的问题。

### 证据与限制

这是官方产品介绍，未提供独立安全评估或交易成功率数据；原文承认部分网站和风控系统仍可能阻断合法购买。按预算、品类或时段预授权并完全委托智能体购买属于未来设想，当时流程仍要求逐笔批准。

[原文](https://openai.com/index/introducing-chatgpt-wallet)
