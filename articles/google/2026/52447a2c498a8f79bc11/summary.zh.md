---
article_id: 52447a2c498a8f79bc11
source_content_hash: 167167d1598879051fb613d8abb0b77929cb6d7e3cb0f8a2fd4eb8939e7c1221
generated_at: '2026-11-16T15:42:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 167167d1598879051fb6
source_anchor: WN3 is based on an encode-process-decode architecture and leverages
  the Functional Generative
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:34+00:00'
  source_content_hash: 167167d1598879051fb613d8abb0b77929cb6d7e3cb0f8a2fd4eb8939e7c1221
  reading_scope: full_text
---

# WeatherNext 3 技术报告：基于原始观测提升全球天气模型分辨率与性能

报告介绍 Google DeepMind 的全球概率天气预报模型 WeatherNext 3（WN3），它基于 encode-process-decode 架构与 Functional Generative Networks（FGN），在 WN2 基础上直接接入并预测原始观测数据。模型以 ERA5（1959 年起）、HRES-fc0-5 分析和 11 通道 0.1° 逐小时静止卫星拼接数据为输入，训练目标还包括卫星降水估计 PARDIG、NASA IMERG、热带气旋（IBTrACS）和地面站观测（METAR、Mesonet、ICOADS）；利用低延迟卫星数据实现每小时一次初始化，单层变量输出达 0.1°、逐小时分辨率，并新增 station 头，可结合海拔、陆海掩码等元数据在全球任意位置和时间预测 2m 温度与露点。模型规模扩大（latent 768→1024，mesh transformer 24→32 层），采用逐步提升分辨率的多阶段训练课程和 epistemic dropout，生成 15 天、64 成员集合预报，训练目标为边际 CRPS。评测（2024 全年及 2026 年 7-8 月实时评测）显示：WN3 在多数分析指标上超越 WN2 和 ECMWF AIFS ENS v2；station 头对未见过测站的 2m 温度 CRPS 较 WN2 早期领先时段最高降低约 30%、较 ENS 约 40%；PARDIG 降水头相对 WN2/ENS 在 IMERG、MRMS 和雨量计上 CRPS 最多分别降低约 60%、30%、10%；逐小时初始化在运行时效上带来约 2-3 小时优势；气旋路径与强度 MAE 较 WN2 略有改善。

**阅读价值：**报告详细给出模型架构（多分辨率编码器/解码器、连续 station 查询头）、完整输入输出数据表、10 阶段训练课程与超参数、计算开销（每 seed 约 6.7 天，约 4.8 TPUv4 + 8.9 TPU7x 芯片年）及评测协议（CRPS、Brier score、可靠性图、pooled CRPS、延迟校正评测），可供研究概率集合天气预报、多模态训练策略和直接利用观测数据替代后处理流程的人员参考。

**证据与限制：**主要评测以 HRES-fc0 为地面真值（与训练/初始化数据同源），并非完全独立；IMERG 对 WN3 不独立，AIFS ENS 评测受插值和真值选择影响；实时评测仅 6 周（2026 年 7 月 1 日至 8 月 11 日），降水结果噪声较大，报告提醒不要过度解读小样本信号；极端降水（>4mm/6h）未评测；WN3 在强度和风圈半径上比 WN2 更欠离散（under-spread），单个样本存在六边形网格伪影和 6 小时边界处的时间不连续，南极等观测稀疏区域 station 头约束不足；cdir 变量技巧异常差，未对外提供。

[原文](https://arxiv.org/pdf/2609.03582)
