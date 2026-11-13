# 使用 GPT-6 系列维护软件

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

文章分享 OpenAI 核心实验团队用 GPT-6 Astra 和 GPT-6.1 Sol 清理无用代码、过期实验及优化测试的实践，强调结合运行数据、项目记录和人工评审形成证据。团队自报合并逾一千四百个维护 PR，删除超过八十万行代码，并观察到镜像缩小和 CI 加速。在特定过期实验审计中，Sol Ultra 以 Astra Ultra 约百分之十四的 API 成本取得约百分之九十二的发现数量。

### 用途

提供从小任务试点、收集运行证据、比较模型成本到逐步扩大审计范围的方法，适合规划代码清理和性能维护工作。

### 证据与限制

属于内部案例与有限范围模型比较，不能视为通用效率保证；部分 CPU 收益为估计，Sol 漏掉了一类依赖特征开关，且有些建议的复杂度超过预期收益。

[原文](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family)
