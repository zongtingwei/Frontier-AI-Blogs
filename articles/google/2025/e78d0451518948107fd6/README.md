# Gemini 2.5 Computer Use 评测方法补充说明报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/32a6e01c8a75811ce51fc674560ff03d7768a6bec21e7426fa4ae2e06c0522e0.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-10-07

该报告由 Google DeepMind 于2025年10月7日发布，详细说明 Gemini 2.5 Computer Use 模型的评测环境、提示词与方法，因为计算机使用评测对 agent 环境和系统指令高度敏感。评测在三种环境进行：Online-Mind2Web、WebVoyager（均为网页 agent 行业标准基准）和 AndroidWorld（测试移动端泛化）。Online-Mind2Web 评测中，按基准要求排除了 search 和 navigate 两个预定义函数并删除系统指令中相关句子，其余沿用 API 默认采样参数（temperature=1），以 pass@1 采集轨迹后由三名独立人工判定取多数票，成功率为 69.0%，并由基准组织方独立验证。WebVoyager 原始数据集含643条查询，按行业惯例将日期更新到未来并移除不可行任务后剩559条；报告指出自报结果因运行时间和任务筛选不同难以比较，而 Browserbase 第三方评测在同一天对相同查询集和网站运行，可比性更强。AndroidWorld 评测在 Pixel 6 模拟器（Android 13，API 33）上进行，仅用截图输入、不提供无障碍树，为移动环境排除了8个网页函数并新增 open_app、long_press_at、go_home 等自定义函数，同时对 Claude Sonnet 4 与 4.5 的 computer use 工具做了类似适配。Browserbase 还用统一 harness 对 Google、Anthropic、OpenAI 三家计算机使用 API 测量准确率和延迟，准确率均基于人工评估。

### 用途

了解计算机使用 agent 基准评测的复现细节：环境配置、函数排除与自定义、系统提示词全文、采样参数和人工评估流程，可用于复现或公平比较各厂商模型在 Online-Mind2Web、WebVoyager、AndroidWorld 上的表现。

### 证据与限制

WebVoyager 的自报结果经过日期改写和任务筛选，跨模型比较困难；AndroidWorld 评测限于 Pixel 6 模拟器和截图输入设置；准确率基于人工判断，可能含主观误差；报告未给出 AndroidWorld 和 Browserbase 的具体数值结果。

[原文](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf)
