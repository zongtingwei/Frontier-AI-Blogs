# GPT‑6.2 Astra 用 AI 重建冷冻电镜分子结构并发布 CryoAnalysisBench

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

博客介绍 OpenAI 与 Ligo Biosciences 合作推出 CryoAnalysisBench，含 100 个任务，覆盖密度图重建、原子模型构建、局部分辨率提升及端到端流程。GPT‑6.2 Astra 可从原始显微电影自主重建密度图并据序列构建原子模型，不依赖 RELION 或 Coot 而自行编写 GPU 分析软件；在三个标准样品上半图分辨率与已提交结构相差 0.1 Å 以内（apoferritin 1.50 Å、β-galactosidase 1.76 Å、20S 蛋白酶体 2.03 Å），部分任务数小时内完成。模型构建方面，超过 80% 复合物的骨架与专家结构匹配（Cα lDDT ≥ 0.85）。

### 用途

可用于了解 AI agent 在冷冻电镜分析中的当前能力边界、基准任务设计与评测方法，以及失败案例（早期决策影响后续分析）的说明，为结构生物学流程自动化评估提供参考。

### 证据与限制

结果基于博客官方报告的基准测试，Astra 主要在较简单复合物上达到接近专家水平；分辨率、lDDT 等数字为该团队自报，非独立同行评审验证；失败案例显示性能尚不完全可靠，不代表可替代专家判断。

[原文](https://openai.com/index/reconstructing-molecular-structures-with-ai)
