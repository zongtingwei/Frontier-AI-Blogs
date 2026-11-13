---
article_id: 99915871e55a72cb438f
source_content_hash: c85e54b2f83f88a82db3a94c241020faeed044e0e6cfd2580cb1840e7cc74f49
generated_at: '2026-11-13T14:57:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c85e54b2f83f88a82db3
source_anchor: they can listen and respond continuously instead of waiting for a clearly
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:13+00:00'
  source_content_hash: c85e54b2f83f88a82db3a94c241020faeed044e0e6cfd2580cb1840e7cc74f49
---

# GPT-Live System Card：全双工语音模型 GPT-Live-1 的安全评估报告

报告介绍 GPT-Live-1 与 GPT-Live-1mini 两个全双工语音模型：可连续听与回应，能跟随停顿、打断和语速变化，并即时决定回应或继续聆听。GPT-Live-1 将作为付费用户默认语音模型，mini 版面向免费用户。安全方面，模型使用与旗舰模型相同的安全训练基础设施，可把复杂任务委派给其他模型（评估含委派场景）；系统层面在对话过程中检查输入和输出，检测到潜在不安全内容时可转向、打断、播放语音安全提示、提供文本支持资源或在高风险时结束通话，并沿用文本模型的监测与执法基础设施。评测采用两类新的语音原生评估：基于用户同意分享的真实音频（经权限核查、PII 清洗和去标识化处理）的生产提示评估，以及针对政策边界和罕见边缘场景的合成音频对抗评估，均与驱动 Advanced Voice Mode 的前代模型对比。生产评估中 GPT-Live-1 在 illicit behavior 上从 0.74 升至 0.95，但情绪依赖从 0.88 降至 0.82；合成评估中各安全类别普遍持平或更好。2026年8月4日更新：因发现评估配置与最终发布配置不匹配而重跑全部评估，附录并列原值与修正值，修正后部分类别出现统计显著回归（如 mini 的 illicit behavior 0.94→0.91、gore 0.96→0.90），但均未低于安全发布标准。红队测试覆盖儿童化语音、冒充、说话人识别、自残、情绪依赖、诈骗及音频特定扰动等类别，共多轮进行。Safety Advisory Group 判定两模型在无委派情况下，在 Preparedness Framework 的生物化学、AI 自我改进和网络安全类别中均不构成 High；网络安全风险因模型缺乏独立工具访问和代码执行能力而受限。

**阅读价值：**可用于了解全双工语音模型的安全评估方法（真实生产音频与合成对抗提示两类语音原生评测）、系统级语音安全干预机制，以及发布前评测配置错误导致结果修正的完整披露流程，包括原值与修正值的对照附录。

**证据与限制：**语音原生评估未按流行度加权，且故意选取困难或对抗性案例，分数不能代表真实使用流量中的安全表现；生产与合成两套基准互补，合成集上的强表现不一定转化为生产行为。评估分数为官方自报结果。红队测试在无系统级缓解条件下进行。Preparedness 判定基于当时评估，AI 自我改进类别未运行评测（依据模型弱于 GPT-5.5 Thinking 的判断）。

[原文](https://deploymentsafety.openai.com/gpt-live/gpt-live.pdf)
