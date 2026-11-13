# OpenAI 将 PyTorch 统一为主要深度学习框架

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-01-30

文章宣布 OpenAI 将主要深度学习框架统一为 PyTorch，以方便团队开发、共享优化后的模型实现，并提高 GPU 研究效率。官方报告，生成模型研究的迭代时间由数周缩短至数天；当时已发布支持 PyTorch 的 Spinning Up，并计划开放 blocksparse 内核绑定。团队仍可因特定技术需求使用其他框架。

### 用途

为研究团队评估框架统一、实现共享与迭代效率提供组织实践参考，也交代了相关教学资源和底层工具的迁移方向。

### 证据与限制

迭代效率提升属于官方内部经验，未提供受控比较；内核绑定在文中仍是开发计划，不能视为当时已完成发布。

[原文](https://openai.com/index/openai-pytorch)
