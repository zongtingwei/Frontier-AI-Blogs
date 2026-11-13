# Caylent 借助 Claude Agent SDK 将数据库迁移从数月缩短至数天

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

案例介绍 Caylent 用 Claude Agent SDK 重建 Accelerate，在客户 AWS 账户内通过 Amazon Bedrock 运行专门负责清点、方言转换、校验和汇总的代理，由工程师验证边界情况及最终输出。企业报告，Arborgold 项目从2,500个存储过程中识别出1,850个废弃对象，迁移工时由估计2,600小时降至约220小时。其他项目也报告了迁移提速和许可费用节省，应用进一步扩展至售前评估与云运维修复。

### 用途

提供数据库现代化的具体流程参考：先识别无用对象，再转换和验证，并结合确定性脚本、最小工具权限、审计记录与人工验收。

### 证据与限制

效率和节省金额均为客户案例自报，缺少独立对照；工时降低同时受废弃代码清理影响，不能全部归因于模型翻译能力，77%的数据库成本降幅属于预测。

[原文](https://claude.com/customers/caylent)
