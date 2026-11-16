# Gemini 1.5 Pro：混合专家架构与百万 token 上下文预览

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-02-15

博客介绍采用混合专家架构的多模态 Gemini 1.5 Pro，官方称其以较少计算达到接近1.0 Ultra 的质量。标准上下文为12.8万 token，当时向部分开发者和企业提供百万 token 私有预览，千万 token 仅在研究中测试。官方报告其在87%的开发基准上超过1.0 Pro，并在最长百万 token 的“大海捞针”评测中以99%的比例找到嵌入文本，同时展示长文档、视频和代码分析。

### 用途

可参考其长文档检索、多模态分析和大型代码库理解案例，设计长上下文应用及相应评估任务，并理解混合专家架构的选择性激活机制。

### 证据与限制

结果来自官方模型评测和演示，不能等同于任意长文本推理的准确率；百万 token 当时属有限预览且延迟较高，千万 token 测试不代表产品可用容量。

[原文](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024)
