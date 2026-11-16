# 谷歌数据中心安全的六层防护详解

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-30

作者实地探访谷歌数据中心，介绍其六层物理安全体系：严格执行“最小权限”协议，每个出入口的读卡器校验权限；采用徽章加圆形门禁（虹膜扫描）双重验证防止尾随；装卸货区物理隔离；所有硬盘用条码和资产标签全程追踪，失效硬盘在第六层经多步骤擦除清零，无法擦除则物理销毁。技术层面服务器多为谷歌自研，含Titan安全芯片，数据传输和存储均加密。

### 用途

了解数据中心物理安全、硬盘生命周期管理与加密技术的具体实现方式，可作为云安全架构设计参考。

### 证据与限制

内容为谷歌官方介绍，属于品牌宣传性质；具体安全细节有所保留，不代表行业通用标准。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/how-data-center-security-works)
