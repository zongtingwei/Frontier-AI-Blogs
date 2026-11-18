# Google Drive的Gemini数据分类正式可用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-17

博客称Google Drive的Gemini AI分类在公开测试后正式可用：管理员用自然语言指令代替手工标注训练文件，可先测试预览标签，并查看近实时的已标文件数、用户接受度和Drive清单报告。自动标签用于规模化DLP、保留规则和审计，管理员控制标签、指令与范围，有权限的编辑者或所有者可接受或修改，审计日志保留记录。

### 用途

管理员可据文中控制台路径部署和预检分类指令，用报告监测覆盖与接受情况，并将标签接入DLP、保留和审计流程，同时明确人工复核及模型覆盖边界。

### 证据与限制

当时每组织仅1个启用的Gemini指令模型、总计最多5个AI分类模型；通常需至少50词和200字符可读或OCR文本，跳过客户端加密及无可读文本的非文本媒体，不覆盖人工或DLP标签。自动回填可能耗时数周或数月，更新指令不重扫旧文件；仅限指定版本，数据按美国或欧洲区域设置处理。

[原文](https://workspaceupdates.googleblog.com/2026/11/gemini-powered-data-classification-in-Google-Drive-is-now-generally-available.html)
