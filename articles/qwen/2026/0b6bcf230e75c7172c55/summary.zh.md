---
article_id: 0b6bcf230e75c7172c55
source_content_hash: e08855c89e4ec6c696f6f11a47bf868151a959504fb0599bd005ef9dbfe432da
generated_at: '2026-11-16T15:42:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e08855c89e4ec6c696f6
source_anchor: 'achieves the highest overall average (58.71),

  surpassing GPT-5.4 (58.25)'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:36+00:00'
  source_content_hash: e08855c89e4ec6c696f6f11a47bf868151a959504fb0599bd005ef9dbfe432da
  reading_scope: full_text
---

# Qwen-AgentWorld 技术报告：面向通用 Agent 的语言世界模型

报告介绍 Qwen-AgentWorld 系列（35B-A3B 与 397B-A17B），报告称其为首批可模拟 7 类 Agent 环境（MCP、Search、Terminal、SWE、Android、Web、OS）的语言世界模型，GUI 域用可访问性树和 UI 视图层次而非像素表示。训练基于超过 1000 万条环境交互轨迹，采用三阶段流程“CPT 注入环境知识、SFT 激活下一状态预测推理、RL 以混合 rubric 与规则奖励提升保真度”，并配套信息论损失掩码、拒绝采样（10025 个候选查询保留 7094 条）等数据处理手段。评测方面构建 AgentWorldBench：由 5 个前沿模型在 9 个基准（如 Terminal-Bench 1.0 & 2.0、OSWorld-Verified）上的真实交互构成，共 2170 个样本，按 Format、Factuality、Consistency、Realism、Quality 五维 rubric 评分。主结果中 Qwen-AgentWorld-397B-A17B 总均分 58.71，高于 GPT-5.4 的 58.25，文本域领先明显（Terminal 57.73 vs 53.69），GUI 域排第五（59.69），落后于 Claude Opus 系列；Search 是所有模型最难的域（最高仅 37.82）。应用上报告验证两种范式：作为解耦的环境模拟器，用其模拟 4k OpenClaw 环境做 Sim RL 使 Claw-Eval 提升 +4.3，可控扰动使 MCPMark 提升 +12.3、WideSearch F1 Item 提升 +16.29，且全虚构搜索世界的可控 Sim RL（F1 Item 50.3%）超过真实搜索引擎训练（45.6%）；作为统一 Agent 基座模型，单轮无工具调用的 LWM RL 热身在 7 个基准上带来增益，其中训练中完全缺失的 Claw-Eval +11.3、QwenClawBench +9.7、BFCL v4 +9.0。分析还显示 RL 后环境预测准确率从 69.9% 升至 78.3%，但 Factuality 始终是最低维度。

**阅读价值：**可用于了解语言世界模型的完整训练配方（CPT→SFT→RL、损失掩码、奖励设计与防 reward hacking 措施）、LWM 评测基准的构建与评审协议，以及用世界模型做 Sim RL 环境扩展和 Agent 热身预训练的具体实验设置与效果数据。

**证据与限制：**评测依赖 LLM judge 的 rubric 打分，绝对分数受 judge 严格程度影响（报告测得不同 judge 分数系统性偏移，仅排名一致，Spearman ρ=0.92–0.99）；报告自述模型在 GUI 域不敌多模态预训练的前沿模型；Sim RL 增益依赖提供足够详细的初始状态，无控制指令时 Sim RL 几乎无效（Tool Decathlon 甚至从 32.4 降至 31.5）；下游基准成绩为报告方自报结果，部分基准（如 SWE-Bench Pro）经内部修改后评测。

[原文](https://arxiv.org/pdf/2606.24597)
