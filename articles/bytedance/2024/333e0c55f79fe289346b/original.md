# DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention

Source: https://arxiv.org/pdf/2405.18428

## Page 1

DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention

                                                Lianghui Zhu 1,2,⋄       Zilong Huang 2            Bencheng Liao 1           Jun Hao Liew 2         Hanshu Yan 2
                                                                                  Jiashi Feng 2         Xinggang Wang 1

                                                       1                                                                                     2
                                                           School of EIC, Huazhong University of Science & Technology                            ByteDance




arXiv:2405.18428v2 [cs.CV] 26 Nov 2024
                                                                               Code & Models: hustvl/DiG




                                         Figure 1. Image generation with the proposed Diffusion Gated Linear Attention Transformers (DiG). We show selected samples from our
                                         class-conditional DiG-XL/2 models trained on ImageNet at 512 × 512 and 256 × 256 resolution, respectively.

                                                                  Abstract                                   formers (DiT). However, DiT models have faced challenges
                                                                                                             with quadratic complexity efficiency, especially when han-
                                         Diffusion models with large-scale pre-training have                 dling long sequences. In this paper, we aim to incorpo-
                                         achieved significant success in the field of visual content         rate the sub-quadratic modeling capability of Gated Linear
                                         generation, particularly exemplified by Diffusion Trans-            Attention (GLA) into the 2D diffusion backbone. Specifi-
                                                                                                             cally, we introduce Diffusion Gated Linear Attention Trans-
                                            ⋄  This work was done when Lianghui Zhu was interning at         formers (DiG), a simple, adoptable solution with minimal
                                         ByteDance.     Corresponding authors: Xinggang Wang (xgwang@
                                         hust.edu.cn) and Zilong Huang (zilong.huang2020@gmail.              parameter overhead. We offer two variants, i,e, a plain
                                         com)                                                                and U-shape architecture, showing superior efficiency and

## Page 2

competitive effectiveness. In addition to superior perfor-      unidirectional scanning modeling and lack of local aware-
mance to DiT and other sub-quadratic-time diffusion mod-        ness. Previous approaches [16, 23] have often addressed the
els at 256 × 256 resolution, DiG demonstrates greater ef-       first issue by performing bidirectional scanning within the
ficiency than these methods starting from a 512 resolution.     same block. Nevertheless, such methods result in a signifi-
Specifically, DiG-S/2 is 2.5× faster and saves 75.7% GPU        cant increase in time consumption and numerical instability
memory compared to DiT-S/2 at a 1792 resolution. Addi-          . To address these challenges, we propose Diffusion GLA
tionally, DiG-XL/2 is 4.2× faster than the Mamba-based          (DiG), which incorporates a lightweight spatial reorient &
model at a 1024 resolution and 1.8× faster than DiT with        enhancement module (SREM) for block-wise scanning di-
FlashAttention-2 at a 2048 resolution.                          rection controlling and local awareness. For the first issue,
                                                                SREM changes the sequence direction with minimal num-
                                                                ber of matrix operations and assigns different scanning in
1. Introduction                                                 a block-by-block manner. The scanning directions contain
                                                                four basic patterns and enable each patch in sequences to
In recent years, diffusion models [4, 20, 52, 55, 60]           be aware of other patches following 4 directions. For the
have emerged as potent deep generative models [13, 48]          second issue, we also incorporate a depth-wise convolution
renowned for their ability to generate high-quality im-         (DWConv) [9] in the SREM to provide local awareness with
ages. Their rapid evolution has spurred extensive applica-      extremely small amounts of parameters. Inspired by U-
tions across various fields, including image-to-image gener-    Net [49], we further propose a U-shape variant of DiG and
ation [8, 64], text-to-image generation [19, 46, 50], speech    analyze the improvements. Crucially, this paper presents
synthesis [7, 29], video generation [21, 33, 35], and 3D gen-   a systematic ablation study and a comprehensive evaluation
eration [42, 65]. Concurrent with the rapid development of      of the proposed modules and architectures. It is important to
sampling algorithms [32, 37, 53], the principal techniques      highlight that DiG adheres to the first practices of linear at-
have evolved into two main categories based on their ar-        tention transformers in diffusion generation, demonstrating
chitectural backbones: U-Net-based methods [20, 54] and         superior efficiency in quadratic and sub-quadratic diffusion
ViT-based methods [14]. U-Net-based approaches continue         models.
to leverage the convolutional neural network (CNN) archi-
                                                                    Compared with the ViT-based method, i.e., DiT [38],
tecture [31, 49], whose hierarchical feature modeling ability
                                                                DiG presents competitive performance on ImageNet [12]
benefits visual generation tasks. On the other hand, ViT-
                                                                256 × 256 generation when using the same hyper-
based methods [1, 38, 63] innovate by incorporating self-
                                                                parameters. Furthermore, DiG is more efficient in terms of
attention mechanisms [58] instead of traditional sampling
                                                                training speed and GPU memory starting from a 512 resolu-
blocks, resulting in streamlined yet effective performance.
                                                                tion. The efficiency in terms of memory and speed empow-
    Due to their excellent scalability in terms of perfor-
                                                                ers DiG to alleviate the resource constraint problem of long-
mance, ViT-based methods [38] have been adopted as
                                                                sequence visual generation tasks. Specifically, DiG demon-
backbones in the most advanced diffusion works, includ-
                                                                strates significant efficiency improvements over compara-
ing PixArt [5, 6], Sora [3], Stable Diffusion 3 [15], etc.
                                                                ble models: DiG-S/2 achieves a 2.5× faster training speed
However, the self-attention mechanism in ViT-based ar-
                                                                and saves 75.7% GPU memory compared to DiT-S/2 at a
chitectures scales quadratically with the input sequence
                                                                1792 × 1792 resolution as shown in Fig. 2. Furthermore,
length, making them resource-intensive when dealing with
                                                                with the same model size, DiG-XL/2 is 4.2× faster than the
long sequence generation tasks, e.g., high-resolution im-
                                                                recent Mamba-based diffusion model at 1024 resolution and
age generation and video generation. Recent works such
                                                                1.8× faster than DiT with well-designed CUDA-optimized
as Mamba [18], RWKV [39] and Gated Linear Attention
                                                                FlashAttention-2 [11] at 2048 resolution as shown in Fig. 3.
Transformer (GLA) [62], try to improve the long-sequence
                                                                    Our main contributions can be summarized as follows:
processing efficiency by integrating Recurrent Neural Net-
                                                                • We propose Diffusion GLA (DiG), which incorporates an
work (RNN) like architecture and hardware-aware algo-
                                                                   efficient DiG block for both global visual context model-
rithms. Since a data-dependent gating mechanism is crucial
                                                                   ing through block-wise scanning, and local visual aware-
for 1D modeling [44], GLA shows outstanding performance
                                                                   ness. To the best of our knowledge, DiG is the first explo-
among the above methods.
                                                                   ration for diffusion backbone with linear attention.
    Motivated by the success of GLA in the natural language
                                                                • Without the burden of quadratic attention, the proposed
processing domain, it is appealing that we can transfer this
                                                                   DiG exhibits higher efficiency in both training speed and
success from language generation to visual content gener-
                                                                   GPU memory cost while maintaining a similar model-
ation by designing a scalable and efficient diffusion back-
                                                                   ing ability as DiT. Notably, DiG is 4.2× faster than
bone with the advanced linear attention [10, 25, 26] method.
However, visual generation with linear models, such as              Multi-path scanning and summation can easily lead to numerical NaN
Mamba, RWKV, and GLA, often faces two challenges, i.e.,         during training [16].

## Page 3

(a) Speed Comparison                                                                              (b) GPU Memory Comparison
                                                                                                                              80                                                    OOM
                                 6.44               DiT-S/2        DiS-S/2         DiG-S/2                                                       DiT-S/2     DiS-S/2          DiG-S/2
                   6                                                                                                                                                      65.73




                                                                                                                                                                                        -75.7% memory
                                                                                                            GPU Memory (GB)
                       5.88                  4.85                                                                             60



FPS w/ log scale
                                                                                2.5× faster
                                                    3.97
                   4                        4.33           3.30                                                               40                                      38.98
                                                                  2.77

                                                                                                                                            Smaller
                                                    3.57
                                Faster
                                                                         2.21
                                                           2.76                                                                                               22.16
                   2                                                                    1.711.21                              20
                                                                  2.10
                                                                                                                                                12.10                     19.64
                                                                         1.38                                                    4.20 5.07 7.08                     15.95
                                                                                                                                                         9.90 12.56
                                                                                0.78 OOM                                             4.09 4.64 5.88 7.53
                   0                                                                                                           0
                       256 512 768 1024 1280 1536 1792 2048                                                                        256 512 768 1024 1280 1536 1792 2048
                                    Resolution                                                                                                 Resolution
Figure 2. Efficiency comparison among DiT [38] with Attention [58], DiS [16] with Mamba [18], and our DiG model. DiG achieves
higher training speed while costs lower GPU memory in dealing with high-resolution images. For example, DiG is 2.5× faster than DiT
and saves 75.7% GPU memory with a resolution of 1792 × 1792, i.e., 12544 tokens per image. Patch size for all models is 2.

                             (a) FPS Comparison w/ img_size = 1024                                                                     (b) FPS Comparison w/ img_size = 2048
           60                                                                                                                  9
                                             DiS           DiT      Flash-DiT                 DiG                                                      DiS       Flash-DiT              DiG


                                                                                                                                   1.5× faster

                       Faster 2.0× faster
           45
                                                                                                                               6

FPS        30                                                                                               FPS



                                                                                              4.2× faster                                                                                               2.8× faster
                                                                                                                                   Faster
                                                                                                                               3
           15

                   0                                                                                                           0
                                      S/2              B/2       L/2                  XL/2                                                   S/2           B/2       L/2                XL/2
                                                        Model Size                                                                                          Model Size
Figure 3. FPS comparison among DiS [16] with Mamba [18], DiT [38] with Attention [58], DiT with Flash Attention-2 (Flash-DiT) [11]
and our DiG model varying from different model sizes. We take DiG as a baseline. With a resolution of 1024 × 1024, DiG is 2.0× faster
than DiS at small size while 4.2× faster at XL size. Furthermore, DiG-XL/2 is 1.8× faster than the most well-designed high-optimized
Flash-DiT-XL/2 with a resolution of 2048 × 2048.

  the Mamba-based diffusion model at 1024 resolution                                                           ear attention [26] is essentially a linear RNN with matrix-
  and 1.8× faster than DiT with well-designed CUDA-                                                            valued-format hidden states. Linear attention introduces
  optimized FlashAttention-2 [11] at 2048 resolution.                                                          a similarity kernel k(x, y) with an associated feature map
• We conduct extensive experiments on the ImageNet 256×                                                        ϕ(·), i.e., k(x, y) = ⟨ϕ(x), ϕ(y)⟩. The calculation of out-
  256. The results demonstrate that DiG presents scal-                                                         put O ∈ RL×d (here L is the sequence length and d is the
  able ability and achieves comparable performance when                                                        dimension) can be represented as follows:
  compared with DiT. Besides, higher efficiency makes
                                                                                                                       Pt                             Pt
  DiG promising to serve as the next-generation backbone                                                                  i=1 k(Qt , Ki )Vi     ϕ(Qt ) i=1 ϕ(Ki )⊤ Vi
  for diffusion models in the context of large-scale long-                                                       Ot = P     t                =          Pt              ,
                                                                                                                            i=1 k(Qt , Ki )       ϕ(Qt ) i=1 ϕ(Ki )⊤
  sequence generation.                                                                                                                                                 (1)
                                                                                                                                                                    ϕ(Q   t )St
2. Related Work                                                                                                St = St−1 + ϕ(Ki )Vi , zt = zt−1 + ϕ(Ki )⊤ , Ot =                ,
                                                                                                                                                                     ϕ(Qt )zt
                                                                                                                                                                       (2)
2.1. Linear Attention Transformer
                                                                                                               where query Q, key K, value V have shapes of L × d and t
Different from standard autoregressive Transformer [59]                                                        is
                                                                                                               Pthe  index of current token. By denoting
                                                                                                                                                     Pt hidden state St =
                                                                                                                  t                                               ⊤
which models the global attention matrix, the original lin-                                                       i=1 ϕ(K i )V i and normalizer zt =    i=1 ϕ(Ki )  where

## Page 4

1
St ∈ Rd×d , zt ∈ Rd×1 , the Eq. (1) can be rewritten as the                    β = σ (XWβ + bβ ) τ ∈ RL×dv ,                          (6)
Eq. 2. Recent works set ϕ(·) to be the identity [34, 56] and
                                                                where t is the index of token, σ is the sigmoid function, b
remove zt [43], resulting linear attention Transformer with
                                                                is the bias term, and τ ∈ R is a temperature term. As shown
the following format:
                                                                in Fig. 4, the final output Yt is obtained as follows:
           St = St−1 + K⊤
                        t Vt ,      Ot = Qt St .         (3)
   Directly using a linear attention Transformer for visual     𝐒!"#        ⊙             ⊕                                     𝐒!
generation leads to poor performance due to the unidirec-                                 ⊗               ⊗         ⊙           𝐘!
tional modeling, so we propose a lightweight spatial reori-
ent & enhancement module to take care of both modeling                      𝐆!       𝐊!       𝐕!          𝐐!        𝐑!
global context in four directions block by block and local       𝐗!
information.
                                                                                    Figure 4. Pipeline of GLA.
2.2. Backbones in Diffusion Models
                                                                           S′t−1 = Gt ⊙ St−1 ∈ Rdk ×dv ,                              (7)
Existing diffusion models typically employ U-Net as back-
bones [17, 20, 47] for image generation. Recently, Vision                    St = S′t−1 + K⊤
                                                                                           t Vt ∈ R
                                                                                                    dk ×dv
                                                                                                           ,                          (8)
Transformer (ViT)-based backbones [1, 3, 5, 6, 38] receive                           ⊤
                                                                             Ot = Qt St ∈ R 1×dv
                                                                                                 ,                                    (9)
significant attention due to the scalability of transformer
and its natural fit for multi-modal learning. However, ViT-                  Rt = Swish(Xt Wr + br ) ∈ R1×dv ,                       (10)
based architectures suffer from quadratic complexity, lim-                                                            1×d
                                                                             Yt = (Rt ⊙ LN(Ot ))WO ∈ R                      ,        (11)
iting their practicability in long sequence generation tasks,
such as high-resolution image synthesis, video generation       where Swish is the Swish [45] activation function, and ⊙
etc. To mitigate this, recent works explore subquadratic-       is the element-wise multiplication operation. In subsequent
time approaches to efficiently handle long sequences. For       sections, we use GLA(·) to refer to the gated linear atten-
example, DiS [16], DiffuSSM [61], and ZigMa [23] employ         tion computation for the input sequence.
state-space models as diffusion backbones for better com-
putation efficiency. Diffusion-RWKV [61] adopt an RWKV          Diffusion Models. Before introducing the proposed
architecture in diffusion models for image generation.          method, we provide a brief review of diffusion models
    Our DiG also follows this line of research, aiming at       (DDPM) [20]. The DDPM takes noise as an input and sam-
improving the efficiency of long sequence processing by         ples images by iterative denoising the input. The forward
adopting Gated Linear Attention Transformer (GLA) as dif-       process of DDPM begins with a stochastic process where
fusion backbones. Our proposed adaptation maintains the         the initial image x0 is gradually corrupted by noise and is
fundamental structure and benefits of GLA while introduc-       finally transformed into a simpler, noise-dominated state.
ing a few crucial modifications necessary for generating        The forward noising process can be represented as follows:
high-fidelity visual data.
                                                                                            T
                                                                                            Y
3. Method                                                                 q(x1:T | x0 ) =         q(xt | xt−1 ),                     (12)
                                                                                            t=1
3.1. Preliminaries                                                                                   √
                                                                            q(xt | x0 ) = N (xt ;        ᾱt x0 , (1 − ᾱt )I),      (13)
Gated Linear Attention Transformer. The Gated Lin-
ear Attention Transformer (GLA) [62] combines a data-            where x1:T is the sequence of noised images from time
dependent gating mechanism and linear attention, achieving      t = 1 to t = T . Then, DDPM learns the reverse process
superior recurrent modeling performance. Given an input         that recovers the original image with learned µθ and Σθ :
X ∈ RL×d (here L is the sequence length and d is the di-
mension), GLA calculates the query, key, and value vectors            pθ (xt−1 | xt ) = N (xt−1 ; µθ (xt ), Σθ (xt )),               (14)
as follows:
                                                                where θ are the parameters of the denoiser, and are trained
         Q = XWQ , K = XWK , V = XWV ,                   (4)    with the variational lower bound [52] on the loglikelihood
                                                                of the observed data x0 .
where WQ , WK , and WV are linear projection weights.
The dimension number of Q, K is dk , and dv is for V.            L(θ) = −p(x0 | x1 )
Next, GLA compute the gating matrix G as follows:                         X
                                               1                        +    DKL (q ∗ (xt−1 | xt , x0 ) ∥ pθ (xt−1 | xt )),
Gt = αt⊤ βt ∈ Rdk ×dv , α = σ (XWα + bα ) τ ∈ RL×dk ,                          t
                                                  (5)                                                                                (15)

## Page 5

(a) Plain DiG                                       (b) U-shape DiG                                        (c) DiG Block
                                       Noised         Timestep 𝑡
   Noise               Σ               Latent
                                                                                  Noise           Σ
                                                                                               1                       SREM
   1               1                   1                                      1                  × 𝑅𝑒𝑠.
     × 𝑅𝑒𝑠.          × 𝑅𝑒𝑠.              × 𝑅𝑒𝑠.        Label 𝑦                  × 𝑅𝑒𝑠.         8
   8               8                   8                                      8
                                                                                                                         ⊕
   Linear and Reshape              Patchify            Embed                  Linear and Reshape                                         𝛼"
                                        1×1                                                                             Scale

                                   #                               Stage 1    #
         RMS Norm                  𝟓
                                       × DiG Block                                × DiG Block                        Feedforward
                                                                              𝟓
                                                                    Concat
 N×                                                                                                                                     γ", 𝛽"
                                           2×Down Sampling                            2×Up Sampling                 Scale & Shift
         DiG Block
                                   #                               Stage 2 #                                         RMS Norm
                                       ×                                          ×
                                   𝟓         DiG Block                        𝟓       DiG Block
  Patchify         Embed                                            Concat
    2×2
                                                                                                                         ⊕
                                           2×Down Sampling                            2×Up Sampling
                  Timestep 𝑡
                                                                   Stage 3
   Noised                                                                                                                                𝛼!
                                                        #                                                               Scale
   Latent                                                   ×
  1                                                     𝟓        DiG Block
     × 𝑅𝑒𝑠.         Label 𝑦
  16                                                                                                                 Gated Linear
                                                                                                                      Attention

   1          2    3           9         8        7         1      4      7            9      6       3             Scale & Shift
                                                                                                                                        γ!, 𝛽!


   4          5    6           6         5        4         2      5      8            8      5       2              RMS Norm              MLP

    7         8    9           3         2        1         3       6     9            7      4       1              Input Tokens          Cond.
         (d) Block-by-Block Scanning Directions of DiG Controlled by SREM
Figure 5. The overview of the proposed DiG models. The figure presents the (a) plain DiG, denoted as DiG, (b) U-shape DiG, denoted as
U-DiG, (c) DiG block, and (d) block-by-block scanning directions of DiG controlled by the SREM.

where L is the full loss. To further simplify the training                    of previous vision transformer architectures [1, 14, 38] to
process of DDPM, researchers reparameterize µθ as a noise                     propose plain DiG and U-shape DiG, which are denoted
prediction network ϵθ and minimize the mean squared error                     as DiG and U-DiG, respectively. DiG first takes a spatial
loss Lsimple between ϵθ (xt ) and the true Gaussian noise ϵt :                representation z output by the VAE encoder [28, 47] as in-
                                                                              put. For example, given a 256 × 256 × 3 image, we obtain
                  Lsimple (θ) = ∥ϵθ (xt ) − ϵt ∥22 .               (16)
                                                                              a spatial representation z of shape 32 × 32 × 4 after the
However, to train a diffusion model that can learn a vari-                    VAE encoder. DiG subsequently converts this spatial input
                                                                                                                   2
able reverse process covariance Σθ , we need to optimize the                  into a token sequence zp ∈ RT ×(P ·C) through a patchify
full DKL term. In this paper, we follow DiT [38]’s training                   layer, where T is length of token sequence, C is the number
recipe where we use the simple loss Lsimple to train the noise                of spatial representation channels, P is the size of image
prediction network ϵθ and use the full loss L to train the co-                patches, and halving P will quadruple T . Specifically, p for
variance prediction network Σθ . After the training process,                  DiG is 2, while for U-DiG, p is 1. Next, we linearly project
we follow the stochastic sampling process to generate im-                     the zp to the vector with dimension D and add frequency-
ages from the learned ϵθ and Σθ .                                             based positional embeddings Epos ∈ RT ×D to all projected
                                                                              tokens as follows:
3.2. Diffusion GLA
We present two variants of Diffusion GLA (DiG), as shown                                   z0 = [z1p W; z2p W; · · · ; zTp W] + Epos ,             (17)
in Fig. 5. Our goal is to be as faithful to the standard GLA
                                                                                                                                    2
architecture as possible to retain its scaling ability and high-              where ztp is the t-th patch of zp , W ∈ R(P ·C)×D is the
efficiency properties. We follow some of the best practices                   learnable projection matrix. As for conditional information

## Page 6

such as noise timesteps t ∈ R, and class labels y ∈ R, we                               Extra Operations
                                                                                                               If Stable?   Time (s)
adopt multi-layer perception (MLP) and embedding layer                                Matrix OPs Scaning
as timestep embedder and label embedder, respectively.             Bidirectional           3           1          ✘          2.18
                                                                   4-directional          13           3          ✘          4.02
            t = MLP(t),         y = Embed(y),             (18)
                                                                   Block-by-Block          2           0          ✔          1.56
where t ∈ R1×D is time embedding and y ∈ R1×D is                  Table 1. Experimental results of different scanning strategies.
label embedding. We then send the token sequence (zl−1 )          Given I = 32, p = 2, all experiments are conducted with XL size
to the l-th block of the DiG encoder, and obtain the output       models. Extra operations include matrix operations and scanning
zl . For the U-DiG variant, there are down-sampling and up-       operations, which both increase the time consumption.
sampling modules between different stages, and shortcuts
in the same stage. Finally, we normalize the output token         3.4. Architecture Details
sequence zL , and feed it to the linear projection head to        We use N DiG blocks, each operating at the hidden dimen-
get the final predicted noise p̂noise and predicted covariance    sion size D. Following previous works [14, 38, 62], we
p̂covariance , as follows:                                        follow standard transformer setting that scales N , D, and
                                                                  attention heads number. Particularly, we provide four con-
     zl = DiGl (zl−1 , t, y),    zn = Norm(zL ),          (19)    figurations: S, B, L, and XL, for the two different variants,
                                                                  as shown in the Table 2. They cover a wide range of flop
            p̂noise , p̂covariance = Linear(zn ),         (20)
                                                                  allocations, ranging from 4.10 Gflops to 89.40 Gflops, pre-
where DiGl is the l-th diffusion GLA block, L is the num-         senting a way to gauge the scaling performance and effi-
ber of blocks, and Norm is the normalization layer. The           ciency. Notably, DiG consumes 70.8% to 76.3% Gflops,
p̂noise and p̂covariance have the same shape as the input         and U-DiG only consumes 66.0% to 67.6% Gflops when
spatial representation, i.e., 32 × 32 × 4.                        compared with the same model size DiT baselines. Both
                                                                  the proposed two variants are computationally efficient.
3.3. DiG Block
                                                                  3.5. Efficiency Analysis
The original GLA block processes input sequence in a re-
current manner, which only enables causal modeling for 1-         GPU contains two important components, i.e., high band-
D sequence. Previous methods [16, 23] employ multi-path           width memory (HBM) and SRAM. HBM has a bigger
scanning within the same block to model global context, but       memory size but SRAM has a larger bandwidth. To make
this leads to a significant increase in time consumption and      full use of SRAM and modeling sequences in a parallel
numerical instability [16], as shown in Table 1. To model         form, we follow GLA to split a whole sequence into many
the global context efficiently, we introduce the DiG block as     chunks that can complete calculations on SRAM. We de-
shown in Fig. 5, which incorporates a spatial reorient & en-      note the chunk size as M , the training complexity is thus
                                                                      T
hancement module (SREM) that enables lightweight spatial          O( M  (M 2 D + M D2 )) = O(T M D + T D2 ), which is less
recognition and controls block-wise scanning directions.          than the traditional attention’s complexity O(T 2 D) when
    Specifically, we present the forward process of DiG           T > D. Furthermore, the scaling analysis of speed and
block in Algo. 1. Following the widespread usage of adap-         GPU memory are shown in Fig. 2 and Fig. 3, which demon-
tive normalization layers [40] in GANs [2, 24] and dif-           strate the high efficiency of the proposed DiG: DiG shows
fusion models [13, 38], we add and normalize the input            notable efficiency gains: DiG-S/2 is 2.5× faster and saves
timestep embedding t and label embedding y to regress             75.7% GPU memory compared to DiT-S/2 at 1792 × 1792.
the scale parameter α, γ, and shift parameter β. Next, we         Additionally, DiG-XL/2 is 4.2× faster than the Mamba-
launch gated linear attention (GLA) and feedforward net-          based model at 1024 resolution and 1.8× faster than DiT
work (FFN) with the adjustment of regressed adaptive layer        with FlashAttention-2 at 2048.
norm (adaLN) parameters. Then, we reshape the sequence
to 2D and launch a lightweight 3 × 3 depth-wise convolu-          4. Experiment
tion (DWConv2d) layer to perceive local spatial informa-
tion. However, we notice that using traditional initialization
                                                                  4.1. Experimental Settings
for DWConv2d leads to slow convergence because convo-             Datasets and metrics. Following previous works [38],
lutional weights are dispersed around. To address this prob-      we use ImageNet [12] for class-conditional image gener-
lem, we use identity initialization that only sets the convolu-   ation learning at a resolution of 256 × 256. The Ima-
tional kernel center as 1, and the surroundings to 0. Lastly,     geNet dataset contains 1,281,167 training images varying
we alternate transpose and flip operations block-by-block         from 1,000 different classes. We use horizontal flipping
to efficiently control block-wise scanning directions using       for data augmentation. We measure the generation perfor-
minimal number of matrix operations.                              mance with Frechet Inception Distance (FID) [36], Incep-

## Page 7

SREM Module                      Algorithm 1: DiG Block Process.
                                                   Input: token sequence zl−1 : (B, T, D), timestep embed t : (B, 1, D), label embed y : (B, 1, D)
                                                   Output: token sequence zl : (B, T, D)
          Flip              Flatten           1    α1 , β1 , γ1 , α2 , β2 , γ2 : (B, 1, D) ← MLP(t + y) // regress parameters of adaLN
                                              2    z′l−1 : (B, T, D) ← zl−1 + α1 ⊙ GLA(Norm(zl−1 ) ⊙ (1 + γ1 ) + β1 ))
         Flatten           Transpose          3 z′′                  ′                    ′
                                                  l−1 : (B, T, D) ← zl−1 + α2 ⊙ FFN(Norm(zl−1 ) ⊙ (1 + γ2 ) + β2 ))
                                                  ′′
                                                            √    √                               ′′
         No                     Yes
                                              4 z
                                                  l−1 : (B, T, T, D) ← DWConv2d(reshape2d(zl−1 )) // SREM module
                 𝑙 % 2 == 0                   5    if l % 2 == 0 then
                                                                   √ √
                                               6         z′′                              ′′
                                                          l−1 : (B, T, T, D) ← transpose(zl−1 ) // transpose the token matrix every two block

                 DW Conv                       7          zl : (B, T, D) ← flatten(z′′
                                                                                    l−1 ) // flatten the token matrix into 1-D sequence
                                              8    end
                                              9    else
                 Reshape 2D                               z′′                         ′′
                                              10
                                                           l−1 : (B, T, D) ← flatten(zl−1 ) // flatten the token matrix into 1-D sequence

                                              11          zl : (B, T, D) ← flip(z′′
                                                                                 l−1 ) // flip the token sequence every two block

 Figure 6. Details of the Spatial Reori- 12 end
 ent & Enhancement Module (SREM). 13 Return: zl

                                                                                                200           DiG-B/2       DiG-L/2        DiG-XL/2
                                                                     GflopsDiG
 Model             Layers N     Hidden Size D             Gflops     GflopsDiT                                DiG-S/8       DiG-S/4        DiG-S/2
                                                                                                160
 DiG-S                12               384                4.30       70.8%
 DiG-B                12                768               17.07      74.1%
                                                                                                120

                                                                                      FID-50K
 DiG-L                24               1024               61.66      76.3%
 DiG-XL               28               1152               89.40      75.3%
 U-DiG-S              20               128                4.10       67.6%                       80
 U-DiG-B              20               256                15.20      66.0%
 U-DiG-L              40               320                53.57      66.3%                       40
 U-DiG-XL             40               416                79.09      66.6%
Table 2. Details of DiG models. We follow DiT [38] model config-                                  0
urations for the Small (S), Base (B), Large (L), and XLarge (XL)                                       100K          200K           300K       400K
variants. Given I = 32, p = 2 for DiG, p = 1 for U-DiG.                                                              Iteration
tion Score [51], sFID [36], and Precision/Recall [30].                               Figure 7. Scaling analysis with DiG model scales and patch sizes.
                                                                                     for DWConv2d (the ✔  ✗ symbol), leads to worse FID, while
Implementation details. We use AdamW optimizer with
                                                                                     the DWConv2d with identity initialization can improve per-
a constant learning rate of 1e − 4. Following the previ-
                                                                                     formance a lot. The experiment with DWConv2d proves
ous works [38], we utilize the exponential moving average
                                                                                     the importance of identity initialization and local aware-
(EMA) of DiG weights during training with a decay rate of
                                                                                     ness. The experiment with full SREM brings the best per-
0.9999. We generate all images with the EMA model. For
                                                                                     formance, taking care of both local information and global
the training of ImageNet, we use an off-the-shelf pretrained
                                                                                     context. Experiments in the last three rows indicate that the
variational autoencoder (VAE) [27, 48].
                                                                                     more suitable position for SREM is after the FFN.
4.2. Model Analysis
Effect of spatial reorient & enhancement module. As                                  Scaling model scales and patch sizes. We investigate the
shown in Table 3, we analyze the effectiveness of the pro-                           scaling ability of DiG among four different model scales
posed spatial reorient & enhancement module (SREM).                                  and three patch sizes on the ImageNet dataset. As depicted
We take the DiT-S/2 as our baseline method. The naive                                in Fig. 7, the performance improves as the models scale
plain DiG with only causal modeling has significantly fewer                          from S/2 to XL/2 and the patch size from 2 to 8. The re-
flops and parameters, but also poor FID performance due                              sults demonstrate the scaling ability of DiG, indicating its
to the lack of global context. We first add the bidirec-                             potential as a large foundational diffusion model.
tional scanning to DiG and observe significant improve-
ment, i.e., 69.28 FID, which demonstrates the importance                             Structural ablation from DiG to U-DiG. We evaluate
of global context. Experiment without identity initialization                        the structural benefits from DiG to U-DiG. As shown in

## Page 8

Spatial Reorient & Enhancement Module
   Model                                                                   SREM Position        Flops (G)    Params (M)    FID-50K
               Bidirectional DWConv2d 4 − directional
   Baseline Method.
   DiT-S/2                                                                                         6.06         33.0            68.4
   Ours.
   DiG-S/2                                                                                         4.29         33.0           175.84
   DiG-S/2              ✔                                                     After FFN            4.29         33.0           69.28
   DiG-S/2              ✔                   ✗
                                            ✔                                 After FFN            4.30         33.1           96.83
   DiG-S/2              ✔                   ✔                                 After FFN            4.30         33.1           63.84
   DiG-S/2              ✔                   ✔                   ✔             After FFN            4.30         33.1            62.06
   DiG-S/2              ✔                   ✔                   ✔            Before Attn.          4.30         33.1            62.34
   DiG-S/2              ✔                   ✔                   ✔        Between Attn. & FFN       4.30         33.1            62.93
Table 3. Ablation of the proposed Spatial Reorient & Enhancement Module (SREM). We validate the effectiveness of each SREM compo-
                                                                                              ✗ ) means use DWConv2d without the
nent and use the same hyperparameters for all models. The “half right and half wrong symbol” (✔
identity initialization. We mark the best result in bold.

  Model                     FID↓    sFID↓        IS↑     P↑         R↑                                                     FID-50K
                                                                                        w/ short cut   w/ hierarchy
  ADM [13]                  10.94   6.02        100.98   0.69   0.63                                                   IN-256 IN-512
  ADM-U                      7.49   5.13        127.49   0.72   0.63
                                                                           DiT-S/2                                     68.40       NaN
  ADM-G                      4.59   5.25        186.70   0.82   0.52
  ADM-G, ADM-U               3.94   6.14        215.84   0.83   0.53       DiG-S/2                                     62.06       99.04
  CDM [22]                  4.88      -         158.71    -         -      DiG-S/2          ✔                          57.01       91.42
                                                                           U-DiG-S/1        ✔               ✔          52.20       82.62
  LDM-8 [48]                15.51     -          79.03   0.65   0.63
  LDM-8-G                    7.76     -         209.52   0.84   0.35             Table 5. Structural ablation from DiG to U-DiG.
  LDM-4-G                    3.95     -         178.22   0.81   0.55
  LDM-4-G                    3.60     -         247.67   0.87   0.48     4.3. Main Results
  Other sub-quadratic-time diffusion methods.
                                                                         We mainly compare the proposed plain DiG with DiT [38].
  DiM-H/2 [57]              2.40      -           -        -      -      For class-conditional image generation on ImageNet 256 ×
  DiS-H/2 [16]              2.10    4.55        271.32   0.82   0.58
                                                                         256, as shown in Table 4, the proposed DiG has fewer
  DiMSUM-L/2-G [41]         2.11    0.59          -        -      -
                                                                         FLOPs but outperforms DiT among four model scales
  Baselines and Ours.
                                                                         with 400K training iterations with the same hyperparame-
  DiT-S/2 (400K) [38]       68.40     -           -        -      -      ters. Furthermore, the DiG-XL/2 (1.2M) with classifier-free
  DiG-S/2 (400K)            62.06   11.77       22.81    0.39   0.56
                                                                         guidance also presents competitive results when compared
  DiT-B/2 (400K)            43.47     -           -        -      -      with concurrent sub-quadratic-time diffusion methods.
  DiG-B/2 (400K)            39.50   8.50        37.21    0.51   0.63
  DiT-L/2 (400K)            23.33     -           -        -      -      5. Conclusion
  DiG-L/2 (400K)            22.90   6.91        59.87    0.60   0.64
  DiT-XL/2 (400K)           19.47     -           -        -      -      In this work, we present DiG, a cost-effective alternative
  DiG-XL/2 (400K)           18.53   6.06        68.53    0.63   0.64     to the vanilla Transformer for diffusion models in image
  DiT-XL/2 (7M)             9.62    6.85        121.50   0.67   0.67     generation tasks. In particular, DiG explores Gated Linear
  DiG-XL/2 (1.2M)           8.60    6.46        130.03   0.68   0.68     Attention Transformers (GLA), attaining comparable ef-
  DiT-XL/2-G (7M)           2.27    4.60        278.24   0.83   0.57     fectiveness and superior efficiency in long-sequence image
  DiG-XL/2-G (1.2M)         2.07    4.53        278.95   0.82   0.60     generation tasks. Experimentally, DiG shows comparable
Table 4. Benchmarking class-conditional image generation on Im-          performance to prior diffusion models on class-conditional
ageNet 256 × 256. DiG models adopt the same hyperparameters              ImageNet 256 × 256 benchmark while significantly reduc-
as DiT [38] for fair comparison. G is the classifier-free guidance.      ing the computational burden starting from a 512 resolu-
We mark the best results in bold.                                        tion. We hope this work can open up the possibility for
                                                                         other long-sequence generation tasks, such as video and au-
Table 5, both the shortcut and hierarchical structures con-              dio modeling.
tribute positively to the metrics. Notably, for the genera-
tion task at a 512 resolution, U-DiG-S/1 achieves a remark-              Limitations. Although DiG shows superior efficiency in
able improvement over DiG-S/2, with an FID gain exceed-                  diffusion image generation, building a large foundation
ing 16.2, which demonstrates the effectiveness of U-DiG in               model like Sora [3] upon DiG is still an area that needs to
generating high-resolution images.                                       be explored further.

## Page 9

References                                                                Mostafa Dehghani, Matthias Minderer, Georg Heigold, Syl-
                                                                          vain Gelly, et al. An image is worth 16x16 words: Trans-
 [1] Fan Bao, Shen Nie, Kaiwen Xue, Yue Cao, Chongxuan Li,                formers for image recognition at scale. arXiv preprint
     Hang Su, and Jun Zhu. All are worth words: A vit backbone            arXiv:2010.11929, 2020. 2, 5, 6
     for diffusion models. In Proceedings of the IEEE/CVF Con-
                                                                     [15] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim
     ference on Computer Vision and Pattern Recognition, pages
                                                                          Entezari, Jonas Müller, Harry Saini, Yam Levi, Dominik
     22669–22679, 2023. 2, 4, 5
                                                                          Lorenz, Axel Sauer, Frederic Boesel, et al. Scaling rectified
 [2] Andrew Brock, Jeff Donahue, and Karen Simonyan. Large                flow transformers for high-resolution image synthesis. arXiv
     scale gan training for high fidelity natural image synthesis.        preprint arXiv:2403.03206, 2024. 2
     arXiv preprint arXiv:1809.11096, 2018. 6
                                                                     [16] Zhengcong Fei, Mingyuan Fan, Changqian Yu, and Junshi
 [3] Tim Brooks, Bill Peebles, Connor Holmes, Will DePue,
                                                                          Huang. Scalable diffusion models with state space backbone.
     Yufei Guo, Li Jing, David Schnurr, Joe Taylor, Troy Luh-
                                                                          arXiv preprint arXiv:2402.05608, 2024. 2, 3, 4, 6, 8
     man, Eric Luhman, Clarence Ng, Ricky Wang, and Aditya
                                                                     [17] Yunxiang Fu, Chaoqi Chen, and Yizhou Yu. Lamamba-diff:
     Ramesh. Video generation models as world simulators.
                                                                          Linear-time high-fidelity diffusion models based on local at-
     2024. 2, 4, 8
                                                                          tention and mamba. arXiv preprint arXiv:2408.02615, 2024.
 [4] Hanqun Cao, Cheng Tan, Zhangyang Gao, Yilun Xu,
                                                                          4
     Guangyong Chen, Pheng-Ann Heng, and Stan Z Li. A sur-
                                                                     [18] Albert Gu and Tri Dao. Mamba: Linear-time sequence
     vey on generative diffusion models. IEEE Transactions on
                                                                          modeling with selective state spaces.        arXiv preprint
     Knowledge and Data Engineering, 2024. 2
                                                                          arXiv:2312.00752, 2023. 2, 3
 [5] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze
     Xie, Yue Wu, Zhongdao Wang, James Kwok, Ping Luo,               [19] Shuyang Gu, Dong Chen, Jianmin Bao, Fang Wen, Bo
     Huchuan Lu, et al. Pixart-alpha: Fast training of diffusion          Zhang, Dongdong Chen, Lu Yuan, and Baining Guo. Vec-
     transformer for photorealistic text-to-image synthesis. arXiv        tor quantized diffusion model for text-to-image synthesis. In
     preprint arXiv:2310.00426, 2023. 2, 4                                Proceedings of the IEEE/CVF Conference on Computer Vi-
                                                                          sion and Pattern Recognition, pages 10696–10706, 2022. 2
 [6] Junsong Chen, Chongjian Ge, Enze Xie, Yue Wu, Lewei
     Yao, Xiaozhe Ren, Zhongdao Wang, Ping Luo, Huchuan Lu,          [20] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising dif-
     and Zhenguo Li. Pixart-sigma: Weak-to-strong training of             fusion probabilistic models. Advances in neural information
     diffusion transformer for 4k text-to-image generation. arXiv         processing systems, 33:6840–6851, 2020. 2, 4
     preprint arXiv:2403.04692, 2024. 2, 4                           [21] Jonathan Ho, William Chan, Chitwan Saharia, Jay Whang,
 [7] Nanxin Chen, Yu Zhang, Heiga Zen, Ron J Weiss, Mo-                   Ruiqi Gao, Alexey Gritsenko, Diederik P Kingma, Ben
     hammad Norouzi, and William Chan. Wavegrad: Esti-                    Poole, Mohammad Norouzi, David J Fleet, et al. Imagen
     mating gradients for waveform generation. arXiv preprint             video: High definition video generation with diffusion mod-
     arXiv:2009.00713, 2020. 2                                            els. arXiv preprint arXiv:2210.02303, 2022. 2
 [8] Jooyoung Choi, Sungwon Kim, Yonghyun Jeong, Youngjune           [22] Jonathan Ho, Chitwan Saharia, William Chan, David J Fleet,
     Gwon, and Sungroh Yoon. Ilvr: Conditioning method for                Mohammad Norouzi, and Tim Salimans. Cascaded diffu-
     denoising diffusion probabilistic models. arXiv preprint             sion models for high fidelity image generation. Journal of
     arXiv:2108.02938, 2021. 2                                            Machine Learning Research, 23(47):1–33, 2022. 8
 [9] François Chollet. Xception: Deep learning with depthwise       [23] Vincent Tao Hu, Stefan Andreas Baumann, Ming Gui, Olga
     separable convolutions. In Proceedings of the IEEE con-              Grebenkova, Pingchuan Ma, Johannes Fischer, and Bjorn
     ference on computer vision and pattern recognition, pages            Ommer. Zigma: Zigzag mamba diffusion model. arXiv
     1251–1258, 2017. 2                                                   preprint arXiv:2403.13802, 2024. 2, 4, 6
[10] Krzysztof Choromanski, Valerii Likhosherstov, David Do-         [24] Tero Karras, Samuli Laine, and Timo Aila. A style-based
     han, Xingyou Song, Andreea Gane, Tamas Sarlos, Peter                 generator architecture for generative adversarial networks.
     Hawkins, Jared Davis, Afroz Mohiuddin, Lukasz Kaiser,                In Proceedings of the IEEE/CVF conference on computer vi-
     et al. Rethinking attention with performers. arXiv preprint          sion and pattern recognition, pages 4401–4410, 2019. 6
     arXiv:2009.14794, 2020. 2                                       [25] Jungo Kasai, Hao Peng, Yizhe Zhang, Dani Yogatama,
[11] Tri Dao.      Flashattention-2: Faster attention with bet-           Gabriel Ilharco, Nikolaos Pappas, Yi Mao, Weizhu Chen,
     ter parallelism and work partitioning.        arXiv preprint         and Noah A Smith. Finetuning pretrained transformers into
     arXiv:2307.08691, 2023. 2, 3                                         rnns. arXiv preprint arXiv:2103.13076, 2021. 2
[12] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li,          [26] Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, and
     and Li Fei-Fei. Imagenet: A large-scale hierarchical image           François Fleuret. Transformers are rnns: Fast autoregressive
     database. In 2009 IEEE conference on computer vision and             transformers with linear attention. In International confer-
     pattern recognition, pages 248–255. Ieee, 2009. 2, 6                 ence on machine learning, pages 5156–5165. PMLR, 2020.
[13] Prafulla Dhariwal and Alexander Nichol. Diffusion models             2, 3
     beat gans on image synthesis. Advances in neural informa-       [27] Diederik P Kingma and Max Welling. Auto-encoding varia-
     tion processing systems, 34:8780–8794, 2021. 2, 6, 8                 tional bayes. arXiv preprint arXiv:1312.6114, 2013. 7
[14] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov,          [28] Diederik P Kingma and Max Welling. Auto-encoding varia-
     Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner,                  tional bayes. arXiv preprint arXiv:1312.6114, 2013. 5

## Page 10

[29] Zhifeng Kong, Wei Ping, Jiaji Huang, Kexin Zhao, and            [44] Zhen Qin, Songlin Yang, and Yiran Zhong. Hierarchically
     Bryan Catanzaro. Diffwave: A versatile diffusion model for           gated recurrent neural network for sequence modeling. Ad-
     audio synthesis. arXiv preprint arXiv:2009.09761, 2020. 2            vances in Neural Information Processing Systems, 36, 2024.
[30] Tuomas Kynkäänniemi, Tero Karras, Samuli Laine, Jaakko             2
     Lehtinen, and Timo Aila. Improved precision and recall met-     [45] Prajit Ramachandran, Barret Zoph, and Quoc V. Le. Search-
     ric for assessing generative models. Advances in neural in-          ing for activation functions, 2017. 4
     formation processing systems, 32, 2019. 7                       [46] Aditya Ramesh, Prafulla Dhariwal, Alex Nichol, Casey Chu,
[31] Yann LeCun, Léon Bottou, Yoshua Bengio, and Patrick                 and Mark Chen. Hierarchical text-conditional image gener-
     Haffner. Gradient-based learning applied to document recog-          ation with clip latents. arXiv preprint arXiv:2204.06125, 1
     nition. Proceedings of the IEEE, 86(11):2278–2324, 1998.             (2):3, 2022. 2
     2                                                               [47] Robin Rombach, Andreas Blattmann, Dominik Lorenz,
[32] Cheng Lu, Yuhao Zhou, Fan Bao, Jianfei Chen, Chongxuan               Patrick Esser, and Björn Ommer. High-resolution image
     Li, and Jun Zhu. Dpm-solver: A fast ode solver for diffusion         synthesis with latent diffusion models. In Proceedings of
     probabilistic model sampling in around 10 steps. Advances            the IEEE/CVF conference on computer vision and pattern
     in Neural Information Processing Systems, 35:5775–5787,              recognition, pages 10684–10695, 2022. 4, 5
     2022. 2                                                         [48] Robin Rombach, Andreas Blattmann, Dominik Lorenz,
[33] Xin Ma, Yaohui Wang, Gengyun Jia, Xinyuan Chen, Zi-                  Patrick Esser, and Björn Ommer. High-resolution image
     wei Liu, Yuan-Fang Li, Cunjian Chen, and Yu Qiao. Latte:             synthesis with latent diffusion models. In Proceedings of
     Latent diffusion transformer for video generation. arXiv             the IEEE/CVF conference on computer vision and pattern
     preprint arXiv:2401.03048, 2024. 2                                   recognition, pages 10684–10695, 2022. 2, 7, 8
[34] Huanru Henry Mao.              Fine-tuning pre-trained trans-   [49] Olaf Ronneberger, Philipp Fischer, and Thomas Brox. U-
     formers into decaying fast weights.           arXiv preprint         net: Convolutional networks for biomedical image segmen-
     arXiv:2210.04243, 2022. 4                                            tation. In Medical image computing and computer-assisted
[35] Kangfu Mei and Vishal Patel. Vidm: Video implicit diffusion          intervention–MICCAI 2015: 18th international conference,
     models. In Proceedings of the AAAI Conference on Artificial          Munich, Germany, October 5-9, 2015, proceedings, part III
     Intelligence, pages 9117–9125, 2023. 2                               18, pages 234–241. Springer, 2015. 2
[36] Charlie Nash, Jacob Menick, Sander Dieleman, and Peter W
                                                                     [50] Chitwan Saharia, William Chan, Saurabh Saxena, Lala
     Battaglia. Generating images with sparse representations.
                                                                          Li, Jay Whang, Emily L Denton, Kamyar Ghasemipour,
     arXiv preprint arXiv:2103.03841, 2021. 6, 7
                                                                          Raphael Gontijo Lopes, Burcu Karagol Ayan, Tim Salimans,
[37] Alexander Quinn Nichol and Prafulla Dhariwal. Improved
                                                                          et al. Photorealistic text-to-image diffusion models with deep
     denoising diffusion probabilistic models. In International
                                                                          language understanding. Advances in neural information
     conference on machine learning, pages 8162–8171. PMLR,
                                                                          processing systems, 35:36479–36494, 2022. 2
     2021. 2
                                                                     [51] Tim Salimans, Ian Goodfellow, Wojciech Zaremba, Vicki
[38] William Peebles and Saining Xie. Scalable diffusion models
                                                                          Cheung, Alec Radford, and Xi Chen. Improved techniques
     with transformers. In Proceedings of the IEEE/CVF Inter-
                                                                          for training gans. Advances in neural information processing
     national Conference on Computer Vision, pages 4195–4205,
                                                                          systems, 29, 2016. 7
     2023. 2, 3, 4, 5, 6, 7, 8
                                                                     [52] Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan,
[39] Bo Peng, Eric Alcaide, Quentin Anthony, Alon Albalak,
                                                                          and Surya Ganguli. Deep unsupervised learning using
     Samuel Arcadinho, Huanqi Cao, Xin Cheng, Michael
                                                                          nonequilibrium thermodynamics. In International confer-
     Chung, Matteo Grella, Kranthi Kiran GV, et al. Rwkv:
                                                                          ence on machine learning, pages 2256–2265. PMLR, 2015.
     Reinventing rnns for the transformer era. arXiv preprint
                                                                          2, 4
     arXiv:2305.13048, 2023. 2
[40] Ethan Perez, Florian Strub, Harm De Vries, Vincent Du-          [53] Jiaming Song, Chenlin Meng, and Stefano Ermon.
     moulin, and Aaron Courville. Film: Visual reasoning with a           Denoising diffusion implicit models.           arXiv preprint
     general conditioning layer. In Proceedings of the AAAI con-          arXiv:2010.02502, 2020. 2
     ference on artificial intelligence, 2018. 6                     [54] Yang Song and Stefano Ermon. Generative modeling by esti-
[41] Hao Phung, Quan Dao, Trung Tuan Dao, Hoang Phan, Dim-                mating gradients of the data distribution. Advances in neural
     itris N Metaxas, and Anh Tuan Tran. Dimsum: Diffusion                information processing systems, 32, 2019. 2
     mamba-a scalable and unified spatial-frequency method for       [55] Yang Song, Jascha Sohl-Dickstein, Diederik P Kingma, Ab-
     image generation. In The Thirty-eighth Annual Conference             hishek Kumar, Stefano Ermon, and Ben Poole. Score-based
     on Neural Information Processing Systems. 8                          generative modeling through stochastic differential equa-
[42] Ben Poole, Ajay Jain, Jonathan T Barron, and Ben Milden-             tions. arXiv preprint arXiv:2011.13456, 2020. 2
     hall. Dreamfusion: Text-to-3d using 2d diffusion. arXiv         [56] Yutao Sun, Li Dong, Shaohan Huang, Shuming Ma, Yuqing
     preprint arXiv:2209.14988, 2022. 2                                   Xia, Jilong Xue, Jianyong Wang, and Furu Wei. Retentive
[43] Zhen Qin, Dong Li, Weigao Sun, Weixuan Sun, Xuyang                   network: A successor to transformer for large language mod-
     Shen, Xiaodong Han, Yunshen Wei, Baohong Lv, Fei Yuan,               els. arXiv preprint arXiv:2307.08621, 2023. 4
     Xiao Luo, et al. Scaling transnormer to 175 billion parame-     [57] Yao Teng, Yue Wu, Han Shi, Xuefei Ning, Guohao Dai, Yu
     ters. arXiv preprint arXiv:2307.14995, 2023. 4                       Wang, Zhenguo Li, and Xihui Liu. Dim: Diffusion mamba

## Page 11

for efficient high-resolution image synthesis. arXiv preprint
     arXiv:2405.14224, 2024. 8
[58] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko-
     reit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia
     Polosukhin. Attention is all you need. Advances in neural
     information processing systems, 30, 2017. 2, 3
[59] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko-
     reit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia
     Polosukhin. Attention is all you need. Advances in neural
     information processing systems, 30, 2017. 3
[60] Enze Xie, Junsong Chen, Junyu Chen, Han Cai, Yujun Lin,
     Zhekai Zhang, Muyang Li, Yao Lu, and Song Han. Sana: Ef-
     ficient high-resolution image synthesis with linear diffusion
     transformers. arXiv preprint arXiv:2410.10629, 2024. 2
[61] Jing Nathan Yan, Jiatao Gu, and Alexander M Rush.
     Diffusion models without attention.           arXiv preprint
     arXiv:2311.18257, 2023. 4
[62] Songlin Yang, Bailin Wang, Yikang Shen, Rameswar
     Panda, and Yoon Kim.           Gated linear attention trans-
     formers with hardware-efficient training. arXiv preprint
     arXiv:2312.06635, 2023. 2, 4, 6
[63] Xiulong Yang, Sheng-Min Shih, Yinlin Fu, Xiaoting
     Zhao, and Shihao Ji.         Your vit is secretly a hybrid
     discriminative-generative diffusion model. arXiv preprint
     arXiv:2208.07791, 2022. 2
[64] Min Zhao, Fan Bao, Chongxuan Li, and Jun Zhu. Egsde:
     Unpaired image-to-image translation via energy-guided
     stochastic differential equations. Advances in Neural Infor-
     mation Processing Systems, 35:3609–3623, 2022. 2
[65] Zhizhuo Zhou and Shubham Tulsiani. Sparsefusion: Dis-
     tilling view-conditioned diffusion for 3d reconstruction. In
     Proceedings of the IEEE/CVF Conference on Computer Vi-
     sion and Pattern Recognition, pages 12588–12597, 2023. 2

## Page 12

DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention
                                                     Supplementary Material
    ImageNet 512 × 512
                                                                     Algorithm 3: 4-directional Scanning.
    Model                 FID↓    sFID↓      IS↑      P↑     R↑
                                                                      Input: token sequence zin : (B, T, D)
    DiT-XL/2 (400K)       20.94      6.78    66.30    0.74   0.58
    DiG-XL/2 (400K)       17.36      6.12    69.42    0.75   0.63     Output: token sequence zout : (B, T, D)
Table 6. Comparing the proposed DiG against DiT on Imagenet          1   z′out,1 : (B, T, D) ← GLA(zin )
512 × 512 benchmark.                                                     /* Extra Operations */
6. Comparison on Larger Image Size                                   2   zin,2 : (B, T, D) ← flip(zin )
We additionally compare the performance of our plain                 3   z′out,2 : (B, T, D) ← GLA(zin,2 )
DiG-XL/2 and DiT-XL/2 on ImageNet 512 × 512 class-
                                                                       /* Flip the sequence to ensure the
conditional image generation. As shown in Table 6, DiG-
                                                                            same direction as zout,1 */
XL/2 outperforms DiT-XL/2 under the same training itera-
                                                                        ′                           ′
tions.                                                               4 zout,2→1 : (B, T, D) ← flip(zout,2 )

                                                                     5   zin,3 : (B, T, D) ←
7. Details of Different Scanning Strategies                               flatten(transpose(reshape2d(zin )))
As mentioned in Section 3.3, traditional multi-path scan-            6   z′out,3 : (B, T, D) ← GLA(zin,3 )
ning methods of causal modeling often lead to numerical
                                                                     7   z′out,3→1 : (B, T, D) ←
instability and complex extra operations. Algorithm 2, Al-
                                                                          flatten(transpose(reshape2d(z′out,3 )))
gorithm 3, and Algorithm 4 present the details of differ-
ent scanning methods, respectively. “GLA” is the scanning            8   zin,4 : (B, T, D) ← flip(zin,3 )
operator. “flip”, “reshape2d”, “transpose”, “flatten”, and           9   z′out,4 : (B, T, D) ← GLA(zin,4 )
“+” are the matrix operators. It can be seen that bidirec-
tional scanning and 4-directional scanning require many ex-         10   z′out,4→1 : (B, T, D) ←
tra matrix operations and scanning operations.                            flatten(transpose(reshape2d(flip(z′out,3 ))))
                                                                    11   zout : (B, T, D) ←
 Algorithm 2: Bidirectional Scanning.                                     z′out,1 + z′out,2→1 + z′out,3→1 + z′out,4→1
  Input: token sequence zin : (B, T, D)                             12   Return: zout
  Output: token sequence zout : (B, T, D)
1   z′out,1 : (B, T, D) ← GLA(zin )
    /* Extra Operations */                                           Algorithm 4: Block-by-Block Scanning.
2   zin,2 : (B, T, D) ← flip(zin )                                    Input: token sequence zin : (B, T, D)
3   z′out,2 : (B, T, D) ← GLA(zin,2 )                                 Output: token sequence zout : (B, T, D)
                                                                     1   z′out : (B, T, D) ← GLA(zin )
    /* Flip the sequence to ensure the
       same direction as zout,1 */                                       /* Extra Operations */
4   z′out,2→1 : (B, T, D) ← flip(z′out,2 )                           2   if l % 2 == 0 then
                      ′        ′
5 zout : (B, T, D) ← zout,1 + zout,2→1                               3       zout : (B, T, D) ← flip(z′out )
6   Return: zout                                                     4   end
                                                                     5   else
                                                                     6       zout : (B, T, D) ←
8. Additional Visualizations                                                  flatten(transpose(reshape2d(z′out )))

We also present additional visualizations of DiG-XL/2 with           7   end
resolutions of 256 × 256 and 512 × 512 in Figure 8- 19.              8   Return: zout

## Page 13

Figure 8. Uncurated 256 × 256 DiG-XL/2 samples.   Figure 9. Uncurated 256 × 256 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0              Classifier-free guidance scale = 4.0
Class label = “golden retriever” (207)            Class label = “husky” (250)

## Page 14

Figure 10. Uncurated 256 × 256 DiG-XL/2 samples.   Figure 11. Uncurated 256 × 256 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0               Classifier-free guidance scale = 4.0
Class label = “arctic fox” (279)                   Class label = “volcano” (980)

## Page 15

Figure 12. Uncurated 256 × 256 DiG-XL/2 samples.   Figure 13. Uncurated 256 × 256 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0               Classifier-free guidance scale = 4.0
Class label = “loggerhead sea turtle” (33)         Class label = “sulphur-crested cockatoo” (89)

## Page 16

Figure 14. Uncurated 512 × 512 DiG-XL/2 samples.   Figure 15. Uncurated 512 × 512 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0               Classifier-free guidance scale = 4.0
Class label = “macaw” (88)                         Class label = “arctic wolf” (270)

## Page 17

Figure 16. Uncurated 512 × 512 DiG-XL/2 samples.   Figure 17. Uncurated 512 × 512 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0               Classifier-free guidance scale = 4.0
Class label = “lion” (291)                         Class label = “red panda” (387)

## Page 18

Figure 18. Uncurated 512 × 512 DiG-XL/2 samples.   Figure 19. Uncurated 512 × 512 DiG-XL/2 samples.
Classifier-free guidance scale = 4.0               Classifier-free guidance scale = 4.0
Class label = “panda” (388)                        Class label = “ice cream” (928)
