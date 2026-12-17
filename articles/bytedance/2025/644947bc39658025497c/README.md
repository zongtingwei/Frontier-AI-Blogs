# Multi-SWE-bench 多语言代码修复基准

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-14

Multi-SWE-bench 将真实 GitHub issue 修复扩展到 Java、TypeScript、JavaScript、Go、Rust、C、C++，含 1,632 个分级样本，均附修复补丁与可复现 Docker 测试环境；构建历经五阶段筛选、测试和 68 名标注者双人复核。团队实验中，模型在其他语言的平均修复成功率普遍低于 10%；同时开放的 Multi-SWE-RL 提供 4,723 个可复现实例。

### 用途

可用于比较模型跨语言定位与修复真实缺陷的能力，并为代码智能体强化学习提供带环境、自动评测和工具链的数据基础。

### 证据与限制

成功率来自团队实验，不能外推至所有模型；七种语言和 GitHub PR 筛选范围无法覆盖全部软件工程场景，新增语言及社区扩展当时属于后续计划。

[原文](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
