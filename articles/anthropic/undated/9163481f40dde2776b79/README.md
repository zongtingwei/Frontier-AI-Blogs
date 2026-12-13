# Genspark 基于 Claude 的 Super Agent 编排150+工具并实现2.5亿美元ARR

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Genspark 从预设节点工作流转向 ReAct 式代理循环：由 Claude 在每一步决定调用150+工具中的哪个、何时回溯或返回结果，并在出错时自行尝试替代方案；Claude 还负责生成 AI 幻灯片、表格和文档背后的代码。公司报告2025年初转向 Super Agent 后年度经常性收入超过2.5亿美元，约50名工程师的代码全部由 AI 编写，约每两个月发布一个大版本。

### 用途

了解用模型驱动的代理循环替代固定工作流架构的设计思路，以及多模型并行规划、AI 全代码工程实践的具体做法，可作构建工具编排型 Agent 产品的参考。

### 证据与限制

内容来自 Anthropic 客户案例页，收入、效率等数据为企业自报，未经独立核实；用户案例为个别轶事，效果因任务而异；对未来模型能力的展望属于公司判断。

[原文](https://claude.com/customers/genspark)
