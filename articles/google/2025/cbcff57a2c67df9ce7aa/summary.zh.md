---
article_id: cbcff57a2c67df9ce7aa
source_content_hash: 5bd68f3302287b67878c4494cae80bf01be8cc3b6ac6decf3ae5f45333850189
generated_at: '2026-11-19T05:31:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5bd68f3302287b67878c
source_anchor: 'Open X-Embodiment: Robotic Learning Datasets and RT-X Models'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:34+00:00'
  source_content_hash: 5bd68f3302287b67878c4494cae80bf01be8cc3b6ac6decf3ae5f45333850189
  reading_scope: full_text
---

# Open X-Embodiment：机器人学习数据集与 RT-X 模型技术报告

该报告介绍 Open X-Embodiment（OXE）协作项目：由 21 个机构汇聚 60 个数据集，构成包含 100 万条以上真实机器人轨迹、覆盖 22 种机器人本体（含 Franka、xArm、Google Robot、WidowX、四足机器人等）的标准化数据集，统一采用 RLDS/tfrecord 格式，报告称其演示 527 种技能（160266 个任务）。模型方面，报告基于 RT-1（35M 参数 Transformer 策略）与 RT-2（视觉-语言-动作模型，将动作表示为文本 token）训练 RT-X：RT-1-X 在 9 种机械臂的机器人数据混合上训练，RT-2-X（55B，基于 PaLI-X）与视觉-语言数据约一比一共同微调。评测共 3600 次真实机器人试验、涉及 6 种机器人。关键结果：在小数据域上 RT-1-X 在 5 个数据集中的 4 个优于各数据集原始方法，报告称平均成功率高出约 50%；在大数据域（Bridge、RT-1 数据）上 RT-1-X 因欠拟合表现不及单数据集训练的 RT-1，而 RT-2-X 优于两者；在 emergent skills 评测中 RT-2-X（75.8%）约为 RT-2（27.3%）的 3 倍。消融显示网络预训练、模型容量（55B vs 5B）与图像历史输入对泛化至关重要。

**阅读价值：**可为机器人学习研究者提供跨本体（X-embodiment）数据格式参照、RT-1-X/RT-2-X 预训练 checkpoint 与训练配方，并作为评估多机器人数据混合收益（正迁移）的实证基线；报告中的消融表可用于判断模型容量、Web 预训练和数据组成对泛化的影响。

**证据与限制：**结果限于机械臂操作任务与报告所用评测设置（如 WidowX、Google Robot），未覆盖感知与执行模态差异很大的机器人，也未研究对新机器人本体的泛化；RT-1-X 在大数据域欠拟合说明小容量模型不总能从多本体数据获益；正迁移结论依赖该报告的对比基线与数据混合，不能推广为普遍规律。

[原文](https://arxiv.org/pdf/2310.08864)
