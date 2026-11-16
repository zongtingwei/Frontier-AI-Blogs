# Qwen3 Embedding 系列：文本嵌入与重排序模型开源

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-05

博客发布 Qwen3 Embedding 系列，基于 Qwen3 基座，含 0.6B/4B/8B 三档嵌入模型（32K 序列长度、支持 MRL 自定义维度与指令）和三档重排序模型，以 Apache 2.0 许可在 Hugging Face 和 ModelScope 开源。架构上嵌入模型用双编码器（取最后 [EOS] token 隐状态），重排序模型用交叉编码器。训练采用三阶段流程：弱监督对比预训练、高质量标注数据监督训练、模型合并；官方报告 8B 嵌入模型在 MTEB 多语言榜单排名第一（2025 年 6 月 5 日，70.58 分）。

### 用途

适合构建多语言检索与重排序流程：0.6B 到 8B 的多档规模可按效率与效果权衡组合，指令感知与 MRL 支持便于任务定制；训练框架（多阶段 + 合成弱监督数据）可供嵌入模型训练参考。

### 证据与限制

排名与分数为官方自报，重排序分数基于 Qwen3-Embedding-0.6B 检索的 top-100 候选；实际部署效果因场景而异，需自行验证。

[原文](https://qwenlm.github.io/blog/qwen3-embedding)
