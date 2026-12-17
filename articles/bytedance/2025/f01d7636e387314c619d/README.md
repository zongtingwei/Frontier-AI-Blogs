# BAGEL：开源统一多模态理解与生成模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-28

博客介绍 Seed 团队开源的 BAGEL：总参数14B、激活参数7B，采用MoT架构，以交错文本、图像、视频和网页数据预训练，统一支持理解、生成、编辑、风格迁移与导航。团队将能力涌现概括为约1.5T tokens出现基础生成、2.5T至3.5T tokens出现传统编辑、3.5T tokens后集中出现复杂控制与推理；官方报告GenEval总分88%，加入CoT后IntelligentBench由44.9升至55.3。博客当时称权重、代码和演示平台已开放。

### 用途

适合研究统一多模态模型的MoT架构、交错数据扩展、CoT对推理型生成与编辑的作用，并可参考其分阶段能力观察和基准组合。

### 证据与限制

榜单分数和“涌现”阶段均来自团队实验，其中复杂智能编辑仍缺乏成熟评测策略，部分结论依赖团队新设基准；比较只覆盖文中所列模型与设置，不能外推为全面领先或证明数据扩展与能力提升的普遍因果关系。

[原文](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)
