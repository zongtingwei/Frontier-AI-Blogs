# OpenAI 将 Kubernetes 扩展到 7,500 节点的经验

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-01-25

博客介绍 OpenAI 将单个 Kubernetes 集群扩展到 7,500 节点，用于支持 GPT-3、CLIP、DALL·E 等大型模型训练及小规模迭代研究。文中给出具体做法：从 Flannel 切换到 Azure VMSS 原生 pod 网络与 CNI 插件以获得主机级吞吐；API Server 与 etcd 运行在集群外专用节点（最大集群 5 台 API Server 加 5 台 etcd）；用 EndpointSlices 将 Endpoints WATCH 负载降低 1000 倍；通过 iptables 标记与 iptables-exporter 按 Namespace 追踪网络用量；用 DCGM、dcgm-exporter 做被动 GPU 健康检查，配合启动时 preflight taint 测试和周期性 CronJob 主动 GPU 测试；用 team-resource-manager 基于团队 taint 分配容量，用 balloon Deployment 占位避免 autoscaler 缩容空闲节点；并采用 Kubernetes 1.18 的 Coscheduling 插件解决 gang scheduling 死锁。当时 7,500 节点下单台 API Server 堆内存最高达 70GB。

### 用途

为运维大规模 Kubernetes 集群的工程师提供可复用的具体方案：网络选型、API Server/etcd 部署拓扑、GPU 健康检查体系、团队资源配额和 gang scheduling 实现，可直接借鉴其 taint、balloon、Coscheduling 等操作步骤。

### 证据与限制

工作负载特殊：多数 pod 独占整个节点、几乎不用 Kubernetes 负载均衡、通信走 pod IP 上的 MPI，博客明确说其方案未必适配典型公司场景。文中未解决 Prometheus TSDB 压缩慢、WAL 回放耗时长及 pod 网络带宽整形等问题，属于当时状态的经验总结。

[原文](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
