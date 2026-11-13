# 衡量大语言模型对 N-day 漏洞利用开发的影响

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

研究评估模型能否根据公开补丁开发已披露漏洞的利用程序，并区分触发崩溃的概念验证与真正代码执行或提权。官方报告，Claude Mythos Preview 在18个 Firefox 引擎补丁中完成8个代码执行利用，在21个 Windows 内核漏洞中完成8条升至 SYSTEM 权限的利用链；作者据此认为补丁部署窗口面临更大压力，建议加快更新并减少漏洞来源。

### 用途

为防御团队重新评估补丁优先级和部署延迟提供实验参考，也展示了通过修补前后对照、独立执行验证区分崩溃与有效利用的方法。

### 证据与限制

这是受控评测：Firefox 使用独立 jsshell，Windows 使用指定虚拟机；公开模型测试关闭了安全防护。结果不涵盖目标发现、投递和规避检测，不能等同真实攻击活动或所有软件的成功率。

[原文](https://www.anthropic.com/research/n-days)
