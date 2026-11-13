---
article_id: 572018fa571958940016
source_content_hash: 1dbb588f5f820cade91bae6b3f4a176a67755e90e8e5895195352c5280b253c9
generated_at: '2026-11-13T15:47:30+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 1dbb588f5f820cade91b
source_anchor: MRC is designed to load balance a multi-plane network by
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:30+00:00'
  source_content_hash: 1dbb588f5f820cade91bae6b3f4a176a67755e90e8e5895195352c5280b253c9
---

# MRC 与 SRv6：大规模 AI 训练网络的多路径容错设计

报告针对同步预训练受通信尾延迟和网络故障影响的问题，将多路径可靠连接协议 MRC、多平面两层 Clos 拓扑与静态 SRv6 源路由共同设计：通过逐包分散、多路径拥塞反馈、乱序数据直接写入、选择性重传及报文裁剪处理负载与丢包，并由端侧绕过故障路径，减少动态路由交互和运维协调。作者报告该方案已用于当时的大规模生产训练：一次五万 GPU 作业遭遇交换机光模块多链路抖动时，吞吐在约一分钟内下降约25%，随后恢复，作业与连接均未失败；七万五千 GPU 作业中的一次上层交换机故障影响约四分之一连接、丢失约58万包，避开故障路径后吞吐基本不受影响，后续重启也未造成影响。受控测试中，800 Gb/s 网卡的应用层带宽约770 Gb/s，四万二千 GPU 的 NCCL 收发测试每网卡最高达92 GB/s；小规模集合通信对比显示 MRC 在负载均衡和丢包恢复方面优于所测 RoCE 配置，但两者拓扑与拥塞控制设置不同，不能据此断言大规模训练具有相同收益。

**阅读价值：**可用于评估训练集群中传输协议、网络拓扑和路由的协同设计，参考生产故障案例区分链路容量损失与作业中断，并借鉴 Clustermapper 的确定路径探测方法定位数据平面故障。

**证据与限制：**证据来自作者的生产观测和受控测试，缺少大规模部署中的 MRC 与 RoCE 直接对照；协议仅支持 RDMA 写入及带立即数写入。平面均衡策略遇到单路径混合流量或局部高丢包时仍有限制，部分异常需外部探测与禁用策略处理；网卡光模块导致全部端口同时失效仍会使连接失败。全平面同时注入1%随机丢包时，MRC 吞吐也仅约为目标的三分之一，不足以持续训练。

[原文](https://cdn.openai.com/pdf/resilient-ai-supercomputer-networking-using-mrc-and-srv6.pdf)
