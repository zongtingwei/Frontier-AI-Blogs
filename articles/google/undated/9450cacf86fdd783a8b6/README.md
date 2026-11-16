# 大型神经网络训练的碳排放与能耗技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/89b7f0b905caffc9d43f2dcbdd08c517bcfc02ab963417f7e9facf8b35b876b3.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告由Google与UC Berkeley研究者撰写，测算了T5、Meena、GShard、Switch Transformer、GPT-3等大型NLP模型的训练能耗与CO2e排放。Google模型基于实测系统功率、训练时长、数据center PUE及当地电网碳强度计算；GPT-3数据由OpenAI提供，采用美国平均碳强度。关键结果：T5（11B参数）训练耗电86 MWh、排放47 tCO2e；GPT-3（175B）耗电1287 MWh、排放552 tCO2e；稀疏MoE模型GShard-600B仅24 MWh、4.3 net tCO2e，比稠密GPT-3能耗低约55X、净CO2e低约130X。报告还修正了此前Evolved Transformer神经架构搜索（NAS）284 tCO2e的估计，指出其误将小规模proxy任务当作全尺寸任务，实际排放仅3.2 tCO2e，相差88X。报告提出三项建议：论文应明确报告能耗与CO2e、将能效纳入评测标准、公布训练所用处理器数量与时长，并与MLPerf合作纳入能耗指标。

### 用途

提供训练碳足迹的简化计算公式（训练时长×处理器数×平均功率×PUE，乘以电网CO2e/KWh），并列出TPU v2/v3、P100、V100的实测平均系统功率，可用于估算自己训练任务的能耗与排放；同时说明选择稀疏模型、能效数据center与清洁能源地区可将碳足迹降低约100–1000X，以及评估NAS成本时需注意proxy任务等细节。

### 证据与限制

报告评估的是Google（及OpenAI提供数据的GPT-3）具体训练运行的实测或合作方提供数据，不覆盖硬件制造与回收的碳成本，也不涉及边缘设备推理；CO2e受数据center位置、电网构成和清洁能源采购核算方式影响很大，数值难以外推到其他组织；GPT-3部分依赖NVIDIA建议的10000块V100等假设；部分2020年数据中心数据当时尚待最终验证；NAS成本修正仅针对Evolved Transformer一例。

[原文](https://arxiv.org/pdf/2104.10350)
