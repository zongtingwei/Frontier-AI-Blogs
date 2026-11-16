---
article_id: 05c5b7289dcf83540a82
source_content_hash: f806359acf0e2e4f35602f0ec72510ad65aba185dad932e7debe3931902d1308
generated_at: '2026-11-16T15:43:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f806359acf0e2e4f3560
source_anchor: Our goal is to develop an instructable agent that can accomplish
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:45+00:00'
  source_content_hash: f806359acf0e2e4f35602f0ec72510ad65aba185dad932e7debe3931902d1308
  reading_scope: full_text
---

# SIMA 技术报告：跨多个模拟3D世界的可指令具身智能体

Google DeepMind 的 SIMA 报告介绍了一个跨多种模拟3D环境遵循自由语言指令的智能体。其界面与人类一致：输入为屏幕图像观察与语言指令，输出为键盘鼠标动作，不访问内部游戏状态、奖励或其他特权信息。环境组合包含 Goat Simulator 3、No Man's Sky、Satisfactory、Teardown、Valheim 等商业游戏，以及 Playhouse、WorldLab、ProcTHOR 和新建的 Construction Lab 研究环境。训练以行为克隆为主，智能体整合预训练的 SPARC 图像-文本编码器与 Phenaki 视频编码器，用 Transformer-XL 构建状态表示，推理时使用 Classifier-Free Guidance 增强语言条件性。评估覆盖7个环境共1,485个任务、9类技能，采用真值判定、OCR 和人类评审（每视频约5名评审）。结果显示跨环境训练的 SIMA 相对环境专用智能体平均提升67%，各环境置换检验 p 值在0.0002至0.036之间；无语言消融表现显著更差（均 p<0.001）；零样本迁移在未见环境中达到非平凡性能。在 No Man's Sky 子集任务上，人类专家成功率60%，SIMA 为34%，无语言基线为11%。

**阅读价值：**提供了在多个真实商业游戏与自建研究环境中，用统一人类接口（像素+语言到键鼠动作）训练通用具身智能体的完整方法：数据收集协议、架构细节、评估框架（真值、OCR、人类评审）与消融实验设计，可作为具身/游戏智能体研究和评估方法设计的参考。

**证据与限制：**报告为初期结果：智能体主要处理约10秒内可完成的短时程任务；定量评估仅覆盖10余个环境中的7个；动作对数概率与静态视觉评估不能可靠预测长任务表现；人类评审存在主观性，100%成功率可能不可达；部分预训练编码器在留出环境上有微调，除 Goat Simulator 3 外零样本结果可能受混淆。结果限于模拟环境，不涉及真实机器人部署。

[原文](https://arxiv.org/pdf/2404.10179)
