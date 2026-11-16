---
article_id: 6387a797d5c0e79284bc
source_content_hash: b2cea20a065f8e9ae4eab61fe44bbc7ec0c316d60b3bf85337c9366ed3508270
generated_at: '2026-11-16T15:48:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b2cea20a065f8e9ae4ea
source_anchor: "agents are systems that would adapt their policy\n               \
  \                          if their actions influenced the world in a different\
  \ way"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:49+00:00'
  source_content_hash: b2cea20a065f8e9ae4eab61fe44bbc7ec0c316d60b3bf85337c9366ed3508270
  reading_scope: full_text
---

# Discovering Agents 报告：基于因果发现的形式化智能体定义与识别算法

该报告（arXiv:2208.08345，Kenton、Kumar、Farquhar、Richens、MacDermott、Everitt，DeepMind、牛津与帝国理工学院）提出智能体的第一个形式化因果定义：智能体是其行为会随“行为影响世界的方式”变化而调整的系统。技术路径是引入带机制变量（mechanised）的结构因果模型（SCM），将变量分为对象层与机制层，通过结构性机制干预判断机制边是否为“终止边”，从而识别决策与效用节点。报告给出三个算法及正确性定理：算法1从干预分布中发现带边标签的机制因果图，算法2将其转换为博弈图（识别智能体），算法3执行反向转换。报告用格子世界老鼠、推荐系统优化人类模型、Actor-Critic、修改动作MDP及零智能体等例子演示方法，例如指出某推荐系统建模解释下存在对人类观点更新的目标导向影响路径，质疑了仅凭图式激励分析的可靠性。报告还讨论变量类型的相对性（依赖模型中包含哪些变量）、建模建议，以及对独立因果机制（ICM）原则适用范围的约束。

**阅读价值：**可用于理解如何从干预实验数据形式化地判断系统是否为智能体、识别其决策与效用节点；为AI安全分析中的因果图建模提供校验工具，避免错误建模导致的激励误判；也提示ICM原则不适用于含智能体决策规则的数据生成过程。

**证据与限制：**算法正确性依赖较强假设（如各弱连通分量为独立智能体子图、智能体在所有机制干预下达到子博弈完美均衡、机制干预可实施任意函数等）；共享效用或非后代效用的多智能体场景会识别失败；方法假设可获得实验性干预数据而非纯观测数据；报告中的例子为理论演示，未在大规模真实系统上验证。

[原文](https://arxiv.org/pdf/2208.08345)
