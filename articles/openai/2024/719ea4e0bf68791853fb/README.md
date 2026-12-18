# Healthify 与 OpenAI 合作用 AI 改进健康追踪与 coaching

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-13

博客介绍印度健康平台 Healthify 与 OpenAI 的合作：其原有 Snap 拍照识食物（对单一印度食品约80%准确率，多食物识别差）和 AI 虚拟营养师 Ria 存在性能与扩展瓶颈。接入 GPT-4 Vision、GPT-4、Whisper、GPT 3.5、GPT-4 Turbo 和 Embeddings 后，Snap 识别精度达到与人工相当，用户食物记录频率提高50%，Ria 对话长度翻倍，教练响应时间减半、客户互动增加18%。团队计划年内扩展至20个国家。

### 用途

了解 LLM、视觉模型与 Embeddings（余弦相似度匹配食物名）在健康追踪场景的具体集成方式和实测效果，可作为 AI 替换自研 CNN/NLU 管线的应用参考。

### 证据与限制

数据来自 Healthify 官方自报及基于其数据的 Stanford 研究，为企业自述效果；50% 健身影响和减重效果为相关性与预期推断，非临床试验结果；“节省一百万生命”为 CEO 的风险调整估计，非实际测量。

[原文](https://openai.com/index/healthify)
