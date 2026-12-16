---
article_id: 0c77ff5e2b269a81b0d4
source_content_hash: 532d99a87b3b3f3638517f9afe8618edab0134ffc6661018c980160ca291adad
generated_at: '2026-12-16T03:45:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 532d99a87b3b3f363851
source_anchor: 'design three electronic devices: a speakerphone, a voice-assistant
  hub, and a handheld virtual pet'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:52+00:00'
  source_content_hash: 532d99a87b3b3f3638517f9afe8618edab0134ffc6661018c980160ca291adad
  reading_scope: full_text
---

# Claude Fable 5.2 真实电子硬件设计测试：从电路板到原型

Anthropic 与 Diode Computers 合作，让 Claude Fable 5.2 在极少提示下完成三件设备（USB speakerphone、语音助手 hub、掌上虚拟宠物）的设计：包括原理图、PCB 元件布局与布线、3D 打印外壳、固件和物料清单，Diode 按其指令组装，三件原型均可运行，speakerphone 使用数周后仍正常。官方报告指出与早期模型相比，Fable 5.2 在几何推理和布线方面显著进步：Diode PCB Gym 得分 69%（Fable 5 为 25%），BenchCAD 2.1 得分 83.5%。Claude 还能自主修正设计，例如重新分配芯片引脚、删除重布走线，并自行运行 DFM 与元件供应检查。

**阅读价值：**了解当前 Claude 模型在 PCB 布局、布线、外壳建模、固件编写和制造约束检查等端到端电子设计流程中的实际能力边界，以及 PCB Gym、BenchCAD 2.1 等可参考的基准分数。

**证据与限制：**三件设备均为早期原型，未经电气验证、天线调校、热测试或商业认证，也未针对量产设计；Claude 未连接测试设备或制造机器，原型由 Diode 工程师实际搭建和测试；长期耐用性未知。所有结果为厂商自报的单次合作测试，样本仅三件设备。

[原文](https://www.anthropic.com/research/claude-electronics-design)
