# BAGEL：开源统一多模态理解与生成模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-28

字节跳动 Seed 团队开源了 BAGEL 统一多模态模型，采用 MoT（Mixture-of-Transformer-Experts）架构，激活参数 7B（总参数 14B），在文本、图像、视频交错数据上预训练。官方报告其在 MMBench、MMMU、GenEval（88%）、GEdit-Bench、IntelligentBench（44.9）等基准上超过此前开源统一模型；加入思维链后 WISE 得分提升 0.18 至 0.70，IntelligentBench 提升至 55.3。团队还观察到一个"三阶段"能力涌现规律：约 1.5T tokens 出现基础生成能力，2.5T-3.5T tokens 出现基础编辑能力，3.5T tokens 之后出现自由编辑、未来帧预测、3D 操作和世界导航等复杂能力。

### 用途

模型权重、代码和演示平台已开源，可用于研究统一多模态架构、交错数据预训练与能力涌现规律，以及复现其理解、生成、编辑和风格迁移能力；三阶段涌现分析对设计多模态训练数据规模有参考价值。

### 证据与限制

基准分数和涌现阶段结论均来自官方自报评测；WISE 排名仅次 GPT-4o 的说法基于所选基准，未见独立第三方验证；涌现能力以团队展示示例和自设基准（IntelligentBench）为依据。

[原文](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)
