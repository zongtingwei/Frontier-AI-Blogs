# Claude状态页改用成功请求计算可用时间

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

Claude当时开始按每个五分钟窗口内成功请求的占比显示状态页uptime，不再仅依据已发布事故，并分别报告各Claude API模型类别、claude.ai和Claude Code。服务器错误（含529）计为失败，4xx客户端错误（含429）不计入；原事故口径仍保留，每日区间和月度数据可下载，客户SLA不变。

### 用途

可用请求结果观察服务和模型类别的可用性变化，并结合保留的事故口径及可下载数据进行核对。

### 证据与限制

该指标是五分钟聚合值且排除4xx错误，不能直接代表单个用户或每次请求的体验；统计方式改变不影响SLA。

[原文](https://claude.com/changelog/status-page-uptime-from-requests)
