# OFA：基于统一Seq2Seq框架的多模态预训练技术报告

[阿里 Qwen 报告目录](../../../../indexes/zh/qwen/reports.md) · [原始 PDF](files/d06504e087798fe26d48b231a9054c961500d307bc74265937998daf7396d52e.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告提出OFA，一个任务无关、模态无关的多模态预训练框架，用统一的序列到序列（Seq2Seq）范式和指令学习统一视觉-语言、视觉、语言三类任务，包括视觉定位、图像描述、VQA、目标检测、图像补全、文本填充等8个预训练任务，下游任务不需额外的任务特定层。模型基于Transformer encoder-decoder，用统一词表表示文本BPE子词、VQGAN图像码和离散化位置token，共发布33M至930M共5个规格，预训练仅使用约20M公开图文对及公开图像、文本数据。评测上，OFA（930M）在VQAv2 test-std达82.0、SNLI-VE test达91.2、MSCOCO图像描述CIDEr达154.9（报告称截至2022年5月31日居MSCOCO榜单首位），RefCOCO/RefCOCO+/RefCOCOg达SOTA；文本生成图像的FID为10.5、IS为31.1，优于DALLE、CogView、NÜWA等对比方法；单模态任务上GLUE与RoBERTa、DeBERTa等相当，Gigaword摘要和ImageNet-1K（OFA Large 85.6 Top-1）具竞争力。报告还展示零样本推理、新任务（grounded QA）与域外图像的迁移能力，并用消融实验说明检测与视觉定位等区域预测任务对多模态细粒度对齐的贡献。

### 用途

可了解统一Seq2Seq+指令范式如何用一个模型覆盖图像理解、生成与语言任务；报告给出完整模型规格、预训练数据构成、各下游任务超参数与Trie约束解码策略，适合复现多模态统一模型、设计多任务预训练配方或参考其在20M量级数据上达到SOTA的做法。

### 证据与限制

结果基于报告发布时的评测（arXiv 2202.03052，2022年），当时模型与代码公开，但后续生态变化未在报告中涉及。预训练仅20M图文对，零样本句对分类准确率低于60%，且报告承认性能对手工指令模板高度敏感、不够鲁棒。单模态成绩为与专用SOTA“相当”而非全面超越；文本生成图像依赖VQGAN码解码器和CLIP筛选采样，定性对比中GLIDE仅用base尺寸公开模型。消融结论基于250k步预训练的Base模型，不能直接外推至最大规格。

[原文](https://arxiv.org/pdf/2202.03052)
