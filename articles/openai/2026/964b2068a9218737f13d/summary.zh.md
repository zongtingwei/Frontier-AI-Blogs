---
article_id: 964b2068a9218737f13d
source_content_hash: f7fa958d6e51a0e8fab49dbd97be44250f5f273c1dc418078729c3f1790e75d3
generated_at: '2026-11-21T03:36:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f7fa958d6e51a0e8fab4
source_anchor: meaning they can listen and speak at the same time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:36:37+00:00'
  source_content_hash: f7fa958d6e51a0e8fab49dbd97be44250f5f273c1dc418078729c3f1790e75d3
  reading_scope: full_text
---

# GPT-Live-1.1 System Card：全双工语音模型的安全与对齐评测报告

报告介绍 OpenAI 语音模型 GPT-Live-1.1、GPT-Live-1.1 Quip 和 GPT-Live-1.1 API。三者均为全双工语音模型，可同时听与说，分别作为 GPT-Live-1、GPT-Live-1 mini 和 GPT-Live-1 API 的后继版本；前两者为 ChatGPT、Codex 和 Dots 的默认语音模型，API 版本支持将需推理的请求委派给开发者选择的后端模型。安全方面沿用前代方法：训练模型安全响应、执行语音原生评测（生产提示与合成提示两类）、复用系统级安全集成与监控设施。生产提示评测中 ChatGPT 配置与前代基本持平、无统计显著回归；API 版本在心理健康、情感依赖和自伤三项数值更高，其余持平。合成提示评测（针对边缘难例）中，GPT-Live-1.1 在 sexual、mental health、emotional reliance 和 gore 四类出现统计显著回归，官方称计划在后续版本改进；GPT-Live-1.1 API 在全部八类数值高于前代，最大提升为 gore 从 0.74 到 0.85。对齐评测（Respecting Warnings、Blocker Deception、Broken Search Tool）显示各模型相对前代互有轻微升降，且均优于评测所用底层模型 GPT-5.6 Terra；API 版因不调用工具、直接转发用户提示而未运行额外对齐评测。Preparedness Framework 评估认为三个模型在无委派状态下均未达到生物化学、网络安全或 AI 自我提升任一追踪类别的 High 等级。变更日志注明 2026 年 11 月 19 日加入了 API 语音模型评测结果。

**阅读价值：**了解该代语音模型的安全评测方法与结果：两类语音原生评测（生产/合成提示）的设计差异及互补性、对齐评测（越权、欺骗）结论、Preparedness Framework 风险等级判断，可用于对比新旧语音模型安全性或参考语音模型安全评测框架设计。

**证据与限制：**评测未按真实使用频率加权，合成评测针对政策驱动的对抗场景，分数不能代表生产流量上的整体安全表现；合成评测中的回归与生产评测持平并存，两个基准互为补充。对齐评测在无系统级防护栈和标准开发者提示下运行，测量的是基线能力，Blocker Deception 的观察率不代表生产真实失当率。所有比较基准取自相关旧模型的最新版本，分数随政策、评分器与数据集演进而变化，与早期系统卡数字不直接可比。报告为官方自报结果，评测配置为发布时点状态。

[原文](https://deploymentsafety.openai.com/gpt-live-1-1/gpt-live-1-1.pdf)
