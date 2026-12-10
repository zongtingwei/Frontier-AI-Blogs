# Claude Enterprise 支持 Microsoft Purview 敏感度标签（MIP）

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客介绍 Claude Enterprise 新增对 Microsoft Purview 敏感度标签的支持：管理员可在 Microsoft 365 连接器和 Office 加载项中按标签阻止文件与邮件；推理钩子的文件检查（beta）可基于标签或内容允许或拒绝聊天与项目中上传的文件；Compliance API 上传事件新增标签 ID 字段供 SIEM 读取。同时安全中心对 Claude Enterprise 正式发布，Admin API 与 Compliance API（beta）可查看组织连接器配置。

### 用途

企业安全管理员可据此将既有 MIP 标签策略接入 Claude 使用场景：配置 Entra 租户后按标签拦截内容、在自建数据安全工具中设置文件检查规则、对特定标签 ID（如 Highly Confidential）设置告警，并用安全中心对照 Anthropic 最佳实践审查配置。

### 证据与限制

标签拦截依赖 Microsoft 上报的标签，不覆盖所有文件或界面；文件检查默认对现有推理钩子客户关闭，且不覆盖所有文件和 Claude 界面；Compliance API 标签 ID 仅覆盖 Word、Excel、PowerPoint 和 PDF 的部分标签与上传；连接器可见性不适用于 HIPAA-ready 组织。标签拦截正式可用，文件检查、Compliance API 标签 ID 与连接器可见性均为 beta，可用性因组织而异。

[原文](https://claude.com/resources/articles/microsoft-purview-sensitivity-labels)
