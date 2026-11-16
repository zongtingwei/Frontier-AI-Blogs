# Gemini API 新增 Flex 与 Priority 推理服务层级

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-02

博客介绍使用统一同步端点的 Flex 和 Priority 服务层级：Flex 面向可容忍延迟的后台任务，以较低可靠性和更高延迟换取相较 Standard 低 50% 的价格；Priority 以溢价提供更高请求优先级和可靠性。Priority 流量超限时自动降至 Standard，响应标明实际服务层级。文中说明 Flex 将面向所有付费层级，Priority 将限于 Tier 2/3 付费项目，两者覆盖 GenerateContent 与 Interactions API。

### 用途

可参考其任务分流方式，将后台摘要、数据补充等请求与实时交互请求配置到不同层级，并依据响应中的实际层级核对服务与计费。

### 证据与限制

Flex 的价格折扣伴随明确的可靠性和延迟取舍；原文未给出 Priority 的具体溢价、延迟指标或可用性保证，降级处理也不等于保持 Priority 服务质量。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-flex-and-priority-inference)
