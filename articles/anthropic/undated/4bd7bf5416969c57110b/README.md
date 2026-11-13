# Stairwell 借助 Claude 解读复杂网络威胁数据

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Stairwell 将 Claude 用于解释可疑文件行为和复杂安全报告，其自有 Maleval 系统仍负责核心恶意软件检测。团队称，大上下文窗口使其能直接处理数万字符的 API 返回内容，并以简单提示生成易懂摘要；内部也用于代码生成和代码库检索。案例强调让不同经验水平的安全人员理解技术发现，而非提供明确的节省时间指标。

### 用途

适合参考如何在专用检测系统之上增加解释与报告层，把复杂技术证据整理成便于分析师理解和行动的信息。

### 证据与限制

文章主要依据团队体验，未提供检测准确率、误报率或摘要忠实度评测；不能将核心恶意软件检测效果归因于 Claude，也未证明其可替代专家判断。

[原文](https://claude.com/customers/stairwell)
