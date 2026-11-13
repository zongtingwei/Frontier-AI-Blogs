---
article_id: b6c56fcb8916fed7f9a2
source_content_hash: a515ce45d23416d3cb68e5414cb15adfa9bc2ec7ebf991be23e5edd079e9d8da
generated_at: '2026-11-13T14:56:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a515ce45d23416d3cb68
source_anchor: to conduct superconducting-qubit measurements end to end, controlling
  live laboratory hardware, interpreting the resulting data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:57+00:00'
  source_content_hash: a515ce45d23416d3cb68e5414cb15adfa9bc2ec7ebf991be23e5edd079e9d8da
---

# 案例研究：智能体自主校准超导量子比特（MIT EQuS × OpenAI 技术报告）

报告介绍 MIT 工程量子系统组（EQuS）与 OpenAI 合作的智能体校准实验：由 GPT-5.6 Sol（Ultra 推理档）驱动的通用智能体通过 Codex app 和一个自研 Jupyter MCP 接入实验室编排软件，控制稀释制冷机中的实时硬件，对一块从未测过的六量子比特芯片（四个固定频率、两个可调频率）执行端到端测量。智能体成功发现全部六个谐振器（约 7.29–7.75 GHz）并确定读出功率，完成 40 项固定频率量子比特目标测量，人工仅干预 4 次；首个量子比特的 T1 为 32.1±1.8 μs、T2 约 59–60 μs、有效温度约 53 mK。可调量子比特测量信噪比差，智能体需较多研究者指导；其在无人提示下监控了一整夜 12 小时、约 200 次测量的自动相干性扫描循环。报告指出智能体在高信噪比场景表现好，但缺乏实验直觉、耗时更长，多量子比特耦合校准和长期漂移诊断仍是开放挑战。

**阅读价值：**展示了在真实实验硬件上运行通用智能体做量子比特校准的完整工作流与失败模式；报告详细描述的“测量技能”（skill）设计——包含模板代码、前置校准、常见失败物理原因与成败示例图——可作为构建实验室智能体系统的可复用经验，帮助研究者判断智能体校准在哪些场景可落地。

**证据与限制：**所用芯片是用于基准测试的简单设计，测量均为领域内标准流程，远比新型多量子比特实验的校准简单；结果基于单块芯片和少量运行，属于早期演示性质。智能体偶有错误判断（如错误接受低可见度拟合），报告承认智能体耗时超过有经验研究者，且测量物理采集为串行速率瓶颈；文中未声称智能体达到或超越人类专家水平。

[原文](https://cdn.openai.com/pdf/case-study-agentic-calibration-of-superconducting-qubits.pdf)
