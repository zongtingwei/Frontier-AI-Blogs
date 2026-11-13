---
article_id: 860e42cfd6d14408e6ea
source_content_hash: 378c526fbbf0cbbf56afeda2c4dbc360a5db05a551b255a4f28610e9557a3b3f
generated_at: '2026-11-13T15:44:10+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 378c526fbbf0cbbf56af
source_anchor: The judge is treated as fixed when computing optimal play by the agents.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:10+00:00'
  source_content_hash: 378c526fbbf0cbbf56afeda2c4dbc360a5db05a551b255a4f28610e9557a3b3f
---

# 通过辩论实现 AI 安全：理论框架与 MNIST 初步实验

报告提出以零和辩论监督复杂任务：两个智能体先给出答案，再交替陈述，由人类裁判判断哪方提供了更真实、有用的信息，并设想通过自我对弈训练，使揭示错误比维持谎言更有利；理论上，无限计算能力的智能体在最优博弈及多项式时间裁判条件下可处理 PSPACE 问题，但这不是实际模型能力或人类监督可靠性的证明。初步实验固定一个预先训练的稀疏图像分类器作为裁判，双方看到完整 MNIST 图像并轮流展示非零像素，使用蒙特卡洛树搜索选择行动；在双方事先承诺标签的条件下，展示6个和4个像素时的诚实方平均胜率分别为88.9%和85.2%，对应随机像素输入时裁判分类准确率为59.4%和48.2%，取消标签承诺后胜率下降。报告同时讨论裁判偏见、理解限制、训练不稳定及安全漏洞，提出奖励有依据的不确定性表达、改进裁判机制等待验证方向；自然语言辩论仍是方案，人类猫狗图像辩论仅有非正式试玩，尚不能据此认定辩论解决了对齐问题。

**阅读价值：**为研究弱监督者如何借助竞争性证据审查强模型提供实验框架，可参考其标签预承诺、信息可见范围和先后手对照设计，并将裁判正确性与辩手说服能力分别评估。

**证据与限制：**MNIST 辩手在测试集上通过搜索完整访问固定裁判，模拟的是辩手无泛化误差的理想情形，并非自然语言模型自我对弈训练成果；人类价值判断、近似均衡的诚实性和训练安全均未获验证，方法也不单独解决分布偏移或对抗鲁棒性。

[原文](https://arxiv.org/pdf/1805.00899)
