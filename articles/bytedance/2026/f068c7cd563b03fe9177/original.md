# Video Depth Anything: Consistent Depth Estimation for Super-Long Videos

Source: https://arxiv.org/pdf/2501.12375

## Page 1

Video Depth Anything: Consistent Depth Estimation for Super-Long Videos

                                                                        Sili Chen Hengkai Guo† Shengnan Zhu Feihu Zhang
                                                                               Zilong Huang Jiashi Feng Bingyi Kang†
                                                                                                      ByteDance
                                                                                        videodepthanything.github.io




arXiv:2501.12375v4 [cs.CV] 14 Oct 2026
                                             3s     175s          22s     161s         42s   140s         59s      122s      79s    99s




                                         Figure 1. Left: Our model can generate consistent depth predictions for long videos with rich actions. The demo video shows a 196-second
                                         (4690 frames) long take of pair skating, as sourced from [14]. Right: Comparison to baselines in terms of accuracy (δ1 ), consistency, and
                                         latency on the Nvidia A100 GPU (denoted with circle size). Consistency is defined as the maximum Temporal Alignment Error (TAE)
                                         among all models minus the TAE of each individual model. Our model achieves the best performance in all aspects.

                                                                       Abstract                                  eliminating the need for additional geometric priors. The
                                                                                                                 model is trained on a joint dataset of video depth and unla-
                                             Depth Anything has achieved remarkable success in                   beled images, similar to Depth Anything V2. Moreover, a
                                         monocular depth estimation with strong generalization abil-             novel key-frame-based strategy is developed for long video
                                         ity. However, it suffers from temporal inconsistency in videos,         inference. Experiments show that our model can be applied
                                         hindering its practical applications. Various methods have              to arbitrarily long videos without compromising quality, con-
                                         been proposed to alleviate this issue by leveraging video gen-          sistency, or generalization ability. Comprehensive evalua-
                                         eration models or introducing priors from optical flow and              tions on multiple video benchmarks demonstrate that our
                                         camera poses. Nonetheless, these methods are only applica-              approach sets a new state-of-the-art in zero-shot video depth
                                         ble to short videos (< 10 seconds) and require a trade-off              estimation. We offer models of different scales to support
                                         between quality and computational efficiency. We propose                a range of scenarios, with our smallest model capable of
                                         Video Depth Anything for high-quality, consistent depth esti-           real-time performance at 30 FPS.
                                         mation in super-long videos (over several minutes) without
                                         sacrificing efficiency. We base our model on Depth Anything
                                         V2 and replace its head with an efficient spatial-temporal              1. Introduction
                                         head. We design a straightforward yet effective temporal
                                         consistency loss by constraining the temporal depth gradient,           Recently, monocular depth estimation (MDE) has made sig-
                                                                                                                 nificant progress, as evidenced by advances in depth foun-
                                             † Corresponding author.                                             dation models [3, 17, 42, 43]. For example, Depth Any-

## Page 2

thing V2 [43] demonstrates a strong generalization ability          is concatenated with eight overlapping frames and two key
in producing depth predictions with rich details in various         frames from the previous video clips, forming a total of 32
scenarios while being computationally efficient. However,           frames. Then, the overlapping frames will be progressively
these models have a major limitation: they are mainly de-           interpolated between the two consecutive windows to ensure
signed for static images and suffer from flickering and mo-         smoothness.
tion blur in videos. This limitation restricts their applications       We compare our model with baselines on five datasets
in robotics [8], augmented reality [12], and advanced video         for zero-shot video depth estimation. Our model achieves
editing [25, 47], which requires temporally consistent depth.       state-of-the-art (SOTA) results on four of the datasets in
    Extensive efforts are being made to address this problem.       terms of spatial accuracy and outperforms all baselines on
Early work [18, 21, 48] often relies on test-time optimization      all datasets in terms of temporal consistency. Not only can
to tune a pretrained monocular depth model with sophisti-           our model produce depth outputs visually comparable to
cated geometry constraints. Given the heavy overhead at             video-diffusion-based methods, but it is also significantly
inference time of these methods, recent work mainly fo-             more computationally efficient. For the first time, we can es-
cuses on feedforward models and can be categorized into             timate consistent depth for videos over several minutes (see
two approaches. The first approach [39] involves design-            Fig. 1). Additionally, we tested our model for zero-shot im-
ing a plug-and-play module to augment monocular depth               age depth estimation on five datasets, noting only a marginal
model predictions with temporal consistency. The training           performance drop on one dataset compared to Depth Any-
of such a module is highly dependent on optical flow [40]           thing V2. As shown in Fig. 1 (right), our model achieves
or camera poses [30] for consistency constraints, making            the best performance in all three aspects: spatial accuracy,
the module susceptible to corresponding errors. The second          temporal consistency, and computational efficiency.
approach [13, 32, 41] repurposes pre-trained video diffusion            Our contributions are summarized as follows:
models [4] into video-to-depth models. These methods excel          • We develop a novel method to transform Depth Anything
at producing fine-grained details, but are computationally in-         into Video Depth Anythingfor depth estimation in arbitrar-
efficient, cannot leverage existing depth foundation models,           ily long videos.
and can only handle videos with limited length.                     • We propose a simple yet effective loss function that en-
    Then, a natural question arises: Is it possible to have a          forces temporal consistency constraints without introduc-
model that can perfectly inherit the capabilities of existing          ing geometric or generative priors.
foundation models while achieving temporal stability for            • Our model not only sets new SOTA (both spatially and
arbitrarily long videos? In this paper, we show that the               temporally) in video depth estimation but is also the most
answer is YES by developing Video Depth Anything based                 computationally efficient.
on Depth Anything V2, without sacrificing its generalization
ability, richness in details, or computational efficiency. This     2. Related Work
target is achieved without introducing any geometric priors         Monocular depth estimation. Early monocular depth es-
or video generation priors.                                         timation [1, 9, 10, 46] efforts were primarily trained and
    Specifically, we first design a lightweight spatial-temporal    tested on in-domain datasets. These models were constrained
head (STH) to replace the DPT head [28] and enable tem-             by the limited diversity of their training data, showing bad
poral information interactions. STH includes four temporal          generalization for zero-shot application. Subsequently, Mi-
attention layers, applied along the temporal dimension for          DaS [3] introduced multi-dataset mixed training using an
each spatial position. Introducing temporal attention only          affine-invariant alignment method, significantly enhancing
in the head prevents the learned representation from being          model generalization. However, due to limitations in the
corrupted by the limited video data. Then, we propose a             backbone model’s performance and noise in the labeled
temporal gradient matching loss to constrain depth predic-          depth data, the resulting depth maps lacked fine details.
tion gradients along the temporal dimension to match those          Following MiDaS [3], monocular depth estimation models
calculated from the ground truth. This loss function is jointly     have generally bifurcated into two categories: relative depth
optimized with the scale-shift-invariant loss and spatial gra-      models that estimate affine-invariant depth (e.g., DPT [28],
dient matching loss [3, 42]. Despite its simplicity, it can         DepthAnything [42, 43], Marigold [17]) and metric depth
effectively boost the model’s temporal consistency. Third, to       models that estimate depth with an absolute scale (e.g.,
maintain the original capabilities of the model, we train it        ZoeDepth [2], Metric3D [45], UniDepth [27]). Metric depth
jointly on 730K video frames with depth annotations using           models require training with metric depth data that includes
supervised learning, and on 0.62 million unlabeled images           camera parameters [45], thus their available training data
using self-training, similar to Depth Anything V2 [43]. To          is more limited compared to affine-invariant depth models,
handle super-long videos at inference time, we developed a          resulting in poorer generalization. Recently, Depth Anything
novel segment-wise processing strategy. Each new segment            V2 [43] leveraged the Dinov2 [23] pre-trained backbone to

## Page 3

train an affine-invariant large-scale model using synthetic       capabilities. We use its trained model as our encoder. To
data with high-detail fidelity. This large model was then         reduce training costs and preserve well-learned features, the
used as a teacher to distill smaller models on 62 million un-     encoder is frozen during training.
labeled datasets [42], achieving SOTA performance in both             Unlike monocular depth encoders that only accept image
generalization and geometric details. However, since Depth        input, our training scenario requires the encoder to process
Anything V2 [43] was trained exclusively on static images,        simultaneously both video and image data. To extract fea-
thus lacks temporal consistency.                                  tures from video frames with an image encoder, we collapse
   Consistent video depth estimation. The core task of            the temporal dimension of a video clip into the batch dimen-
consistent video depth estimation is to obtain temporal con-      sion. The input data are denoted as X ∈ R(B×N )×C×H×W ,
sistent and accuracy depth maps. Early methods for video          where B represents the batch size, N is the number of frames
depth relied on test-time training [18, 21, 48], which were       in the video clip, N = 1 for the image as input, C, H, W
impractical for applications for their low efficiency. In re-     are the number of channels, height, width of the frames, re-
cent years, learning-based models have emerged. Some of           spectively. The encoder takes X as input to produce a series
                                                                                                                  H   W
these models, such as MAMo [44], use optical flow [33] to         of intermediate feature maps Fi ∈ R(B×N )×( p × p )×Ci , p
warp features, while others [29] depends on relative poses        is the patch size of the encoder. Although the image en-
between frames to construct cost volumes. However, their          coder extracts strong visual representations from individual
performance were suffered from errors of inaccurate opti-         frames, it neglects the temporal information interactions be-
cal flow or pose estimation. Additional approaches have           tween frames. Thus, the spatiotemporal head is introduced
attempted to enhance off-the-shelf monocular depth estima-        to model the temporal relationship among the frames.
tion (MDE) models with temporal stability model blocks            Spatiotemporal Head. The spatiotemporal head (STH) is
[39]. Nevertheless, these efforts have not achieved satisfac-     built upon the DPT [28] head and with the only modifica-
tory results due to suboptimal model designs and inadequate       tion being the insertion of temporal layers to capture tempo-
geometric consistency constraints. Furthermore, video diffu-      ral information. A temporal layer consists of a multi-head
sion models such as ChronoDepth [32], DepthCrafter [13],          self-attention [34] model (SA) and a feed-forward network
and DepthAnyVideo[41] show better details and temporal            (FFN). When inputting a feature Fi into the temporal layer,
consistency. But they suffered from slow inference speeds         the temporal dimension N is isolated, and self-attention is
and require extensive video depth training data. Limited by       executed solely along the temporal dimension to facilitate
the large memory, these models [13] were typically tested         the interaction of temporal features. To capture temporal
only within the maximum window length used during train-          positional relationships among different frames, we utilize
ing, leading to depth flickering between windows and poor         absolute positional embedding to encode temporal positional
temporal and spatial consistency in long videos.                  information from the video sequence.
                                                                      The spatiotemporal head uniformly samples 4 feature
3. Video Depth Anything                                           maps from Fi (including the final features from the encoder,
In this section, we introduce Video Depth Anything, a feed-       denoted as F4 ) as inputs, and predicts a depth map D ∈
forward video transformer model to efficiently estimate tem-      RH×W . As shown in Figure 2, the selected features Fi are
porally consistent video depth. We adopt the affine-invariant     fed into the Reassemble layer to produce a feature pyramid.
depth, but share the same scale and shift across the entire       Then, the features are gradually fused from low resolution
video. The pipeline of our method is shown in Fig. 2. Our         to high resolution by the Fusion layer. The Reassemble and
model is built upon Depth Anything V2 with an additional          Fusion layer are proposed by DPT [28]. The final fused
temporal module and video dataset training (Sec. 3.1). A          high-resolution feature maps are passed through the output
novel loss to enfoce temporal consistency is proposed in          layer to produce the depth map D. To reduce the additional
Sec. 3.2. Finally, a strategy combined with overlapping           computational load, we insert the temporal layer at a few
frames and key frames is presented to efficiently support         positions with lower feature resolutions.
super-long video inference (Sect. 3.3).
                                                                  3.2. Temporal Gradient Matching loss
3.1. Architecture
                                                                  In this section, we start with the Optical Flow Based Warping
Due to the lack of sufficient video depth data, we start with a   (OPW) loss, then explore new loss designs and ultimately
pre-trained image depth estimation model, Depth Anything          propose a Temporal Gradient Matching Loss (TGM) that
V2, and adopt a joint training strategy using both image and      does not rely on optical flow, yet still ensures the temporal
video data.                                                       consistency of predictions between frames.
Depth Anything V2 Encoder. Depth Anything V2 [43]                 OPW loss. To constrain temporal consistency, previous
is the current state-of-the-art monocular depth estimation        video models such as [19, 38, 39] assume that the depths
model, characterized by its high accuracy and generalization      at corresponding positions in adjacent frames, identified

## Page 4

Figure 2. Overall pipeline and the spatio-temporal head. Left: Our model is composed of a backbone encoder from Depth Anything V2
and a newly proposed spatio-temporal head. We jointly train our model on video data using ground-truth depth labels for supervision and on
unlabeled images with pseudo labels generated by a teacher model. During training, only the head is learned. Right: Our spatiotemporal
head inserts several temporal layers into the DPT head, while preserving the original structure of DPT head [28].
through optical flow, are consistent, e.g., the Optical Flow            assumption is that the change in depth at the same image
based Warping (OPW) loss proposed in NVDS [39]. OPW                     position between adjacent frames should be consistent with
loss is computed after obtaining corresponding points on                that in the ground truth. Since this process is akin to calculat-
the basis of optical flow and warping. Specifically, for two            ing the gradient of values in temporal dimension, we name
consecutive depth prediction results, pi and pi+1 . pi+1 is             it Temporal Gradient Matching Loss, as given by
warped to pˆi according to the wrapping relationship derived                           1 X
                                                                                           N −1
from the optical flow, and then the loss is calculated with:              LTGM =                 ∥| di+1 − di | − | gi+1 − gi |∥1 . (3)
                               N
                                                                                    N − 1 i=1
                          1 X
             LOPW =               ∥ pi − pˆi ∥1 ,          (1)          In practice, we only compute the TGM loss in regions where
                        N − 1 i=2                                       the change in ground truth depth, i.e., | gi+1 − gi |< 0.05.
where N denotes the length of a video window, and || · ||1              This threshold helps to avoid sudden changes in depth map
represents ℓ1 distance. However, there is a fundamental                 caused by edges, dynamic objects, and other factors that
issue with the OPW loss: the depth of corresponding points              introduce unsteadiness during training.
is not invariant across adjacent frames. This assumption                   Our total loss to supervise video depth data is as follows:
holds true only when adjacent frames are stationary. For                                   Lall = αLTGM + βLssi ,                   (4)
instance, in driving scenario, when a car is moving forward,
                                                                        where Lssi is a scale- and shift-invariant loss to supervise
the distance to static objects in front decreases relative to
                                                                        single images proposed by MiDaS [3]. α and β are weights
the car, violating the assumption of LOP W . To address this
                                                                        to balance spatio-temporal consistency and spatial structure
inherent issue of OPW, we propose a new loss function to
                                                                        in a single frame.
constrain the temporal consistency of depth.
Temporal gradient matching loss (TGM). When calcu-                      3.3. Inference strategy for super-long sequence
lating the loss, we do not assume that the depth of the cor-
responding points in adjacent frames remains unchanged.                 To handle videos of arbitrary length, a straightforward ap-
Instead, we posit that the change in depth of corresponding             proach is simply to concatenate the model outputs from dif-
points between adjacent prediction frames should be consis-             ferent video windows. However, this method fails to ensure
tent with the change observed in ground truth. We refer to              smooth transitions between windows. A more sophisticated
this discrepancy as a stable error (SE) given by:                       technique entails inferring video windows with overlapping
                       N −1                                             regions. By utilizing the predicted depth of the overlapping
                  1 X
      LSE =                  ∥| dˆi − di | − | gˆi − gi |∥1 . (2)       regions to compute an affine transform, predictions from one
               N − 1 i=1                                                window can be aligned with those from another. Neverthe-
Here, di , gi are scaled and shifted versions of the predictions        less, this method can introduce accumulated errors through
and ground truth. dˆi , gˆi denotes the warped depth from the           successive affine alignments, leading to depth drift in ex-
subsequent frame using optical flow. | · | is used to represent         tended videos. To address these challenges in ultra-long
the absolute values.                                                    videos with a limited inference window size, we proposed
    However, generating optical flow incurs additional over-            key-frame referencing to inherit scale and shift information
head. To address the dependence on optical flow, we further             from past predictions and overlapping interpolation to ensure
generalize the above assumption. Specifically, it is not nec-           smooth inference across local windows.
essary to use the corresponding points obtained from the                Key-frame referencing. As illustrated in Fig. 3, a subse-
optical flow. Instead, we directly use the depth at the same            quent video clip for inference is composed of three parts:
coordinate in adjacent frames to calculate the loss. The                N − To − Tk future frames, To overlapping frames from

## Page 5

Previous clip: 𝑁 frames              Target: 𝑁 – 𝑇𝑜 – 𝑇𝑘 frames   appendix for details. In addition to video depth evaluation,
                                                                             we also assess our model’s performance on static images [43]
                                                                             on five image benchmarks [5, 11, 15, 22, 31].
                                                                             Metrics. We evaluate our video depth model using both
          Δ𝑘                   𝑇𝑘         𝑇𝑜        Build inference clip
                                                                             geometric accuracy and temporal stability metrics. In ac-
                                                                             cordance with [13], we first align the predicted depth maps
      Depth
    Inference                                                                with the ground truth by applying a uniform scale and shift
                                                                             throughout the video. For geometric accuracy, we compute
                                    Stitching        𝑁     Depth Inference   the Absolute Relative Error (AbsRel) and δ1 metrics [13, 43].
                                                                             To assess temporal stability, we use the Temporal Alignment
                                                                             Error (TAE) metric in [41], to measure the reprojection error
                                                                             of the depth maps between consecutive frames.
Figure 3. Inference strategy for long videos. N is the video clip
lenght consumed by our model. Each inference video clip is built             4.2. Zero-shot Depth Estimation
by N − To − Tk future frames, To overlapping/adjacent frames,
                                                                             We compare our model against four representative video
and Tk key frames. The key frames are selected by taking every
∆k -th frame going backward. Then, the new depth predictions
                                                                             depth estimation models: NVDS [39], ChronoDepth [32],
will be scale-shift-aligned to the previous frames based on the Tk           DepthCrafter [13], and DepthAnyVideo [41] on established
overlapping frames. We use N = 32, To = 8, Tk = 2, ∆k = 12.                  video depth benchmarks. Furthermore, we introduce two
                                                                             robust baselines, 1) Depth Anything V2 [43] (DAv2), and
the previous clip and Tk key frames. The key frames are                      2) NVDS + DAv2, i.e., replacing the base model in NVDS
subsampled from the previous frames with an interval of                      with DAv2. It is important to note that DepthAnyVideo [41]
size ∆k . Therefore, the video clip to be consumed share the                 supports a maximum of 192 frames per video; therefore,
same length as during training. This approach incorporates                   we report metrics for the Sintel [5] dataset exclusively for
content from earlier windows into the current window with                    this model, as other datasets contain videos that exceed
minimal computation burden. Furthermore, we carefully                        this frame limit. For static image evaluation, we com-
select the values of Tk and ∆k to ensure that the first frame                pare the performance of our model with DepthCrafter [13],
of a video is always positioned at the beginning of each clip,               DepthAnyVideo [41], and Depth Anything V2 [43].
thereby enhancing depth consistency for extended videos.
                                                                             Video depth results. As demonstrated in Table 1, our VDA
According to our experiment results, such simple strategy
                                                                             model achieves state-of-the-art performance across all long
can significantly reduce accumulated scale drift, especially
                                                                             video datasets, excelling in both geometric and temporal met-
for long video.
                                                                             rics. This underscores the effectiveness of our robust foun-
Depth clip stitching. Using To overlapping frames (in                        dation model and the innovative design of our video model.
Fig. 3) between two consecutive windows is crucial for avoid-                Notably, on the KITTI [11], Scannet [7], and Bonn [24]
ing flickering depth predictions. The effects of overlapping                 datasets, our model surpasses other leading methods by a
frames are twofold. First, by sharing partial frame features,                significant margin of approximately 10% in the geometric ac-
the scale and shift across consecutive windows will be more                  curacy metric δ1 , although it is trained on much fewer video
similar. Second, the depth prediction for the overlapping                    data compared to DepthCrafter [13] (over 10 million frames)
frames is updated by interpolating between the two segments.                 and DepthAnyVideo [41] (6 million frames). For the short
Assume the depth for the oi -th overlapping frame from the                   video synthetic dataset Sintel [5], where sequences contain
previous segment is denoted by Dpre   oi , and the depth from                around 50 frames each, DepthCrafter [13] exhibits better ac-
the current segment is denoted by Dcur   oi . The final depth is             curacy than our model. This discrepancy may be attributed
updated as Doi = Dpre                cur
                        oi · wi + Doi · (1 − wi ), where wi                  to the absence of movie data, which features frames with
linearly decays from 1 to 0 as i increases from 1 to To .                    focal lengths similar to those in Sintel [5], in our model’s
                                                                             training set. It is also worth highlighting that our compact
4. Experiments                                                               model, VDA-S, which has significantly lower latency com-
                                                                             pared to other models (as shown in Table 3), demonstrates
4.1. Evaluation
                                                                             superior geometric accuracy over representative diffusion-
Datasets. For the quantitative evaluation of video depth                     based methods for long videos.
estimation, we utilize five datasets that encompass a wide                   Image depth results. The datasets in Table 2 consist of
range of scenes, including indoor [7, 22, 24], outdoor [11],                 single images, identical to those utilized in DAv2 [43]. Al-
and wild environments [5]. Each video is evaluated using up                  though our model is designed for videos, it demonstrates
to 500 frames, which is significantly more extensive than the                the capability to handle static images. As shown in Table 2,
110 frames used in [13]. For results with 110 frames, see the                our video depth model achieves competitive depth metrics

## Page 6

KITTI [11]               Scannet [7]             Bonn [24]              NYUv2 [22]            Sintel [5](~50 frames)    Scannet (170 frames[41])
        Method / Metrics                                                                                                                                                                 δ1 Rank
                                  AbsRel (↓)   δ1 (↑)   AbsRel (↓)      δ1 (↑)    AbsRel (↓)    δ1 (↑)    AbsRel (↓)    δ1 (↑)     AbsRel (↓)     δ1 (↑)              TAE (↓)
        DAv2-L [43]                 0.137      0.815         0.150      0.768       0.127       0.864       0.094       0.928        0.390         0.541               1.140               5.5
        NVDS [39]                   0.233      0.614         0.207      0.628       0.199       0.674       0.217       0.598        0.408         0.464               2.176               8.5
        NVDS [39] + DAv2-L [43]     0.227      0.617         0.194      0.658       0.191       0.700       0.184       0.679        0.449         0.503               2.536               7.7
        ChoronDepth [32]            0.243      0.576         0.190      0.682       0.159       0.793       0.199       0.665        0.551         0.478               1.022               6.6
        DepthCrafter [13]           0.164      0.753         0.169      0.730       0.153       0.803       0.141       0.822        0.299         0.695               0.639               5.0
        DepthAnyVideo [41]            -          -             -          -           -           -           -           -          0.405         0.659               0.967                -
        VDA-S (Ours-Syn)            0.089      0.937         0.124      0.839       0.081       0.955       0.087       0.953        0.326         0.596               0.702               4.0
        VDA-L (Ours-Syn)            0.083      0.946         0.087      0.933       0.070       0.961       0.064       0.967        0.300         0.633               0.570               1.7
        VDA-S (Ours)                0.086      0.942         0.110      0.876       0.083       0.950       0.077       0.959        0.339         0.584               0.703               3.9
        VDA-L (Ours)                0.083      0.944         0.089      0.926       0.071       0.959       0.062       0.971        0.295         0.644               0.570               1.7


Table 1. Zero-shot video depth estimation results. We compare with representative single-image [43] and video depth estimation
models [13, 32, 39, 41]. “VDA-S” and “VDA-L” denote our model with ViT-Small and ViT-Large backbones, respectively. Models denoted
with “-Syn” are trained exclusively on public datasets, as detailed in supplementary. The best and the second best results are highlighted.
                                            KITTI                        Sintel                      NYUv2                          ETH3D                        DIODE
        Method / Metrics                                                                                                                                                                δ1 Rank
                                  AbsRel (↓)        δ1 (↑)      AbsRel (↓)        δ1 (↑)       AbsRel (↓)      δ1 (↑)      AbsRel (↓)           δ1 (↑)      AbsRel (↓)     δ1 (↑)
        DepthCrafter [13]            0.107          0.891            0.568        0.652          0.082         0.936             0.179          0.793         0.141        0.857           4
        DepthAnyVideo [41]           0.073          0.946            0.687        0.692          0.058         0.963             0.123          0.881         0.072        0.942          2.4
        DAv2-L [43]                  0.074          0.946            0.487        0.752          0.045         0.979             0.131          0.865         0.066        0.952          1.4
        VDA-L (Ours)                 0.075          0.946            0.496        0.754          0.046         0.978             0.132          0.863         0.067        0.950           2


Table 2. Zero-shot single-image depth estimation results. We compare with representative single-image [43] and video depth estimation
models [13, 41] with single-frame inputs. “VDA-L” denotes our model with ViT-Large backbone. The best and the second best results are
highlighted.
                                                                                                           Videos         Timeline              DAv2             DC             Ours               GT




Figure 4. Video depth estimation accuracy for different frame
length. We compare our model (VDA-L) with DepthCrafter [13]                                              Figure 5. Qualitative comparison for real-world long video
and DepthAnyVideo [41] from 110 to 500 frames on Bonn [24],                                              depth estimation. We compare our model with DAv2-L [43]
Scannet [7], and NYUv2 [22].                                                                             and DepthCrafter [13] on 500-frame videos from Scannet [7] and
                                                                                                         Bonn [24].
compared to DAv2-L [43] across most datasets. This demon-                                                video visualization in 5. The second column represents im-
strates that our model not only retains the geometric accuracy                                           age temporal profiles obtained by slicing images along the
of the foundational model but also delivers high accuracy                                                timeline at the red-line positions. The subsequent columns
and consistency in video depth estimation.                                                               represent the corresponding depth profiles. The red boxes
Long video quantitative results. We selected 10 scenes                                                   highlight instances where the depth profile of our model
each from Bonn [24] and Scannet [7], and 8 scenes from                                                   more closely resembles the ground truth (GT) compared to
NYUv2 [22], with each scene comprising 500 video frames.                                                 DepthCrafter [13], indicating superior geometric accuracy.
We then evaluated the video depth at frame lengths of 110,                                               Furthermore, our model demonstrates better temporal con-
192, 300, 400, and 500, where 110 and 192 correspond                                                     sistency, as shown in the blue boxes. In these instances,
to the maximum window sizes of DepthCrafter [13] and                                                     DepthCrafter [13] exhibits drifted depth, and DAv2-L [43]
DepthAnyVideo [41], respectively. The variation in metrics                                               produces flickering depth.
is shown in Figure 4. As illustrated, our model significantly                                               In addition to long videos, we present in-the-wild short
outperforms DepthCrafter [13] in all evaluated frame lengths                                             video results in Figure 6. Depth Any Video [41] exhibits
for all datasets, exhibiting minimal metric degradation as the                                           depth inconsistency even within a single reference window,
number of frames increases. Furthermore, our model sur-                                                  as indicated by the blue boxes. Although DepthCrafter [13]
passes DepthAnyVideo [41] in Scannet [7] and NYUv2 [22],                                                 demonstrates smoother depth along video frames compared
and achieves comparable results in Bonn [24] for the 110                                                 to Depth Any Video [41], it fails to estimate accurate depth
and 192 frame metrics. Most notably, our approach supports                                               in some complex environments.
inference for arbitrarily long videos, providing a substantial                                           Inference time. We measure the inference latency of
advantage in practical applications.                                                                     various models on an A100 GPU. As shown in Table 3,
Qualitative results. We present two results of the long                                                  our large model achieves the lowest inference time com-

## Page 7

Input Video          Depth Anything v2          DepthCrafter          Depth Any Video               Ours




Figure 6. Qualitative comparison for in-the-wild short video depth estimation. We compare with Depth-Anything-V2 [43],
DepthCrafter [13] and DepthAnyVideo [41] on videos with less than 100 frames from DAVIS [26]. Red boxes show incorrect depth
estimation while blue boxes show inconsistent depth estimation.
       Method               Precision    Latency (ms)                otherwise specified. The metrics reported without a dataset
                                                                     name represent the mean values across all datasets.
       ChronoDepth            FP16            506
       DepthCrafter           FP16            910                    Temporal Loss. Temporal loss experiments are conducted
       DepthAnyVideo          FP16            159                    on the TartanAir [37] and VKITTI [6] datasets. In addition
       NVDS                   FP32            204                    to the TGM+SSI loss we proposed, we evaluate the perfor-
       DAv2-L                 FP32             60                    mance of three other loss functions. The VideoAlign loss is
       VDA-L (Ours)           FP32             67                    a straightforward design that aligns predicted video depth
       VDA-S (Ours)           FP32            9.1                    to the ground truth using a shared scale-shift and computes
                                                                     the l1 loss. Building upon VideoAlign, the VideoAlign+SSI
Table 3. Inference latency comparisons for video depth estima-       loss introduces an additional spatial loss to supervise the
tion. We measure average runtime for each frame on a single A100     single-frame structure. The OPW+SSI loss combines optical
GPU with a resolution of 518 × 518.                                  flow-based warping loss proposed in [39] with a single-frame
pared to both diffusion-based methods (DepthAnyVideo [41]            spatial loss. SE refers to the stable error loss introduced in
and DepthCrafter [13]) and the transformer-based method              Equation 2. As shown in Table 4, while VideoAlign and
(NVDS [39]). This performance is attributed to our feed-             VideoAlign+SSI exhibit good geometric metrics, their video
forward transformer structure and lightweight temporal mod-          stability metrics are poor. Among loss functions with tem-
ules. Notably, the latency of our large model, VDA-L, is only        poral constraints, our proposed TGM+SSI loss significantly
approximately 10% greater than that of DAv2-L [13, 43],              outperforms the OPW+SSI loss on both geometric and sta-
which uses the same encoder structure, thus demonstrating            bility metrics, and achieves metrics comparable to SE+SSI.
the efficiency of our spatiotemporal head. Furthermore, the          It shows that TGM not only corrects the errors from OPW
inference latency of our small model is less than 10ms, indi-        but also eliminates the dependency on optical flow.
cating its potential for real-time applications.                     Inference Strategies. To ablate our inference strategy, we
                                                                     consider four different inference schemes. Baseline, infer-
4.3. Ablation Studies
                                                                     ence is performed independently on each window without
Througout this section, we use the VDA-S model with a                overlapping frames. Overlap Alignment (OA), based on
window size of 16, trained without image distillation unless         scale-shift invariant alignment of the overlapping frames

## Page 8

Loss                   AbsRel (↓)      δ1 (↑)    TAE (↓)            Strategy                 Window           AbsRel (↓)        δ1 (↑)          TAE (↓)
     VideoAlign                0.151        0.846      1.326             Baseline                    16              0.157            0.826             0.874
     VideoAlign+SSI            0.151        0.848      1.207             OA                          16              0.146            0.845             0.792
     OPW [39]+SSI              0.182        0.771      0.918             OI                          16              0.157            0.826             0.783
     SE+SSI                    0.160        0.836      0.753             OI+KR(Ours)                 16              0.145            0.849             0.761
     TGM+SSI (Ours)            0.166        0.832      0.767             OI+KR(Ours)                 32              0.144            0.851             0.718
                                                                         OI+KR(Ours)                 48              0.143            0.852             0.732
Table 4. Ablation studies on the effectiveness of the temporal
losses. “VideoAlign” denotes the spatial loss with a shared scale-
                                                                        Table 5. Ablation studies on the effectiveness of different infer-
shift alignment applied to the entire video. “SSI” is the image-level
                                                                        ence strategies and window sizes. “Baseline” denotes directly
spatial loss used in [43]. “OPW” refers to the optical flow-based
                                                                        inference for video clips without overlapping. “OA” denotes infer-
warping loss described in [39]. “SE” refers to the stable error as
                                                                        ence with a overlap of 4 frames and perform scale-shift alignment
introduced in Equation 2. “TGM” represents our proposed temporal
                                                                        across windows. “OI” denotes depth clip stitching with a overlap
gradient matching loss.
                                                                        of 4 frames. “OI+KR” combines the “OI” with our proposed key-
between two neighboring windows, this method stitches the               frame referencing with extra 2 key-frames.
two windows together. Overlap Interpolation (OI), follow-
ing the approach in DepthCrafter [13], this method splices
                                                                         Input Video
two windows together after performing linear interpolation
in the overlap region. Overlap Interpolation + KeyFrame
Reference (OI+KR), on the basis of OI, we additionally
                                                                                OA
introduce key frames from the previous window as a refer-
ence for the current inference. As shown in Table 5, OA
achieves metrics comparable to those of OI+KR. However,
it leads to cumulative scale drift during long video inference.             OI+KR
This issue is illustrated in Figure 7, where we evaluate OA
and OI+KR on an extended video with a duration of 4′ 04′′ .                                                                                             t
                                                                                          0m20s                    2m20s                     4m04s
Notably, the red boxed region in the last frame of the video
processed by OA highlights a cumulative drift in the depth
scale. In contrast, OI+KR maintains global scale consis-                Figure 7. Qualitative comparisons of different inference strate-
                                                                        gies. We compare overlap alignment (OA) with our proposed
tency more effectively throughout the duration of the video.
                                                                        overlap interpolation and key-frame referencing (OI + KR) on a
One possible explanation for the better metrics of OA in the            self-captured video with 7320 frames.
evaluation datasets is that the 500-frame evaluation video
dataset is not long enough to reflect the scale drift issues                  Datasets
                                                                                                  Image-datasets               Video-datasets
encountered in real-world, long-duration videos.                                              AbsRel (↓)    δ1 (↑)    AbsRel (↓)    δ1 (↑)    TAE (↓)
Window sizes. As shown in Table 5, the model with a                           Video               0.180     0.876          0.145    0.849       0.761
                                                                              Video + Image       0.167     0.883          0.142    0.852       0.742
window size of 32 exhibits better geometric accuracy and
temporal consistency compared to the model with a window                Table 6. Ablation studies on the effectiveness of the image
size of 16. However, increasing the window size beyond                  dataset distillation. “Video” denotes training using only video
32 does not yield additional benefits. Given that a larger              datasets. “Video + Image” merges video and image datasets for
window size requires more resources for both training and               training using image-level distillation [43].
inference, we select a window size of 32 for our final model.
Training Strategies. In addition to training on synthetic               porally consistent. The model is built on top of Depth Any-
datasets, we conduct an ablation study of distillation train-           thing V2 and is based on three key components. First, a
ing strategies by incorporating an equal amount of pseudo-              spatial-temporal head to involve temporal interactions by
labeled real datasets. As shown in Table 6, the inclusion of            applying a temporal self-attention layer to feature maps.
real single-frame datasets in the distillation training process         Second, a simple temporal gradient matching loss function
results in a notable enhancement of single-frame depth met-             is used to enforce temporal consistency. Third, to enable
rics in both AbsRel and δ1 . Furthermore, it also improves              long-video depth estimation, a novel keyframe-based strat-
video depth metrics.                                                    egy is developed for segment-wise inference along with a
                                                                        depth stitching method. Extensive experiments show that our
5. Conclusion                                                           model achieves state-of-the-art performance in three aspects:
                                                                        spatial accuracy, temporal consistency, and computational
In this paper, we present a novel method named Video Depth              efficiency. Consequently, it can produce high-quality depth
Anythingfor estimating the depth of the video that is tem-              predictions for videos lasting several minutes.

## Page 9

References                                                                madreza Mostajabi, Steven Basart, MatthewR. Walter, and
                                                                          Gregory Shakhnarovich. Diode: A dense indoor and outdoor
 [1] Shariq Farooq Bhat, Ibraheem Alhashim, and Peter Wonka.              depth dataset. arXiv: Computer Vision and Pattern Recogni-
     Adabins: Depth estimation using adaptive bins. In Proceed-           tion,arXiv: Computer Vision and Pattern Recognition, Aug
     ings of the IEEE/CVF conference on computer vision and               2019. 5, 13
     pattern recognition, pages 4009–4018, 2021. 2                   [16] Junpeng Jing, Ye Mao, and Krystian Mikolajczyk. Match-
 [2] Shariq Farooq Bhat, Reiner Birkl, Diana Wofk, Peter                  stereo-videos: Bidirectional alignment for consistent dynamic
     Wonka, and Matthias Müller. Zoedepth: Zero-shot trans-               stereo matching. 2024. 12
     fer by combining relative and metric depth. arXiv preprint      [17] Bingxin Ke, Anton Obukhov, Shengyu Huang, Nando Met-
     arXiv:2302.12288, 2023. 2                                            zger, Rodrigo Caye Daudt, and Konrad Schindler. Repurpos-
 [3] Reiner Birkl, Diana Wofk, and Matthias Müller. Midas v3.             ing diffusion-based image generators for monocular depth
     1–a model zoo for robust monocular relative depth estimation.        estimation. In Proceedings of the IEEE/CVF Conference on
     arXiv preprint arXiv:2307.14460, 2023. 1, 2, 4                       Computer Vision and Pattern Recognition, pages 9492–9502,
 [4] Andreas Blattmann, Tim Dockhorn, Sumith Kulal, Daniel
                                                                          2024. 1, 2
     Mendelevitch, Maciej Kilian, Dominik Lorenz, Yam Levi,          [18] Johannes Kopf, Xuejian Rong, and Jia-Bin Huang. Ro-
     Zion English, Vikram Voleti, Adam Letts, et al. Stable               bust consistent video depth estimation. In Proceedings of
     video diffusion: Scaling latent video diffusion models to            the IEEE/CVF Conference on Computer Vision and Pattern
     large datasets. arXiv preprint arXiv:2311.15127, 2023. 2             Recognition, pages 1611–1621, 2021. 2, 3
 [5] Daniel J. Butler, Jonas Wulff, Garrett B. Stanley, and          [19] Pengzhi Li, Yikang Ding, Linge Li, Jingwei Guan, and Zhi-
     Michael J. Black. A Naturalistic Open Source Movie for               heng Li. Towards practical consistent video depth estimation.
     Optical Flow Evaluation, page 611–625. Jan 2012. 5, 6, 13            In Proceedings of the 2023 ACM International Conference on
 [6] Yohann Cabon, Naila Murray, and Martin Humenberger. Vir-
                                                                          Multimedia Retrieval, ICMR ’23, page 388–397, New York,
     tual kitti 2. arXiv preprint arXiv:2001.10773, 2020. 7, 11
                                                                          NY, USA, 2023. Association for Computing Machinery. 3
 [7] Angela Dai, Angel X Chang, Manolis Savva, Maciej Hal-
                                                                     [20] I Loshchilov. Decoupled weight decay regularization. arXiv
     ber, Thomas Funkhouser, and Matthias Nießner. Scannet:
                                                                          preprint arXiv:1711.05101, 2017. 13
     Richly-annotated 3d reconstructions of indoor scenes. In        [21] Xuan Luo, Jia-Bin Huang, Richard Szeliski, Kevin Matzen,
     Proceedings of the IEEE conference on computer vision and            and Johannes Kopf. Consistent video depth estimation. ACM
     pattern recognition, pages 5828–5839, 2017. 5, 6, 11, 12, 13         Transactions on Graphics (ToG), 39(4):71–1, 2020. 2, 3
 [8] Xingshuai Dong, Matthew A Garratt, Sreenatha G Anavatti,        [22] Pushmeet Kohli Nathan Silberman, Derek Hoiem and Rob
     and Hussein A Abbass. Towards real-time monocular depth              Fergus. Indoor segmentation and support inference from rgbd
     estimation for robotics: A survey. IEEE Transactions on In-          images. In ECCV, 2012. 5, 6, 13
     telligent Transportation Systems, 23(10):16940–16961, 2022.     [23] Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy Vo,
     2                                                                    Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel
 [9] David Eigen, Christian Puhrsch, and Rob Fergus. Depth                Haziza, Francisco Massa, Alaaeldin El-Nouby, et al. Dinov2:
     map prediction from a single image using a multi-scale deep          Learning robust visual features without supervision. arXiv
     network. Advances in neural information processing systems,          preprint arXiv:2304.07193, 2023. 2
     27, 2014. 2                                                     [24] E. Palazzolo, J. Behley, P. Lottes, P. Giguère, and C. Stachniss.
[10] Huan Fu, Mingming Gong, Chaohui Wang, Kayhan Bat-                    ReFusion: 3D Reconstruction in Dynamic Environments for
     manghelich, and Dacheng Tao. Deep ordinal regression net-            RGB-D Cameras Exploiting Residuals. 2019. 5, 6, 11, 12, 13
     work for monocular depth estimation. In Proceedings of the      [25] Bohao Peng, Jian Wang, Yuechen Zhang, Wenbo Li, Ming-
     IEEE conference on computer vision and pattern recognition,          Chang Yang, and Jiaya Jia. Controlnext: Powerful and effi-
     pages 2002–2011, 2018. 2                                             cient control for image and video generation. arXiv preprint
[11] Andreas Geiger, Philip Lenz, Christoph Stiller, and Raquel           arXiv:2408.06070, 2024. 2
     Urtasun. Vision meets robotics: The kitti dataset. The Inter-   [26] F. Perazzi, J. Pont-Tuset, B. McWilliams, L. Van Gool, M.
     national Journal of Robotics Research, 32(11):1231–1237,             Gross, and A. Sorkine-Hornung. A benchmark dataset and
     2013. 5, 6, 11, 12, 13, 14, 15                                       evaluation methodology for video object segmentation. In
[12] Aleksander Holynski and Johannes Kopf. Fast depth densifi-           Computer Vision and Pattern Recognition, 2016. 7, 14, 16
     cation for occlusion-aware augmented reality. ACM Transac-      [27] Luigi Piccinelli, Yung-Hsu Yang, Christos Sakaridis, Mattia
     tions on Graphics (ToG), 37(6):1–11, 2018. 2                         Segu, Siyuan Li, Luc Van Gool, and Fisher Yu. Unidepth:
[13] Wenbo Hu, Xiangjun Gao, Xiaoyu Li, Sijie Zhao, Xiaodong              Universal monocular metric depth estimation. In Proceedings
     Cun, Yong Zhang, Long Quan, and Ying Shan. Depthcrafter:             of the IEEE/CVF Conference on Computer Vision and Pattern
     Generating consistent long depth sequences for open-world            Recognition, pages 10106–10116, 2024. 2
     videos. arXiv preprint arXiv:2409.02095, 2024. 2, 3, 5, 6, 7,   [28] René Ranftl, Alexey Bochkovskiy, and Vladlen Koltun. Vi-
     8, 11, 12, 13, 14, 15, 16                                            sion transformers for dense prediction. In Proceedings of
[14] Zihao Huang, ShouKang Hu, Guangcong Wang, Tianqi Liu,                the IEEE/CVF international conference on computer vision,
     Yuhang Zang, Zhiguo Cao, Wei Li, and Ziwei Liu. Wildavatar:          pages 12179–12188, 2021. 2, 3, 4
     Web-scale in-the-wild video dataset for 3d avatar creation.     [29] Mohamed Sayed, John Gibson, Jamie Watson, Victor
     arXiv preprint arXiv:2407.02165, 2024. 1                             Prisacariu, Michael Firman, and Clément Godard. Simplere-
[15] Vasiljevic Igor, Kolkin Nicholas, Shanyi Zhang, Ruotian Luo,         con: 3d reconstruction without 3d convolutions. In European
     Haochen Wang, FalconZ. Dai, AndreaF. Daniele, Moham-

## Page 10

Conference on Computer Vision, pages 1–19. Springer, 2022.             3
     3                                                                 [43] Lihe Yang, Bingyi Kang, Zilong Huang, Zhen Zhao, Xiao-
[30] Johannes L Schonberger and Jan-Michael Frahm. Structure-               gang Xu, Jiashi Feng, and Hengshuang Zhao. Depth anything
     from-motion revisited. In Proceedings of the IEEE confer-              v2. arXiv:2406.09414, 2024. 1, 2, 3, 5, 6, 7, 8, 11, 12, 13
     ence on computer vision and pattern recognition, pages 4104–      [44] Rajeev Yasarla, Hong Cai, Jisoo Jeong, Yunxiao Shi, Risheek
     4113, 2016. 2                                                          Garrepalli, and Fatih Porikli. Mamo: Leveraging memory and
[31] Thomas Schops, Johannes L. Schonberger, Silvano Galliani,              attention for monocular video depth estimation. In Proceed-
     Torsten Sattler, Konrad Schindler, Marc Pollefeys, and An-             ings of the IEEE/CVF International Conference on Computer
     dreas Geiger. A multi-view stereo benchmark with high-                 Vision, pages 8754–8764, 2023. 3
     resolution images and multi-camera videos. In 2017 IEEE           [45] Wei Yin, Chi Zhang, Hao Chen, Zhipeng Cai, Gang Yu, Kaix-
     Conference on Computer Vision and Pattern Recognition                  uan Wang, Xiaozhi Chen, and Chunhua Shen. Metric3d:
     (CVPR), Jul 2017. 5, 13                                                Towards zero-shot metric 3d prediction from a single image.
[32] Jiahao Shao, Yuanbo Yang, Hongyu Zhou, Youmin Zhang,                   In Proceedings of the IEEE/CVF International Conference
     Yujun Shen, Matteo Poggi, and Yiyi Liao. Learning tempo-               on Computer Vision, pages 9043–9053, 2023. 2
     rally consistent video depth from video diffusion priors. arXiv   [46] Weihao Yuan, Xiaodong Gu, Zuozhuo Dai, Siyu Zhu, and
     preprint arXiv:2406.01493, 2024. 2, 3, 5, 6                            Ping Tan. Neural window fully-connected crfs for monocu-
[33] Zachary Teed and Jia Deng. Raft: Recurrent all-pairs field             lar depth estimation. In Proceedings of the IEEE/CVF con-
     transforms for optical flow. In Computer Vision–ECCV 2020:             ference on computer vision and pattern recognition, pages
     16th European Conference, Glasgow, UK, August 23–28,                   3916–3925, 2022. 2
     2020, Proceedings, Part II 16, pages 402–419. Springer, 2020.     [47] Yabo Zhang, Yuxiang Wei, Dongsheng Jiang, Xiaopeng
     3                                                                      Zhang, Wangmeng Zuo, and Qi Tian. Controlvideo: Training-
[34] A Vaswani. Attention is all you need. Advances in Neural               free controllable text-to-video generation. arXiv preprint
     Information Processing Systems, 2017. 3                                arXiv:2305.13077, 2023. 2
[35] Qiang Wang, Shizhen Zheng, Qingsong Yan, Fei Deng, Kaiy-          [48] Zhoutong Zhang, Forrester Cole, Richard Tucker, William T
     ong Zhao, and Xiaowen Chu. Irs: A large naturalistic indoor            Freeman, and Tali Dekel. Consistent depth of moving objects
     robotics stereo dataset to train deep models for disparity and         in video. ACM Transactions on Graphics (ToG), 40(4):1–12,
     surface normal estimation, 2021. 11                                    2021. 2, 3
[36] Ruicheng Wang, Sicheng Xu, Cassie Dai, Jianfeng Xiang,            [49] Yang Zheng, Adam W Harley, Bokui Shen, Gordon Wetzstein,
     Yu Deng, Xin Tong, and Jiaolong Yang. Moge: Unlocking                  and Leonidas J Guibas. Pointodyssey: A large-scale synthetic
     accurate monocular geometry estimation for open-domain                 dataset for long-term point tracking. In Proceedings of the
     images with optimal training supervision, 2024. 16                     IEEE/CVF International Conference on Computer Vision,
[37] Wenshan Wang, Delong Zhu, Xiangwei Wang, Yaoyu Hu,                     pages 19855–19865, 2023. 11, 12
     Yuheng Qiu, Chen Wang, Yafei Hu, Ashish Kapoor, and
     Sebastian Scherer. Tartanair: A dataset to push the limits
     of visual slam. In 2020 IEEE/RSJ International Conference
     on Intelligent Robots and Systems (IROS), pages 4909–4916.
     IEEE, 2020. 7, 11
[38] Yiran Wang, Zhiyu Pan, Xingyi Li, Zhiguo Cao, Ke Xian,
     and Jianming Zhang. Less is more: Consistent video depth
     estimation with masked frames modeling. In Proceedings of
     the 30th ACM International Conference on Multimedia, MM
     ’22, page 6347–6358. ACM, Oct. 2022. 3
[39] Yiran Wang, Min Shi, Jiaqi Li, Zihao Huang, Zhiguo Cao,
     Jianming Zhang, Ke Xian, and Guosheng Lin. Neural video
     depth stabilizer. In Proceedings of the IEEE/CVF Interna-
     tional Conference on Computer Vision, pages 9466–9476,
     2023. 2, 3, 4, 5, 6, 7, 8, 13
[40] Haofei Xu, Jing Zhang, Jianfei Cai, Hamid Rezatofighi, and
     Dacheng Tao. Gmflow: Learning optical flow via global
     matching. In Proceedings of the IEEE/CVF conference on
     computer vision and pattern recognition, pages 8121–8130,
     2022. 2
[41] Honghui Yang, Di Huang, Wei Yin, Chunhua Shen, Haifeng
     Liu, Xiaofei He, Binbin Lin, Wanli Ouyang, and Tong He.
     Depth any video with scalable synthetic data. arXiv preprint
     arXiv:2410.10815, 2024. 2, 3, 5, 6, 7, 11, 12, 13, 14, 15, 16
[42] Lihe Yang, Bingyi Kang, Zilong Huang, Xiaogang Xu, Jiashi
     Feng, and Hengshuang Zhao. Depth anything: Unleashing
     the power of large-scale unlabeled data. In CVPR, 2024. 1, 2,

## Page 11

Video Depth Anything: Consistent Depth Estimation for Super-Long Videos
                                                              Supplementary Material
1. More Qualitative Results                                                 respectively, corresponding to the settings in [13]. As
                                                                            shown in Tab. 7, our model demonstrates a significant ad-
We present more qualitative comparisons among different                     vantage of approximately 7% over both DepthCrafter [13]
approaches for static images and evaluation videos.                         and Depth Any Video [41] on the Scannet dataset [7]. On
                                                                            the KITTI dataset [11], our model significantly outperforms
In-the-wild image results. Static image depth estimation                    DepthCrafter [13] by about 7%. Additionally, our model
results are shown in Fig. 8. DepthCrafter [13] and Depth                    achieves comparable results on Bonn [24] and KITTI [11]
Any Video [41] exhibit poor performance on oil paintings.                   compared to Depth Any Video [41]. It is worth noting
DepthCrafter [13] also struggles with transparent objects                   that the parameters of our model and the video depth data
such as glass and water. Compared with these methods,                       used for training are significantly smaller than those of
our model demonstrates superior depth estimation results in                 DepthCrafter [13] and Depth Any Video [41], demonstrating
complex scenarios. Moreover, our model shows depth esti-                    the effectiveness and efficiency of our method.
mation results for static images that are comparable to those
of Depth-Anything-V2 [43], demonstrating that we have                       3. Limitations and future work
successfully transformed Depth-Anything-V2 into a video
depth model without compromising its spatial accuracy.                      Our model is trained primarily on publicly available video
                                                                            depth datasets, which may limit its capabilities due to the
  Input Image   Depth Anything v2   DepthCrafter   Depth Any Video   Ours   data quantity. We believe that with more data, the model’s
                                                                            performance can be further improved, and the backbone
                                                                            network can be unlocked for fine-tuning. Additionally, al-
                                                                            though our model is significantly more computationally effi-
                                                                            cient than the baselines, it still faces challenges in handling
                                                                            streaming videos, which we leave as future work.

                                                                            4. More Details of Pipeline
                                                                            Spatiotemporal head details. Among the four temporal
                                                                            layers, two are inserted after the Reassemble layers at the two
                                                                            smallest resolutions, and the other two are inserted before
                                                                            the last two Fusion layers.
Figure 8. Qualitative comparison for static image depth esti-
                                                                               The shape of the feature is transformed into (B × Hf ×
mation. We compare our model with Depth-Anything-V2 [43],
                                                                            Wf ) × N × C before each temporal layer and is transformed
DepthCrafter [13], and Depth Any Video [41] on static image depth
estimation. Our model demonstrates visualization results compara-           back to (B × N ) × C × Hf × Wf after each temporal layer.
ble to those of Depth-Anything-V2 [43].                                     Here, B denotes the batch size, N represents the number of
                                                                            frames in the video clip, Hf and Wf are the height and width
Evaluation video results. We showcase five video visual-                    of the feature, respectively, and C represents the number of
ization results from the evaluation datasets Scannet [7] and                channels in the feature, as shown in Fig. 10
Bonn [24] in Fig. 9. For enhanced visualization, all predicted
video depths are aligned to the ground truth video depths us-               Image distillation details. We follow the approach in [43]
ing the same method as in the evaluation. DepthCrafter [13]                 and use a teacher model that comprises a ViT-giant encoder
exhibits depth drift in long videos, as indicated by the blue               and is trained on synthetic datasets. The loss function used
boxes. Moreover, our model demonstrates superior depth                      for distillation is identical to the spatial loss employed for
accuracy compared to DepthCrafter [13], as highlighted in                   video depth data.
the red boxes.

2. Short video depth quantitative results                                   Training dataset details. For video training, we utilize
                                                                            four synthetic datasets with precise depth annotations: Tar-
We compare our model with DepthCrafter [13] and Depth                       tanAir [37], VKITTI [6], PointOdyssey [49], and IRS [35],
Any Video [41] on the KITTI [11], Bonn [24], and Scan-                      totally 0.55 million frames. The TartanAir [37], VKITTI [6],
net [7] datasets, with frame lengths of 110, 110, and 90,                   PointOdyssey [49], and IRS [35] datasets contain 0.31M,

## Page 12

Videos                Timeline                DAv2                       DC                     Ours                   GT




Figure 9. Qualitative comparison for real-world long video depth estimation. We compare with Depth-Anything-V2 [43] and
DepthCrafter [13] on 500-frames videos from Scannet [7] and Bonn [24] . We show changes in color and depth over time at the vertical red
line in videos. White boxes show inconsistent estimation. Blue boxes show our algorithm has higher accuracy.
                                                                    KITTI(110) [11]         Bonn(110) [24]        Scannet(90) [7]
        Method / Metrics   Params(M)    # Video Training Data(M)
                                                                   AbsRel (↓)    δ1 (↑)   AbsRel (↓)   δ1 (↑)   AbsRel (↓)   δ1 (↑)
        DepthCrafter         2156.7            10.5~40.5             0.111       0.885      0.066       0.979     0.125      0.848
        DepthAnyVideo        1422.8                 6                0.073       0.957      0.051       0.981     0.112      0.883
        VDA-L (Ours)          381.8               0.55               0.079       0.950      0.053       0.972     0.075      0.954

Table 7. Zero-shot short video depth estimation results. We compare with DepthCrafter [13] and DepthAnyVideo [41] in short video
depth benchmark. “VDA-L” denotes our model with ViT-Large backbone. The default inference resolution of our model is set to 518 pixels
on the short side, maintaining the aspect ratio. The best and the second best results are highlighted.


0.04M, 0.1M, and 0.1M frames, respectively. Addition-                  we excluded 0.13M frames from PointOdyssey [49] that do
ally, 0.18 million frames from wild binocular videos labeled           not contain background depth ground truth, resulting in our
with [16] are included for training. We also incorporate a             usage of only half of the original dataset. Due to the uneven
subset of real-world unlabeled datasets from [43] for single           data distribution across the four training datasets, we employ
image supervision, totaling 0.62 million frames. Notably,              a uniform sampler to ensure that each dataset contributes

## Page 13

𝐵×𝑁 ×𝐶×𝐻! ×𝑊!                        tion to video depth evaluation, we also assess our model’s
                       reshape                                   performance on static images. Following [43], we perform
                            𝐵×𝐻! ×𝑊! ×𝑁×𝐶                        evaluations on five image benchmarks: KITTI [11], Sin-
                                                                 tel [5], NYUv2 [22], ETH3D [31], and DIODE [15]. To
                    Temporal layer
                                                                 ensure a fair comparison, all evaluation videos and images
                                                                 are excluded from the training datasets.
                       reshape
                            𝐵×𝑁 ×𝐶×𝐻! ×𝑊!                        Evaluation metric details. All video metrics we evalu-
                                                                 ated are based on ground truth depth. Specifically, we use
Figure 10. Temporal layer. The feature shape is adjusted for     the least squares method to compute the optimal scale and
temporal attention.                                              shift to align the entire inferred video inverse depth with
equally during training.                                         the ground truth inverse depth. The aligned inferred video
                                                                 inverse depth is then transformed into depth, which is subse-
                                                                 quently used to compute the video metrics with the ground
Implementation Details The weights are initialized from          truth depth. For geometric accuracy, we compute the Abso-
Depth Anything V2 [43]. Training comprises two stages. In        lute Relative Error (AbsRel) and δ1 metrics, following the
the first stage, synthetic and wild binocular data are used.     procedures outlined in [13, 43]. To assess temporal stability,
In the second stage, synthetic videos and unlabeled single       we use the Temporal Alignment Error (TAE) metric in [41],
images are employed. Models labeled ’-Syn’ in the main           to measure the reprojection error of the depth maps between
paper are exceptionally trained using synthetic videos and       consecutive frames. We use Equation 5.
unlabeled images in a single stage. Besides the loss defined
in Equation 4 of the main paper used for synthetic videos, un-                 1     X N −1
labeled single images are supervised using the same method         T AE =                AbsRel(f (x̂kd , pk ), x̂k+1
                                                                                                                  d   )+
                                                                            2(N − 1)                                     (5)
as described in [43]. During training, we uniformly sam-                             k=1
ple video clips of 32 frames from each dataset, resize the                             AbsRel(f (x̂k+1
                                                                                                   d   , pk+1    k
                                                                                                          − ), x̂d )
shorter edge of images to 518 pixels, and perform random
center cropping, resulting in training clips with a resolution      Here, f represents the projection function that maps the
of 518×518×32. We use the AdamW [20] optimizer with a            depth x̂kd from the k-th frame to the (k + 1)-th frame using
cosine scheduler, setting the base learning rate to 1e−4 . The   the transformation matrix pk . pk+1
                                                                                                 −    is the inverse matrix for
batch size is set to 16 for video frames, each with a length     inverse projection. N denotes the number of frames.
of 32 frames, and 128 for image datasets. The loss weights
for the single frame loss, TGM loss, and distillation loss are   Baseline implementations. We obtain the inferences of
set to 1.0, 10.0, and 0.5, respectively.                         DepthCrafter [13], Depth Any Video [41], and NVDS [39]
                                                                 using the respective inference code provided by the authors.
5. More Details of Evaluation                                    Specifically, DepthCrafter [13] employs different inference
                                                                 resolutions for different datasets. Depth Any Video [41]
Evaluation dataset details. We use a total of five datasets
                                                                 infers with a maximum dimension of 1024. NVDS [39]
for video depth evaluation: KITTI [11], Scannet [7],
                                                                 performs inference on a video twice, with a minimum di-
Bonn [24], NYUv2 [22], and Sintel [5]. Specifically, we
                                                                 mension of 384, once in the forward direction and once in
use Scannet [7] and NYUv2 [22] for static indoor scenes,
                                                                 the backward direction, and computes the mean result from
Bonn [24] for dynamic indoor scenes, KITTI [11] for out-
                                                                 these two passes. For Depth-Anything-V2 [43], we obtain
door scenes, and Sintel [5] for wild scenes. For NYUv2 [22],
                                                                 the video depth results by inferring each frame individually
we sample 8 videos from the original dataset, which contains
                                                                 with a minimum dimension of 518.
36 videos. Our evaluation comprises three different set-
tings: long videos, long videos with different frame lengths,
                                                                 6. Applications
and short videos. For the long video evaluation, we use
all five datasets and set the maximum frame length to 500        Dense point cloud generation. By aligning single frame
for each video. For the evaluation of long videos with           with metric depth, which can be obtained from a metric depth
different frame lengths, we select subsets of videos with        model or a sparse point cloud acquired through SLAM, our
frame lengths greater than 500 from Scannet [7], Bonn [24],      model can generate a depth point cloud for the entire en-
and NYUv2 [22]. For the short video evaluation, we use           vironment using camera information. The generated point
KITTI [11], Bonn [24], and Scannet [7], setting the max-         cloud can then be transformed into a mesh and utilized for
imum frame lengths to 110, 110, and 90, respectively, in         3D reconstruction, AR, and VR applications. We present a
accordance with the settings in DepthCrafter [13]. In addi-      point cloud generation case in Fig. 12. Here, we sample 10

## Page 14

Input



                                                            t


Stereo




Figure 11. 3D Video Conversion. A video from the DAVIS
dataset [26] is transformed into a 3D video using our model.
frames spanning approximately 5 seconds from the KITTI
dataset [11]. After obtaining the inferred inverse depth, we
compute the global scale and shift by aligning the first frame
with the corresponding metric inverse depth. We then apply
the affine transformation to the entire set of inverse depth
frames and convert them to depth. The final point cloud is
generated by merging the point clouds from each frame. As
shown in Fig. 12, our model generates a clean and regu-
lar point cloud compared to DepthCrafter [13] and Depth
Any Video [41]. Point cloud generation for wild videos
is illustrated in Fig. 13. Compared to DepthCrafter [13]
and DepthAnyVideo [41], our model produces more regular
point clouds.

3D Video Conversion. Our model can be used to generate
3D videos. Compared to 3D videos generated by monocular
depth models, those produced by our video depth model ex-
hibit smoother and more consistent 3D effects. An example
is presented in Fig.11.

## Page 15

Scene image




              DepthCrafter                                   Depth Any Video                                     Ours




Figure 12. Dense point cloud generation. We compare our model with DepthCrafter [13] and DepthAnyVideo [41] for dense point cloud
generation on the KITTI dataset [11]. Our model generates a clean and regular point cloud from multiple frames spanning approximately 5
seconds. In contrast, the point cloud generated by DepthCrafter [13] contains several obvious discontinuous layers. DepthAnyVideo [41]
produces a point cloud with numerous noisy outliers and noticeable distortion in distant views.

## Page 16

DepthCrafter               Depth Any Video                   Ours




Figure 13. Point cloud generation for wild videos. We compare our method with DepthCrafter [13] and DepthAnyVideo [41] using three
videos from DAVIS dataset [26]. Camera intrinsics, along with aligned scale and shift parameters, are derived from processing the first
frame of each video through MoGe [36]. Point cloud distortions are highlighted with red boxes.
