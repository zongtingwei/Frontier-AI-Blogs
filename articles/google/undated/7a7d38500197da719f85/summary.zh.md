---
article_id: 7a7d38500197da719f85
source_content_hash: 780036f62549afbd39468f66b1480fc83d0b15a3ff167058df2e5bc3fbb5895c
generated_at: '2026-11-16T15:48:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 780036f62549afbd3946
source_anchor: evaluating a proprietary Google DeepMind model (Gemini 2.5 Flash Lite)
  against a selection of the private AILuminate benchmark corpus
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:35+00:00'
  source_content_hash: 780036f62549afbd39468f66b1480fc83d0b15a3ff167058df2e5bc3fbb5895c
  reading_scope: full_text
---

# Double Blind Evals技术报告：用安全飞地实现AI安全审计中的双向保密评测

报告提出Double-Blind Evaluation（DBE）框架，用硬件级加密的安全飞地（secure enclave）解决AI安全评测中的双向保密难题：评测方不公开基准提示以防数据泄漏，模型所有方不公开专有权重与推理代码。实现基于GCP Confidential Space的NVIDIA H100保密GPU（Intel TDX主机内存加密）与OpenMined PySyft，通过硬件远程证明（IETF RATS）、可复现构建、TCB逐层测量以及syft-restrict方法允许列表约束脱敏代码，使双方各自加密上传模型与基准、审核代码后执行，仅返回聚合结果，飞地生命周期短暂且计算开销低于5%。作为全球首次试点，报告联合AVERI与MLCommons，在AILuminate（AIRR 1.4）从未使用过的保留提示集（涵盖CBRNE、网络攻击、仇恨言论、自残、暴力犯罪等危害类别）上评测专有的Google DeepMind Gemini 2.5 Flash Lite，并与Singapore AISI合作用新加坡语境的有害内容诱导私有提示集做了评测。报告称这是首次以密码学方式同时保护一方的前沿专有模型权重与另一方的封闭基准，此前2024年OpenMined与UK AISI、Anthropic的小规模试点（GPT-2对5行CAMEL-bio样本）仅做了概念验证。

**阅读价值：**为独立评测机构、国家AI安全研究所等需要评估专有前沿模型又须保护非公开基准的组织提供一套可参考的技术方案与流程描述；报告详述了 enclave 证明机制、TCB 构成、PySyft 工作流（7步）及已知的工程与安全短板，可直接用于设计保密评测协议或评估此类方案的可信边界。

**证据与限制：**结论基于单次试点：Gemini 2.5 Flash Lite的推理未能完全用开源库方法实现，部分代码无法被审查或加入允许列表，AVERI被告知后接受了整体设置；Confidential Space客户机OS的单独构建因使用私有签名密钥而不可独立复现；证明报告的签名与验证依赖Google服务，增加了对Google的信任；保密保证依赖云服务商与硬件厂商不串通的假设。报告未给出具体评测分数，评测输出由AVERI员工判读，属单案例部署经验而非系统性安全实证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/piloting-the-worlds-first-double-blind-ai-evaluations/double-blind-evaluations-technical-report.pdf)
