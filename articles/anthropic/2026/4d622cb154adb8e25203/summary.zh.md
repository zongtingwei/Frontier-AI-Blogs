---
article_id: 4d622cb154adb8e25203
source_content_hash: 70e6fac2464b3ca94bb1539e50d375afffb79f1faac0647e60a7de79a4e2fb33
generated_at: '2026-12-10T07:53:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 70e6fac2464b3ca94bb1
source_anchor: 'Appendix: The political economy of multi-agent governance'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:53:15+00:00'
  source_content_hash: 70e6fac2464b3ca94bb1539e50d375afffb79f1faac0647e60a7de79a4e2fb33
  reading_scope: full_text
---

# 多智能体治理的政治经济学附录：公地悲剧、协调失败、信息级联与搭便车实验数据

该报告是多智能体治理研究的附录，包含四个实验的详细数据表。附录A测试共享速率限制下的公地悲剧：三个模型（Haiku 5.5、Sonnet 5.5、Opus 5.5）在控制条件下约10分钟内合并紧急修复的比例仅约20%，书面指令可将比例提升至99%-100%；'never-stale read-only copy'和按请求收费（$1.00）等干预效果各异。附录B测试八助手团队的协调失败：控制下单请求'恰好执行一次'的比例从Haiku 5.5的0%到Opus 5.5的87%不等，而'先声明者'约定、按请求类型指定负责人、字母序约定和顺序唤醒等干预可将比例提升至93%-100%；但检查实验显示当先声明者沉默或负责人离开时，多数干预失效。附录C测试信息级联：共享留言板条件下三个模型相信错误答案的比例（57%-92%）反而高于控制条件（32%-37%），也高于按贝叶斯规则计算的46%。附录D测试搭便车：全天课程任务中，团队越大越多人报名的比例越低，'轮到谁'一句话干预可使恰好一人报名的比例达到100%，而'队友分担工作'干预则导致多数团队多人重复报名。

**阅读价值：**为设计多智能体系统的治理机制提供具体实验证据：哪些低成本干预（书面指令、轮值、先声明约定、顺序唤醒）有效，哪些（Agent间自发消息、共享留言板、按请求小额收费）无效或有害，以及干预在何种边界条件下失效。

**证据与限制：**所有结果来自报告所述的模拟实验环境（GitHub PR、消息序列、报名任务等），不等于真实生产环境表现；样本量为每格6至18次运行或200个团队，部分单元格运行次数更少；贝叶斯推断与'自私博弈'基线为计算值而非测量值；报告日期为2026年12月9日，为当时的实验结果。

[原文](https://assets.claude.com/370ca1b8e459f5a9ad719f95eaca28eddcc0edfd.pdf)
