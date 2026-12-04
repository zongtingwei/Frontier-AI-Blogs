# Claude Cowork 测试支持 EDR 传感器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-02

博客介绍，安全团队当时可在 Claude Cowork 运行代码的虚拟机内部署端点检测与响应（EDR）传感器，以观察计算机自身传感器无法看到的活动。传感器会把检测到的活动报告给安全团队已有工具，但不会阻止这些活动。测试版覆盖 macOS 和 Windows 上 Claude Desktop 的本地 Cowork 会话。

### 用途

企业安全团队可据此评估如何把 Cowork 虚拟机内的活动纳入现有监测流程，并明确部署和可见性边界。

### 证据与限制

该能力当时仅适用于 Team、Enterprise 方案及 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 渠道；必须由 IT 通过 MDM 部署受支持厂商的传感器，此前不会安装任何内容。它只负责检测和报告，不提供阻断。

[原文](https://claude.com/changelog/cowork-edr-sensors-beta)
