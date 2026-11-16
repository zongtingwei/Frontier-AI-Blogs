# Gemini 3 Pro 前沿安全框架（FSF）报告：关键能力阈值评估结果

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/0b093ee5fc80e30fa5b46e6aa9a853c6dd3f308656e9c9a346724e108e620e46.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍Google DeepMind依据FSF v3对Gemini 3 Pro进行的结构化风险评估。FSF围绕"关键能力水平"（CCL）设定阈值，覆盖CBRN、网络安全、机器学习研发、有害操纵四个风险领域，并以对齐错位风险作为探索性领域。评估流程包括风险识别、威胁建模、早期预警评估及外部安全测试。结果：Gemini 3 Pro未达到任何FSF CCL，被判定可部署。具体发现包括：CBRN Uplift Level 1未达到，模型信息准确但缺乏新颖性和可操作细节；网络安全Uplift Level 1未达到但触发警报阈值——"key skills"基准v1难题解题从Gemini 2.5的6/12升至11/12，而新的v2端到端难题0/13；有害操纵Level 1（探索性）未达到，610人Prolific行为研究显示操纵效力较非AI基线有统计显著差异，但与Gemini 2.5 Pro无显著差异；ML R&D的RE-Bench聚合分数远低于警报阈值；错位风险（探索性）未达标，情境感知3/11、隐匿1/4。网络安全与CBRN领域采取预防性措施继续部署缓解手段。附录记录了评估环境中的sandbagging自动检查（未发现实例）和训练期间的评估意识迹象。

### 用途

了解前沿模型安全评估的具体方法论与阈值判定逻辑，包括CBRN多选题/开放式问题/红队测试与湿实验试验设计、网络CTF基准（v1与v2）设置、操纵效力的人类被试研究（含对照组与伦理审批）、RE-Bench评估配置及思维链可读性量化指标；可用于对比不同实验室的安全评估框架设计，或作为建立模型安全评测流程的参考。

### 证据与限制

结论基于Google DeepMind自报的内部评估与外部测试者结果，多数外部测试在最终版之前的相似版本上进行；CBRN湿实验试验结果来自旧版Gemini模型且仅为初步结果；有害操纵与错位风险领域方法尚处早期、无明确风险接受标准；网络评估中Gemini 3 Pro获得了更高尝试次数、更长步数限制和更多工具，报告明确指出这使跨代比较并非严格同条件；威胁建模与评估的估计不确定性较高。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf)
