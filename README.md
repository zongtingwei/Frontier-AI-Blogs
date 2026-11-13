# OpenAI × Anthropic Blog Archive

持续归档 OpenAI、Anthropic 与 Claude 官方文章，重点关注 **大模型技术与能力、办公与生产力、生物医药与生命科学**。

本仓库保存英文/默认语言原文的可读 Markdown、可追溯元数据、关联论文/代码链接和每日增量。官方原文权利归原作者；仓库当前为私人研究档案。

- [收录覆盖与缺口](reports/coverage.md)
- [最近运行状态](reports/latest-run.json)
- [大模型专题](indexes/by-topic/llm.md)
- [办公与生产力专题](indexes/by-topic/productivity.md)
- [生命科学专题](indexes/by-topic/life-sciences.md)
- [按年份浏览](indexes/by-year/)
- [每日新增与修订](digests/)
- [完整机器可读索引](indexes/all.jsonl)
- [每日推送衔接说明](docs/briefings.md)
- [中文摘要补全进度](reports/summaries.md)
- [全部中文摘要](indexes/zh/all.md)
- [大模型中文摘要](indexes/zh/llm.md) · [办公生产力中文摘要](indexes/zh/productivity.md) · [生命科学中文摘要](indexes/zh/life-sciences.md)

## 收录范围

| 来源 | 内容 |
|---|---|
| OpenAI | News、研究/工程/安全/产品文章、客户案例、官方工作指南与 Academy 文章 |
| OpenAI Developers | 开发者博客 |
| Anthropic | News、Research、Engineering、Institute，以及独立路径的模型发布文章 |
| Claude | Articles、Guides、客户案例 |
| Claude Developers | claude.dev 技术博客 |
| Alignment Science | alignment.anthropic.com 研究文章 |
| Transformer Circuits | transformer-circuits.pub 可解释性研究 |

通过官方站点地图、RSS/Atom 和列表页合并发现。优先默认语言；不重复保存翻译镜像。视频、招聘、定价、连接器目录不计入文章总数。PDF、代码和数据集保留关联链接；交互图表不等同于离线完整复制。抓取失败的条目仍保留，并在覆盖报告和重试队列中显示。

## 自动更新

- 每日北京时间 **07:17** 增量更新，**08:17** 补跑。
- 每周一 **04:23** 全面核对发现入口，并分批复查超过 30 天未检查的旧文章。
- GitHub Actions 支持手动触发。调度可能延迟；09:00 的 Codex 精选必须检查仓库更新时间，不能把抓取失败解释为没有新文章。
- 全文抓取、分类与索引生成不依赖模型 API 密钥。中文摘要由现有两个 Codex 每日精选任务在阅读正文后写入；新增或修订正文进入 `state/enrichment.jsonl`，原文版本变化后需要刷新对应摘要。

运行状态 `partial` 表示仍有文章正文待处理或某个发现入口失败，并不表示整个归档失效。Actions 成功表示流程完成，不代表每个页面都可访问；具体缺口见覆盖报告。

来源发现分为 healthy、degraded 和 failed：备用入口异常但其他渠道仍保持覆盖时，保留警告和失败 URL；全部渠道失效或发现数量较基线下降超过 30% 时，工作流报错。OpenAI 列表页在云端可能返回 403，RSS 和站点地图仍可继续提供发现结果。

## 本地运行

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt pytest
PYTHONPATH=src .venv/bin/python -m archive.pipeline --mode backfill
PYTHONPATH=src .venv/bin/python -m archive.briefing
PYTHONPATH=src .venv/bin/python -m archive.validate
.venv/bin/pytest -q
```

已归档文章不会在 `backfill` 时无条件重抓。`--skip-discovery` 可从既有清单续跑；`--source anthropic` 限定来源；`--limit 100` 限定本轮页数。`daily` 检查新增、失败、站点地图修改和近期文章；`reconcile` 额外滚动检查旧文章。不要在同一个工作目录同时运行两个写入进程。

## 数据约定

每篇文章位于 `articles/<publisher>/<year>/<stable-id>/`：

- `original.md`：自动提取的原文正文，包含原文链接与图表链接。
- `metadata.json`：发布时间及其来源、规范链接、跳转别名、正文哈希、标签依据、抓取状态。
- `summary.zh.md`：阅读正文后生成的中文摘要；文件头记录 `source_content_hash`，原文修订后摘要应重生成。

发布时间、首次发现时间和正文修改时间分别保存。日期无法核实时保留空值。`short_page` 是原页正文较短或主要引向论文/附件，不代表保存了关联论文全文。规则标签仅供初筛，生命科学证据层级由阅读任务核实。

`state/catalog.json` 是可续跑的权威清单；`indexes/` 是派生视图；`state/deliveries/` 保存已推送文章及版本。正文哈希仅比较正文，网页导航变化不应产生文章修订。

## 历史中文摘要

2026-11-13 的历史补全已覆盖全部 **2,709 篇可用正文**：OpenAI 1,487 篇，Anthropic/Claude 1,222 篇。三个重点专题均已覆盖：大模型 1,828 篇、办公与生产力 1,798 篇、生命科学 337 篇（专题可重叠）。另有 2 条记录尚缺可用正文，继续保留在抓取重试队列中，不编造摘要。后续实时覆盖率以[摘要报告](reports/summaries.md)为准。

历史补全使用用户明确授权的已登录 Codex CLI，三个重点专题优先，其余文章随后处理。CLI 在只读沙箱中接收完整归档正文，返回结构化摘要；控制程序校验文章 ID、中文字段、原文短引文和正文版本后才写入文件。不会从标题或模板伪造正文摘要。

一篇附带详细操作记录的网络安全评测文章，根据正文评测概要单独整理了高层摘要，未复述附录操作轨迹，阅读范围记录在 `source_scope`。语义抽查记录见[摘要审阅记录](reports/summary-audit.json)；自动校验与抽查不代表每篇都经过人工逐句核对。

```bash
# 仅在已授权使用本机登录的 Codex CLI 时执行；不需要导出登录凭据。
PYTHONPATH=src .venv/bin/python -m archive.summaries run --workers 3
PYTHONPATH=src .venv/bin/python -m archive.summaries report
PYTHONPATH=src .venv/bin/python -m archive.summaries verify --require-complete
```

运行可断点续跑，已存在且对应当前正文的摘要会跳过。任务日志和模型原始结果保存在被 Git 忽略的 `.cache/summary-backfill/`；正式摘要、中文索引和覆盖报告进入仓库。GitHub Actions 只更新摘要状态报告，不调用本机 CLI 或复制账号凭据。

遇到 429、额度或登录限制时停止领取新批次，保留已经完成的结果；待限制解除后可降低并发续跑。发送中断或终止信号时，调度器会等待已开始的批次保存，停止启动队列中的新批次。
