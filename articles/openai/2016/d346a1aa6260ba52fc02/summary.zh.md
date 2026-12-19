---
article_id: d346a1aa6260ba52fc02
source_content_hash: 44b0a31b3ae76046f90764d61d6abf54bfc6435171d6e65a3c0375fa822550d1
generated_at: '2026-12-19T06:33:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 44b0a31b3ae76046f907
source_anchor: by looking at screen pixels and operating a virtual keyboard and mouse
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:52+00:00'
  source_content_hash: 44b0a31b3ae76046f90764d61d6abf54bfc6435171d6e65a3c0375fa822550d1
  reading_scope: full_text
---

# OpenAI 发布 Universe 平台：让 AI 像人一样用电脑玩游戏和操作网页

OpenAI 当时发布 Universe，这是一个通过 VNC 远程桌面让 AI 智能体观察屏幕像素并输出键盘、鼠标操作来使用任意程序的平台，可将任何程序转为 Gym 环境，无需访问程序内部或源代码。首发布包含约 1000 个环境，包括 Atari 游戏、1000 个 Flash 游戏（其中 100 个带奖励函数）、以及 Mini World of Bits 的 80 个浏览器任务基准，数百个环境支持强化学习。基础设施经 Go 编写的批量 VNC 客户端优化，可单进程并行驱动约 20 个环境、每秒 60 帧、延迟约 100ms；验证实验中 universe-starter-agent 训练约一小时达到 Pong 得分 +17（满分 21），超过人类在同一版本上的 -11。

**阅读价值：**可用于搭建和运行通用 AI 训练环境：安装 Docker 与 universe Python 库后即可启动各环境 runtime（VNC 端口 5900、WebSocket 端口 15900），用官方 starter agent 或自写 TensorFlow/Theano 智能体训练，也可附上 VNC 客户端观察或与智能体协同操作。研究者还可参考其 Flash 游戏得分用卷积网络 OCR 提取奖励、以及通过保存 VNC 流量录制人类示范做行为克隆的方案。

**证据与限制：**这是 2016 年左右的历史发布内容，描述的运行方式、环境与代码仓库反映当时状态，不代表现仍可用。博客承认完整 Universe 复杂度超出当时技术能力：浏览器任务的强化学习存在困难探索问题，需依赖人类示范的行为克隆才能解决；Universe 环境还需智能体实时应对波动的动作与观察延迟。文中性能数据为官方自报，Pong 结果基于特定 4 倍速帧跳版本。

[原文](https://openai.com/index/universe)
