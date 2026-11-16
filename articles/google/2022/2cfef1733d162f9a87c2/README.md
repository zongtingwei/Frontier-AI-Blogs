# 安全调查工具支持导出CSV搜索结果

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-15

管理员除了导出 Google Sheets 文件外，还可以将安全调查工具中的日志事件数据下载为 CSV，以便在工具外继续分析，CSV 导出上限为 100,000 行。导出的 Sheets 文件共享权限遵循域配置，如果新建文件默认向所有人共享，导出数据也可能对所有人可见。

### 用途

适合将安全日志交给外部分析流程、脚本或审计工具处理，并保留大规模事件数据的离线分析能力。

### 证据与限制

CSV 导出最多 100,000 行；导出的 Sheets 可能继承宽松的域共享设置，管理员需要注意数据暴露范围。

[原文](https://workspaceupdates.googleblog.com/2022/06/csv-exports-for-security-investigation-tool-data.html)
