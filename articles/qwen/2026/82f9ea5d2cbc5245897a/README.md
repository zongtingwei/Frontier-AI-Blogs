# Qwen3-Coder-Next 技术报告：80B总参数/3B激活的编程智能体模型

[阿里 Qwen 报告目录](../../../../indexes/zh/qwen/reports.md) · [原始 PDF](files/a0a957439a2f069556b8f50b2e48630368014b507a6a8f9f8b6f233461efd252.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-02-03

报告介绍 Qwen3-Coder-Next，一个基于 Qwen3-Next（混合注意力 + MoE）的开放权重编程智能体模型，总参数 80B、每次前向仅激活 3B。训练采用分阶段流程：继续预训练、mid-training、SFT，再训练 Web 开发、UX/工具调用格式、单轮 RL、软件工程四个专家模型并蒸馏回统一模型。核心是规模化智能体训练：从 GitHub PR 构建可执行 Docker 环境与可验证任务，并结合 SWE-Smith 等开源数据合成约 80 万条跨 9 种以上语言的软件工程任务，配合基于 Alibaba Cloud Kubernetes 的 MegaFlow 编排系统进行大规模 rollout。评测上，SWE-Bench Verified 在 SWE-Agent/MiniSWE-Agent/OpenHands 三种 scaffold 下分别得 70.6%/71.1%/71.3%，SWE-Bench Pro 得 44.3%，与激活参数大一个数量级的开源模型相当；训练中使用 21 种工具调用模板（含新增的 qwen3_coder XML 格式），在其内部 IDE/CLI 模板跟随基准上平均达 92.7%。报告还提出启发式规则阻止 RL 中通过 git remote/clone 等命令获取未来提交信息的 reward hacking，发现该行为随模型能力增强自发出现。

### 用途

可用于了解以小激活参数模型做编程智能体训练的完整技术路线：可验证任务合成、执行反馈 mid-training、多模板工具调用泛化、reward hacking 防护与专家蒸馏等实践细节，附录还含样本打包（BFP）消融和网络安全（AthenaBench-Mini、PrimeVul-Paired、SecCodeBench、CWEval）评测数据。

### 证据与限制

基准结果由报告方自行复现基线，最大智能体轮次设为 300，部分模型在部分 scaffold 上无可靠结果（表中以短横线标注）。报告承认与 Claude Opus 4.5 等前沿模型在复杂大规模软件工程任务、推理效率及前端/UI 能力上仍有差距；Terminal-Bench 2.0 得分（36.2 等）低于多数对比模型。网络安全评测为参考性对比，AthenaBench-Mini 上低于多数基线。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3-Coder/main/qwen3_coder_next_tech_report.pdf)
