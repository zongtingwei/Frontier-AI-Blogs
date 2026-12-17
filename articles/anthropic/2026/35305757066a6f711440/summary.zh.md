---
article_id: 35305757066a6f711440
source_content_hash: aed036405f1fb85072a3cbf8d6d5946a2e8940b27a2b3cebfb90cf6ed188b4f4
generated_at: '2026-12-17T05:39:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aed036405f1fb85072a3
source_anchor: MHS reduces this integration work to hours or minutes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:19+00:00'
  source_content_hash: aed036405f1fb85072a3cbf8d6d5946a2e8940b27a2b3cebfb90cf6ed188b4f4
  reading_scope: full_text
---

# Model Hardware Standard（MHS）研究预览：让 AI 智能体安全操作实验与制造设备

Anthropic 与 HHMI Janelia 合作开发的 Model Hardware Standard（MHS）发布研究预览，向首批科研实验室和先进制造商开放。MHS 通过标准化驱动程序，用 read/write 等基础指令和自然语言标签生成设备参考文件，使 AI 智能体可发现并并行操作显微镜、移液工作站、机械臂等设备，把原本需数周或数月的硬件集成缩短到数小时或数分钟，并支持全天候自主实验和实时调整参数。官方测试观察到 Claude 以探索方式调校激光并将经验写成确定性脚本，AWS、Tecan、QIAGEN、Universal Robots 等厂商也在为其设备添加 MHS 支持。

**阅读价值：**帮助实验室与制造团队评估是否用 MHS 简化多设备集成与自主实验编排；开发者可了解其驱动机制、三种控制方式（MCP、命令行、代码文件）及申请研究预览的渠道。

**证据与限制：**该标准处于研究预览阶段，尚未开源；仅支持有可编程接口的硬件。官方指出 Claude 的空间和物理推理存在局限，仍需专家监督，例如 Genentech 研究人员需引导 Claude 识别蛋白样品起泡属物理故障而非软件缺陷。厂商项目多为早期探索或计划，效果为博客官方与合作方自报。

[原文](https://www.anthropic.com/news/model-hardware-standard-research-preview)
