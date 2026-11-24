# RapidResponseBench：用少量样本快速响应 LLM 越狱攻击的技术报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/ac79d7e3f81a0365a25601c10457e7a1d5f33c3cc1b4ab696c2b9d49a61c1736.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2024-11-12

该报告提出“越狱快速响应”范式：不求构建对一切攻击都鲁棒的静态防御，而是在部署中监测到少量越狱样本后快速修补。报告构建 RapidResponseBench，包含 PAIR、ReNeLLM、Skeleton Key、Many-shot Jailbreaking、Crescendo、Cipher 六种黑盒越狱策略及各自的分布外（OOD）变体，并用 WildChat 良性查询测量误拒率。五种基线方法均依赖“越狱增殖”，即用 Llama-3.1-70B-Instruct 从少量观测样本自动生成相似越狱变体（每策略最多1000条）。在以 Llama-Guard-2-8B 为输入护栏、目标模型为 GPT-4o、Llama-3-Instruct-8B 和 Mistral-7B-Instruct-v0.2 的设置下，最强的 Guard Fine-tuning（LoRA 微调输入分类器）平均使分布内攻击成功率下降约99.6%、OOD 下降约93.6%，单例观测下 ASR 降幅超过15倍，且良性误拒率增幅很小。分析显示增殖数量影响大于增殖模型能力；报告还讨论了及时识别、响应流程与威胁模型等现实适用条件。

### 用途

可用于理解部署期越狱防御的快速适配思路：报告开源了基准与攻击、防御实现， Guard Fine-tuning 的 LoRA 微调流程、分类阈值校准方法和增殖提示词均可直接参考，用于设计输入护栏的应急更新机制。

### 证据与限制

结果限于六种黑盒策略与三个目标模型，攻击判定依赖 Llama-3-Instruct-70B 越狱分类器；假设越狱输出可事后检测但不拦截流式输出。报告自述未来攻击可能更难应对，且若攻击者知晓快速响应机制，可能设计针对性新策略；对单次输出即可造成重大危害的高风险威胁模型，仅靠快速响应可能不足。

[原文](https://arxiv.org/pdf/2411.07494)
