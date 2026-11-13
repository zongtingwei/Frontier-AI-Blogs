# GeneBench-Pro 案例报告：SV 掩蔽 Hi-C 环强度估计

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/369c32605e918a89f8d9caf8c9a19efb1f954df7e93692a9f62b197464d32d46.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-06-26

该报告介绍 GeneBench-Pro 的一个案例任务：给定来自真实实验的 chr8 上 24 个 20 kb Hi-C bin 的接触矩阵（含 40 kb 粗分辨率文件）、bin 注释及最小化提示，要求分析者在 bin (8,17) 的 20 kb 互作上估计 case 与 control 的环强度，即各条件重复间 log2(observed/expected) 均值及其差值。参考解法分三阶段：先掩蔽低 mappability bin（m<0.6，bins 10、11）和 case 特异的 SV stripe（bins 9–12 × 15–18），再拟合负二项 GLM 背景（重复截距、条件特异 GC 与距离衰减项、酶切位点项，固定离散度 α=1/18），最后在 20 kb 目标像素上打分。报告给出参考答案 case 1.8808、control −0.5186、delta 2.3993（容差 ±0.020），并用完整消融表展示各捷径的失败机制：原始计数对比得 3.4160，不掩 SV 得 2.1892，合并 GC 得 2.3066，合并距离衰减得 2.6705，用 40 kb 表面打分仅 0.9517。离散度敏感性检验（size 9–36）中最差字段误差为 0.0073。

### 用途

展示 Hi-C 环强度估计中背景建模的完整决策链：为何原始计数不可自归一化、低 mappability 与 SV stripe 需在背景拟合前掩蔽、GC 与距离衰减须按条件分开建模、定量须回到 20 kb 分辨率。消融表可用作分析流程设计或评测任务构建的对照参考，附带的诊断代码（statsmodels GLM、残差斜率检验）可直接复用。

### 证据与限制

报告称数据来自真实实验，但数据生成过程按模拟设定描述（负二项采样、构造性伪影与真环增益均为已知参数）；参考解、容差与固定离散度为该基准的约定，并非通用方法默认设置。结论限于本案例的单个目标互作与合成伪影结构，不构成对其他 Hi-C 数据集或方法的普适评测。

[原文](https://cdn.openai.com/pdf/genebench-pro/chromatin-loop-strength-structural-variant-mapping-artifact-masking.pdf)
