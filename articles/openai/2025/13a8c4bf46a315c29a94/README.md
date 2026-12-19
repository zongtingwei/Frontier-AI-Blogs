# BrowseComp：测量 AI 浏览代理查找难寻信息能力的基准

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-10

博客介绍 OpenAI 开源的 BrowseComp 基准，含 1,266 道答案简短唯一、难找但易验证的问题，主题由训练人员依据个人兴趣创建。题目需通过三项难度检查：当时模型（GPT-4o 含/不含浏览、o1、早期 deep research 版本）无法解答、五个简单搜索首页无答案、他人十分钟内难以解决。验证中人类训练员在禁用 AI 助手、限时两小时的条件下仅解决 29.2% 的问题（其中 86.4% 与参考答案一致）。模型评测显示 GPT-4o 准确率 0.6%、加浏览后 1.9%、o1 为 9.9%，Deep Research 达 51.5%（该模型训练数据专门针对 BrowseComp 类任务）；Deep Research 每题 64 次采样后用 best-of-N 等聚合策略可再提升 15%–25%。

### 用途

可用于了解该基准的题目构建方法、难度设定标准与各模型准确率数据；研究者可在 OpenAI 的 simple evals GitHub 仓库获取基准并评估浏览代理的信息查找能力。

### 证据与限制

题目限定短答案、单一正确答案，博客承认其与开放式真实用户查询分布的相关性不明。评测时 GPT-4o（含浏览）、o1 等均为当时模型，结果反映当时能力，不代表当前产品表现。Deep Research 在含 BrowseComp 类任务的训练数据上训练，其成绩可能偏高。博客还要求不要在网上以明文或图片公开数据集示例，以防训练语料泄漏。

[原文](https://openai.com/index/browsecomp)
