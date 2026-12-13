# Claude 揭开 NIST ECDSA 椭圆曲线种子来源之谜

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-16

博客介绍 Anthropic 员工在 2026 年 10 月借助内部研究模型，让 Claude 在不到半小时内查明 NIST P-192、P-224、P-256、P-384、P-521 的 seed 并非此前传闻的短语哈希，而是用 Unix 时间戳初始化的 C 库 lrand48 伪随机数生成器输出，例如 P-256 对应第 1,842 次迭代候选。官方报告还称 Claude 通过 lrand48 顶位清零特征与 LLL 格基约简恢复截断状态，并解释了 P-192 及部分 ANSI X9.62 示例曲线基点来自 FreeLIP 随机数生成器。

### 用途

了解 ECDSA 标准曲线 seed 长达二十多年来源疑问的最终答案，以及用弱 PRNG 输出特征和格基约简恢复 PRNG 内部状态的具体技术方法；博客附有可复现 seed 与部分基点的 CC0 公共领域代码。

### 证据与限制

官方称此发现不构成密码学破解或曲线弱点，且属事后解释而非新攻击；B-163 二元曲线 seed 及 P-224、P-256、P-384、P-521 的基点来源仍未解释，部分被跳过的候选曲线的筛选标准也不明。

[原文](https://www.anthropic.com/research/ecdsa-curve-origins)
