# OpenAI 如何扩展 Git 以支持大规模并行开发

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-02

文章介绍 OpenAI 为代理并行开发构建的 Git 后端 Pando：按分支独立协调写入，将不可变 packfile 存入对象存储，并通过复用文件、区域缓存及后台合并扩大读取吞吐。系统保留 Git 协议与客户端兼容性，但放弃全仓库引用的统一时间点快照；官方报告其在内部单体仓库中使推送中位延迟降低近 80%，每天传输接近一 PB 的 Git 数据。

### 用途

为大型仓库基础设施设计提供具体参考，展示如何通过一致性取舍、缓存复用和分层合并缓解多代理并发读写瓶颈。

### 证据与限制

性能数据来自 OpenAI 内部部署，对其他架构的部分比较采用模拟；跨分支读取不保证同一时间点视图，复用文件也可能增加冗余传输，收益依赖工作负载。

[原文](https://openai.com/index/scaling-git-at-openai)
