# Qwen-SVG 技术报告：以纯代码表示统一视觉-语言-音频生成

[阿里 Qwen 报告目录](../../../../indexes/zh/qwen/reports.md) · [原始 PDF](files/6989fea1add97b62d8567b27a0394ba3e0fbffb7c48cdbdfc12ed410c1d7f954.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 Qwen-SVG，一个以可执行代码作为视觉、语言与音频统一表示的多模态生成系统。核心思路是将三种模态都表达为具有显式语义的纯代码：CodeImage 用 SVG 路径、渐变描述静态图像，CodeVideo 以 CSS keyframes 和 <animateTransform> 描述运动，CodeLanguage 用 <text> 排版或 <path> 轮廓绘制书法字形，新提出的 CodeAudio 基于改进离散余弦变换（MDCT，2N 窗长、N 跳步，16kHz 时 64ms 窗/32ms 跳），用自定义 <audio> 和 <cosine> 标签存储帧时间戳、频点索引、量化系数与增益（如 q9 profile 中量化值 -9 到 9 映射到系数幅度），由 JavaScript 渲染器 overlap-add 重建波形。基于该表示，系统将九类任务统一为条件代码生成，包括文本到代码语言/图像/视频/音频、像素图/视频到代码视频，以及文本或参考图驱动的音视频联合生成。报告以示例形式展示各任务生成结果，如将吉他照片转为矢量路径、由静帧生成船只平移 560 像素的关键帧动画等。报告称纯代码表示消除了模态间表征差异并具备可解释性。

### 用途

可用于了解如何用可编辑代码（SVG/CSS/自定义音频标签）统一表达多模态生成任务，以及 CodeAudio 的 MDCT 编码、增益控制与 JavaScript 解码合成细节；对研究向量图形生成、可解释多模态表征和代码式音视频合成有方法参考价值。

### 证据与限制

报告以示例演示为主，未提供系统性定量评测基准、与基线模型的对比数据或用户研究；渲染效果受 SVG/CSS 能力限制，主要展示风格化卡通与物体级场景；音频为有损参数化近似，重建质量边界未给出客观指标；结论中统一生成范式的有效性属作者观点。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen-SVG/main/Qwen-SVG-tech-report.pdf)
