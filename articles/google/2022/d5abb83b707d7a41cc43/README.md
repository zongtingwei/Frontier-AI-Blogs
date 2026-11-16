# Google Meet优化虚拟机环境中的会议质量

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-11-30

Google Meet现在可以检测是否运行在Citrix或VMWare等VDI环境中，并自动调整以获得更好的视频和音频性能。该优化还可降低VDI的CPU、GPU和内存需求，从而改善会议质量和整体性能。管理员需要在Chrome中启用Enterprise Hardware Platform API策略，终端用户无需操作。

### 用途

适合通过虚拟桌面参加Google Meet的组织，可用于降低虚拟机资源压力并改善会议体验。

### 证据与限制

博客描述的是自动优化机制，没有提供具体音视频指标、资源节省比例或独立测试结果；管理员必须先启用相应Chrome策略。

[原文](https://workspaceupdates.googleblog.com/2022/11/improved-meeting-quality-for-virtual-machines.html)
