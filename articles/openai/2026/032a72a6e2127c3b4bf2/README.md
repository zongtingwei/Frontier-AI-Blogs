# Wasmer 如何用 Codex 构建面向边缘计算的 Node.js 运行时

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

案例介绍 Wasmer 使用 Codex 开发 Edge.js，使 Node.js 工作负载可在 WebAssembly 沙箱中运行，支持不依赖 Docker 的 JavaScript 应用、MCP 和智能体。Codex 参与从初始架构到产品打磨的全过程，并协助利用日志和低层调试定位错误。团队自报两周完成该运行时，估计不用 Codex 需一年，并称开发速度提高了10至20倍。

### 用途

展示小团队如何将编码智能体用于贯穿架构、实现和底层排障的复杂工程项目，为评估类似协作方式提供案例参考。

### 证据与限制

开发提速来自企业自述，“一年”是未使用 Codex 的反事实估计，非受控比较；文中未提供兼容性、性能或安全测试，不能据此验证完整 Node.js 支持及行业首创主张。

[原文](https://openai.com/index/wasmer)
