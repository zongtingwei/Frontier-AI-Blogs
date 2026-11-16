# 管理员报告改为显示各数据源最新可用数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-18

Admin console 的 Highlights、Aggregate Reports 和 Security 报告改为默认显示各数据源最新可用指标，并移除日期选择器；指标延迟时会提示“最新可用数据”，部分过时值旁会出现星号。Reporting API 不受此次变化影响，管理员仍可用 API 查询历史日期范围，报告中的“最近 7 天、上个月、最近 6 个月”下拉选项继续可用。

### 用途

帮助管理员区分最新可用数据与延迟指标，减少把报告日期误认为数据新鲜度的误解，并保留通过 Reporting API 进行历史查询的能力。

### 证据与限制

“最新”仅指各数据源当前可用的数据，可能仍存在延迟；博客特别提到 Docs 报告可能延迟三个或更多工作日。此次变化只影响管理控制台显示，不影响 Reporting API。

[原文](https://workspaceupdates.googleblog.com/2017/04/updates-to-admin-console-to-always-show-latest-date-date-picker-removal.html)
