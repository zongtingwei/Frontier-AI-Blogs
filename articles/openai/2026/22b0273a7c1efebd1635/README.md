# 用 Evals 系统化测试 Codex Agent Skills

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-22

博客介绍一种以评测（evals）驱动迭代 Codex skill 的方法：先用可量化的成功标准（结果、流程、风格、效率）定义行为，再以一个搭建 Vite + React + Tailwind demo 应用的示例 skill 演示完整流程，包括用 /skills 或 $ 前缀手动触发以暴露隐含假设、维护 10–20 条含正例和负例的 prompt CSV、用 codex exec --json 记录 JSONL trace 并写确定性检查（如是否运行 npm install、是否生成 package.json），最后用 --output-schema 输出结构化 rubric JSON 由模型做只读风格检查。

### 用途

可直接照搬文中模式为自有 skill 搭建评测管线：CSV prompt 集、JSONL trace 检查脚本和 rubric schema 均给出可复用代码，适合在 CI 中捕获 skill 触发失败、步骤偏离与回归。

### 证据与限制

内容针对 Codex 的 skill 机制与 codex exec 命令行为，示例为教学用的最小 demo skill；文中效果描述为博客作者经验，未给出跨场景的量化评测结果；CSV prompt 数量建议（10–20 条）为作者实践建议而非硬性标准。

[原文](https://developers.openai.com/blog/eval-skills)
