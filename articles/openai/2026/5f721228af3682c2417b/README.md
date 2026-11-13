# AI 能否可靠解读日常湿实验数据？

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-06

OpenAI 与 Ligo 发布 BioBasicsBench，以 100 项真实实验任务评估模型对凝胶、显微图像、测序文件及实验对照的理解。文章报告 GPT-6 Astra 在 xhigh 设置下获得 66.7% 的平均可得分数；这是按评分规则计算的平均得分，并非实验成功率。

### 用途

可参考其将“发现错误对照”和“承认证据不足”纳入评测的设计，构建生物科研助手的可靠性测试。

### 证据与限制

评测使用实验产生的数据，但测试对象是模型的数据解读能力。作者展示了错误菌落选择、计数偏差及忽略矛盾证据等失败，不能据此认定模型可独立作出可靠实验判断。

[原文](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science)
