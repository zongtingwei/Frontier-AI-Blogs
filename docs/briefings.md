# 每日更新与推送

OpenAI 和 Anthropic 分别生成一份中文日报，优先收录大模型、办公生产力和生命科学文章。新增或修订文章的中英文摘要覆盖全部归档文章，不受每期推送篇数限制。

## 每日流程

| 时间（北京时间） | 任务 |
|---|---|
| 07:17、08:17 | GitHub Actions 发现新文章、重试待处理正文，更新原文和分类 |
| 09:00 | 两条现有 Codex 推送先完成双语同步，再分别选文和发送日报 |
| 每周一 04:23 | GitHub Actions 补查历史文章和遗漏链接 |

GitHub 定时任务在云端运行；双语生成和两条推送在配置好的本地 Codex 环境运行，需要电脑联网且 Codex 可运行。定时任务可能延迟，时间表不是精确送达承诺。

## 双语同步

维护环境使用 `GLM_API_KEY`，可配置 `KIMI_API_KEY` 作为备用。也可以通过 `--credentials-docx` 指定私有凭据文件；密钥和文件路径不写入读者页面。

```bash
PYTHONPATH=src python -m archive.daily sync
```

该命令在写入锁内完成：

1. 从最新 `main` 创建独立工作目录，保留现有工作区的未提交改动。
2. 上次抓取超过 18 小时或没有更新记录时，先重新发现、抓取文章；失败正文保留在自动重试队列。
3. 为全部缺失或过期的中文摘要读取完整原文并生成摘要，逐篇验证来源片段与正文版本，再将中文摘要对照完整原文校验数字、单位与证据；有误时自动重写。
4. 生成对应英文摘要并审校。正文或中文摘要改变后，英文摘要和审校记录自动失效。
5. GLM 不可用时，使用已配置的 Kimi 处理剩余队列。失败结果保留供下次运行续接；未全部完成时返回失败，不宣称同步成功。
6. 对新增或修订文章阅读全文分类，并进行第二轮复核。按实质主题判断三大类，排除顺带提到的行业、职业背景、导航文字和比喻；不符合的归入其他文章。分类绑定正文及规则版本，失败时自动续跑。
7. 重建两种语言的公司、专题、年份、月份目录，更新首页数量、阅读页、下载文件及两条推送候选。
8. 验证全部当前摘要、分类和原文后提交。只允许正常快进推送；远端有并发更新时，从最新版本重新合并有效摘要并构建，最多尝试三次。

两个推送任务共用写入锁。同一次同步不会重复生成已有且通过审校的摘要。运行记录位于忽略的 `.cache/daily-sync/status.json`；成功结果包含工作目录和远端提交号，候选文章从该工作目录读取。

## 选文与发送

| 公司 | 候选文章 | 推送记录 |
|---|---|---|
| OpenAI | `indexes/briefing-openai.json` | `state/deliveries/openai.json` |
| Anthropic | `indexes/briefing-anthropic.json` | `state/deliveries/anthropic.json` |

候选只包含已有当前双语摘要、主题分类且两者均复核通过的文章。先按最近 24 小时、7 天、30 天及更早文章分组，再优先三大专题；已推送文章的实质修订按修订时间排序。历史回填不算当天发布。同一 `article_id` 与 `content_hash` 组合只推送一次。

每篇包含标题、实际发布日期、原文链接、2–3 句中文摘要、具体用途和证据限制。读取原文和已有双语摘要后选文，不为日报另改摘要。旧文标注“往期文章”，正文修订标注“更新”；不足十篇时说明实际数量，不凑数。使用简短标题和具体陈述，区分模型预测、湿实验、临床结果和企业自报数据。易变的当前产品信息另外核实官网。

准备一份 JSON 文件：

```json
{
  "publisher": "openai",
  "thread_id": "现有推送聊天 ID",
  "articles": [{"article_id": "文章 ID", "content_hash": "当前正文 SHA-256"}],
  "markdown": "完整中文日报正文"
}
```

保存选文、日报与去重记录：

```bash
PYTHONPATH=src python -m archive.daily record --input /path/to/briefing.json
```

该命令也使用同一写入锁和最新远端版本，复核公司、正文版本、双语摘要及去重记录；在同一提交中保存日报、账本及刷新后的目录。重复提交同一期选文返回已保存日报；部分重复或文章已修订时拒绝保存，需重新选文。

仓库保存成功后，在原聊天发送保存的日报正文，不另建推送。若仓库保存成功但聊天发送中断，下次任务对照聊天历史补发已保存日报，不重复写入账本。保存失败时保留草稿并报告真实状态，不将其记作已发送。

抓取错误、API 报错和本地路径仅用于维护诊断，不进入公开阅读页或日报文章列表。

## 验证

```bash
PYTHONPATH=src python -m archive.summaries verify --require-complete
PYTHONPATH=src python -m archive.english_summaries verify --require-complete
PYTHONPATH=src python -m archive.english_review verify --require-complete
PYTHONPATH=src python -m archive.validate
pytest -q
```
