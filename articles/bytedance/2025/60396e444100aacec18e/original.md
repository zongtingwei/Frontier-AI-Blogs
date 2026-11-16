# Depth Anything 3: A Single-Transformer Architecture for Space Reconstruction from Any Views

Source: https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views

# Depth Anything 3: A Single-Transformer Architecture for Space Reconstruction from Any Views

Date

2025-11-27

Category

Visual

**Depth Anything 3 (DA3),**

**a visual spatial**

**reconstruction model**.

**(1) Simple architecture**: Powered by just a single transformer—without any bespoke architecture, the model delivers strong visual pretraining capability. Its lightweight architecture makes training and deployment more efficient.

**(2) Unified representation**: The model employs the unified "depth-ray" representation, eliminating the need for additional multi-task training methods. This enables the model to focus on learning fundamental spatial geometric correlations, delivering more stable performance across tasks and improving both precision and efficiency.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omih37apm.gif)


DA3 can quickly complete 3D reconstruction across diverse scenes

**its philosophy of "simple design and precise focus,"**DA3 sets a new state-of-the-art (SOTA) in visual spatial reconstruction. It surpasses prior SOTA VGGT by an average of 35.7% in camera pose accuracy and 23.6% in geometric reconstruction accuracy. Notably, DA3 also raises the benchmark in monocular depth estimation, a task where DA2 had already delivered SOTA performance.


![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymih2iuh9.jpeg)


**The tech report and model code of DA3 are now publicly available:**

Tech Report：

https://arxiv.org/abs/2511.10647

Code Link：

https://github.com/ByteDance-Seed/depth-anything-3

GitHub：

https://depth-anything-3.github.io

HF Demo：

https://huggingface.co/spaces/depth-anything/depth-anything-3


## 1. Simplifying the Fundamentals: Distilling the Underlying Mechanisms of Spatial Reconstruction

**overly complex architectures and inefficiently coupled output representations**.

**"minimalist modeling"**as its core design principle, it aims to redefine the key fundamental capabilities that a model should possess.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omih3cwop.jpeg)


DA3 employs a single transformer, introduces an input-adaptive cross-view self-attention mechanism, and leverages a dual-DPT head to predict depth and ray maps from visual tokens.


- **Focusing on geometric essence with a single architecture**

**spatial geometric**

**reconstruction fundamentally relies on cross-view feature correlation**

**s**

**and global spatial modeling**. These tasks can be unified and handled under a single modeling mechanism without the need to design task-specific modules.

- **Achieving minimal yet sufficient outputs in visual spatial reconstruction**

**a unified "depth-ray" representation**. Here, depth indicates the distance from a pixel to the camera, while the ray represents the pixel's projection direction in 3D space. This representation fully and concisely encompasses the core geometric information required for 3D reconstruction, eliminating the need for additional, redundant task-specific representations.

## 2. High-Precision Output in a Single Step, Eliminating the Need For Iterative Optimization

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omih3ei8r.gif)


![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/mih2fnk8.jpg)

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/mih2fnza.jpg)

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/mih2focu.jpg)

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/mih2fomc.jpg)

3\. Team Vision: Achieving Human-Level Visual Recognition Capabilities
