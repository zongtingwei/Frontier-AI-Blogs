# Neural GPU 的扩展与局限

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-11-02

文章通过精心设计训练课程和扩大模型规模，扩展 Neural GPU 可学习的算法任务；扩大规模还需要节省内存的实现。作者报告，模型可学习十进制算术并泛化到更长数字，也能处理含运算优先级的长表达式，但后者仅在二进制表示下取得不完全准确的结果。即使常规长数乘法接近全对，模型仍会在大量前导零等高度对称的非典型输入上失败。

### 用途

为算法学习研究提供训练策略，也提示评测应加入特殊结构输入，不能只检查随机样本上的长度泛化。

### 证据与限制

文中的任意长度泛化表述不等于所有输入均正确；摘要明确给出反例，且未提供完整测试分布和误差统计。

[原文](https://openai.com/index/extensions-and-limitations-of-the-neural-gpu)
