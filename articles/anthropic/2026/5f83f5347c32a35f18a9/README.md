# 利用 Claude 发现密码算法的数学弱点

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-28

文章报告，研究人员借助 Claude Mythos Preview 改进了后量子签名候选方案 HAWK 的密钥恢复攻击，并发现针对七轮 AES 的新攻击方法。前者利用格中的特殊对称性降低攻击复杂度，后者借助称为 Möbius Bridge 的方法，将既有攻击速度提升约200至800倍。两项研究各耗费约10万美元 API 成本，模型承担大量探索工作，但人工验证仍需显著投入；团队同时推出 CryptanalysisBench。

### 用途

为 AI 辅助密码分析提供研究流程参考，展示文献检索、数学推理、计算验证与人工审查的协作方式，并凸显验证能力可能成为研究瓶颈。

### 证据与限制

HAWK 攻击仍为指数复杂度，较大密钥仍难以实际攻击，且不推广至其他格密码方案；AES 结果仅针对七轮简化版本，并依赖不切实际的大量选择明文。文章明确两项结果不要求生产系统调整，也未攻破完整 AES。

[原文](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)
