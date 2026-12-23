# FrontierScience：评测AI科研能力的物理化学生物新基准

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-16

OpenAI介绍FrontierScience基准，包含超过700道文本题（金集160题），覆盖物理、化学和生物。Olympiad分集由42位国际奖牌得主或国家队教练出题，共109枚奖牌，含100道短答案题；Research分集由45位博士级科学家设计，含60道按10分评分细则打分的多步研究子任务，模型得分至少7/10才算正确。初始评测中GPT-5.2在Olympiad得77%、Research得25%，Gemini 3 Pro在Olympiad得76%。

### 用途

了解评测专家级科学推理能力的方法与评分架构；研究者可使用开源的Olympiad金集100题和Research金集60题复现评测、对比模型表现，并通过失败分析定位推理、逻辑、计算及小众概念上的不足。

### 证据与限制

评分为模型（GPT-5）自动评分而非专家人工逐题批改；任务经过对OpenAI内部模型的筛选，可能偏向不利于这些模型；长任务使用多细则评分客观性低于检查最终答案。基准未覆盖生成真正新假设、视频等多模态及与真实实验系统交互的能力。文中评测数字为官方自报结果。

[原文](https://openai.com/index/frontierscience)
