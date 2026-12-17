# Sheets 的 Fill with Gemini 增加单元格来源引用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-28

博客介绍，使用 Google Sheets 的 AI 函数生成单元格值时，Gemini 会在网页端的各个单元格内列出所参考的具体网页来源，便于逐项核查。升级后的处理还提高响应速度和单元格间一致性，每次请求最多处理 3,000 个单元格；官方内部研究报告，500 单元格任务最高比手工录入快 55 倍。

### 用途

适合批量摘要、分类和处理表格数据，并可按单元格追溯网页出处，先核验来源再把生成结果用于后续工作。

### 证据与限制

55 倍结果来自 95 人参与的内部研究，仅比较英语用户以英语提示完成 500 单元格任务时的手工录入与 Fill with Gemini，不能外推为所有任务的效率。引用提高可核查性但不等于结果必然准确；功能自 2026 年 10 月 20 日起最长 15 天渐进发布，且仅限博客列明的 Business、Enterprise、Google AI、教育及扩展访问套餐。

[原文](https://workspaceupdates.googleblog.com/2026/10/fill-with-gemini-now-provides-cell-level-citations-for-web-sources-and-supports-larger-requests.html)
