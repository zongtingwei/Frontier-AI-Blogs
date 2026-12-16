# SeedVR: Seeding Infinity in Diffusion Transformer Towards Generic Video Restoration

Source: https://arxiv.org/pdf/2501.01320

## Page 1

SeedVR: Seeding Infinity in Diffusion Transformer
                                                                         Towards Generic Video Restoration

                                                    Jianyi Wang1,2∗            Zhijie Lin2 Meng Wei2 Yang Zhao2 Ceyuan Yang2                                  Fei Xiao2
                                                                                         Chen Change Loy1 Lu Jiang2
                                                                         1                                                            2
                                                                             Nanyang Technological University                             ByteDance




arXiv:2501.01320v4 [cs.CV] 22 Mar 2025
                                                                               https://iceclear.github.io/projects/seedvr/




                                         Figure 1. Speed and performance comparisons. SeedVR demonstrates impressive restoration capabilities, offering fine details and enhanced
                                         visual realism. Despite its 2.48B parameters, SeedVR is over 2× faster than existing diffusion-based video restoration approaches [20, 64, 82].
                                         With delicate designs, SeedVR is as efficient as the Stable Diffusion Upscaler [2], even with five times the parameter count. (Zoom-in for
                                         best view)

                                                                    Abstract                                       advances in diffusion-based restoration, these methods of-
                                                                                                                   ten face limitations in generation capability and sampling
                                          Video restoration poses non-trivial challenges in maintain-              efficiency. In this work, we present SeedVR, a diffusion
                                         ing fidelity while recovering temporally consistent details               transformer designed to handle real-world video restoration
                                         from unknown degradations in the wild. Despite recent                     with arbitrary length and resolution. The core design of
                                                                                                                   SeedVR lies in the shifted window attention that facilitates
                                             ∗ Work was done during Jianyi Wang’s internship at ByteDance in       effective restoration on long video sequences. SeedVR fur-
                                         Singapore. (iceclearwjy@gmail.com)                                        ther supports variable-sized windows near the boundary of

## Page 2

both spatial and temporal dimensions, overcoming the reso-         previous methods [31, 73, 74], our Swin-MMDiT adopts
lution constraints of traditional window attention. Equipped       a significantly larger attention window of 64 × 64 over an
with contemporary practices, including causal video au-            8 × 8 compressed latent, compared to the 8 × 8 pixel space
toencoder, mixed image and video training, and progressive         commonly used in window attention for low-level vision
training, SeedVR achieves highly-competitive performance           tasks [31, 73, 74]. When processing arbitrary input reso-
on both synthetic and real-world benchmarks, as well as            lutions with Swin-MMDiT using a large window, we can
AI-generated videos. Extensive experiments demonstrate             no longer assume that the input spatial dimensions will be
SeedVR’s superiority over existing methods for generic video       multiples of the window size. Additionally, the shifted win-
restoration.                                                       dow mechanism in Swin results in uneven 3D windows near
                                                                   the boundaries of the space-time volume. To address these,
                                                                   we design a 3D rotary position embedding [48] within each
1. Introduction                                                    window to model the varying-sized windows.
                                                                      To enhance the SeedVR training, we further incorporate
Generic video restoration (VR) is a classical computer vision      several techniques inspired by recent work. First, building on
task, seeking to reconstruct high-quality (HQ) outputs from        Yu et al. [71], we develop a causal video variational autoen-
low-quality (LQ) input videos. A broad range of works have         coder (CVVAE) that compresses time and space by factors
been proposed to tackle the challenges posed by complex            of 4 and 8, respectively. This CVVAE significantly reduces
and often unknown degradations [6, 56, 61, 81] encountered         the computational cost of VR, especially for high-resolution
in real-world VR scenarios [4, 5, 32, 33, 55, 63].                 videos, while maintaining high reconstruction quality. Sec-
    More recently, diffusion-based image [54, 60, 70] and          ond, motivated by Dehghani et al. [15], we train SeedVR on
video restoration methods [12, 20, 64, 67, 82], often built on     images and videos with native and varying resolutions. Fi-
U-Net architectures with full-attention layers, have shown         nally, we employ a multi-stage progressive training strategy
promise in addressing the issues found in previous ap-             to accelerate convergence on large-scale datasets. Extensive
proaches such as over-smoothing. However, the attention            experimental results demonstrate that our SeedVR performs
design in diffusion leads to significant computational costs       steadily well across various VSR benchmarks from differ-
and performance degradation when processing resolutions            ent sources, serving as a strong baseline for VR in diverse
different from those used during training, limiting their appli-   real-world scenarios, as shown in Figure 1. See the supple-
cability for restoring long-duration, high-resolution videos.      mentary materials for the videos.
    As such, previous VR approaches [12, 20, 64, 67, 82]              To our knowledge, SeedVR is among the earliest explo-
rely on patch-based sampling [24, 54], i.e., dividing the          rations on training a large scalable diffusion transformer
input video into overlapping spatial-temporal patches and          model designed for generic video restoration. The main
fusing these patches using a Gaussian kernel at each diffu-        contributions are as follows: 1) We tackle the key challenge
sion step. The large overlap (e.g., 50% of the patch size),        in diffusion-based VR, i.e., handling inputs with arbitrary
required for ensuring a coherent output without visible patch      resolutions, by proposing simple yet effective diffusion trans-
boundaries, often leads to considerably slow inference speed.      former blocks based on a shifted window attention mecha-
This inefficiency becomes even more pronounced when pro-           nism. 2) We further develop a casual video autoencoder, con-
cessing long videos at high resolutions. For instance, VEn-        siderably improving both training and inference efficiency
hancer [20] takes 387 seconds to generate 31 frames at a res-      while achieving favorable video reconstruction quality. As
olution of 1344 × 768 with 50 sampling steps, even when us-        shown in Figure 1, SeedVR is at least 2× faster than exist-
ing only temporal overlap. Likewise, Upscale-A-Video [82],         ing diffusion-based VR methods [20, 64, 82], despite having
using a spatial overlapping of 384 × 384 and a temporal over-      2.48B parameters, which is over 3.5× more than Upscale-
lapping of 2, takes 414 seconds to process the same video          A-Video [82]. 3) By leveraging large-scale joint training on
clip, rendering it less practical for real-world use.              images and videos, along with multi-scale progressive train-
    In this work, we present SeedVR, a Diffusion Trans-            ing, SeedVR achieves state-of-the-art performance across
former (DiT) model designed for generic video restoration          diverse benchmarks, outperforming existing approaches by
(VR) that tackles resolution constraints efficiently. We pro-      a large margin. Serving as the largest-ever diffusion trans-
pose a design using large non-overlapping window attention         former model towards generic VR, we believe SeedVR will
in DiT, which we found effective for achieving competi-            push the frontiers of advanced VR and inspire future research
tive VR quality at a lower computational cost. Specifically,       in developing large vision models for real-world VR.
SeedVR uses MMDiT [17] as its backbone and replaces full
self-attention with a window attention mechanism. While            2. Related Work
various window attention designs have been explored, we
aim to keep our design as simple as possible and hence use         Attention Mechanism in Restoration. Early restora-
the Swin attention [35], resulting in Swin-MMDiT. Unlike           tion approaches that adopted CNN-based architectures [4–

## Page 3

6, 22, 23, 46, 50, 55] typically struggled to capture long-       32, 33, 55, 69] focus primarily on synthetic data, result-
range pixel dependencies due to limited receptive fields. Re-     ing in limited effectiveness for real-world VR. Later ap-
cent advances in transformer models have inspired a series        proaches [6, 61, 77] have shifted towards real-world VR,
of restoration methods [7, 11, 31, 33, 61, 83, 84] that intro-    yet still struggle to produce realistic textures due to lim-
duce attention mechanisms into restoration networks, fur-         ited generative capabilities. Motivated by recent advances
ther improving performance on restoration benchmarks. To          in diffusion models [21, 39, 45, 47, 62], several diffuison-
mitigate the quadratic complexity of the self-attention mech-     based VR approaches [20, 64, 82] have emerged, showing
anism [52], many of these approaches [11, 31, 33, 83, 84]         impressive performance. While fine-tuning from a diffusion
use window attention to reduce computational costs. For in-       prior [45, 57] provides efficiency, these methods still inherit
stance, SwinIR [31] adopts Swin Transformer [35] with a 8×        limitations inherent to diffusion priors. In particular, they use
8 window attention. SRFormer [83] and SRFormerV2 [84]             a basic autoencoder without temporal compression, result-
further increase the window size to 24 × 24 and 40 × 40,          ing in inefficient training and inference. Additionally, their
respectively, to enhance performance. Despite these im-           reliance on full attention imposes resolution constraints, fur-
provements, limited window sizes still restrict the recep-        ther increasing the inference cost. Unlike existing diffusion-
tive field, especially in diffusion models where text em-         based VR approaches, we redesign the whole architecture
beddings interact with image embeddings within each win-          with an efficient video autoencoder and a flexible window
dow. As a result, existing diffusion-based restoration meth-      attention mechanism, achieving effective and efficient VR
ods [20, 45, 54, 60, 70, 82] continue to rely on full attention   with arbitrary length and resolution.
to achieve effective restoration with text guidance.
   In this study, we focus on investigating the window at-        3. Methodology
tention mechanism within a diffusion transformer for VR.          We focus on effective VR with arbitrary lengths and reso-
By employing a substantially larger attention window, i.e.,       lutions, which is still underexplored. As depicted in Fig-
64 × 64 in an 8× compressed latent space, our method              ure 1a, our approach employs a similar architecture follow-
interacts with text prompts and captures long-range depen-        ing SD3 [17], where a pretrained autoencoder is applied to
dencies. We also introduce variable-sized windows near            compress the input video into latent space, and the corre-
the boundaries of each dimension, reducing resolution con-        sponding text prompt is encoded by three pretrained, frozen
straints. This design allows our approach to circumvent the       text encoders [13, 42, 43]. To relax the resolution constraints
reliance on tiled sampling strategies [24, 54] enables direct     of the MMDiT block used in SD3, we introduce a Swin-
application to VR tasks with any length and resolution.           MMDiT block based on a shifted window mechanism, as
Diffusion Transformer. The development of DiT [40] has            detailed in Sec. 3.1. We further present our casual video
made diffusion transformer the prevailing architecture for        autoencoder in Sec. 3.2, which significantly improves the
diffusion models [8–10, 17, 19, 25, 27, 30, 34, 41, 65, 78].      training and inference efficiency compared to existing ap-
To reduce the high computational cost of generating high-         proaches [20, 64, 82]. In Sec. 3.3, we discuss the train-
resolution images and videos, common approaches include           ing strategies to effectively train our model on large-scale
using separate temporal and spatial attention [78], applying      datasets.
token compression [8] and generating outputs in a multi-
stage manner [25]. Instead of relying on the full atten-          3.1. Shifted Window Based MM-DiT
tion mechanism, FIT [10] interleaves window attention and         MMDiT has been proven to be an effective transformer
global attention with two types of transformer. While this        block by SD3 [17], where separate weights are applied to
method is efficient, it falls short of handling variable-sized    the two modalities, i.e., visual input and text, thus enabling
inputs in VR. Inf-DiT [65] enables upscaling on images            a bidirectional flow of information between visual features
of varying shapes and resolutions by using local attention        and text tokens. However, the full attention nature of
in an autoregressive manner, though it is limited by a fi-        MMDiT makes it unsuitable for VR, which requires the
nite receptive field. The approach most similar to ours           capability of handling inputs with arbitrary lengths and
is VideoPoet [27], which uses three types of 2D window            resolutions. To this end, we introduce a shifted window
attention for video super-resolution, each performing self-       attention mechanism into MMDiT, which we call as
attention within a local window aligned along one of three        Swin-MMDiT. Given a video feature X ∈ RT ×H×W ×d
axes. However, this method still struggles with arbitrary         and a text embedding Ctext ∈ RL×d , the video feature
input shapes, as it requires a full attention operation along     is first flattened to X ′ ∈ RT HW ×d , following the NaViT
one axis. In contrast, our approach introduces a flexible 3D      scheme [15]. For MMDiT [17], it directly extracts
window attention that can be effectively applied to VR with       (QX ′ , KX ′ , VX ′ ) and (Qtext , Ktext , Vtext ) from X ′ and
varying resolutions.                                              Ctext , respectively. Full attention is then applied on
Video Restoration. Most previous works [4, 5, 12, 29,             the concatenation Cat(·) of the extracted features, i.e.,

## Page 4

…
                                                                Caption                                                 …
                                                                                                              Swin-MMDiT-Block n

                                                                                                                   Unflatten
                                                                T5 XXL                                          Window Partition
                                                                                                                    Flatten
       Add Noise                     C                 C       CLIP-G/14
                                                               CLIP-L/14                                        Video Attention
                                 Patching &                                                                              𝑄𝑋 ′
                                   Flatten                                                                     …                 …      …
                                   Linear             Linear
                                                                Pooled                                                                  …
                                                                                                                        …
                                                                                                                   𝐶𝑎𝑡(𝐾𝑋 ′ , 𝐾𝑡𝑒𝑥𝑡 )




        Diffusion Transformer
                                                                 MLP             Shifted
                                      Swin-MMDiT-Block 1                                                        Text Attention
                                                                                                                         𝑄𝑡𝑒𝑥𝑡
                                      Swin-MMDiT-Block 2           +                                           …                 …      …
                                               …                 MLP
                                                                                                                                        …
                                                                                                                      …
                                                               Sinusoidal
                                      Swin-MMDiT-Block n
                                                               Encoding                                                 …
                                                                                                                   𝐶𝑎𝑡(𝐾𝑋 ′ , 𝐾𝑡𝑒𝑥𝑡 )



                                                               Timestep
                                 Modulation                                                                  Swin-MMDiT-Block n+1

                                                                                                                 Video Attention
                                   Linear
                                                                                                                 Text Attention

                                                                                                                         …
                                Unpatching &
                                 Unflatten




                                (a) Overall Architecture                                     (b) Swin-MMDiT Details
Figure 2. Model architecture and the details of Swin-MMDiT of SeedVR. Our approach introduces a shifted window mechanism into the
transformer block, bypassing the resolution constrain of vanilla attention. We further adopt large attention windows around the center and
variable-sized windows near the boundary, enabling long-range dependency capturing given inputs of any length and size.

(Cat(QX ′ , Qtext ), Cat(KX ′ , Ktext ), Cat(VX ′ , Vtext )).               dow, avoiding the resolution bias introduced by positional
Instead of using the standard full attention, our Swin-                     embeddings.
MMDiT employs two types of window attention: a regular                         As shown in Figure 2, for simplicity, we use separate
window attention starting from the top-left unflattened pixel               attention mechanisms for video and text features instead of
of X, and a shifted window attention, offset by half the                    the single multi-modality attention in MMDiT [17]. Specif-
window size from the regular windows.                                       ically, the key and value of the video window features and
                                                                            text features are concatenated. We then compute attention by
   As shown in Figure 1b, the first transformer block uses                  calculating the similarity between the concatenated key and
regular window attention with a t × h × w window. Specif-                   value with the query of the video window and text features,
ically, the video feature X is first divided into ( Tt + 1) ×               respectively. This approach does not increase computational
(H            W
  h + 1) × ( w + 1) windows, with some windows smaller                      cost, and in practice, we observe no significant drop in per-
than t × h × w. In Swin Transformer [35, 36], a cyclic-                     formance.
shifting strategy with a masking mechanism is required to
make the window size divisible by the feature map size. In
                                                                            3.2. Causal Video VAE
contrast, our Swin-MMDiT benefits from the flexibility of
NaViT and Flash attention [14]. Here, the partitioned win-                  To process video input, existing diffusion-based VR meth-
dow features are flattened into a concatenated 2D tensor, and               ods [20, 64, 82] typically fine-tune a pretrained image autoen-
attention is calculated within each window, eliminating the                 coder for video by inserting 3D convolution layers. Without
need for complex masking strategies on the 3D feature map.                  temporal compression, these video autoencoders are ineffi-
The subsequent transformer block applies shifted window                     cient for both training and inference. Moreover, the limited
attention, where windows are offset by ( 2t , h2 , w2 ) before at-          number of latent channels ( i.e., 4) prevents these autoen-
tention is calculated similarly to regular window attention.                coders from reconstructing videos with high quality. Instead
For attention calculations, we replace the absolute 2D posi-                of fine-tuning a pretrained image autoencoder, we train a
tional frequency embeddings used in SD3 with 3D relative                    video autoencoder from scratch with the following improve-
rotary positional embeddings (RoPE) [48] within each win-                   ments: 1) We use a causal 3D residual block rather than a

## Page 5

ResBlock3D




                                                                                  Spat.-Temp. Down                             Spat.-Temp. Down
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           GroupNorm



  CausalConv3D   ResBlock3D   ResBlock3D   Spat. Down   ResBlock3D   ResBlock3D                      ResBlock3D   ResBlock3D                      ResBlock3D   ResBlock3D                 ResBlock3D   ResBlock3D   GroupNorm   CausalConv3D   CausalConv3D   ResBlock3D   ResBlock3D   ResBlock3D   Spat.-Temp. Up   ResBlock3D   ResBlock3D   ResBlock3D   Spat.-Temp. Up   ResBlock3D   ResBlock3D   ResBlock3D              ResBlock3D   ResBlock3D   ResBlock3D                 ResBlock3D   ResBlock3D   GroupNorm   CausalConv3D
                                                                                                                                                                            Spat. Attn.                                                                                                                                                                                                                              Spat. Up                                          Spat. Attn.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          CausalConv3D

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           GroupNorm

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          CausalConv3D




Figure 3. The model architecture of casual video autoencoder. In contrast to naively inflating an existing image autoenoder, we redesign a
casual video VAE with spatial-temporal compression capability to achieve a strong reconstruction capability.
vanilla 3D block to capture spatial-temporal representations.                                                                                                                                                                                                                                                         LQ conditions, which is crucial for training real-world VR
In this way, our video autoencoder is capable of handling                                                                                                                                                                                                                                                             models. Furthermore, eliminating the need to load pretrained
long videos by cutting them into clips. 2) We increase the                                                                                                                                                                                                                                                            VAE and text models saves GPU memory, allowing for a
latent channels to 16 following SD3 [17], to increase the                                                                                                                                                                                                                                                             larger batch size for training.
model capacity for better reconstruction. 3) We apply a                                                                                                                                                                                                                                                               Progressively Growing Up of Resolution and Duration.
temporal compression factor of 4 for more efficient video                                                                                                                                                                                                                                                             Our model is trained based on SD3-Medium [17] with 2.2B
encoding. The overall architecture is shown in Figure 3. We                                                                                                                                                                                                                                                           parameters. Although SD3-Medium handles high resolu-
follow the common practice [17] to train our casual video                                                                                                                                                                                                                                                             tions, e.g., 1024 × 1024, we found it challenging to directly
VAE on a large dataset with ℓ1 loss, LPIPS loss [75] and                                                                                                                                                                                                                                                              adapt it into a VR model with our architecture at that reso-
GAN loss [18].                                                                                                                                                                                                                                                                                                        lution. Instead, we begin by tuning on short, low-resolution
                                                                                                                                                                                                                                                                                                                      videos (5 frames at 256 × 256) and progressively increase
3.3. Large-scale Training                                                                                                                                                                                                                                                                                             the lengths and resolutions to (9 frames at 512 × 512) and
Training a large-scale VR model on millions of high-                                                                                                                                                                                                                                                                  eventually 21 frames at 768×768. The final model is trained
resolution videos is challenging and remains under-explored.                                                                                                                                                                                                                                                          on data with varying lengths and resolutions. We observe a
Existing VR approaches [20, 64, 82] are trained on limited                                                                                                                                                                                                                                                            rapid convergence with this progressive tuning strategy.
resources, which inevitably hinders their ability to generalize                                                                                                                                                                                                                                                       Injecting Noise to Condition. We follow existing meth-
to more complex, real-world VR tasks. Besides model archi-                                                                                                                                                                                                                                                            ods [6, 56, 82] to create synthetic LQ-HQ image and video
tectures, we extend our exploration to include more diverse                                                                                                                                                                                                                                                           pairs for training. While effective, we observe a degradation
training data and training strategies to scale up the training.                                                                                                                                                                                                                                                       gap between synthetic LQ videos and real-world ones, as
Large-scale Mixed Data of Images and Videos. By virtue                                                                                                                                                                                                                                                                synthetic videos typically exhibit much more severe degra-
of the flexibility of our model architecture, we can train the                                                                                                                                                                                                                                                        dations than those found in real-world videos. Simply low-
model on image and video data simultaneously. To this end,                                                                                                                                                                                                                                                            ering the degradation level for synthetic training data could
we first collect a large-scale mixed dataset of images and                                                                                                                                                                                                                                                            weaken the model’s generative ability, so instead, we fol-
videos. Specifically, we collect about 10 million images                                                                                                                                                                                                                                                              low the strategy of injecting random noise to the latent LQ
and 5 million videos. The images vary in resolution, with                                                                                                                                                                                                                                                             condition [3, 82]. This is done by diffusing the condition as
                                                                                                                                                                                                                                                                                                                         τ
most exceeding 1024 × 1024 pixels. The videos are 720p,                                                                                                                                                                                                                                                               CLQ   = ατ CLQ + στ ϵ, where ϵ ∼ N (0, I), τ is the noise
randomly cropped from higher-resolution videos to improve                                                                                                                                                                                                                                                             level associated with the early steps in the noise schedule
training efficiency. In practice, we observe that cropping                                                                                                                                                                                                                                                            defined by αt and σt .
yields better performance than resizing. To ensure high-                                                                                                                                                                                                                                                                   Besides adding noise to the LQ condition, we enable the
quality data, we further apply several evaluation metrics [1,                                                                                                                                                                                                                                                         flexible use of the text encoder by randomly replacing the
26, 53, 58] to filter out low-quality samples.                                                                                                                                                                                                                                                                        text input to each of the three text encoders with null prompts,
Precomputing Latents and Text Embeddings. Training on                                                                                                                                                                                                                                                                 similar to SD3 [17]. Although a similar approach could be
high-resolution data poses challenges for training efficiency                                                                                                                                                                                                                                                         applied to LQ conditions to enhance the model’s generative
due to the slow encoding speed required to convert large                                                                                                                                                                                                                                                              capability, we found that excessively strong generative ability
videos into latent space with the pretrained VAE. In practice,                                                                                                                                                                                                                                                        often results in reduced output fidelity. Therefore, we opted
encoding a 720p video with 21 frames takes approximately                                                                                                                                                                                                                                                              not to include it in the final model.
2.9s on average, roughly as long as a single forward pass of
the diffusion transformer model. In addition, encoding the                                                                                                                                                                                                                                                            4. Experiments
low-quality (LQ) condition also requires VAE processing,
doubling the encoding time per training iteration. By pre-                                                                                                                                                                                                                                                            Implementation Details. We train SeedVR on 256 NVIDIA
computing high-quality (HQ) and LQ video latent features                                                                                                                                                                                                                                                              H100-80G GPUs with around 150 720p frames per batch
along with text embeddings, we can achieve a 4× speed up                                                                                                                                                                                                                                                              per GPU. We initialize the model parameters from SD3-
in training. Applying diverse degradations on large-scale                                                                                                                                                                                                                                                             Medium [17] and train the full model following the strate-
data also ensures sufficient random degradations applied to                                                                                                                                                                                                                                                           gies discussed in Sec. 3.3. We mostly follow the training

## Page 6

Table 1. Quantitative comparisons on VSR benchmarks from diverse sources, i.e., synthetic (SPMCS, UDM10, REDS30, YouHQ40), real
(VideoLQ), and AIGC (AIGC38) data. The best and second performances are marked in red and orange , respectively.
 Datasets    Metrics     Real-ESRGAN [56]   SD ×4 Upscaler [2]   ResShift [74]   RealViFormer [77]   MGLD-VSR [64]   Upscale-A-Video [82]   VEhancer [20]   Ours
              PSNR ↑          22.55               22.75             23.14             24.19              23.41             21.69                18.20       22.37
              SSIM ↑          0.637               0.535             0.598             0.663              0.633             0.519                0.507       0.607
              LPIPS ↓         0.406               0.554             0.547             0.378              0.369             0.508                0.455       0.341
             DISTS ↓          0.189               0.247             0.261             0.186              0.166             0.229                0.194       0.141
 SPMCS
              NIQE ↓          3.355               5.883             6.246             3.431              3.315             3.272                4.328       3.207
             MUSIQ ↑          62.78               42.09             55.11             62.09              65.25             65.01                54.94       64.28
            CLIP-IQA ↑        0.451               0.402             0.598             0.424              0.495             0.507                0.334       0.587
             DOVER ↑          8.566               4.413             5.342             7.664              8.471             6.237                7.807       10.508
              PSNR ↑          24.78               26.01             25.56             26.70              26.11             24.62                21.48       25.76
              SSIM ↑          0.763               0.698             0.743             0.796              0.772             0.712                0.691       0.771
              LPIPS ↓         0.270               0.424             0.417             0.285              0.273             0.323                0.349       0.231
             DISTS ↓          0.156               0.234             0.211             0.166              0.144             0.178                0.175       0.116
 UDM10
              NIQE ↓          4.365               6.014             5.941             3.922              3.814             3.494                4.883       3.514
             MUSIQ ↑          54.18               30.33             51.34             55.60              58.01             58.31                46.37       59.14
            CLIP-IQA ↑        0.398               0.277             0.537             0.397              0.443             0.458                0.304       0.524
             DOVER ↑          7.958               3.169             5.111             7.259              7.717             9.238                8.087       10.537
              PSNR ↑          21.67               22.94             22.72             23.34              22.74             21.44                19.83       20.44
              SSIM ↑          0.573               0.563             0.572             0.615              0.578             0.514                0.545       0.534
              LPIPS ↓         0.389               0.551             0.509             0.328              0.271             0.397                0.508       0.346
             DISTS ↓          0.179               0.268             0.234             0.154              0.097             0.181                0.229       0.138
 REDS30
              NIQE ↓          2.879               6.718             6.258             3.032              2.550             2.561                4.615       2.729
             MUSIQ ↑          57.97               25.57             47.50             58.60              62.28             56.39                37.95       57.55
            CLIP-IQA ↑        0.403               0.202             0.554             0.392              0.444             0.398                0.245       0.451
             DOVER ↑          5.552               2.737             3.712             5.229              6.544             5.234                5.549       6.673
              PSNR ↑          22.31               22.51             22.67             23.26              22.62             21.32                18.68       21.15
              SSIM ↑          0.605               0.528             0.579             0.606              0.576             0.503                0.510       0.554
              LPIPS ↓         0.342               0.518             0.432             0.362              0.356             0.404                0.449       0.298
             DISTS ↓          0.169               0.242             0.215             0.193              0.166             0.196                0.175       0.118
 YouHQ40
              NIQE ↓          3.721               5.954             5.458             3.172              3.255             3.000                4.161       2.913
             MUSIQ ↑          56.45               36.74             54.96             61.88              63.95             64.450               54.18       67.45
            CLIP-IQA ↑        0.371               0.328             0.590             0.438              0.509             0.471                0.352       0.635
             DOVER ↑          10.92               5.761             7.618             9.483             10.503             9.957               11.444       12.788
              NIQE ↓          4.014               4.584             4.829              4.007             3.888             3.490                4.264       3.874
             MUSIQ ↑          60.45               43.64             59.69              57.50             59.50             58.31                52.59       54.41
 VideoLQ
            CLIP-IQA ↑        0.361               0.296             0.487              0.312             0.350             0.371                0.289       0.355
             DOVER ↑          8.561               4.349             6.749              6.823             7.325             7.090                8.719       8.009
              NIQE ↓          4.942               4.399             4.853              4.444             4.162             4.124                4.759       3.955
             MUSIQ ↑          58.39               56.72             64.38              58.73             62.03             63.15                53.36       65.91
 AIGC38
            CLIP-IQA ↑        0.442               0.554             0.660              0.473             0.528             0.497                0.395       0.638
             DOVER ↑          12.275             10.547             12.082            10.245            11.008             12.857              12.178       13.424


settings in SD3 [17] to train the diffusion transformer. We                          nal length. We follow previous work [82] to test on synthetic
follow Upscale-A-Video [82] to synthesize training pairs.                            benchmarks i.e., SPMCS [68], UDM10 [49], REDS30 [38],
The entire training process requires about 30K H100-80G                              and YouHQ40 [82], using the same degradations as training.
GPU hours. As for the training of our casual video VAE, we                           Additionally, we evaluate the models on a real-world dataset
follow the standard settings in SD3 [17] and train on internal                       (i.e., VideoLQ [6]) and an AIGC dataset (i.e., AIGC38) that
data with a resolution of 17 × 256 × 256. The model is                               collects 38 AI-generated videos.
trained on 32 NVIDIA H100-80G GPUs with a batch size
of 5 per GPU for 115,000 iterations.                                                 4.1. Comparison with Existing Methods
Experimental Settings. We use various metrics to evalu-                              Quantitative Comparisons. As shown in Table 1, our
ate both the frame quality and overall video quality. For                            method achieves significantly superior performance on 4
synthetic datasets with LQ-HQ pairs, we employ full-                                 out of 6 benchmarks (i.e., SPMCS, UDM10, YouHQ40, and
reference metrics such as PSNR, SSIM, LPIPS [76], and                                AIGC38). Similar to other diffusion-based methods, our
DISTS [16], and no-reference metrics including NIQE [37],                            SeedVR shows limitations on certain metrics like PSNR and
CLIP-IQA [53], MUSIQ [26], and DOVER [59]. For real-                                 SSIM [54, 70, 72] on these benchmarks because these met-
world and AIGC test data, we adopt no-reference metrics,                             rics are primarily designed to measure pixel-level fidelity and
i.e., NIQE, CLIP-IQA, MUSIQ, and DOVER due to the ab-                                structural similarity, while SeedVR focuses on perceptual
sence of ground truth. To ensure fair comparisons, all testing                       quality. As can be observed, SeedVR obtains high DISTS,
videos are processed to be 720p while maintaining the origi-                         LPIPS, NIQE and DOVER scores, indicating the high per-

## Page 7

Figure 4. Qualitative comparisons on both real-world videos in VideoLQ [6] dataset (the first and second row) and AIGC dataset (the
third and fourth row). Our SeedVR is capable of generating realistic details. When compared to existing methods, it notably excels in its
restoration capabilities, successfully removing the degradations while maintaining the textures of the buildings, the panda’s nose and the face
of the terracotta warrior. (Zoom-in for best view).

ceptual quality of its generated results. It is worth noting that         on both real-world [6] and AIGC videos. Our seedVR out-
MGLD-VSR and RealViFormer are trained on REDS [38],                       performs existing VR approaches by a large margin in both
which explains their strong performance on the correspond-                degradation removal and texture generation. Specifically,
ing test set, REDS30. Even so, our approach remains com-                  SeedVR effectively recovers detailed structures, such as the
petitive, achieving the best DOVER score on REDS30. The                   building architectures with severely degraded video inputs.
consistent superiority across datasets from various sources               For AIGC videos, SeedVR faithfully restores fine details,
demonstrates the effectiveness of our method.                             such as the panda’s nose and the terracotta warrior’s face in
Qualitative Comparisons. Figure 4 shows visual results                    Figure 4, where other approaches produce blurred details.

## Page 8

Table 2. Quantitative comparisons on VAE models commonly used in existing latent diffusion models [20, 28, 44, 45, 66, 80]. The best and
second performances are marked in red and orange , respectively.
                Methods            Params     Temporal         Spatial       Latent
                                                                                        PSNR ↑     SSIM ↑     LPIPS ↓      rFVD ↓
                 (VAE)              (M)      Compression     Compression    Channel
         SD 2.1 [45]                 83.7          -              8             4        29.50       0.9050    0.0998       8.14
         VEnhancer [20]              97.7          -              8             4        30.81       0.9356    0.0751      11.10
         Cosmos [44]                 90.2          4              8            16        32.34       0.9484    0.0847      13.02
         OpenSora [80]              393.3          4              8             4        27.70       0.8893    0.1661      47.04
         OpenSoraPlan v1.3 [28]     147.3          4              8            16        30.41       0.9280    0.0976      27.70
         CV-VAE (SD3) [79]          181.9          4              8            16        33.21       0.9612    0.0589       6.50
         CogVideoX [66]             215.6          4              8            16        34.30       0.9650    0.0623       6.06
         Ours                       250.6          4              8            16        33.83       0.9643    0.0517       1.85

4.2. Ablation Study                                                    Table 3. Training efficiency (sec/iter) with different window sizes.

Effectiveness of Casual Video VAE. We first examine the                       Temp. Win.                 Spat. Win. Size
significance of the proposed casual video VAE. As shown                         Length       8×8       16 × 16 32 × 32      64 × 64
in Table 2, our VAE demonstrates better video reconstruc-                        t=1        455.49     138.29     58.37      23.68
tion quality. Compared to state-of-the-art VAE models for                        t=5        345.78     110.01     46.49      20.29
video generation and restoration, our VAE reaches the lowest          Table 4. Ablation study on the performance of different window
rFVD [51] score, 69.5% lower than the second best. Besides,           sizes. All baselines are trained on 16 NVIDIA A100-80G cards for
our VAE achieves the best LPIPS score and competitive                 12.5k iterations. The comparison is conducted on YouHQ40 [82]
PSNR and SSIM relative to CogVideoX [66], indicating its              synthetic data and measured by DOVER (↑) [59].
superior reconstruction capability.
Window Size for Attention. Besides the powerful VAE, a                                Temp. Win.           Spat. Win. Size
key aspect of our design is the flexible window attention,                              Length       32 × 32 64 × 64        Full
which enables restoration at arbitrary resolutions. We mea-                    .        t=1          11.947     10.690 10.799
sure the performance with different window sizes. Specifi-                              t=3          11.476     10.429     9.145
cally, we train the model using different window sizes under                            t=5          10.558     11.595     8.521
the same settings for 12.5k iterations. Results show that
                                                                       ral dependencies, requiring additional training to prevent
smaller window sizes significantly increase training time.
                                                                       performance degradation. 3) For a spatial window size of
As shown in Table 3, training time rises considerably with
                                                                       64 × 64, performance is comparable with shorter temporal
smaller windows; for instance, with 1 × 8 × 8 window, the
                                                                       lengths, i.e., 1 and 3. Increasing the window length to 5 no-
training time required is 455.49, which is 19.24 times longer
                                                                       tably improves results, likely because the larger window size
than a 1 × 64 × 64 window. This increase is due to each
                                                                       captures long-range dependencies and enhances semantic
window being assigned a text prompt in the attention compu-
                                                                       alignment between text prompts and restoration. These ob-
tation, introducing text guidance while retaining flexibility
                                                                       servations validate our design choice of using a 5 × 64 × 64
for arbitrary resolutions. Therefore, using larger window
                                                                       attention window.
sizes reduces the number of text tokens required for atten-
tion, improving both training and inference efficiency.
                                                                       5. Conclusion
    We further validate the performance under different
window sizes on the YouHQ40 dataset [82] measured by                  We have presented SeedVR, a novel diffusion transformer
DOVER [59]. From Table 4, we make the following obser-                model designed as foundational architecture to tackle high-
vations: 1) The performance of full spatial attention declines        quality VR with arbitrary resolutions and lengths. SeedVR
as the temporal window length increases. We believe this is           builds on the strengths of existing diffusion-based methods,
due to the high token count in full attention, which requires         yet addresses key limitations through a flexible architec-
a much longer training period, far beyond 12.5k iterations,           ture that combines a large attention window, a causal video
to converge fully. Larger temporal windows amplify this               autoencoder, and efficient training strategies. Extensive ex-
need. 2) Smaller spatial windows, e.g., 32 × 32, outperform           periments demonstrate SeedVR’s superior ability to handle
full attention, but still show a performance drop as temporal         both synthetic and real-world degradations, with improved
length increases. We hypothesize that smaller temporal and            visual realism and detail consistency across frames. Notably,
spatial windows, like e.g., 1 × 32 × 32, allow for faster con-        SeedVR is over twice as fast as existing methods despite
vergence, leading to better performance. However, smaller             its larger parameter size. In the future, we will improve the
spatial windows may face difficulties in capturing tempo-             sampling efficiency and robustness of SeedVR.

## Page 9

Acknowledgement: This research is supported by the Na-                [12] Zhikai Chen, Fuchen Long, Zhaofan Qiu, Ting Yao, Wengang
tional Research Foundation, Singapore under its AI Singa-                  Zhou, Jiebo Luo, and Tao Mei. Learning spatial adaptation
pore Programme (AISG Award No: AISG2-PhD-2022-01-                          and temporal coherence in diffusion models for video super-
033[T]). We sincerely thank Zhibei Ma for data processing,                 resolution. In Proceedings of the IEEE/CVF Conference on
Jiashi Li for hardware maintenance. We also give thanks to                 Computer Vision and Pattern Recognition (CVPR), 2024. 2, 3
                                                                      [13] Mehdi Cherti, Romain Beaumont, Ross Wightman, Mitchell
Shangchen Zhou and Zongsheng Yue for research discus-
                                                                           Wortsman, Gabriel Ilharco, Cade Gordon, Christoph Schuh-
sions.
                                                                           mann, Ludwig Schmidt, and Jenia Jitsev. Reproducible scal-
                                                                           ing laws for contrastive language-image learning. In Proceed-
References                                                                 ings of the IEEE/CVF Conference on Computer Vision and
 [1] Laion-aesthetics. https://laion.ai/blog/laion-                        Pattern Recognition (CVPR), 2023. 3
     aesthetics/, 2022. 5                                             [14] Tri Dao. FlashAttention-2: Faster attention with better paral-
                                                                           lelism and work partitioning. In Proceedings of International
 [2] Stable Diffusion x4 Upscaler. https://huggingface.
                                                                           Conference on Learning Representations (ICLR), 2024. 4
     co / stabilityai / stable - diffusion - x4 -
     upscaler, 2023. 1, 6                                             [15] Mostafa Dehghani, Basil Mustafa, Josip Djolonga, Jonathan
                                                                           Heek, Matthias Minderer, Mathilde Caron, Andreas Steiner,
 [3] Andreas Blattmann, Tim Dockhorn, Sumith Kulal, Daniel
                                                                           Joan Puigcerver, Robert Geirhos, Ibrahim M Alabdulmohsin,
     Mendelevitch, Maciej Kilian, Dominik Lorenz, Yam Levi,
                                                                           et al. Patch n’pack: Navit, a vision transformer for any aspect
     Zion English, Vikram Voleti, Adam Letts, et al. Stable
                                                                           ratio and resolution. Proceedings of Advances in Neural
     video diffusion: Scaling latent video diffusion models to
                                                                           Information Processing Systems (NeurIPS), 2024. 2, 3
     large datasets. arXiv preprint arXiv:2311.15127, 2023. 5
                                                                      [16] Keyan Ding, Kede Ma, Shiqi Wang, and Eero P Simoncelli.
 [4] Kelvin CK Chan, Xintao Wang, Ke Yu, Chao Dong, and
                                                                           Image quality assessment: Unifying structure and texture sim-
     Chen Change Loy. BasicVSR: The search for essential com-
                                                                           ilarity. IEEE Transactions on Pattern Analysis and Machine
     ponents in video super-resolution and beyond. In Proceedings
                                                                           Intelligence (TPAMI), 2020. 6
     of the IEEE/CVF Conference on Computer Vision and Pattern
                                                                      [17] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim En-
     Recognition (CVPR), 2021. 2, 3
                                                                           tezari, Jonas Müller, Harry Saini, Yam Levi, Dominik Lorenz,
 [5] Kelvin CK Chan, Shangchen Zhou, Xiangyu Xu, and                       Axel Sauer, Frederic Boesel, et al. Scaling rectified flow trans-
     Chen Change Loy. BasicVSR++: Improving video super-                   formers for high-resolution image synthesis. In Proceedings
     resolution with enhanced propagation and alignment. In Pro-           of International Conference on Machine Learning (ICML),
     ceedings of the IEEE/CVF Conference on Computer Vision                2024. 2, 3, 4, 5, 6
     and Pattern Recognition (CVPR), 2022. 2, 3                       [18] Ian Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing
 [6] Kelvin C.K. Chan, Shangchen Zhou, Xiangyu Xu, and                     Xu, David Warde-Farley, Sherjil Ozair, Aaron Courville, and
     Chen Change Loy. Investigating tradeoffs in real-world video          Yoshua Bengio. Generative adversarial networks. Proceed-
     super-resolution. In Proceedings of the IEEE/CVF Confer-              ings of Advances in Neural Information Processing Systems
     ence on Computer Vision and Pattern Recognition (CVPR),               (NeurIPS), 2014. 5
     2022. 2, 3, 5, 6, 7                                              [19] Ali Hatamizadeh, Jiaming Song, Guilin Liu, Jan Kautz, and
 [7] Hanting Chen, Yunhe Wang, Tianyu Guo, Chang Xu, Yiping                Arash Vahdat. Diffit: Diffusion vision transformers for image
     Deng, Zhenhua Liu, Siwei Ma, Chunjing Xu, Chao Xu, and                generation. In Proceedings of the European Conference on
     Wen Gao. Pre-trained image processing transformer. In Pro-            Computer Vision (ECCV), 2025. 3
     ceedings of the IEEE/CVF Conference on Computer Vision           [20] Jingwen He, Tianfan Xue, Dongyang Liu, Xinqi Lin, Peng
     and Pattern Recognition (CVPR), 2021. 3                               Gao, Dahua Lin, Yu Qiao, Wanli Ouyang, and Ziwei Liu.
 [8] Junsong Chen, Chongjian Ge, Enze Xie, Yue Wu, Lewei                   Venhancer: Generative space-time enhancement for video
     Yao, Xiaozhe Ren, Zhongdao Wang, Ping Luo, Huchuan Lu,                generation. arXiv preprint arXiv:2407.07667, 2024. 1, 2, 3,
     and Zhenguo Li. PixArt-\sigma: Weak-to-strong training of             4, 5, 6, 8
     diffusion transformer for 4k text-to-image generation. arXiv     [21] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising dif-
     preprint arXiv:2403.04692, 2024. 3                                    fusion probabilistic models. In Proceedings of Advances in
 [9] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze              Neural Information Processing Systems (NeurIPS), 2020. 3
     Xie, Yue Wu, Zhongdao Wang, James Kwok, Ping Luo,                [22] Yan Huang, Wei Wang, and Liang Wang. Bidirectional recur-
     Huchuan Lu, and Zhenguo Li. PixArt-α: Fast training of                rent convolutional networks for multi-frame super-resolution.
     diffusion transformer for photorealistic text-to-image synthe-        Proceedings of Advances in Neural Information Processing
     sis. In Proceedings of the IEEE/CVF Conference on Computer            Systems (NeurIPS), 2015. 3
     Vision and Pattern Recognition (CVPR), 2024.                     [23] Takashi Isobe, Xu Jia, Shuhang Gu, Songjiang Li, Shengjin
[10] Ting Chen and Lala Li. FIT: Far-reaching interleaved trans-           Wang, and Qi Tian. Video super-resolution with recurrent
     formers. arXiv preprint arXiv:2305.12689, 2023. 3                     structure-detail network. In Proceedings of the European
[11] Xiangyu Chen, Xintao Wang, Jiantao Zhou, Yu Qiao, and                 Conference on Computer Vision (ECCV), 2020. 3
     Chao Dong. Activating more pixels in image super-resolution      [24] Álvaro Barbero Jiménez. Mixture of diffusers for scene com-
     transformer. In Proceedings of the IEEE/CVF Conference on             position and high resolution image generation. arXiv preprint
     Computer Vision and Pattern Recognition (CVPR), 2023. 3               arXiv:2302.02412, 2023. 2, 3

## Page 10

[25] Yang Jin, Zhicheng Sun, Ningyuan Li, Kun Xu, Hao Jiang,         [37] Anish Mittal, Rajiv Soundararajan, and Alan C Bovik. Mak-
     Nan Zhuang, Quzhe Huang, Yang Song, Yadong Mu, and                   ing a “completely blind” image quality analyzer. IEEE Signal
     Zhouchen Lin. Pyramidal flow matching for efficient video            processing letters, 2012. 6
     generative modeling. arXiv preprint arXiv:2410.05954, 2024.     [38] Seungjun Nah, Sungyong Baik, Seokil Hong, Gyeongsik
     3                                                                    Moon, Sanghyun Son, Radu Timofte, and Kyoung Mu
[26] Junjie Ke, Qifei Wang, Yilin Wang, Peyman Milanfar, and              Lee. NTIRE 2019 challenge on video deblurring and
     Feng Yang. Musiq: Multi-scale image quality transformer. In          super-resolution: Dataset and study. In Proceedings of the
     Proceedings of the IEEE/CVF International Conference on              IEEE/CVF International Conference on Computer Vision
     Computer Vision (ICCV), 2021. 5, 6                                   Workshops (CVPR-W), 2019. 6, 7
[27] Dan Kondratyuk, Lijun Yu, Xiuye Gu, Jose Lezama, Jonathan       [39] Alexander Quinn Nichol, Prafulla Dhariwal, Aditya Ramesh,
     Huang, Grant Schindler, Rachel Hornung, Vighnesh Birodkar,           Pranav Shyam, Pamela Mishkin, Bob Mcgrew, Ilya Sutskever,
     Jimmy Yan, Ming-Chang Chiu, et al. VideoPoet: A large lan-           and Mark Chen. Glide: Towards photorealistic image gen-
     guage model for zero-shot video generation. In Proceedings           eration and editing with text-guided diffusion models. In
     of International Conference on Machine Learning (ICML),              Proceedings of International Conference on Machine Learn-
     2024. 3                                                              ing (ICML), 2022. 3
[28] PKU-Yuan Lab and Tuzhan AI etc. Open-sora-plan. https:          [40] William Peebles and Saining Xie. Scalable diffusion models
     //doi.org/10.5281/zenodo.10948109, 2024. 8                           with transformers. In Proceedings of the IEEE/CVF Interna-
[29] Dasong Li, Xiaoyu Shi, Yi Zhang, Ka Chun Cheung, Simon               tional Conference on Computer Vision (ICCV), 2023. 3
     See, Xiaogang Wang, Hongwei Qin, and Hongsheng Li. A            [41] Adam Polyak, Amit Zohar, Andrew Brown, Andros Tjandra,
     simple baseline for video restoration with grouped spatial-          Animesh Sinha, Ann Lee, Apoorv Vyas, Bowen Shi, Chih-
     temporal shift. In Proceedings of the IEEE/CVF Conference            Yao Ma, Ching-Yao Chuang, et al. Movie Gen: A cast of
     on Computer Vision and Pattern Recognition (CVPR), 2023.             media foundation models. arXiv preprint arXiv:2410.13720,
     3                                                                    2024. 3
[30] Zhimin Li, Jianwei Zhang, Qin Lin, Jiangfeng Xiong, Yanxin      [42] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya
     Long, Xinchi Deng, Yingfang Zhang, Xingchao Liu, Minbin              Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,
     Huang, Zedong Xiao, et al. Hunyuan-DiT: A powerful multi-            Amanda Askell, Pamela Mishkin, Jack Clark, et al. Learning
     resolution diffusion transformer with fine-grained chinese           transferable visual models from natural language supervi-
     understanding. arXiv preprint arXiv:2405.08748, 2024. 3              sion. In Proceedings of International Conference on Machine
[31] Jingyun Liang, Jiezhang Cao, Guolei Sun, Kai Zhang, Luc              Learning (ICML), 2021. 3
     Van Gool, and Radu Timofte. SwinIR: Image restoration           [43] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee,
     using swin transformer. In Proceedings of the IEEE/CVF               Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and
     International Conference on Computer Vision Workshops                Peter J Liu. Exploring the limits of transfer learning with a
     (ICCV-W), 2021. 2, 3                                                 unified text-to-text transformer. Journal of Machine Learning
[32] Jingyun Liang, Yuchen Fan, Xiaoyu Xiang, Rakesh Ranjan,              Research (JMLR), 2020. 3
     Eddy Ilg, Simon Green, Jiezhang Cao, Kai Zhang, Radu Tim-       [44] Fitsum Reda, Jinwei Gu, Xian Liu, Songwei Ge, Ting-Chun
     ofte, and Luc V Gool. Recurrent video restoration transformer        Wang, Haoxiang Wang, and Ming-Yu Liu. Cosmos tokenizer:
     with guided deformable attention. Proceedings of Advances            A suite of image and video neural tokenizers. https://
     in Neural Information Processing Systems (NeurIPS), 2022.            github.com/NVIDIA/Cosmos-Tokenizer, 2024. 8
     2, 3                                                            [45] Robin Rombach, Andreas Blattmann, Dominik Lorenz,
[33] Jingyun Liang, Jiezhang Cao, Yuchen Fan, Kai Zhang,                  Patrick Esser, and Björn Ommer. High-resolution image
     Rakesh Ranjan, Yawei Li, Radu Timofte, and Luc Van Gool.             synthesis with latent diffusion models. In Proceedings of
     VRT: A video restoration transformer. IEEE Transactions on           the IEEE/CVF Conference on Computer Vision and Pattern
     Image Processing (TIP), 2024. 2, 3                                   Recognition (CVPR), 2022. 3, 8
[34] Yixin Liu, Kai Zhang, Yuan Li, Zhiling Yan, Chujie Gao,         [46] Mehdi SM Sajjadi, Raviteja Vemulapalli, and Matthew Brown.
     Ruoxi Chen, Zhengqing Yuan, Yue Huang, Hanchi Sun, Jian-             Frame-recurrent video super-resolution. In Proceedings of
     feng Gao, et al. Sora: A review on background, technology,           the IEEE/CVF Conference on Computer Vision and Pattern
     limitations, and opportunities of large vision models. arXiv         Recognition (CVPR), 2018. 3
     preprint arXiv:2402.17177, 2024. 3                              [47] Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan,
[35] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei, Zheng               and Surya Ganguli. Deep unsupervised learning using
     Zhang, Stephen Lin, and Baining Guo. Swin transformer:               nonequilibrium thermodynamics. In Proceedings of Inter-
     Hierarchical vision transformer using shifted windows. In            national Conference on Machine Learning (ICML), 2015.
     Proceedings of the IEEE/CVF International Conference on              3
     Computer Vision (ICCV), 2021. 2, 3, 4                           [48] Jianlin Su, Murtadha Ahmed, Yu Lu, Shengfeng Pan, Wen
[36] Ze Liu, Jia Ning, Yue Cao, Yixuan Wei, Zheng Zhang,                  Bo, and Yunfeng Liu. Roformer: Enhanced transformer with
     Stephen Lin, and Han Hu. Video swin transformer. In Pro-             rotary position embedding. Neurocomputing, 2024. 2, 4
     ceedings of the IEEE/CVF Conference on Computer Vision          [49] Xin Tao, Hongyun Gao, Renjie Liao, Jue Wang, and Jiaya
     and Pattern Recognition (CVPR), 2022. 4                              Jia. Detail-revealing deep video super-resolution. In Proceed-

## Page 11

ings of the IEEE/CVF International Conference on Computer             video super-resolution models. In Proceedings of the AAAI
     Vision (ICCV), 2017. 6                                                Conference on Artificial Intelligence, 2023. 2, 3
[50] Yapeng Tian, Yulun Zhang, Yun Fu, and Chenliang Xu.              [62] S. Yang, J. Sohl-Dickstein, D. P. Kingma, A. Kumar, S. Er-
     TDAN: Temporally-deformable alignment network for video               mon, and B. Poole. Score-based generative modeling through
     super-resolution. In Proceedings of the IEEE/CVF Confer-              stochastic differential equations. In Proceedings of Interna-
     ence on Computer Vision and Pattern Recognition (CVPR),               tional Conference on Learning Representations (ICLR), 2021.
     2020. 3                                                               3
[51] Thomas Unterthiner, Sjoerd Van Steenkiste, Karol Kurach,         [63] Xi Yang, Wangmeng Xiang, Hui Zeng, and Lei Zhang. Real-
     Raphael Marinier, Marcin Michalski, and Sylvain Gelly. To-            world video super-resolution: A benchmark dataset and a
     wards accurate generative models of video: A new metric &             decomposition based learning scheme. In Proceedings of
     challenges. arXiv preprint arXiv:1812.01717, 2018. 8                  the IEEE/CVF International Conference on Computer Vision
[52] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko-               (ICCV), 2021. 2
     reit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia       [64] Xi Yang, Chenhang He, Jianqi Ma, and Lei Zhang. Motion-
     Polosukhin. Attention is all you need. Proceedings of Ad-             guided latent diffusion for temporally consistent real-world
     vances in Neural Information Processing Systems (NeurIPS),            video super-resolution. In Proceedings of the European Con-
     2017. 3                                                               ference on Computer Vision (ECCV), 2024. 1, 2, 3, 4, 5,
[53] Jianyi Wang, Kelvin CK Chan, and Chen Change Loy. Ex-                 6
     ploring clip for assessing the look and feel of images. In       [65] Zhuoyi Yang, Heyang Jiang, Wenyi Hong, Jiayan Teng,
     Proceedings of the AAAI Conference on Artificial Intelligence,        Wendi Zheng, Yuxiao Dong, Ming Ding, and Jie
     2023. 5, 6                                                            Tang. Inf-DiT: Upsampling any-resolution image with
                                                                           memory-efficient diffusion transformer. arXiv preprint
[54] Jianyi Wang, Zongsheng Yue, Shangchen Zhou, Kelvin C.K.
                                                                           arXiv:2405.04312, 2024. 3
     Chan, and Chen Change Loy. Exploiting diffusion prior for
     real-world image super-resolution. International Journal of      [66] Zhuoyi Yang, Jiayan Teng, Wendi Zheng, Ming Ding, Shiyu
     Computer Vision (IJCV), 2024. 2, 3, 6                                 Huang, Jiazheng Xu, Yuanming Yang, Wenyi Hong, Xiao-
                                                                           han Zhang, Guanyu Feng, et al. Cogvideox: Text-to-video
[55] Xintao Wang, Kelvin CK Chan, Ke Yu, Chao Dong, and
                                                                           diffusion models with an expert transformer. arXiv preprint
     Chen Change Loy. Edvr: Video restoration with enhanced
                                                                           arXiv:2408.06072, 2024. 8
     deformable convolutional networks. In Proceedings of the
                                                                      [67] Chang-Han Yeh, Chin-Yang Lin, Zhixiang Wang, Chi-
     IEEE/CVF International Conference on Computer Vision
                                                                           Wei Hsiao, Ting-Hsuan Chen, and Yu-Lun Liu. Diffir2vr-
     Workshops (CVPR-W), 2019. 2, 3
                                                                           zero: Zero-shot video restoration with diffusion-based image
[56] Xintao Wang, Liangbin Xie, Chao Dong, and Ying Shan.                  restoration models. arXiv preprint arXiv:2407.01519, 2024.
     Real-esrgan: Training real-world blind super-resolution with          2
     pure synthetic data. In Proceedings of the IEEE/CVF Interna-
                                                                      [68] Peng Yi, Zhongyuan Wang, Kui Jiang, Junjun Jiang, and Jiayi
     tional Conference on Computer Vision Workshops (ICCV-W),
                                                                           Ma. Progressive fusion video super-resolution network via
     2021. 2, 5, 6
                                                                           exploiting non-local spatio-temporal correlations. In Proceed-
[57] Xiang Wang, Hangjie Yuan, Shiwei Zhang, Dayou Chen, Jiu-              ings of the IEEE/CVF International Conference on Computer
     niu Wang, Yingya Zhang, Yujun Shen, Deli Zhao, and Jingren            Vision (ICCV), 2019. 6
     Zhou. VideoComposer: Compositional video synthesis with          [69] Geunhyuk Youk, Jihyong Oh, and Munchurl Kim. FMA-Net:
     motion controllability. Proceedings of Advances in Neural             Flow-guided dynamic filtering and iterative feature refine-
     Information Processing Systems (NeurIPS), 2024. 3                     ment with multi-attention for joint video super-resolution and
[58] Haoning Wu, Chaofeng Chen, Jingwen Hou, Liang Liao, An-               deblurring. In Proceedings of the IEEE/CVF Conference on
     nan Wang, Wenxiu Sun, Qiong Yan, and Weisi Lin. Fast-vqa:             Computer Vision and Pattern Recognition (CVPR), 2024. 3
     Efficient end-to-end video quality assessment with fragment      [70] Fanghua Yu, Jinjin Gu, Zheyuan Li, Jinfan Hu, Xiangtao
     sampling. Proceedings of the European Conference on Com-              Kong, Xintao Wang, Jingwen He, Yu Qiao, and Chao Dong.
     puter Vision (ECCV), 2022. 5                                          Scaling up to excellence: Practicing model scaling for photo-
[59] Haoning Wu, Erli Zhang, Liang Liao, Chaofeng Chen, Jing-              realistic image restoration in the wild. In Proceedings of
     wen Hou, Annan Wang, Wenxiu Sun, Qiong Yan, and Weisi                 the IEEE/CVF Conference on Computer Vision and Pattern
     Lin. Exploring video quality assessment on user generated             Recognition (CVPR), 2024. 2, 3, 6
     contents from aesthetic and technical perspectives. In Pro-      [71] Lijun Yu, Jose Lezama, Nitesh Bharadwaj Gundavarapu, Luca
     ceedings of the IEEE/CVF International Conference on Com-             Versari, Kihyuk Sohn, David Minnen, Yong Cheng, Agrim
     puter Vision (ICCV), 2023. 6, 8                                       Gupta, Xiuye Gu, Alexander G Hauptmann, Boqing Gong,
[60] Rongyuan Wu, Tao Yang, Lingchen Sun, Zhengqiang Zhang,                Ming-Hsuan Yang, Irfan Essa, David A Ross, and Lu Jiang.
     Shuai Li, and Lei Zhang. SeeSR: Towards semantics-aware               Language model beats diffusion - tokenizer is key to visual
     real-world image super-resolution. In Proceedings of the              generation. In Proceedings of International Conference on
     IEEE/CVF Conference on Computer Vision and Pattern                    Learning Representations (ICLR), 2024. 2
     Recognition (CVPR), 2024. 2, 3                                   [72] Zongsheng Yue and Chen Change Loy. Difface: Blind face
[61] Liangbin Xie, Xintao Wang, Shuwei Shi, Jinjin Gu, Chao                restoration with diffused error contraction. arXiv preprint
     Dong, and Ying Shan. Mitigating artifacts in real-world               arXiv:2212.06512, 2022. 6

## Page 12

[73] Zongsheng Yue, Jianyi Wang, and Chen Change Loy. Resshift:
     Efficient diffusion model for image super-resolution by resid-
     ual shifting. In Proceedings of Advances in Neural Informa-
     tion Processing Systems (NeurIPS), 2023. 2
[74] Zongsheng Yue, Jianyi Wang, and Chen Change Loy. Effi-
     cient diffusion model for image restoration by residual shift-
     ing. IEEE Transactions on Pattern Analysis and Machine
     Intelligence (TPAMI), 2024. 2, 6
[75] Richard Zhang, Phillip Isola, Alexei A Efros, Eli Shechtman,
     and Oliver Wang. The unreasonable effectiveness of deep fea-
     tures as a perceptual metric. In Proceedings of the IEEE/CVF
     Conference on Computer Vision and Pattern Recognition
     (CVPR), 2018. 5
[76] Richard Zhang, Phillip Isola, Alexei A Efros, Eli Shechtman,
     and Oliver Wang. The unreasonable effectiveness of deep fea-
     tures as a perceptual metric. In Proceedings of the IEEE/CVF
     Conference on Computer Vision and Pattern Recognition
     (CVPR), 2018. 6
[77] Yuehan Zhang and Angela Yao. RealViformer: Investigating
     attention for real-world video super-resolution. Proceedings
     of the European Conference on Computer Vision (ECCV),
     2024. 3, 6
[78] Zhenghao Zhang, Junchao Liao, Menghao Li, Long Qin, and
     Weizhi Wang. Tora: Trajectory-oriented diffusion transformer
     for video generation. arXiv preprint arXiv:2407.21705, 2024.
     3
[79] Sijie Zhao, Yong Zhang, Xiaodong Cun, Shaoshu Yang,
     Muyao Niu, Xiaoyu Li, Wenbo Hu, and Ying Shan. Cv-vae:
     A compatible video vae for latent generative video models.
     Proceedings of Advances in Neural Information Processing
     Systems (NeurIPS), 2024. 8
[80] Zangwei Zheng, Xiangyu Peng, Tianji Yang, Chenhui Shen,
     Shenggui Li, Hongxin Liu, Yukun Zhou, Tianyi Li, and Yang
     You. Open-sora: Democratizing efficient video production
     for all. https://github.com/hpcaitech/Open-
     Sora, 2024. 8
[81] Shangchen Zhou, Kelvin C.K. Chan, Chongyi Li, and
     Chen Change Loy. Towards robust blind face restoration
     with codebook lookup transformer. In Proceedings of Ad-
     vances in Neural Information Processing Systems (NeurIPS),
     2022. 2
[82] Shangchen Zhou, Peiqing Yang, Jianyi Wang, Yihang Luo,
     and Chen Change Loy. Upscale-A-Video: Temporal-
     consistent diffusion model for real-world video super-
     resolution. In Proceedings of the IEEE/CVF Conference
     on Computer Vision and Pattern Recognition (CVPR), 2024.
     1, 2, 3, 4, 5, 6, 8
[83] Yupeng Zhou, Zhen Li, Chun-Le Guo, Song Bai, Ming-Ming
     Cheng, and Qibin Hou. SRFormer: Permuted self-attention
     for single image super-resolution. In Proceedings of the
     IEEE/CVF International Conference on Computer Vision
     (ICCV), 2023. 3
[84] Yupeng Zhou, Zhen Li, Chun-Le Guo, Li Liu, Ming-Ming
     Cheng, and Qibin Hou. SRFormerV2: Taking a closer look
     at permuted self-attention for image super-resolution. arXiv
     preprint arXiv:2303.09735, 2024. 3
