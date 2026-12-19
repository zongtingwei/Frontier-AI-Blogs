---
article_id: b074ccdb2d9ec0277b65
source_content_hash: 20ce6bf83d88d693415ddc130f6a1e8497366ab31e7d2e1d4b8d24273295a84e
generated_at: '2026-12-19T06:32:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 20ce6bf83d88d693415d
source_anchor: Pro, Plus, and Team users can activate ChatGPT’s new agentic capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:23+00:00'
  source_content_hash: 20ce6bf83d88d693415ddc130f6a1e8497366ab31e7d2e1d4b8d24273295a84e
  reading_scope: full_text
---

# ChatGPT agent 发布：统一代理系统打通研究与操作

博客介绍 ChatGPT agent，将 Operator 的网页交互、deep research 的信息综合与对话能力整合到统一代理系统中，用虚拟计算机运行可视浏览器、文本浏览器、终端和 API 访问等工具完成端到端任务。官方报告的评测结果包括：Humanity's Last Exam pass@1 得 41.6（并行8次 rollout 后升至44.4），FrontierMath 准确率 27.4%，BrowseComp 68.9%，SpreadsheetBench 直接编辑表格时 45.5%（高于 Copilot in Excel 的 20.0%），并在内部投行建模基准上明显超过 deep research 与 o3。功能首先向 Pro、Plus 和 Team 用户推出，Pro 每月400条、其他付费用户每月40条消息。

**阅读价值：**了解 agent mode 的启用方式（工具下拉菜单选择）、可用工具组合、 connectors 登录与浏览器接管操作，以及任务可中断、接管浏览器或定时重复执行等交互机制；评测分数可作当时模型能力的对比参考。

**证据与限制：**评测分数由 OpenAI 自报，FrontierMath 中 OpenAI 独占237/290道私有题、未含 tier 4，且 agent 使用浏览器与终端而对比模型无此权限；SpreadsheetBench 评测环境（OSX/LibreOffice）与基准作者（Windows/Excel）不同，可能存在评分差异。博客自述产品处于早期阶段，幻灯片生成功能为 beta，格式与导出尚有偏差；官方同时提醒代理系统整体风险更高，用户需注意 prompt injection 与敏感数据处理。

[原文](https://openai.com/index/introducing-chatgpt-agent)
