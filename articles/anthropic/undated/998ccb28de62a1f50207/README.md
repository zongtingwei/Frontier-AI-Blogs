# GitLab 借助 Claude 支持稳定、安全的软件开发

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 GitLab 当时将 Claude 3 系列用于部分 Duo 功能，并采用多模型策略，为代码生成、交互聊天、规划摘要及漏洞解释与修复等场景选择合适模型。团队设立模型评估小组，持续评估不同供应商和模型版本，并认为 Claude 的长上下文有助于结合代码背景生成答案。案例还强调开发工具和文档降低了传统软件工程师参与 AI 功能开发的门槛，以及双方对隐私和透明度的重视。

### 用途

为 DevSecOps 平台集成生成式 AI 提供组织与工程参考：建立按用例选型的评估机制，利用现成模型接口和文档，让非机器学习背景的工程师参与功能开发。

### 证据与限制

文章主要依据管理者与工程师的定性评价，未给出代码准确率、开发效率、漏洞修复效果或安全测试数据；隐私与稳定性的价值主张不能视为已验证的安全保证，也未逐一说明各功能使用的模型。

[原文](https://claude.com/customers/gitlab)
