---
article_id: df3a2fb63c3e425bcc87
source_content_hash: ae1dc61d64c3aacb84861e1439696dc6959c465b615f37e827e180186bbc9501
generated_at: '2026-12-11T03:19:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ae1dc61d64c3aacb8486
source_anchor: 'UI-TARS-2 Technical Report: Advancing GUI Agent'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:03+00:00'
  source_content_hash: ae1dc61d64c3aacb84861e1439696dc6959c465b615f37e827e180186bbc9501
  reading_scope: full_text
---

# UI-TARS-2 技术报告：多轮强化学习驱动的 GUI 智能体

报告介绍字节跳动 Seed 的 UI-TARS-2，一个以 GUI 为中心的原生智能体模型，架构为 532M 视觉编码器加 23B 激活参数（230B 总参数）的 MoE LLM，从 Seed-thinking-1.6 预训练检查点初始化。训练方法包含四个支柱：数据飞轮（CT、SFT、RFT 与多轮 RL 迭代，采用原地出声思考标注和在线交互式标注）、稳定化多轮 PPO 框架（含 Decoupled GAE、Length-Adaptive GAE、价值预训练、非对称裁剪）、融合文件系统与终端的混合 GUI 环境及 GUI-SDK 扩展、支持大规模 rollout 的统一沙箱平台；并通过参数插值合并 GUI-Browsing、GUI-General、Game、GUI-SDK 等垂直智能体。评测上，模型在 Online-Mind2Web 达 88.2、OSWorld 47.5、WindowsAgentArena 50.6、AndroidWorld 73.3，超过 UI-TARS-1.5 及 Claude、OpenAI 等基线；接入 GUI-SDK 后 Terminal Bench 45.3、SWE-Bench Verified 68.7、BrowseComp-zh 50.5、BrowseComp-en 29.6。游戏方面，15 局内测游戏集的平均归一化得分为 59.8（约为人类水平 60%），LMGame-Bench 上与前沿专有模型具竞争力（如 Candy Crush 163.2 高于 o3 的 106.0）。报告还分析了训练熵上升、思考长度变化、VLM 作为验证器可行（ORM F1 83.8）、推理时步数扩展和 W4A8 量化（生成速率 29.6→47 tokens/s，OSWorld 47.5→44.4）等现象。

**阅读价值：**为构建多轮 RL 智能体提供了可复用的工程与训练方案参考：数据飞轮的冷启动与迭代数据流设计、异步有状态 rollout 与流式部分填充训练池、PPO 稳定化技巧（价值预训练、长度自适应 GAE）、垂直模型参数插值合并、以及混合接口 RL 与量化的部署权衡，均可供智能体训练与基础设施设计借鉴；报告中的训练动态分析（熵、交互轮数、奖励）对调试大规模智能体 RL 有直接参考价值。

**证据与限制：**结果均为报告方自报的基准分数，比较依赖各基线的评测设置（如部分结果标注†表示使用扩展 GUI-SDK 动作空间）；15 Games Collection 为自建内测集，得分按人类参考归一化，LMGame-Bench 成绩为三次运行取均值±标准差，两套游戏评测口径不同；ORM 存在较高假阳性率，作者报告未观察到明显奖励作弊但依赖人工抽查；Tetris、Sokoban 等长程规划任务表现较弱；OSWorld 量化后精度下降，效率与精度存在权衡；全部结果截至报告发布时（2025 年 9 月 arXiv v2）。

[原文](https://arxiv.org/pdf/2509.02544)
