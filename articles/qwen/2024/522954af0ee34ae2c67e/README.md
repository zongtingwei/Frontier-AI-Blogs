# Qwen2：多尺寸、多语言与长上下文模型系列

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-07

Qwen2 从 Qwen1.5 演进而来，发布 0.5B、1.5B、7B、57B-A14B 和 72B 五种规模的基础与指令模型，并在英语和中文之外加入 27 种语言训练数据。博客介绍了全系列采用 GQA、部分模型支持最高 128K 上下文，以及通过 YARN 或 Dual Chunk Attention 扩展长上下文；Qwen2-72B-Instruct 在博客列出的 16 项基准和多语言评测中表现出较强能力。模型已开放到 Hugging Face 和 ModelScope，除 Qwen2-72B 及其指令模型继续使用 Qianwen License 外，其他规模采用 Apache 2.0。

### 用途

可用于多语言文本生成、代码与数学任务、长文档信息抽取，以及基于 Hugging Face、ModelScope 和社区框架的微调、量化、部署与本地运行。

### 证据与限制

性能和安全结论来自博客自报的基准、人工评测及多语言有害回答测试，属于特定设置下的比较结果。128K 长上下文能力由 Needle in a Haystack 等测试支持，不能直接等同于所有长文档任务中的可靠理解；不同模型的上下文上限和许可证不同。

[原文](https://qwenlm.github.io/blog/qwen2)
