# ELM：基于模型内省分类的语言模型概念知识擦除方法技术报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/bf4a2db38f11ac6e75fae0b83a3d391deb95e63f72b405dc0588a478ad08624c.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-07-21

报告提出 Erasure of Language Memory（ELM），将大语言模型视为自身知识的分类器：用“专家/新手”两类前缀提示获得类条件 logits，微调低秩适配器（LoRA，rank 4，应用于 Zephyr 早期 4-7 层，η=500），使模型在目标概念上匹配“新手”条件分布，配合保留损失 Lretain 维持通用能力，小模型额外加流畅性损失 Lfluency。在 WMDP-bio/cyber 及 Harry Potter 擦除任务上，ELM 使 Zephyr-7B、Llama3-8B、Qwen2.5-32B、Llama3-70B 等模型的擦除概念 MCQ 分数降至接近随机的约 25%-33%，MMLU 降幅较小（如 Zephyr-7B 从 58.5 降至 56.6），反向困惑度低于 RMU 和 RepNoise；对 GCG 和 BEAST 攻击在 5000 步优化内未见恢复擦除知识，微调攻击仅部分恢复（Bio 29.7%→42.2%）。消融显示擦除、保留、流畅性三项损失分别对应无辜性、特异性和无缝性。

### 用途

了解一种以模型自分类为目标的概念级遗忘方法及其与 RMU、RepNoise、WHP 的系统对比，可用于设计或评测 LLM 知识擦除方案；消融和超参数分析（层选择、LoRA 秩、η 取值）为复现提供参考，代码与数据开源于 elm.baulab.info。

### 证据与限制

评测基于 WMDP、Harry Potter 等 MCQ 基准与自建指标（R-PPL、线性探测），仅限英文语料；对语义相邻安全概念精度也有轻微下降，深层互联概念擦除可能波及其他知识；生成文本有时语义不连贯；报告自述擦除指标未检出残留知识不代表绝对删除，且该技术也可能被滥用于抹除合法知识。

[原文](https://arxiv.org/pdf/2410.02760)
