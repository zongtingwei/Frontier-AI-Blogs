# Google Drive 上传同名文件时改进去重

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-09-06

Google Drive 改进了从 Drive 下载文件、在本地修改后重新上传的处理方式。上传与现有文件同名的文件时，系统会进行去重，并将旧文件保存在修订历史中；同名文件夹也会合并。若用户希望保留独立副本，可在上传后点击“Keep as separate file”。博客称该功能当时已向网页 Rapid release 用户提供。

### 用途

适合反复上传更新版本的文件，减少重复文件并保留回退到旧版本的路径。

### 证据与限制

去重依据是文件名，博客没有说明同名但内容不同的全部判定规则；发布状态和可用范围属于当时的说明。

[原文](https://workspaceupdates.googleblog.com/2016/09/improving-deduplication-flow-when.html)
