---
article_id: ccb1dd7c618fa94c55c7
source_content_hash: 0f6b6350c6a00d41becc92538265b9bb85ca2055dded501979db4e3e17a92d11
generated_at: '2026-12-16T04:06:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0f6b6350c6a00d41becc
source_anchor: By October 2026, our most-used internal agent platform had about 43,000
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:31+00:00'
  source_content_hash: 0f6b6350c6a00d41becc92538265b9bb85ca2055dded501979db4e3e17a92d11
  reading_scope: full_text
---

# Anthropic 智能体规模化报告：团队规模因子与科研加速证据

报告（2026年12月）总结 Anthropic 内部约八个月使用 Claude 智能体团队的经验。截至2026年10月，最常用的内部智能体平台同时运行约43,000个智能体，远超约5,300名员工；约四分之三的智能体在10个以上的团队中工作。用时估计显示，需要一个人一个工作周以上的任务占智能体输出 token 的比例从3月的约4%升至10月的约70%；人参与的成功会话中开放性任务占比从5%升至41%。报告提出“团队规模因子”（λ，按 T(N)=W/Nλ 拟合）衡量扩大团队带来的提速：14项内部测试中该因子在0.38至0.91之间；训练步加速测试中20个智能体达到五智能体团队最终加速（约1.5倍）只用约一半时间。对抗体设计测试（结构预测模型评分，非湿实验）中100智能体团队以约一半时间匹配10智能体团队最终得分，规模因子约0.3；显微镜操作测试中硬件数量限制更大团队的收益。安全方面报告介绍可追溯身份、沙箱、网关与分域隔离，并指出监督负担随团队规模增长。

**阅读价值：**可了解大规模智能体团队的量化度量方法（团队规模因子及其拟合方式）、智能体在真实公司环境中的使用规模与任务复杂度变化，以及超出模型能力之外通过增员并行分工换取时间的边界条件，为设计和管理多智能体协作提供参考。

**证据与限制：**数据主要为 Anthropic 内部自报观测和受控测试；时间与难度估计由 Claude Sonnet 5.5 自动评定，报告自认是不完美指标；药物设计得分来自结构预测模型而非实验室验证，属早期测试；开放科研项目结果未经同行评审；团队规模、模型版本与软件同时变化，难以将研究加速归因于单一因素。

[原文](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf)
