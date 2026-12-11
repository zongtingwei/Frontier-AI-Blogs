# Qwen-SVG：用纯代码统一表示视觉、语言与音频生成

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

博客介绍 Qwen-SVG 框架，将图像、视频、文字和音频统一编码为单个 SVG 代码文件：视觉用 `<path>` 和 `<linearGradient>` 绘制形状与光影，视频用 `<animateTransform>` 和 CSS keyframes 驱动动画，文字用 `<text>` 排版或用路径记录笔画，音频则以 `<cosine>` 元素存储基于 MDCT 变换的量化余弦系数，由 JavaScript 解码器合成波形。文中给出茶场景、蝴蝶动画、中英文书法及语音重建等示例，其中一个语音样本用 107 行代码重建 73,168 个采样点。

### 用途

可下载博客附带的 SVG 源文件在浏览器中直接查看代码如何渲染图像、动画、字幕并解码音频；音频部分详细说明了 16 kHz 采样、64 ms 窗长、32 ms 帧移等编码参数，适合了解以代码为统一多模态表示的具体实现方式。

### 证据与限制

博客为官方技术介绍，示例均为精选演示；作者自述 SVG 的表达能力有限，Qwen-SVG 尚无法刻画真实世界的全部复杂性，属于初步探索，文中未给出与其他生成方法的系统评测对比。

[原文](https://qwen.ai/blog?id=qwen-svg)
