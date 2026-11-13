---
article_id: a2a811b50a4c64f58274
source_content_hash: bc0478b0d4ca42115df2f47964e389df8e913a38439c43c4076871169fe08be5
generated_at: '2026-11-13T06:59:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c57098481c57ff
source_anchor: MRC takes the packets from a single transfer and sprays them across
  hundreds of paths
validation: schema, Chinese text, exact source anchor, source version
---

# 以 MRC 超级计算机网络加速大规模 AI 训练

文章介绍 OpenAI 与多家硬件及云服务伙伴共同开发的 MRC 网络协议，并通过 Open Compute Project 发布规范。它结合多平面拓扑、自适应分组多路径分发、丢包处理及 SRv6 源路由，减少拥塞并在微秒级绕过故障，使十万级 GPU 网络可采用两层交换结构。官方报告，该方案当时已部署于其最大的 GB200 训练集群，并在部分链路抖动和交换机维护事件中维持训练连续性。

**阅读价值：**适合研究大规模同步训练的网络设计，重点可参考端点承担故障绕行、静态控制平面和多路径传输如何共同减少尾延迟与维护中断。

**证据与限制：**效果来自官方部署经验，依赖支持协议的网卡、交换设备与拓扑；文章未给出统一的端到端训练提速或节能比例，部分故障仍会造成暂时减速。

[原文](https://openai.com/index/mrc-supercomputer-networking)
