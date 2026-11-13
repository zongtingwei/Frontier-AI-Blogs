# 将Kubernetes扩展至7500个节点

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-01-25

文章总结OpenAI将单个Kubernetes集群扩展至7500节点的工程经验，用于大型模型训练与快速研究迭代。核心措施包括原生Pod网络、控制平面隔离、EndpointSlices降载、监控查询修复，以及GPU健康检查和团队资源分配。针对MPI任务需要全部成员就绪的特点，团队还采用协同调度，并说明监控存储与外网流量仍存在挑战。

### 用途

为大规模GPU训练集群排查控制平面、监控和调度瓶颈提供具体案例，尤其适合整节点分配及MPI工作负载。

### 证据与限制

经验来自特定硬件、网络和研究负载：通常单Pod占满节点、服务流量少且无需考虑网络拓扑调度，不能直接推广到普通业务集群。

[原文](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
