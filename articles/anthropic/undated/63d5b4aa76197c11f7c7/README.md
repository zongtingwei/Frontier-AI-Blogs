# Bolt 基于 Claude Agent SDK 构建自主设计系统智能体

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 StackBlitz 为 Bolt 构建设计系统智能体，汇总 Storybook、GitHub、npm、Figma 令牌和文档，消解冲突后生成统一表示，再据此制作符合品牌规范的原型。案例使用 Opus 4.7、停止钩子和并行子智能体支持长任务，自报首次整理平均约53分钟、后续原型约五分钟；超过一万名用户上传设计系统，缓存效率约90%。

### 用途

提供多来源设计资料整合、长任务反馈、子任务隔离和增量索引的实现思路，适合参考如何减少原型与正式组件之间的差距。

### 证据与限制

时间、缓存效率和返工减少均来自企业案例，缺少统一任务条件；生产交付仍需工程师连接业务逻辑，且源设计系统更新后需重新索引。

[原文](https://claude.com/customers/bolt)
