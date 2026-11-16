# Google 回答 Meltdown 与 Spectre 安全问题

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-01-05

博客解释由推测执行引发的三种攻击变体：Variant 1（CVE-2017-5753）涉及边界检查绕过，Variant 2（CVE-2017-5715）涉及分支目标注入，Variant 3（CVE-2017-5754）涉及恶意数据缓存加载，三者需要分别防护。官方报告称 G Suite 和 GCP 已更新以应对已知攻击路径，Google Cloud 可通过实时迁移更新基础设施；使用自有操作系统的客户仍需自行应用安全补丁。博客还称其多数工作负载的性能影响可忽略，但建议在实际环境中测试。

### 用途

可用于理解三种漏洞的区别、云平台与客户操作系统的责任边界，以及补丁部署和性能评估的基本方法。

### 证据与限制

安全状态、补丁可用性和性能影响均按博客发布时描述；“多数工作负载影响可忽略”是 Google 的报告，实际结果取决于具体软件、硬件和工作负载。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/answering-your-questions-about-meltdown-and-spectre)
