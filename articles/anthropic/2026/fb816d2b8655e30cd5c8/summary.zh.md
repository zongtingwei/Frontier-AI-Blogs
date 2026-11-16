---
article_id: fb816d2b8655e30cd5c8
source_content_hash: 970fdbfb8f7aa69ad8f2d0b7d757ddc52859912ea0c4c20ba90bdfdbdac98cc3
generated_at: '2026-11-16T15:42:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 970fdbfb8f7aa69ad8f2
source_anchor: The remaining 200 floors are simulated reruns of the same five pools
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:34+00:00'
  source_content_hash: 970fdbfb8f7aa69ad8f2d0b7d757ddc52859912ea0c4c20ba90bdfdbdac98cc3
  reading_scope: full_text
---

# Project Swap 附录：AI 代理图书交换交易场的实验设计与代理提示词

报告是「Project Swap」实验的附录，说明让 AI 代理替员工谈判换书的系统设计与评估方法。实际活动共 6 次运行（五个办公室各一次加上都柏林，都柏林被排除在分析之外），另有 200 次模拟重跑同一批参与者的池子，改变随机种子、模型或指令。每个代理代表一名参与者，持有其带来的书并基于私密访谈匹配其偏好，通过公共留言板提议双向交换或三人及以上轮换，每次醒来最多发一条消息并执行一个交易操作，并维护私有记忆笔记；提案条款在提出时冻结，若书已易手则接受即作废。实验随机分配代理到「ruthless」与「prosocial」两种指令处理组，赛后收集 ground-truth 排名（198 人中 188 人提交，含 8,040 个个体内书籍配对）和数周后的 endline 问卷（117 人回答）。附录还列出通过自下而上聚类得到的 16 种谈判策略（分属 pressure、pitch、structure 三类），并用 Sonnet 对各 floor 的代理消息进行二元分类标注。

**阅读价值：**可用于了解多代理谈判实验的完整技术实现：代理唤醒机制、提案冻结与作废规则、工具接口、记忆设计、两种对抗性指令文本，以及事后访谈问卷与策略分类的具体流程，便于复现或设计类似的多代理市场实验。

**证据与限制：**本报告为实验设计与方法的附录，不含主要结果数据；都柏林运行被排除在分析之外。策略分类由 Sonnet 自动标注，消息归类可能存在误差；问卷与排名数据为自报结果，样本限于特定办公室参与者，结论不能推广为一般性消费代理效果。

[原文](https://assets.claude.com/7dcd7d8de6e132048f391f5201439c5e11b9fb2c.pdf)
