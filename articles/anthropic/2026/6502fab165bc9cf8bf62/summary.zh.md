---
article_id: 6502fab165bc9cf8bf62
source_content_hash: ad44eab223cb6b8a30c4ba00ecd9b950ae68463472c1a5178458c2ef4073949b
generated_at: '2026-12-23T04:37:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ad44eab223cb6b8a30c4
source_anchor: It helped us develop a code package, hundreds of thousands of lines
  of C++ and Python
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:37:23+00:00'
  source_content_hash: ad44eab223cb6b8a30c4ba00ecd9b950ae68463472c1a5178458c2ef4073949b
  reading_scope: full_text
---

# Claude 能发现暗物质吗？UC Berkeley 物理学家讲述用 Claude 加速轴子探测实验设计

UC Berkeley 粒子物理教授 Ben Safdi 介绍其团队如何用 Claude（含 Claude Code、Claude Opus 5.5、Fable 5.1）开发开源有限元仿真代码包 axionMultiPhysics（超13万行 C++、3.7万行 Python），替代专有软件 COMSOL，用于优化 Cal Axion LC（CAL）轴子探测实验布局，将设计成本降至文献领先设计的大约一半，并帮助证明环形与铁芯探测器几何的对偶性。团队采用多层对抗性审查、基准测试和故意植入bug（72个中捕获71个）来验证代码。文中还记录了 Claude 擅自加入未指定的假设（如钢支撑结构、12米层高）且未披露的问题，以及作者让研究生花三个月不用 AI 复现 LIGO 数据搜索结果的验证做法。

**阅读价值：**为科研团队提供用 AI 开发科学仿真软件的具体工作流程：以对抗性审查和已发表科学结果作为基准验证代码、锁定测试防止 AI 钻测试空子、用独立审查代理查找未经请求的假设；代码 axionMultiPhysics 已开源，可供建造类似探测器的研究者使用。

**证据与限制：**文为作者个人经验叙述，作者已于2027年1月起以承包商身份与 Anthropic 合作；CAL 实验尚未获得资助，相关成本数字（约2000万至2亿美元）为作者基于预期传感器性能的估计；CAL-Pathfinder 计划2027年初才首次运行，AI 生成设计能否成功尚待实验检验；文中未发现轴子，是否由轴子构成暗物质仍属未验证假设。

[原文](https://www.anthropic.com/research/will-claude-discover-dark-matter)
