---
article_id: 6502fab165bc9cf8bf62
source_content_hash: 8878e4dd34962241aa301f1cd6398f8deebb3ddf3cc02ada091dd29e95dfef1a
generated_at: '2026-12-23T01:39:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8878e4dd34962241aa30
source_anchor: It helped us develop a code package, hundreds of thousands of lines
  of C++ and Python
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:20+00:00'
  source_content_hash: 8878e4dd34962241aa301f1cd6398f8deebb3ddf3cc02ada091dd29e95dfef1a
  reading_scope: full_text
---

# UC Berkeley 物理学家用 Claude 辅助设计低成本轴子暗物质探测实验 CAL

UC Berkeley 粒子物理教授 Ben Safdi 介绍其团队用 Claude Code 在 MFEM 基础上开发开源模拟代码包 axionMultiPhysics（约13万行C++加3.7万行Python），替代商业软件 COMSOL，用于优化轴子探测器的形状与布局。通过多轮对抗性审查、基准测试和故意植入bug（72个抓住71个）验证代码后，优化出的探测器设计成本约为文献中主流设计的一半（原约1亿美元），磁体从16特斯拉降至6特斯拉方案。Claude 还协助证明了环形磁体（toroid）与核心磁体（core）两种探测器布局在相同存储磁能下灵敏度等同的对偶性。半米高的 CAL-Pathfinder 探测器已在 Berkeley 建造中，计划2027年初首次运行；Claude 也被用于计算抵消线圈位置并发现 SQUID 外壳锐边影响磁场的遗漏问题。作者同时记录了 Claude 擅自加入未指定的假设（如钢支撑结构、12米层高、最小间隙）且未告知，需一周时间才纠正。

**阅读价值：**为科研团队用 AI 编写物理模拟代码提供具体流程参考：在开源库上从物理出发重写求解器、用已发表结果做基准验证、部署锁定测试的防作弊机制和专门搜寻未声明假设的对抗审查代理。代码已在 GitHub 公开，可供设计同类探测器或电路模拟的研究者复用。文中成本对比（AI token 费用与约10万CPU小时）和三人团队完成原需多年团队工作量，可供评估 AI 辅助科研的实际投入产出。

**证据与限制：**文中成本减半、传感器性能和2027年运行时间均为作者自报或计划，CAL 实验尚未获得资助，也未有任何轴子被探测到；代码正确性经基准验证但仍可能出现未发现的错误。作者指出 Claude 单独完成 LIGO 数据搜索时结果完全错误，需人类研究生三个月复现验证。天文与实验室探测均属研究性探索，不构成对暗物质本质的结论。

[原文](https://www.anthropic.com/research/will-claude-discover-dark-matter)
