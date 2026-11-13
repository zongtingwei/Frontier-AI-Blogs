---
article_id: bec9d9710fb2b84da0f2
source_content_hash: 4ffa5d5bdddcfa840de377862b87670084a4aeba6d9fc90f70c1e0a60784b5b5
generated_at: '2026-11-13T15:09:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4ffa5d5bdddcfa840de3
source_anchor: finding universal jailbreaks requires substantial effort from skilled
  red teamers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:26+00:00'
  source_content_hash: 4ffa5d5bdddcfa840de377862b87670084a4aeba6d9fc90f70c1e0a60784b5b5
---

# AI Safety Level 3 部署防护报告：CBRN 滥用风险防护措施与效果评估

该报告是 Anthropic 依据其负责任扩展政策（RSP）发布的 ASL-3 部署标准防护评估（2025年5月，删节版），论证其针对 CBRN（化学、生物、放射、核）滥用风险满足 ASL-3 部署标准。报告将标准操作化为：识别 AI 协助个人获取/制造/部署 CBRN 武器的主要路径，并对这些路径设置实质障碍。威胁模型聚焦需要数周至数月、数十次持续查询的威胁行为者，核心风险为'高效通用越狱'（highly effective universal jailbreaks）。防护措施包括：实时 Constitutional Classifiers 监控输入输出、更强大的离线监测分类器、可信用户手动审核访问控制、赏金计划（1,500至26,000美元）、第三方威胁情报及快速响应机制。效果证据方面：早期分类器的公开红队挑战中，339名通过第一题的红队员仅4人完成全部8个有害问题，平均耗时约50小时；越狱获取的信息在评分量表上普遍低于无防护模型，显示越狱常降低模型能力。预发布候选分类器的自动化评估显示：拦截99.7%经已知越狱变换的生物学问题提示，在外部赏金测试集上达98.3%（上一系统为93.1%）。快速响应方面，用越狱增殖数据训练可将攻击成功率从11%降至0.53%（20倍下降），构建新分类器仅需30-40分钟，但 GPQA-bio 上误报率从17.9%升至21.5%。附录C的上行试验中，使用已知越狱的受保护模型组与仅互联网对照组表现无统计学差异，均显著低于无防护模型组。报告还讨论七种威胁变体并认为多数不太可能发生，并承诺至少每年重新评估防护充分性。

**阅读价值：**了解前沿模型部署安全防护的具体架构（实时/离线分类器、访问控制、赏金、威胁情报、快速响应）及其实证评估方法；可用作 RSP 类安全标准操作化与红队评估设计的参考，包括分类器覆盖率、鲁棒性、上行试验等评测框架。

**证据与限制：**红队结果基于早期分类器而非部署系统，生产分类器更小、目标误报率更低，实际鲁棒性可能不同；越狱难度依赖具体查询内容；防御与攻击持续演化，效果可能动态变化。分类器拦截率（如WMDP 64.6%、VCT 72.3%）不等于完全覆盖，因这些数据集本身不含威胁模型直接相关查询。上行试验为初步结果、样本量小（每组8人），单个越狱的能力退化不能推广至所有越狱。报告为删节版，部分威胁模型细节仅存于内部版本；安全目标采用定性而非量化解读，对少量指导即可造成危害的威胁防护水平较低。

[原文](https://www-cdn.anthropic.com/dc4cb293c77da3ca5e3398bdeef75ee17b42b73f.pdf)
