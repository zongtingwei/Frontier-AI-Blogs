---
article_id: 277870ffc8d71544c046
source_content_hash: f1c03051900e9850022565b6b76892c6e59ea266ee0aaa8faa77e5be9c050127
generated_at: '2026-11-13T06:15:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80cdafb98b3990
source_anchor: Pando reuses packfiles (Git’s format for compressing multiple objects
  together) across fetches
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI 如何扩展 Git 以支持大规模并行开发

文章介绍 OpenAI 为代理并行开发构建的 Git 后端 Pando：按分支独立协调写入，将不可变 packfile 存入对象存储，并通过复用文件、区域缓存及后台合并扩大读取吞吐。系统保留 Git 协议与客户端兼容性，但放弃全仓库引用的统一时间点快照；官方报告其在内部单体仓库中使推送中位延迟降低近 80%，每天传输接近一 PB 的 Git 数据。

**阅读价值：**为大型仓库基础设施设计提供具体参考，展示如何通过一致性取舍、缓存复用和分层合并缓解多代理并发读写瓶颈。

**证据与限制：**性能数据来自 OpenAI 内部部署，对其他架构的部分比较采用模拟；跨分支读取不保证同一时间点视图，复用文件也可能增加冗余传输，收益依赖工作负载。

[原文](https://openai.com/index/scaling-git-at-openai)
