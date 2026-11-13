---
article_id: 992dfcd82176c8c82d76
source_content_hash: 1226f660340c4653a5812c0d70a3d0045023e26a73763daa03c81a0beae0d694
generated_at: '2026-11-13T15:47:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 1226f660340c4653a581
source_anchor: Our experiments in Fig. 2 show that the simplest way to increase performance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:55+00:00'
  source_content_hash: 1226f660340c4653a5812c0d70a3d0045023e26a73763daa03c81a0beae0d694
---

# Neural GPU：模型扩展、课程学习与算法泛化的局限

报告研究Neural GPU能否从算术样例学到可推广至更长输入的算法，该架构随输入长度反复应用共享卷积，提供二次量级计算；实验在13项任务上对各配置运行约15个随机种子，以更长测试输入上整段输出准确率超过99%的种子比例衡量泛化。增大模型和设计课程均能改善结果，十进制乘法采用二进制、四进制再到十进制的课程优于经五进制过渡，扩大模型则通过中间激活转存CPU及减小批量缓解显存限制；混合算术表达式在长度41上训练后，对长度201的二进制表达式取得30%的完整答案准确率。报告同时发现随机长输入上的高准确率掩盖了结构性失败：模型会在长进位链、对称数字及大量前导零上出错，1121个十进制加法训练种子中94%的模型在进位长度7至9位时错误率跨过50%，加入训练长度内的困难样例仍未解决更长进位问题，输入对齐也呈现帮助加法却损害乘法的任务差异。

**阅读价值：**为算法学习实验提供可复用的评估思路：同时检查随机种子成功率、整段输出准确率、长度外推，以及长进位和前导零等结构化测试，避免仅凭随机测试判断模型已掌握算法。

**证据与限制：**长输入泛化属于有限测试上的经验结果，并非任意长度、任意输入均正确的证明；效果依赖模型规模、课程和初始化，二进制复杂表达式的结果不能外推至十进制表达式，报告中的极长进位训练次数估计也只是粗略外推。

[原文](https://arxiv.org/pdf/1611.00736)
