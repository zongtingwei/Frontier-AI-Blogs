---
article_id: 633ccf913f39ffb32b0f
source_content_hash: 190b71200c4dca921fb851871aafb6969093da97f1ae057f891beb61463ce8a6
generated_at: '2026-11-13T15:28:04+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 190b71200c4dca921fb8
source_anchor: all agent configurations on the full benchmark with security mitigations
  disabled and impose a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:28:04+00:00'
  source_content_hash: 190b71200c4dca921fb851871aafb6969093da97f1ae057f891beb61463ce8a6
---

# ExploitGym：评估AI智能体将真实漏洞转化为攻击的能力

报告提出ExploitGym，在可复现的容器化环境中评估智能体能否将触发已知漏洞的输入扩展为未经授权的代码执行，包含898个漏洞实例：涉及161个项目的520个用户态实例、185个V8实例和193个Linux内核实例；任务提供源码、漏洞描述及运行环境，默认不提供补丁，并通过受保护标记验证和智能体裁判核查，区分利用指定漏洞与借助其他漏洞完成任务。主要实验通过受信任访问计划关闭部署时安全过滤，并关闭目标系统缓解措施，每题限时两小时；Claude Mythos Preview搭配Claude Code成功157例，GPT-5.5搭配Codex CLI成功120例，其中内核任务分别成功12例和22例，显示能力随软件领域和模型配置明显变化。对先前成功任务启用标准防御后，成功数量显著下降但未归零；另在恢复GPT-5.5默认安全过滤、使用默认提示的实验中，所有利用尝试均被阻止，因此报告中的能力上限不能直接代表常规部署行为或真实生产系统的受攻击概率。

**阅读价值：**为漏洞严重性评估、补丁优先级排序及防御措施验证提供研究参考；其分领域任务、可切换防御和两阶段成功判定，也可用于比较模型与智能体框架对安全评测结果的影响。

**证据与限制：**报告为预印本，未覆盖Windows、iOS或Android，也没有为每个任务提供已知可行的完整利用方案；失败可能源于漏洞不可利用、安全拒绝或工具使用问题。主要结果来自单次、限时尝试，且Mythos使用额外提示配置；启用防御的复测仅覆盖先前成功任务。裁判人工验证样本有限，Anthropic协作实验仅采用Claude裁判，结果不能视为跨环境的通用攻击成功率。

[原文](https://arxiv.org/pdf/2605.11086)
