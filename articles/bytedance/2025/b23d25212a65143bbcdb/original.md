# Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders

Source: https://arxiv.org/pdf/2412.17808

## Page 1

Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders

                                                        Rui Chen1,2 Jianfeng Zhang2† Yixun Liang1,3 Guan Luo2,4 Weiyu Li1,3
                                                           Jiarui Liu1,3 Xiu Li2 Xiaoxiao Long1,3 Jiashi Feng2 Ping Tan1,3†
                                                                                            †
                                                                                                Corresponding authors
                                                         1
                                                             The Hong Kong University of Science and Technology 2 ByteDance Seed
                                                                           3
                                                                             LightIllusions 4 Tsinghua University




arXiv:2412.17808v3 [cs.CV] 24 Mar 2025
                                                                        https://aruichen.github.io/Dora


                                                                 Abstract                                    tent generation methods [4, 5, 11, 13, 23, 28, 32, 35, 37, 51,
                                                                                                             53, 66] have transformed the field, making it more accessi-
                                             Recent 3D content generation pipelines commonly em-             ble to many more users.
                                         ploy Variational Autoencoders (VAEs) to encode shapes                   Following the success of text-to-image generation mod-
                                         into compact latent representations for diffusion-based gen-        els [7, 9, 21, 46, 64], recent 3D content creation ap-
                                         eration. However, the widely adopted uniform point sam-             proaches [45, 58, 65] adopt a two-stage pipeline: encod-
                                         pling strategy in Shape VAE training often leads to a sig-          ing 3D shapes into a latent space using variational auto-
                                         nificant loss of geometric details, limiting the quality of         encoders (VAEs), followed by training a latent diffusion
                                         shape reconstruction and downstream generation tasks. We            model. The performance of such a generative pipeline heav-
                                         present Dora-VAE, a novel approach that enhances VAE                ily relies on the VAE’s capability to faithfully encode and
                                         reconstruction through our proposed sharp edge sampling             reconstruct 3D shapes.
                                         strategy and a dual cross-attention mechanism. By iden-                 Existing 3D VAEs operate by sampling points on mesh
                                         tifying and prioritizing regions with high geometric com-           surfaces for shape encoding and then reconstructing the
                                         plexity during training, our method significantly improves          original 3D meshes by its decoder. This process faces
                                         the preservation of fine-grained shape features. Such sam-          unique challenges compared to 2D image VAEs where the
                                         pling strategy and the dual attention mechanism enable the          input image is fully observable. In comparison, the sampled
                                         VAE to focus on crucial geometric details that are typ-             point cloud often cannot capture all the necessary shape in-
                                         ically missed by uniform sampling approaches. To sys-               formation, which could harm the performance of 3D VAEs.
                                         tematically evaluate VAE reconstruction quality, we addi-               Volume-based method [45] leverages sparse convolu-
                                         tionally propose Dora-bench, a benchmark that quantifies            tion [56] to process millions of voxelized points for high-
                                         shape complexity through the density of sharp edges, in-            fidelity reconstruction. Its dense sampling captures precise
                                         troducing a new metric focused on reconstruction accuracy           shape information. However, this method produces large
                                         at these salient geometric features. Extensive experiments          latent codes (commonly > 10,000 tokens), which signifi-
                                         on the Dora-bench demonstrate that Dora-VAE achieves                cantly complicate the training of diffusion models. On the
                                         comparable reconstruction quality to the state-of-the-art           other hand, vector-set (Vecset) methods [31, 63, 65, 67]
                                         dense XCube-VAE while requiring a latent space at least             use transformers to achieve compact latent representations
                                         8× smaller (1,280 vs. > 10,000 codes). Project page:                (hundreds to thousands of tokens), enabling efficient diffu-
                                         https://aruichen.github.io/Dora.                                    sion [31, 65]. However, due to the quadratic complexity of
                                                                                                             transformer networks, it often only samples a few thousand
                                                                                                             points to represent a 3D shape, which leads to information
                                         1. Introduction                                                     loss and performance degradation. Therefore, we seek to
                                                                                                             improve the reconstruction quality of Vecset-based VAEs
                                         3D content creation is vital to delivering realistic and im-        and maintain their compact representation.
                                         mersive experiences in various industries, including games,             We begin by analyzing the shape reconstruction capa-
                                         movies, and AR/VR. However, traditional 3D modeling                 bility of Vecset-based VAEs. Through careful analysis,
                                         typically demands significant expertise and manual effort,          we find these methods have limited reconstruction perfor-
                                         making it time-consuming and challenging, especially for            mance, which stems from their commonly used uniform
                                         non-expert users. Recent advances in AI-powered 3D con-             sampling. When computational constraints limit the total


                                                                                                         1

## Page 2

point
                                                          4096     8192                    16384                 20480         40960
                                                 number




                   (a) Ground Truth(GT)

                                                                     (b) Visual results of the uniform samling



 F-Score (0.005)




                           Sample points
                   (d) Reconstruction accuracy                   (c) Visual results of our sharp edge sampling (SES)


Figure 1. Sampling strategy comparison. Given the ground truth mesh shown in (a), we visualize point clouds produced by uniform
sampling in (b) and those generated by our proposed Sharp Edge Sampling (SES) in (c), at various sampling rates. In (d), we compare
the reconstruction accuracy trained with our SES and the uniform sampling using the F-score metric. The comparison demonstrates SES
consistently outperforms uniform sampling under varying sampling rates, as the point clouds generated by SES are more effective in
capturing the salient features of the object.


number of sampled points, uniform sampling fails to pri-                      all structure. This approach ensures comprehensive cover-
oritize geometrically salient regions, leading to the loss of                 age of both fine details and global geometry.
fine details. To validate this observation, we experiment on                      Building upon SES, we present Dora-VAE, a novel
a 3D mesh with intricate geometric details (e.g., keyboard                    method achieving high-fidelity reconstruction while main-
buttons) shown in Figure 1 (a). We visualize the point cloud                  taining compact latent representations. To fully leverage
with different sampling strategies at various sampling den-                   these detail-rich point clouds sampled by our SES, we de-
sities in (b) and (c). As demonstrated in Figure 1 (b), even                  sign a dual cross-attention architecture that effectively pro-
with increasing sampling rates, uniform sampling fails to                     cesses both salient and uniform regions during encoding.
preserve sharp features like keyboard buttons. This sim-                      As shown in Figure 1, our method significantly outperforms
ple experiment confirms that uniform sampling fundamen-                       uniform sampling in preserving shape details on the key-
tally limits the capturing of geometric details, which in turn                board (c), with consistent improvements in F-Score across
affects the VAE’s reconstruction capability and the result                    different sampling rates (d).
quality of the learned diffusion models.                                          The common evaluation protocol for 3D VAEs is also bi-
    Inspired by the success of importance sampling in var-                    ased. It typically uses a set of randomly selected 3D shapes,
ious geometric processing tasks [20, 57], we introduce a                      and employs general metrics (e.g., F-score, Chamfer dis-
similar strategy for 3D VAE training. While existing im-                      tance) to measure the shape reconstruction quality. How-
portance sampling methods focus on down-sampling point                        ever, we argue it is necessary to divide the test shapes into
clouds, our task requires sampling points directly from                       sub-classes of different shape complexity to better evaluate
mesh surfaces for shape VAE training [58, 65]. This                           these 3D VAEs. To facilitate the evaluation of 3D VAEs,
fundamental difference necessitates a new sampling ap-                        we further introduce Dora-Bench, a new benchmark based
proach specifically designed for preserving geometric fea-                    on existing datasets with our novel Sharp Normal Error
tures from mesh representations.                                              (SNE) metric. Dora-Bench categorizes test shapes based
    To address this challenge, we propose a Sharp Edge                        on their geometric complexity and SNE focuses on measur-
Sampling (SES) algorithm that adaptively samples points                       ing the reconstruction quality of salient geometric features.
based on geometric saliency. Specifically, SES first identi-                  This combination enables a more rigorous assessment of 3D
fies edges with significant dihedral angles on the mesh, in-                  VAEs.
dicating regions of high geometric complexity. It then sam-                       Extensive experiments demonstrate that our Dora-VAE
ples points along these salient regions while maintaining a                   achieves superior results. When integrated into downstream
balance with uniformly sampled points to capture the over-                    3D diffusion models, it significantly enhances the qual-


                                                                          2

## Page 3

ity of generated 3D shapes, which validates that our novel           pling (SDS) to optimize 3D representations [25, 38, 47] us-
sampling strategy and dual cross-attention architecture ef-          ing 2D diffusion model priors. While these methods can
fectively preserve geometric details with compact latent             achieve photorealistic results, they suffer from slow gener-
spaces. To summarize, our main contributions include: 1)             ation speed, training instability, and often struggle to main-
We propose Dora-VAE, a novel 3D VAE model for high-                  tain geometric consistency. Large reconstruction models,
quality reconstruction with compact latent representations,          like LRM [22] and follow-up works [29, 36, 49, 52, 55, 60]
accompanied by Dora-Bench, a comprehensive benchmark                 employ large-scale sparse-view reconstruction for efficient
for evaluating 3D VAEs. 2) We introduce, for the first time,         3D generation. However, their lack of explicit geometric
importance sampling to the task of 3D VAE learning and               priors often leads to compromised geometric fidelity and
propose a Sharp Edge Sampling (SES) algorithm to priori-             inconsistent surface details. 3D native generative models
tize geometrically salient regions. Building on SES, we de-          [31, 58, 63, 65, 67], represented by 3DShape2VecSet [63],
sign a dual cross-attention architecture to effectively encode       adopt a two-stage approach: first training a 3D VAE to en-
these detail-rich point clouds. 3) We develop a systematic           code shapes into latent space, then training a conditional
evaluation benchmark based on existing datasets with our             latent diffusion model for generation. This approach en-
novel Sharp Normal Error (SNE) metric that specifically as-          sures better geometric consistency through the VAE’s built-
sesses reconstruction accuracy of fine geometric details, en-        in geometric constraints. However, the quality of generated
abling more rigorous evaluation than conventional random             shapes is fundamentally limited by the VAE’s reconstruc-
sampling approaches.                                                 tion capability. Recent works [31, 62] have shown that im-
                                                                     proving VAE reconstruction directly enhances downstream
2. Related work                                                      generation quality, which motivates our focus on advancing
                                                                     VAE design.
Importance Sampling in Point Clouds. Importance sam-
pling techniques have been widely used in point cloud pro-
cessing tasks [20, 57]. For instance, APES [57] proposes
                                                                     3. Method
attention-based sampling for point cloud classification and          In this section, we present Dora-VAE for high-quality 3D
segmentation. However, these methods operate directly on             reconstruction, and Dora-Bench for 3D VAE evaluation.
point clouds rather than meshes, making them less suitable           We first briefly review 3DShape2VecSet [63] in Section 3.1,
for VAE-based shape representation where preserving com-             the foundation of our method and then detail our key inno-
plete geometric information is crucial.                              vations in Section 3.2 and Section 3.3.
3D Shape VAEs. Recent 3D shape VAEs follow two main
approaches: volume-based and vector set-based. Volume-               3.1. Preliminary: 3DShape2VecSet
based methods [45, 59] like XCube [45] use sparse convo-             3DShape2VecSet [63] introduces a transformer-based 3D
lution to encode voxelized surfaces, achieving high recon-           VAE that encodes uniformly sampled surface points into
struction quality but requiring large latent codes (> 10,000         compact latent codes. Given a 3D surface S, their pipeline
tokens). While these methods excel at preserving geomet-             consists of three key steps:
ric details, their large latent spaces pose significant chal-        • Surface Sampling: Uniformly sample Nd points on the
lenges for downstream diffusion model training. In con-                surface S using Poisson disk sampling [61] to obtain a
trast, vector set-based approaches [31, 58, 63, 65, 67] en-            dense point cloud Pd , then downsample it to Ns points
code uniformly sampled surface points using transformers,              via Farthest Point Sampling (FPS) [39] to get a sparse
producing highly compact latent spaces that are particularly           point cloud Ps :
suitable for diffusion models. However, these methods of-
ten struggle with geometric detail preservation, especially             Pd = {pid ∈ S | i = 1, ..., Nd }, Ps = FPS(Pd , Ns ). (1)
in regions with complex surface features. Our analysis re-
veals that this limitation primarily stems from their uniform        • Feature Encoding: Compute the point cloud feature C via
sampling strategy: when computational constraints restrict             the cross-attention between Ps and Pd , followed by some
the total number of processable points, uniform sampling               self-attention layers to generate the latent code z:
fails to prioritize geometrically significant regions, leading
to insufficient capture of fine details. This information loss             C = CrossAttn(Ps , Pd , Pd ), z = SelfAttn(C).      (2)
at the sampling stage fundamentally limits these methods’
ability to learn and preserve intricate geometric features.          • Geometry Decoding: Further decode z through self-
3D Content Creation. Current 3D generation methods                     attention layers and predict occupancy values using ran-
can be categorized into three groups. Optimization-based               domly sampled spatial query points Qspace ∈ R3 :
methods [10, 30, 33, 34, 37, 43, 44, 48, 50, 54], pio-
neered by DreamFusion [43] utilize score distillation sam-                       Ô = CrossAttn(Qspace , SelfAttn(z)).         (3)


                                                                 3

## Page 4

tween the normal vectors of adjacent faces, providing a di-
                                                                                                                   rect measure of surface curvature at mesh edges. For each
                                     uniform points ��
                                                                                                                   edge e shared by adjacent faces f1 and f2 , we compute the
                        sample                                                                                     dihedral angle θe as:
                                                                                                                                                            
                                                                                                                                                 nf1 · nf2
                                                                                      dense points ��
       mesh                                                                                                                      θe = arccos                   ,           (4)
                                     salient points ��
                                                                                                                                                ∥nf1 ∥∥nf2 ∥

  ��
                           (a) Sharp edge sampling                                                                 where nf1 and nf2 are the normals of f1 and f2 . The salient
                                                                                          spatial points           edge set Γ contains all edges with a dihedral angle exceed-
                                                                                                  Q
                KV                                                                   KV                            ing a predefined threshold τ :
                         Cross attention                                                  Cross attention

              FPS

                                               Self attention       Self attention
                                                                                          occupancy field
                                                                                                                                         Γ = {e | θe > τ }                     (5)
                    Q
 FPS                                                                                             iso-surface       Let NΓ = |Γ| represent the number of the salient edges.
                         Cross attention                        z                                                  Salient Points Sampling. For each salient edge e ∈ Γ, we
                KV
                                                                                                                   collect its two vertices ve,1 and ve,2 into a salient vertex set
  ��                                                                                                               PΓ :
                          (b) Architecture of Dora-VAE                                        mesh
                                                                                                                                     PΓ = {ve,1 , ve,2 | e ∈ Γ},                (6)
Figure 2. Overview of Dora-VAE. (a) We utilize the proposed
                                                                                                                   where duplicate vertices from connecting edges are in-
sharp edge sampling technique to extract both salient and uni-
form points from the input mesh. These points are then com-                                                        cluded only once. Let NV = |PΓ | denote the number of
bined with dense points, effectively capturing both salient regions                                                unique vertices in PΓ .
and smooth areas. (b) To enhance the encoding of point clouds                                                         Given a target number of salient points Ndesired , we gen-
sampled through sharp edge sampling, we design a dual cross-                                                       erate the salient point set Pa based on the available salient
attention architecture.                                                                                            vertices:

While this method generates compact latent codes for diffu-                                                              
sion, the uniform sampling limits its ability to capture fine                                                            FPS(PΓ , Ndesired ), if Ndesired <= NV ,
                                                                                                                         
geometric details. Our work addresses this limitation by                                                             Pa = PΓ ∪ Pinterpolated , if 0 < NV < Ndesired ,          (7)
                                                                                                                         
                                                                                                                           ∅,                  if NV = 0.
                                                                                                                         
carefully designed sampling and encoding strategies.

3.2. Dora-VAE                                                                                                      When we have excess salient vertices (Ndesired ≤ NV ),
                                                                                                                   we use FPS to downsample PΓ to obtain Pa . For cases
Figure 2 gives an overview of our pipeline. For each input                                                         with insufficient salient vertices (NV < Ndesired ), we in-
mesh, we augment the uniformly sampled point cloud Pu                                                              clude all vertices from PΓ and supplement with additional
with more important points Pa sampled by our proposed                                                              points Pinterpolated . These additional points are generated
sharp edge sampling strategy, which forms the dense point                                                          by uniformly sampling (Ndesired − NV )/NΓ points along
cloud Pd . During the encoding process, we compute the at-                                                         each salient edge in Γ, ensuring comprehensive coverage
tention for Pu and Pa separately via a simple-yet-effective                                                        of salient features. When no salient edges are detected
dual cross attention mechanism and sum the results for self-                                                       (NV = 0), Pa remains empty.
attention to compute the latent code z. Our VAE training
largely follows that of 3DShape2VecSet [63], which is su-                                                          3.2.2. Dual Cross Attention
pervised by a loss evaluated on the occupancy field.                                                               Given the point clouds Pd produced by our SES strat-
                                                                                                                   egy, we design a dual cross-attention architecture to effec-
3.2.1. Sharp Edge Sampling (SES)                                                                                   tively encode both uniform and salient regions. Follow-
We propose SES to effectively sample points from geomet-                                                           ing 3DShape2VecSet [63], we first downsample Pu and Pa
rically salient regions. To ensure surface coverage, we also                                                       seperately using FPS:
sample points uniformly. Our final sampled point cloud Pd
                                                                                                                             Ps = FPS(Pu , Ns,1 ) ∪ FPS(Pa , Ns,2 ),           (8)
combines uniformly sampled points Pu with points specif-
ically sampled from salient regions Pa as Pd = Pu ∪ Pa .                                                           where Ns,1 and Ns,2 is the number of downsampled point
Our method computes salient points Pa through two steps:                                                           clouds from Pu and Pa , respectively. We then compute
detecting salient edges and sampling points from these re-                                                         cross-attention features separately for uniform and salient
gions.                                                                                                             points as follows:
Salient Edges Detection. Given a triangular mesh, we
                                                                                                                                   Cu = CrossAttn(Ps , Pu , Pu )               (9)
identify a set of salient edges Γ by analyzing dihedral an-
gles between adjacent faces, which calculates the angle be-                                                                        Ca = CrossAttn(Ps , Pa , Pa )              (10)


                                                                                                               4

## Page 5

3.3. Dora-Bench
                                                                                          3.3.1. Geometric Complexity-based Evaluation
                                                                                          To enable a more rigorous evaluation of VAE performance,
                                                                                          we propose Dora-bench, a benchmark that systematically
                                                                                          categorizes test shapes based on their geometric complex-
                  (a) Counts of Different Datasets Across Detail Levels
                                                                                          ity. Unlike previous methods that use randomly selected
                                                                                          test sets, we measure shape complexity using the number
                                                                                          of salient edges NΓ (Section 3.2.1) and classify shapes into
                                                           L1L2
                                                           L3L4
                                                                                          four levels:
                                                                                          • Level 1 (Less Detail): 0 < NΓ ≤ 5000;
                                                                                          • Level 2 (Moderate Detail): 5000 < NΓ ≤ 10000;
  (b) Total Counts by Detail Levels       (c) Visualization of detail levels
                                                                                          • Level 3 (Rich Detail): 10000 < NΓ ≤ 50000;
                                                                                          • Level 4 (Very Rich Detail): NΓ > 50000.
Figure 3. Our proposed benchmark include 3D shapes from the                                   We curate test shapes from multiple public datasets in-
ABO [14], GSO [18], Meta [3], and Objaverse [16] datasets. (a)                            cluding GSO [18], ABO [14], Meta [3], and Objaverse [16]
The histogram of different datasets across different shape com-                           to ensure diverse geometric complexities. Figure 3 shows
plexities. (b) The pie chart of the total counts by shape complexi-                       the distribution of shapes across complexity levels (a,b) and
ties. (c) Sample shapes of different shape complexities.                                  example meshes from each level (c). Please refer to our
                                                                                          supplementary materials for more examples.
                                                        reconstructed shape               3.3.2. Sharp Normal Error (SNE)
                                                                                          Building on our Dora-bench, we further introduce Sharp
                      dilate
                                                                                          Normal Error (SNE) to evaluate reconstruction quality in
                                                                                          salient regions. While existing metrics like Chamfer Dis-
                                                                                          tance and F-Score capture overall shape similarity, they fail
 canny                                                                                    to specifically assess the preservation of fine geometric de-
                                                                          render          tails. SNE addresses this limitation by measuring normal
                                                                                          map differences between reconstructed and ground truth
                                      MSE                                                 shapes in geometrically significant areas. As illustrated in
                                                                                          Figure 4, we render normal maps of the ground truth shape
                                                                                          from multiple viewpoints and identify salient regions using
                                                                                          Canny edge detection. These regions are dilated to create
  GT normal                                                         normal                evaluation masks. The final SNE metric is computed as
                                                                                          the Mean Squared Error between ground truth and recon-
Figure 4. The process of computing sharp normal errors (SNE).
                                                                                          structed normal maps within the masked areas. This pro-
We compute MSE loss in the sharp regions of the normal.
                                                                                          cess enables focused evaluation of how well VAEs preserve
                                                                                          sharp geometric features during reconstruction.

The final point cloud feature C combines both attention re-                               4. Experiments
sults:
                                                                                          We conducted intensive experiments to validate the effec-
                               C = Cu + Ca .                                   (11)       tiveness of our proposed 3D VAE and compare it with other
                                                                                          state-of-the-art methods.
This dual attention design enables separate focus on uni-                                 4.1. Implementation Details
form and salient regions during feature extraction. Fol-
                                                                                          We follow CLAY [65] for mesh preprocessing to ensure wa-
lowing 3DShape2VecSet [63], we use C to predict the oc-
                                                                                          tertight 3D models. Our VAE is trained on a subset filtered
cupancy field Ô through self-attention blocks. The whole
                                                                                          from Objaverse [16], containing approximately 400,000 3D
model with parameters ψ are optimized using MSE loss:
                                                                                          meshes. We filter out low-quality meshes with missing
                                            "   #                                         faces or severe self-intersections to ensure training stabil-
                                           ∂ Ô                                           ity. Our training is conducted on 32 A100 GPUs for two
             ∇ψ LMSE (Ô, O) = E 2(Ô − O)        .                            (12)       days using a batch size of 2048 and a learning rate of 5e-5.
                                           ∂ψ
                                                                                          We employ Flash-Attention-v2 [15], mixed-precision train-
                                                                                          ing with FP16 and gradient checkpointing [12] to optimize


                                                                                      5

## Page 6

GT                        Ours                      Craftsman                    Xcube                      Xcube
Level 1




Level 2




Level 3




Level 4




Figure 5. Qualitative comparison of the VAE reconstruction results. † indicates the fine-tuning model that uses the same training data as
ours.


                                                                   6

## Page 7

↑ F-score(0.01) × 100      ↑ F-score(0.005) × 100          ↓ CD × 10000              ↓ SNE × 100
   Methods               LCL
                                 L1      L2     L3      L4   L1     L2      L3     L4    L1    L2    L3    L4      L1     L2   L3   L4
   Xcube [45]           >10000 98.968 98.799 98.615 98.226 95.525 93.872 92.322 85.365 6.315 6.288 7.935    9.926 1.579 1.432 1.430 1.679
   Xcube† [45]          >10000 99.393 99.794 99.824 99.079 96.753 95.535 93.422 87.365 4.015 4.142 5.740    7.627 1.543 1.408 1.259 1.639

   Craftsman [31]        256    98.016 95.874 91.756 81.739 87.994 82.549 73.000 57.379 4.389 9.129 14.530 33.441 1.906 1.873 2.191 3.933
           w/o DCA       1280   99.964 99.925 99.678 97.890 96.561 95.975 91.618 83.124 2.236 2.506 4.444   6.432 1.448 1.215 1.205 1.828
   Ours
          w/o SES,DCA    1280   99.944 99.814 97.294 96.779 95.977 94.623 88.406 79.240 2.422 2.983 3.980   6.196 1.496 1.313 1.352 2.207
                         256    99.507 98.986 96.669 89.577 93.272 90.466 82.386 68.669 3.356 5.202 10.276 24.527 1.555 1.410 1.618 3.035
   Ours    full
                         1280   99.988 99.955 99.880 99.170 97.038 96.831 93.458 87.473 2.097 2.500 3.945 5.265 1.433 1.186 1.137 1.579

       Table 1. Quantitative comparison in Dora-bench. † indicates the fine-tuning model that uses the same training data as ours.


memory usage and training efficiency. For the parameters in                 to ours, it requires a significantly larger latent space - more
sharp edge sampling, we set Ndesired = 16384 and τ = 30.                    than 8× the size of ours (> 10,000 dimensions vs. 1,280).
We set the low threshold to 20 and the high threshold to 200                This substantial reduction in latent code length, while main-
for the canny edge detection.                                               taining high reconstruction fidelity, makes our method par-
                                                                            ticularly suitable for training 3D diffusion models. In con-
4.2. Evaluation Setting                                                     trast, Craftsman-VAE shows a noticeable degradation in re-
Metrics. We evaluate reconstruction quality by comparing                    construction quality for complex shapes, failing to capture
input meshes with their decoded counterparts from differ-                   fine geometric details. Additional visual comparisons are
ent 3D VAEs using 1M sampled points under three met-                        provided in the appendix.
rics: 1) F-score (r) [26], which reconstruction accuracy by
                                                                            4.4. Quantitative Comparison
computing precision and recall of point correspondences
within distance threshold r. Specifically, we report F-score                Table 1 presents quantitative results of different methods
(0.01) and F-score (0.005) with shapes normalized [−1, 1].                  across different complexity levels of Dora-bench. Our
2) Chamfer Distance (CD), which computes the average                        method consistently outperforms baselines across all levels,
distance between each reconstructed point and its nearest                   with larger margins on more complex shapes (L3 and L4).
ground truth point. 3) Sharp Normal Errors (SNE) as pro-                    The advantage is particularly evident in CD metrics, where
posed in Section 3.3.2, which evaluate normal map differ-                   our method with only 256 latent codes surpasses even our
ences in salient regions. For fair comparison, we also report               fine-tuned version of XCube-VAE (3.356 vs. 4.015). When
Latent Code Length (LCL) as longer codes typically enable                   using 1280 latent codes, our method further decreases CD
better reconstruction.                                                      to 2.097, achieving a 47.77% improvement over XCube-
Baselines. We compare Dora-VAE with state-of-the-art                        VAE† . We attribute XCube-VAE’s lower performance to its
approaches, including: 1) XCube-VAE [45], a volumet-                        use of NKSR [24] for mesh extraction, which introduces
ric method with larger latent codes; 2) XCube-VAE† [45],                    additional quantization errors.
our fine-tuned version of the original XCube-VAE on the                        Notably, our method demonstrates superior performance
same dataset; 3) Craftsman-VAE[31], which fine-tune the                     in preserving geometric details, as reflected by the SNE
3DShape2VecSet [63] with shorter latent codes on Obja-                      metric. For example, in L4 shapes where geometric com-
verse. We exclude VAE models from Direct3D [58] and                         plexity is highest, our method achieves an SNE of 1.579
CLAY[65] as as their implementations were not publicly                      compared to 1.639 from XCube-VAE† , representing a 3.7%
available at submission time.                                               improvement. This significant gain in SNE aligns with our
                                                                            qualitative observations in Figure 5, where our method bet-
4.3. Qualitative Comparison                                                 ter preserves fine details such as sharp edges and complex
Figure 5 shows visual comparisons of different methods                      surface variations, demonstrating the effectiveness of our
across different complexity levels from our Dora-bench                      sharp edge sampling strategy.
dataset. We visualize both ground truth and reconstructed
                                                                            4.5. Ablation Studies
meshes using surface normal coloring to highlight geomet-
ric details. For shapes with lower complexity (L1 and                       To evaluate the contribution of each component, we com-
L2), all methods achieve comparable reconstruction qual-                    pare our full model with two variants under the same train-
ity. However, when dealing with shapes of higher complex-                   ing conditions:
ity (L3 and L4), the advantages of our method become ob-                    • Ours w/o SES, DCA. This variant removes both sharp
vious. While XCube-VAE achieves similar visual quality                        edge sampling (SES) and dual cross attention (DCA), i.e.


                                                                        7

## Page 8

GT                             Full                           Input Image              Ours              Craftsman




         w/o SES, DCA                      w/o DAC




Figure 6. Ablation studies of our method. Given the ground truth
of mesh, we employ both our full model and its variations to recon-
struct the ground truth mesh, highlighting significant reconstruc-
tion discrepancies with red boxes.


  using only uniformly sampled point clouds with Poisson
  disk sampling [61], while maintaining an equal Nd .                     Figure 7. The diffusion results of the single image to 3D genera-
• Ours w/o DCA. This variant retains SES but removes                      tion trained on our Dora-VAE and Craftsman† . The 3D geometry
  DCA, i.e. using a single cross attention adopted by [63].               generated by the diffusion model trained on our proposed Dora-
                                                                          VAE has more details under the same experimental environment.
As shown in Figure 6 and Table 1, our full model consis-
tently outperforms these variants, validating the effective-              sions for future work.
ness of both components.
                                                                          6. Conclusion
5. Application: Single Image to 3D                                        In this work, we introduce Dora-VAE, a novel VAE de-
We demonstrate the effectiveness of our VAE by applying                   signed for high-quality 3D shape compression and recon-
it to single-image 3D generation through diffusion mod-                   struction. At its core, Dora-VAE introduces sharp edge
els. Following CLAY [65], we implement a latent diffu-                    sampling to effectively capture salient geometric features,
sion model based on the DiT [42] architecture. For a fair                 complemented by a dual cross-attention architecture that
comparison, we fine-tune Craftsman-VAE on our dataset                     enhances the encoding of these detail-rich point clouds.
(denoted as Craftsman-VAE† ) since both Craftsman-VAE                     To enable more rigorous evaluation of VAE performance,
and 3DShape2VecSet were originally trained on smaller                     we develop Dora-bench, which systematically categorizes
datasets. Note that XCube-VAE is excluded from compar-                    shapes based on geometric complexity and introduces the
ison due to its 10,000-dimensional latent codes being im-                 Sharp Normal Error (SNE) metric for specifically assessing
practical for diffusion model training. Figure 7 shows some               the preservation of fine geometric details. Our comprehen-
generation results from diffusion models trained with our                 sive experiments demonstrate that Dora-VAE significantly
Dora-VAE and Craftsman-VAE† . Both models share identi-                   outperforms existing methods across varying levels of shape
cal architecture (0.39B parameters) and training conditions               complexity. Furthermore, we show that the improved re-
(same dataset, 32 A100 GPUs, 3 days). Our Dora-VAE                        construction capability of Dora-VAE directly enhances the
demonstrates significantly better preservation of geometric               quality of downstream tasks by applying it to single-image
details in the generated shapes, validating its effectiveness             3D generation. The superior performance in generating ge-
as a foundation for 3D generation tasks. While further im-                ometric details validates our approach of focusing on salient
provements could be achieved with more extensive training                 region sampling and encoding for 3D VAE design.
data and computational resources, we focus on validating                  Acknowledgements. This work is partially supported by
the VAE’s capabilities in this work and leave such exten-                 the project L0751 between Bytedance and HKUST.


                                                                      8

## Page 9

Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders
                                               Supplementary Material
   This supplementary material provides additional details            randomly selected between 256 and 1280 during training.
and results to complement our main paper. We first present            This approach facilitates progressive training in the subse-
implementation details (Appendix A), followed by exten-               quent diffusion stage. The KL divergence weight is set to
sive comparisons of VAE performance (Appendix B) and                  0.001. We train our Dora-VAE on the Objaverse [16] train-
3D generation comparisons between our method and base-                ing set using 32 A100 GPUs with a batch size of 2048 for
lines (Appendix C). We conclude with a discussion of the              two days.
limitations and future work in Appendix D.                            Diffusion Model for Image-to-3D. We apply our Dora-
                                                                      VAE to the downstream image-to-3D task. Specifically,
A. More implementation details                                        we implement a conditional diffusion model based on the
                                                                      DiT architecture [7, 41], similar to Direct3D [58] and
Data Processing. Our training data consists of approxi-               CLAY [65]. The model conditions on image features ex-
mately 400,000 3D meshes carefully filtered from Obja-                tracted by DINOv2 [40] from single-view images rendered
verse [16]. Following CLAY [65], we preprocess all meshes             using BlenderProc [17]. Our diffusion model contains 0.39
to ensure watertight geometry. The dataset is randomly split          billion parameters and is trained on 32 A100 GPUs for three
into training and test sets, where the test set is further uti-       days.
lized to construct our Dora-bench benchmark.
Dora-bench Construction. We introduce Dora-bench,                     B. More comparison of VAE
a comprehensive benchmark designed to evaluate 3D re-
construction quality across different levels of geometric             We present comprehensive quantitative and qualitative com-
complexity. The benchmark integrates data from multiple               parisons of our Dora-VAE against existing methods on the
sources: ABO [14], GSO [18], Meta [3], and Objaverse [16]             Dora-bench dataset. In addition to the baselines discussed
test set. The benchmark categorizes models into four detail           in the main paper, we include 3DShape2VecSet [63], which
levels (Level 1 to Level 4), with approximately 800 sam-              was trained on ShapeNet [6] rather than the larger Obja-
ples per level. Due to the scarcity of highly detailed models         verse [16] dataset.
in ABO, GSO, and Meta datasets, Level 4 samples are pre-              Quantitative Results.           We see in Table S2,
dominantly sourced from the Objaverse test set.                       3DShape2VecSet [63] consistently underperforms across
                                                                      all detail levels, primarily due to its limited training data
Evaluation Metrics. We employ multiple complementary
                                                                      affecting generalization capability.
metrics to comprehensively evaluate reconstruction quality.
                                                                      Qualitative Evaluation. Figures S8 and S9 present vi-
To assess fine-grained geometric details, we compute the
                                                                      sual comparisons for Level 3 and 4 examples (specific data
Sharp Normal Error (SNE) by rendering normal maps from
                                                                      sources listed in Table S3). For XCube [45], we present
22 fixed, evenly spaced viewpoints around each object using
                                                                      only its fine-tuned version (XCube† ) as it slightly outper-
nvdiffrast [27]. For quantitative evaluation of overall geo-
                                                                      forms the original version. We see our Dora-VAE outper-
metric accuracy, we utilize the Kaolin library [19] to com-
                                                                      forms all other baselines. While XCube demonstrates rich
pute two additional metrics: F-score, which measures the
                                                                      visual details, we observe that its geometry sometimes de-
coverage and completeness of the reconstructed shape, and
                                                                      viates from the ground truth mesh. We attribute this to
Chamfer Distance (CD), which evaluates the bi-directional
                                                                      quantization errors introduced during mesh extraction using
similarity between the reconstructed and ground truth point
                                                                      NKSR [24], which explains its lower performance in met-
clouds.
                                                                      rics like chamfer distance (CD) and SNE despite visually
VAE Architecture and Training. Our VAE architecture
                                                                      appealing results.
follows recent successful designs [31, 67], with 8 self-
attention layers in the encoder and 16 in the decoder. For
                                                                      C. Image-to-3D Generation Comparison
sharp edge sampling, we set the number of sampled points
Nd = 32768, target sharp points Ndesired = 16384 and an-              We evaluate our Dora-VAE-based latent diffusion model
gle threshold τ = 30. Following 3DShape2VecSet [63], we               against state-of-the-art methods for single-image 3D gen-
construct Qspace by combining two types of point sampling:            eration. Our comparison includes 1) LRM-based methods:
points randomly sampled near the mesh surface and points              MeshFormer [36] and CRM [55], as well as 2) industry so-
uniformly sampled within the spatial range of [-1,1].                 lution: Tripo v2.0 [2]. We use the official code and model
   We adopt the multi-resolution training strategy proposed           provided by CRM [55] for inference and obtain the results
in CLAY [65], where the latent code length (LCL) Ns is                of MeshFormer [36] and Tripo v2.0 [2] from their hugging-


                                                                  9

## Page 10

↑ F-score(0.01) × 100       ↑ F-score(0.005) × 100           ↓ CD × 10000                  ↓ SNE × 100
Methods               LCL
                               L1      L2     L3      L4    L1     L2      L3     L4    L1     L2     L3       L4      L1     L2   L3   L4
Xcube [45]           >10000 98.968 98.799 98.615 98.226 95.525 93.872 92.322 85.365 6.315     6.288   7.935   9.926   1.579 1.432 1.430 1.679
Xcube† [45]          >10000 99.393 99.794 99.824 99.079 96.753 95.535 93.422 87.365 4.015     4.142   5.740   7.627   1.543 1.408 1.259 1.639

VecSet [63]           512     94.768 88.890 80.126 59.347 77.545 67.929 55.516 34.619 27.380 42.075 100.975 159.151 2.939 3.056 3.470 6.034
Craftsman [31]        256     98.016 95.874 91.756 81.739 87.994 82.549 73.000 57.379 4.389   9.129 14.530    33.441 1.906 1.873 2.191 3.933
        w/o DCA       1280    99.964 99.925 99.678 97.890 96.561 95.975 91.618 83.124 2.236   2.506   4.444   6.432   1.448 1.215 1.205 1.828
Ours
       w/o SES,DCA    1280    99.944 99.814 97.294 96.779 95.977 94.623 88.406 79.240 2.422   2.983   3.980   6.196   1.496 1.313 1.352 2.207
                      256     99.507 98.986 96.669 89.577 93.272 90.466 82.386 68.669 3.356   5.202 10.276    24.527 1.555 1.410 1.618 3.035
Ours    full
                      1280    99.988 99.955 99.880 99.170 97.038 96.831 93.458 87.473 2.097   2.500 3.945      5.265 1.433 1.186 1.137 1.579

       Table S2. Quantitative comparison in Dora-bench. † indicates the fine-tuning model that uses the same training data as ours.

                            Objaverse/000-002/0aecee43ac2749499a16ab4388a0baa2
                            ABO/B07MF1TQYR
                            Meta/meta ADT 1 0 WireShelvingUnitBlackSmall 1 3d
                            Objaverse/000-009/yC4xcavDg89GZgqjJtUs5KYbrgz
                            ABO/B07V4FNHCD
                            Objaverse/000-149/61ace9488e1c45718530e2d8f9da4a9d
                            GSO/Sootheze Cold Therapy Elephant
                            ABO/B07JYN8DBM
                            ABO/B07N6Q9JB1
                            ABO/B07XJB28C7
                            Meta/meta DTC 1 0 BasketPlasticRectangular 3d
                            Objaverse/000-008/8f0d1d4df2d64d1aa7c062868ca09535
                            GSO/Rubbermaid Large Drainer
                            Meta/meta DTC 1 0 Pottery B0CJJ59SLH BlueHairFairy 3d
                                                    Table S3. Data sources for Figure S8 and S9


face demo and product website. Note that CLAY [65] and                       limitations and promising directions for future research.
Rodin Gen-1 [1] are excluded due to implementation un-                       Current Limitations. The primary limitation of our
availability and usage limitations at submission time.                       approach lies in maintaining high-quality reconstructions
    As demonstrated in Figures S10 and S11, our method                       when further reducing the number of latent tokens. This
achieves superior results compared to LRM-based ap-                          challenge becomes particularly evident when comparing
proaches in terms of both geometric detail and fidelity. The                 with recent advances in 2D domain, such as Deep Com-
performance limitations of MeshFormer and CRM can be                         pression Autoencoder (DC-AE) [8], which has achieved re-
attributed to their lack of explicit geometric constraints,                  markable compression rates while preserving reconstruc-
leading to unstable or lower-quality reconstructions.                        tion quality.
    Our method achieves comparable geometric quality to                      Future Directions. We envision two main directions for
Tripo v2.0, a leading commercial solution, while using                       future work: 1) Enhanced Compression Efficiency: We
significantly more constrained resources. Specifically, we                   aim to explore novel techniques for increasing the com-
achieve these results with only three days of training on 32                 pression rate of 3D VAEs while maintaining reconstruc-
A100 GPUs and approximately 400,000 training samples.                        tion quality. This research direction could potentially bridge
This remarkable performance, achieved with limited com-                      the efficiency gap between 2D and 3D compression meth-
putational resources and training data compared to com-                      ods. 2) Advanced Diffusion Models: Building upon Dora-
mercial solutions, demonstrates the effectiveness of Dora-                   VAE’s superior reconstruction capabilities, we plan to de-
VAE in enhancing geometric detail and improving diffusion                    velop more powerful image-to-3D diffusion models. We
model performance.                                                           believe that the improved reconstruction quality offered by
                                                                             Dora-VAE can directly boost the performance ceiling of dif-
D. Limitations and Future Directions                                         fusion models, enabling higher-quality generation results
                                                                             under the same training conditions.
While Dora-VAE achieves state-of-the-art reconstruction
quality with 1,280 latent code tokens, we identify several


                                                                        10

## Page 11

GT                       Ours                   Craftsman                 3DShape2VecSet                    Xcube
Level 4




Level 3




Figure S8. Qualitative comparison of the VAE reconstruction results. † indicates the fine-tuning model that uses the same training data as
ours.


                                                                   11

## Page 12

GT                       Ours                   Craftsman                 3DShape2VecSet                    Xcube
Level 4




Level 3




Figure S9. Qualitative comparison of the VAE reconstruction results. † indicates the fine-tuning model that uses the same training data as
ours.


                                                                   12

## Page 13

Input Image   Ours                  MeshFormer                        CRM             Tripo v2.0




                     Figure S10. Qualitative comparison of the Image-to-3D results.




                                                  13

## Page 14

Input Image   Ours                 MeshFormer                       CRM           Tripo v2.0




                 Figure S11. Qualitative comparison of the Image-to-3D results.




                                              14

## Page 15

References                                                                 [15] Tri Dao. Flashattention-2: Faster attention with better paral-
                                                                                lelism and work partitioning. In The Twelfth International
 [1] Rodin gen-1, 2024. https://hyperhuman.deemos.                              Conference on Learning Representations, ICLR 2024, Vi-
     com/rodin/. 10                                                             enna, Austria, May 7-11, 2024. OpenReview.net, 2024. 5
 [2] Tripo ai, 2024. https://www.tripo3d.ai/. 9
                                                                           [16] Matt Deitke, Dustin Schwenk, Jordi Salvador, Luca Weihs,
 [3] Digital twin catalog. META, 2024. https://www.                             Oscar Michel, Eli VanderBilt, Ludwig Schmidt, Kiana
     projectaria.com/datasets/dtc/. 5, 9                                        Ehsani, Aniruddha Kembhavi, and Ali Farhadi. Obja-
 [4] Yukang Cao, Yan-Pei Cao, Kai Han, Ying Shan, and Kwan-                     verse: A universe of annotated 3d objects. arXiv preprint
     Yee K. Wong. Dreamavatar: Text-and-shape guided 3d hu-                     arXiv:2212.08051, 2022. 5, 9
     man avatar generation via diffusion models. In Proceedings
                                                                           [17] Maximilian Denninger, Dominik Winkelbauer, Martin Sun-
     of the IEEE/CVF Conference on Computer Vision and Pat-
                                                                                dermeyer, Wout Boerdijk, Markus Knauer, Klaus H. Strobl,
     tern Recognition, pages 958–968, 2024. 1
                                                                                Matthias Humt, and Rudolph Triebel. Blenderproc2: A
 [5] Yukang Cao, Liang Pan, Kai Han, Kwan-Yee K Wong, and                       procedural pipeline for photorealistic rendering. Journal of
     Ziwei Liu. Avatargo: Zero-shot 4d human-object interaction                 Open Source Software, 8(82):4901, 2023. 9
     generation and animation. arXiv preprint arXiv:2410.07164,
                                                                           [18] Laura Downs, Anthony Francis, Nate Koenig, Brandon Kin-
     2024. 1
                                                                                man, Ryan Hickman, Krista Reymann, Thomas B McHugh,
 [6] Angel X Chang, Thomas Funkhouser, Leonidas Guibas,
                                                                                and Vincent Vanhoucke. Google scanned objects: A high-
     Pat Hanrahan, Qixing Huang, Zimo Li, Silvio Savarese,
                                                                                quality dataset of 3d scanned household items. In 2022 In-
     Manolis Savva, Shuran Song, Hao Su, et al. Shapenet:
                                                                                ternational Conference on Robotics and Automation (ICRA),
     An information-rich 3d model repository. arXiv preprint
                                                                                pages 2553–2560. IEEE, 2022. 5, 9
     arXiv:1512.03012, 2015. 9
                                                                           [19] Clement Fuji Tsang, Maria Shugrina, Jean Francois
 [7] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze
                                                                                Lafleche, Or Perel, Charles Loop, Towaki Takikawa, Vismay
     Xie, Yue Wu, Zhongdao Wang, James Kwok, Ping Luo,
                                                                                Modi, Alexander Zook, Jiehan Wang, Wenzheng Chen, Tian-
     Huchuan Lu, and Zhenguo Li. Pixart-α: Fast training of dif-
                                                                                chang Shen, Jun Gao, Krishna Murthy Jatavallabhula, Ed-
     fusion transformer for photorealistic text-to-image synthesis,
                                                                                ward Smith, Artem Rozantsev, Sanja Fidler, Gavriel State,
     2023. 1, 9
                                                                                Jason Gorski, Tommy Xiang, Jianing Li, Michael Li, and
 [8] Junyu Chen, Han Cai, Junsong Chen, Enze Xie, Shang Yang,
                                                                                Rev Lebaredian. Kaolin: A pytorch library for accelerating
     Haotian Tang, Muyang Li, Yao Lu, and Song Han. Deep
                                                                                3d deep learning research. 9
     compression autoencoder for efficient high-resolution diffu-
                                                                           [20] Fabian Groh, Patrick Wieschollek, and Hendrik P. A. Lensch.
     sion models. arXiv preprint arXiv:2410.10733, 2024. 10
                                                                                Flex-convolution (million-scale point-cloud learning beyond
 [9] Junsong Chen, Yue Wu, Simian Luo, Enze Xie, Sayak Paul,
                                                                                grid-worlds). In Asian Conference on Computer Vision
     Ping Luo, Hang Zhao, and Zhenguo Li. Pixart-δ: Fast and
                                                                                (ACCV), 2018. 2, 3
     controllable image generation with latent consistency mod-
     els, 2024. 1                                                          [21] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffu-
[10] Rui Chen, Yongwei Chen, Ningxin Jiao, and Kui Jia. Fan-                    sion probabilistic models. arXiv preprint arxiv:2006.11239,
     tasia3d: Disentangling geometry and appearance for high-                   2020. 1
     quality text-to-3d content creation. In Proceedings of the            [22] Yicong Hong, Kai Zhang, Jiuxiang Gu, Sai Bi, Yang Zhou,
     IEEE/CVF International Conference on Computer Vision                       Difan Liu, Feng Liu, Kalyan Sunkavalli, Trung Bui, and
     (ICCV), 2023. 3                                                            Hao Tan. LRM: large reconstruction model for single image
[11] Rui Chen, Mingyi Shi, Shaoli Huang, Ping Tan, Taku Ko-                     to 3d. In The Twelfth International Conference on Learn-
     mura, and Xuelin Chen. Taming diffusion probabilistic mod-                 ing Representations, ICLR 2024, Vienna, Austria, May 7-11,
     els for character control. In ACM SIGGRAPH 2024 Con-                       2024. OpenReview.net, 2024. 3
     ference Papers, New York, NY, USA, 2024. Association for              [23] Yicong Hong, Kai Zhang, Jiuxiang Gu, Sai Bi, Yang Zhou,
     Computing Machinery. 1                                                     Difan Liu, Feng Liu, Kalyan Sunkavalli, Trung Bui, and Hao
[12] Tianqi Chen, Bing Xu, Chiyuan Zhang, and Carlos Guestrin.                  Tan. Lrm: Large reconstruction model for single image to
     Training deep nets with sublinear memory cost. CoRR,                       3d, 2024. 1
     abs/1604.06174, 2016. 5                                               [24] Jiahui Huang, Zan Gojcic, Matan Atzmon, Or Litany, Sanja
[13] Yongwei Chen, Rui Chen, Jiabao Lei, Yabin Zhang, and Kui                   Fidler, and Francis Williams. Neural kernel surface re-
     Jia. Tango: Text-driven photorealistic and robust 3d styliza-              construction. In Proceedings of the IEEE/CVF Conference
     tion via lighting decomposition. Advances in Neural Infor-                 on Computer Vision and Pattern Recognition, pages 4369–
     mation Processing Systems, 35:30923–30936, 2022. 1                         4379, 2023. 7, 9
[14] Jasmine Collins, Shubham Goel, Kenan Deng, Achlesh-                   [25] Bernhard Kerbl, Georgios Kopanas, Thomas Leimkühler,
     war Luthra, Leon Xu, Erhan Gundogdu, Xi Zhang, Tomas                       and George Drettakis. 3d gaussian splatting for real-time
     F Yago Vicente, Thomas Dideriksen, Himanshu Arora, et al.                  radiance field rendering. ACM Trans. Graph., 42(4):139–1,
     Abo: Dataset and benchmarks for real-world 3d object un-                   2023. 3
     derstanding. In Proceedings of the IEEE/CVF conference                [26] Arno Knapitsch, Jaesik Park, Qian-Yi Zhou, and Vladlen
     on computer vision and pattern recognition, pages 21126–                   Koltun. Tanks and temples: benchmarking large-scale scene
     21136, 2022. 5, 9                                                          reconstruction. ACM Trans. Graph., 36(4), 2017. 7


                                                                      15

## Page 16

[27] Samuli Laine, Janne Hellsten, Tero Karras, Yeongho Seol,                   Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, Rus-
     Jaakko Lehtinen, and Timo Aila. Modular primitives for                     sell Howes, Po-Yao Huang, Hu Xu, Vasu Sharma, Shang-
     high-performance differentiable rendering. ACM Transac-                    Wen Li, Wojciech Galuba, Mike Rabbat, Mido Assran, Nico-
     tions on Graphics, 39(6), 2020. 9                                          las Ballas, Gabriel Synnaeve, Ishan Misra, Herve Jegou,
[28] Yushi Lan, Fangzhou Hong, Shuai Yang, Shangchen Zhou,                      Julien Mairal, Patrick Labatut, Armand Joulin, and Piotr Bo-
     Xuyi Meng, Bo Dai, Xingang Pan, and Chen Change Loy.                       janowski. Dinov2: Learning robust visual features without
     Ln3diff: Scalable latent neural fields diffusion for speedy 3d             supervision, 2023. 9
     generation. In ECCV, 2024. 1                                          [41] William Peebles and Saining Xie. Scalable diffusion models
[29] Jiahao Li, Hao Tan, Kai Zhang, Zexiang Xu, Fujun                           with transformers. arXiv preprint arXiv:2212.09748, 2022.
     Luan, Yinghao Xu, Yicong Hong, Kalyan Sunkavalli, Greg                     9
     Shakhnarovich, and Sai Bi. Instant3d: Fast text-to-3d                 [42] William Peebles and Saining Xie. Scalable diffusion models
     with sparse-view generation and large reconstruction model.                with transformers. In Proceedings of the IEEE/CVF Inter-
     arXiv preprint arXiv:2311.06214, 2023. 3                                   national Conference on Computer Vision, pages 4195–4205,
[30] Weiyu Li, Rui Chen, Xuelin Chen, and Ping Tan. Sweet-                      2023. 8
     dreamer: Aligning geometric priors in 2d diffusion for con-           [43] Ben Poole, Ajay Jain, Jonathan T. Barron, and Ben Milden-
     sistent text-to-3d. International Conference on Learning                   hall. Dreamfusion: Text-to-3d using 2d diffusion. arXiv,
     Representations (ICLR), 2024. 3                                            2022. 3
[31] Weiyu Li, Jiarui Liu, Rui Chen, Yixun Liang, Xuelin Chen,             [44] Lingteng Qiu, Guanying Chen, Xiaodong Gu, Qi Zuo, Mu-
     Ping Tan, and Xiaoxiao Long. Craftsman: High-fidelity                      tian Xu, Yushuang Wu, Weihao Yuan, Zilong Dong, Liefeng
     mesh generation with 3d native generation and interactive                  Bo, and Xiaoguang Han. Richdreamer: A generalizable
     geometry refiner. arXiv preprint arXiv:2405.14979, 2024. 1,                normal-depth diffusion model for detail richness in text-to-
     3, 7, 9, 10                                                                3d. In IEEE/CVF Conference on Computer Vision and Pat-
[32] Yixun Liang, Xin Yang, Jiantao Lin, Haodong Li, Xiao-                      tern Recognition, CVPR 2024, Seattle, WA, USA, June 16-22,
     gang Xu, and Yingcong Chen. Luciddreamer: Towards                          2024, pages 9914–9925. IEEE, 2024. 3
     high-fidelity text-to-3d generation via interval score match-         [45] Xuanchi Ren, Jiahui Huang, Xiaohui Zeng, Ken Museth,
     ing. arXiv preprint arXiv:2311.11284, 2023. 1                              Sanja Fidler, and Francis Williams. Xcube: Large-scale 3d
[33] Chen-Hsuan Lin, Jun Gao, Luming Tang, Towaki Takikawa,                     generative modeling using sparse voxel hierarchies. In Pro-
     Xiaohui Zeng, Xun Huang, Karsten Kreis, Sanja Fidler,                      ceedings of the IEEE/CVF Conference on Computer Vision
     Ming-Yu Liu, and Tsung-Yi Lin. Magic3d: High-resolution                    and Pattern Recognition, pages 4209–4219, 2024. 1, 3, 7, 9,
     text-to-3d content creation. In IEEE Conference on Com-                    10
     puter Vision and Pattern Recognition (CVPR), 2023. 3                  [46] Robin Rombach, Andreas Blattmann, Dominik Lorenz,
[34] Fangfu Liu, Diankun Wu, Yi Wei, Yongming Rao, and Yueqi                    Patrick Esser, and Björn Ommer. High-resolution image syn-
     Duan. Sherpa3d: Boosting high-fidelity text-to-3d genera-                  thesis with latent diffusion models. In Conference on Com-
     tion via coarse 3d prior, 2023. 3                                          puter Vision and Pattern Recognition (CVPR), pages 10684–
[35] Minghua Liu, Chao Xu, Haian Jin, Linghao Chen, Mukund                      10695, 2022. 1
     Varma T, Zexiang Xu, and Hao Su. One-2-3-45: Any single               [47] Tianchang Shen, Jun Gao, Kangxue Yin, Ming-Yu Liu, and
     image to 3d mesh in 45 seconds without per-shape optimiza-                 Sanja Fidler. Deep marching tetrahedra: a hybrid repre-
     tion. 2024. 1                                                              sentation for high-resolution 3d shape synthesis. Advances
[36] Minghua Liu, Chong Zeng, Xinyue Wei, Ruoxi Shi, Linghao                    in Neural Information Processing Systems, 34:6087–6101,
     Chen, Chao Xu, Mengqi Zhang, Zhaoning Wang, Xiaoshuai                      2021. 3
     Zhang, Isabella Liu, Hongzhi Wu, and Hao Su. Meshformer:              [48] Yichun Shi, Peng Wang, Jianglong Ye, Long Mai, Kejie Li,
     High-quality mesh generation with 3d-guided reconstruction                 and Xiao Yang. Mvdream: Multi-view diffusion for 3d gen-
     model. arXiv preprint arXiv:2408.10198, 2024. 3, 9                         eration. arXiv:2308.16512, 2023. 3
[37] Yuan Liu, Cheng Lin, Zijiao Zeng, Xiaoxiao Long, Lingjie              [49] Jiaxiang Tang, Zhaoxi Chen, Xiaokang Chen, Tengfei Wang,
     Liu, Taku Komura, and Wenping Wang. Syncdreamer: Gen-                      Gang Zeng, and Ziwei Liu. Lgm: Large multi-view gaussian
     erating multiview-consistent images from a single-view im-                 model for high-resolution 3d content creation. arXiv preprint
     age. arXiv preprint arXiv:2309.03453, 2023. 1, 3                           arXiv:2402.05054, 2024. 3
[38] Ben Mildenhall, Pratul P. Srinivasan, Matthew Tancik,                 [50] Jiaxiang Tang, Jiawei Ren, Hang Zhou, Ziwei Liu, and Gang
     Jonathan T. Barron, Ravi Ramamoorthi, and Ren Ng. Nerf:                    Zeng. Dreamgaussian: Generative gaussian splatting for effi-
     Representing scenes as neural radiance fields for view                     cient 3d content creation. In The Twelfth International Con-
     synthesis. In European Conference on Computer Vision                       ference on Learning Representations, ICLR 2024, Vienna,
     (ECCV), 2020. 3                                                            Austria, May 7-11, 2024. OpenReview.net, 2024. 3
[39] Carsten Moenning and Neil A Dodgson. Fast marching far-               [51] Dmitry Tochilkin, David Pankratz, Zexiang Liu, Zixuan
     thest point sampling. Technical report, University of Cam-                 Huang, , Adam Letts, Yangguang Li, Ding Liang, Christian
     bridge, Computer Laboratory, 2003. 3                                       Laforte, Varun Jampani, and Yan-Pei Cao. Triposr: Fast 3d
[40] Maxime Oquab, Timothée Darcet, Theo Moutakanni, Huy V.                    object reconstruction from a single image. arXiv preprint
     Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez,                     arXiv:2403.02151, 2024. 1


                                                                      16

## Page 17

[52] Peng Wang, Hao Tan, Sai Bi, Yinghao Xu, Fujun Luan,                   [65] Longwen Zhang, Ziyu Wang, Qixuan Zhang, Qiwei Qiu,
     Kalyan Sunkavalli, Wenping Wang, Zexiang Xu, and Kai                       Anqi Pang, Haoran Jiang, Wei Yang, Lan Xu, and Jingyi Yu.
     Zhang.       Pf-lrm: Pose-free large reconstruction model                  Clay: A controllable large-scale generative model for creat-
     for joint pose and shape prediction.          arXiv preprint               ing high-quality 3d assets. ACM Transactions on Graphics
     arXiv:2311.12024, 2023. 3                                                  (TOG), 43(4):1–20, 2024. 1, 2, 3, 5, 7, 8, 9, 10
[53] Tengfei Wang, Bo Zhang, Ting Zhang, Shuyang Gu, Jianmin               [66] Xuying Zhang, Bo-Wen Yin, Yuming Chen, Zheng Lin, Yun-
     Bao, Tadas Baltrusaitis, Jingjing Shen, Dong Chen, Fang                    heng Li, Qibin Hou, and Ming-Ming Cheng. Temo: Towards
     Wen, Qifeng Chen, and Baining Guo. Rodin: A generative                     text-driven 3d stylization for multi-object meshes. arXiv
     model for sculpting 3d digital avatars using diffusion, 2022.              preprint arXiv:2312.04248, 2023. 1
     1                                                                     [67] Zibo Zhao, Wen Liu, Xin Chen, Xianfang Zeng, Rui Wang,
[54] Zhengyi Wang, Cheng Lu, Yikai Wang, Fan Bao, Chongxuan                     Pei Cheng, BIN FU, Tao Chen, Gang YU, and Shenghua
     Li, Hang Su, and Jun Zhu. Prolificdreamer: High-fidelity and               Gao. Michelangelo: Conditional 3d shape generation based
     diverse text-to-3d generation with variational score distilla-             on shape-image-text aligned latent representation. In Ad-
     tion. arXiv preprint arXiv:2305.16213, 2023. 3                             vances in Neural Information Processing Systems (NeurIPS),
[55] Zhengyi Wang, Yikai Wang, Yifei Chen, Chendong Xi-                         2023. 1, 3, 9
     ang, Shuo Chen, Dajiang Yu, Chongxuan Li, Hang Su,
     and Jun Zhu. Crm: Single image to 3d textured mesh
     with convolutional reconstruction model. arXiv preprint
     arXiv:2403.05034, 2024. 3, 9
[56] Francis Williams, Jiahui Huang, Jonathan Swartz, Gergely
     Klar, Vijay Thakkar, Matthew Cong, Xuanchi Ren, Rui-
     long Li, Clement Fuji-Tsang, Sanja Fidler, Eftychios Sifakis,
     and Ken Museth. fvdb: A deep-learning framework for
     sparse, large-scale, and high-performance spatial intelli-
     gence. ACM Transactions on Graphics (TOG), 43(4):133:1–
     133:15, 2024. 1
[57] Chengzhi Wu, Junwei Zheng, Julius Pfrommer, and Jürgen
     Beyerer. Attention-based point cloud edge sampling. In Pro-
     ceedings of the IEEE/CVF Conference on Computer Vision
     and Pattern Recognition (CVPR), 2023. 2, 3
[58] Shuang Wu, Youtian Lin, Feihu Zhang, Yifei Zeng, Jingxi
     Xu, Philip Torr, Xun Cao, and Yao Yao. Direct3d: Scalable
     image-to-3d generation via 3d latent diffusion transformer.
     arXiv:2405.14832, 2024. 1, 2, 3, 7, 9
[59] Bojun Xiong, Si-Tong Wei, Xin-Yang Zheng, Yan-Pei Cao,
     Zhouhui Lian, and Peng-Shuai Wang. OctFusion: Octree-
     based diffusion models for 3d shape generation. arXiv, 2024.
     3
[60] Jiale Xu, Weihao Cheng, Yiming Gao, Xintao Wang,
     Shenghua Gao, and Ying Shan. Instantmesh: Efficient 3d
     mesh generation from a single image with sparse-view large
     reconstruction models. arXiv preprint arXiv:2404.07191,
     2024. 3
[61] Cem Yuksel. Sample elimination for generating poisson disk
     sample sets. The Eurographs Association & John Wiley &
     Sons, Ltd., 2015. 3, 8
[62] Biao Zhang and Peter Wonka. Lagem: A large geometry
     model for 3d representation learning and diffusion. arXiv
     preprint arXiv:2410.01295, 2024. 3
[63] Biao Zhang, Jiapeng Tang, Matthias Nießner, and Peter
     Wonka. 3dshape2vecset: A 3d shape representation for neu-
     ral fields and generative diffusion models. ACM Transactions
     on Graphics (SIGGRAPH), 42(4), 2023. 1, 3, 4, 5, 7, 8, 9,
     10
[64] Lvmin Zhang, Anyi Rao, and Maneesh Agrawala. Adding
     conditional control to text-to-image diffusion models, 2023.
     1


                                                                      17
