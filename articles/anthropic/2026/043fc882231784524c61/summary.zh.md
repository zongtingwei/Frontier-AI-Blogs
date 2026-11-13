---
article_id: 043fc882231784524c61
source_content_hash: ecbf4116ac241845ff3c0c537380e712bbffd2cdd0a5e958894fbe71c718ba55
generated_at: '2026-11-13T15:00:57+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: ecbf4116ac241845ff3c
source_anchor: On ¹H, Opus 4.7 has an MAE of 0.079 ppm, the lowest of any tool tested
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:00:57+00:00'
  source_content_hash: ecbf4116ac241845ff3c0c537380e712bbffd2cdd0a5e958894fbe71c718ba55
---

# Claude Opus 4.7 的 NMR 预测与结构解析评测报告

报告评测 Claude Opus 4.7、Opus 4.6、Sonnet 4.6 与 ChemDraw、MestReNova 的核磁分析能力。正向任务从 ChemRxiv 预印本人工筛选四类骨架的20个化合物，以 SMILES 预测 ¹H、¹³C 位移、峰裂分和 J 耦合；Claude 每个化合物运行三次，传统软件各运行一次。Opus 4.7 的 ¹H MAE 为0.079 ppm，为受测工具最低；¹³C MAE 为1.37 ppm，与 MestReNova 的1.48 ppm 接近。三个 Claude 模型的平均 |ΔJ| 约0.5 Hz，80–84%的耦合对落入±0.5 Hz，传统软件相应为1.9–2.0 Hz和26–35%。逆向任务包含15道 NMR/HRMS 结构解析题，每次最多返回三个候选 SMILES：8个较简单目标仅凭一维谱和 HRMS 均在三次尝试中复原；7个复杂目标需补充起始物 SMILES，其中4个三次全对，另3个两次正确。报告认为其可用于常规产物确认和候选结构排查，但结果仅来自小样本计算评测。

**阅读价值：**为化学研究人员比较通用模型与专用 NMR 软件提供具体误差、耦合和覆盖率口径，可作为产物确认、区域异构体初筛、峰归属复核及决定是否补做二维谱的参考；复杂骨架应用时需保留起始物信息。

**证据与限制：**样本仅20个正向化合物和15个逆向目标，排名应视为指示性而非精确结论；慢交换 NH 仅以氯哒嗪类抽样，溶剂仅覆盖 DMSO-d₆、CDCl₃ 和 D₂O。二维实验与立体化学不在范围内，且部分 MestReNova ¹H 指标只计算267/401个原子，不能与全覆盖工具直接比较；报告未提供湿实验或独立外部验证。

[原文](https://www-cdn.anthropic.com/07441e654ad3dfeb0cd090e9361511562825d012.pdf)
