# Gemini 3 Flash 的 Agentic Vision：用代码逐步检查图像

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-27

博客介绍 Gemini 3 Flash 的 Agentic Vision，通过“思考、行动、观察”循环生成并执行 Python，对图像裁剪、旋转、标注或计算，再将处理结果放回上下文继续检查。官方报告，启用代码执行后，多数视觉基准的质量提升为5%至10%；文中还引用建筑图纸平台准确率提高5%的案例，并展示手指计数和表格数据绘图。

### 用途

可为细小文字识别、高分辨率图纸检查、图像计数及视觉数据计算提供实现参考，通过局部图像和代码计算结果辅助回答。

### 证据与限制

基准提升和平台案例均为文中报告，正文未提供完整评测设置，不能推定所有任务都有相同收益。当时旋转和视觉数学仍需明确提示；网页搜索、反向图片搜索及其他模型规模支持属于探索或计划。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/agentic-vision-gemini-3-flash)
