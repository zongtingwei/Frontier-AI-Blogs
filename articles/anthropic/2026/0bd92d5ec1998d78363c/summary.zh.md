---
article_id: 0bd92d5ec1998d78363c
source_content_hash: 896bc17b626e9bb66a054c7bd77b8f619b5b914c5e58b73c32d23eda5dbd9a09
generated_at: '2026-12-16T03:45:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 896bc17b626e9bb66a05
source_anchor: a team of 100 agents matched the predicted antibody design quality
  of a team of 10 in about half the time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:17+00:00'
  source_content_hash: 896bc17b626e9bb66a054c7bd77b8f619b5b914c5e58b73c32d23eda5dbd9a09
  reading_scope: full_text
---

# Anthropic智能体团队规模化报告：团队扩展因子与科研加速证据

博客介绍Anthropic内部智能体团队的使用情况：2026年10月内部平台约43,000个智能体同时运行，约为员工数的8倍，约72%的智能体以10个以上的团队协作。报告提出“团队扩展因子”衡量团队规模带来的提速：14项内部测试中该因子在0.38至0.91之间，100个智能体团队达到95%目标分数比10个团队快约10倍，仅多用约14%的输出token。早期测试还显示100智能体团队在抗体设计任务中用约一半时间追平10智能体团队的预测得分，智能体操控显微镜等物理设备也可加速观测。

**阅读价值：**了解大规模多智能体协作在企业研发中的量化效果，以及团队扩展因子的定义与测法（拟合T(N)=W/N^λ），可用于评估自身任务是否适合扩大智能体团队规模；文中关于过度审批、协调开销等失败案例对设计多智能体系统有直接参考意义。

**证据与限制：**数据为Anthropic自报的内部统计和受控测试结果，任务时间估计由Claude模型给出，属于估算而非客观测量；抗体设计得分来自结构预测模型，未经湿实验验证；智能体工作量与研发提速的因果关系难以从真实环境数据中分离，科学领域结论仅为早期小规模测试。

[原文](https://www.anthropic.com/institute/scaling-agents)
