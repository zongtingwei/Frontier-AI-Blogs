# Google Cloud Directory Sync 支持设置群组成员删除上限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-11-04

博客介绍 GCDS 新增群组成员删除上限功能，可防止同步时误删成员导致用户失去对 Drive 文件或 Google Cloud Platform 资源的访问。上限可不设，范围可为 0-100% 或任何大于 0 的数字；一旦某次同步删除超过该百分比或数量，同步将中止。功能已全面可用，默认关闭，需在 GCDS 群组级别启用并使用最新版 GCDS。

### 用途

帮助使用 GCDS 的管理员为群组同步增加安全阀，避免大规模误删成员引发的访问事故。

### 证据与限制

默认关闭且非必需；为当时功能状态，需升级到最新版本 GCDS 才能使用。

[原文](https://workspaceupdates.googleblog.com/2019/11/set-group-membership-deletion-limits-in-gcds.html)
