# 用 GPT-Live-1 和 Codex 让 LED 显示屏动起来

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-23

作者记录了借助 Codex 将128×64 HUB75 LED 面板改造成语音交互显示装置的过程：先识别硬件并在 Mac 上搭建原型，再将常驻语音和渲染服务迁到 Raspberry Pi。系统由 GPT-Live-1 负责可打断的对话，GPT-5.6 Luna 承接检索与工具任务，本地渲染器校验场景后通过 DDP 发送画面。文章还说明如何补齐图片检索工具和上下文交接，让连续指令能够正确更新显示内容。

### 用途

为语音与实体设备结合的个人项目提供架构参考，尤其展示了对话、工具调用、场景校验和像素渲染的分工。

### 证据与限制

这是特定硬件与私人代码库上的个人实践，未提供完整可复现代码、延迟、成本或长期稳定性测试；模型与接口描述反映文章当时的实现。

[原文](https://developers.openai.com/blog/bringing-my-led-display-to-life)
