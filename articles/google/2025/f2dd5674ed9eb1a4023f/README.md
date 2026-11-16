# Google Meet 通过超声波近距离检测自动签到会议室

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-04

博客介绍 Meet 利用会议室硬件发出的超声波信号，让笔记本麦克风在入会准备界面识别所在会议室，并突出显示 Companion mode 入口。用户通过该入口加入后可自动签到对应会议室，以减少操作步骤和音频反馈；启用动态画面时还会提示使用 Face Match 显示姓名，近距离检测当时默认开启且可按设备关闭。

### 用途

适用于携带笔记本进入会议室的参会者，可引导其使用 Companion mode，并减少手动选择会议室签到的步骤。

### 证据与限制

仅支持 Chrome 中的 Meet 网页端，检测限入会准备界面及进入 Companion mode 后的短暂时段；g.co/present 和 g.co/companion 页面本身不检测。官方仅验证认证外设，其他外设性能不保证；自动签到失败仍可手动签到，原文未提供检测准确率。

[原文](https://workspaceupdates.googleblog.com/2025/08/automatic-room-check-in-in-google-meet.html)
