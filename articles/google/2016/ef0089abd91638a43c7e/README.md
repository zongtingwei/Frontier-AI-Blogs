# Google Sheets 限制 GOOGLEFINANCE 历史数据的外部访问

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-09-27

博客宣布 GOOGLEFINANCE 的历史证券数据将不能再通过下载、Apps Script 或 API 在 Sheets 外部访问。已有由该函数生成历史数据的表格，在尝试下载或通过脚本、API 访问时，相应单元格会显示“#N/A”。用户仍可在 Sheets 应用内查看历史数据，并继续下载或以脚本、API 访问当前数据。

### 用途

使用 GOOGLEFINANCE 的自动化流程或数据导出任务需要据此检查兼容性，并区分历史数据与当前数据的访问方式。

### 证据与限制

这是当时的产品变更说明，不涉及历史数据内容是否准确，也没有说明替代接口或迁移方案。

[原文](https://workspaceupdates.googleblog.com/2016/09/historical-googlefinance-data-no-longer.html)
