# 3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting

Source: https://arxiv.org/pdf/2405.18424

## Page 1

3DitScene: Editing Any Scene via Language-guided Disentangled
                                         Gaussian Splatting
                                         QIHANG ZHANG, The Chinese University of Hong Kong, HKSAR
                                         YINGHAO XU, Stanford University, United States of America
                                         CHAOYANG WANG, Snap Inc., United States of America
                                         HSIN-YING LEE, Snap Inc., United States of America
                                         GORDON WETZSTEIN, Stanford University, United States of America
                                         BOLEI ZHOU, University of California Los Angeles, United States of America




arXiv:2405.18424v1 [cs.CV] 28 May 2024
                                         CEYUAN YANG, ByteDance, China
                                                                            “Move the girl, then delete the girl and Rotate the camera”




                                                        “Rotate the camera then delete the dog”                                                   “Rotate the dog”




                                                     “Remove the headscarf then move the camera”                                              “Move the boy outside”




                                         Fig. 1. Image pairs edited by 3DitScene. Our method has the capability to simultaneously handle diverse types of editing across both 2D and 3D dimensions.

                                         Scene image editing is crucial for entertainment, photography, and adver-         techniques. Language features from CLIP then introduce semantics into
                                         tising design. Existing methods solely focus on either 2D individual object       3D geometry for object disentanglement. With the disentangled Gaussians,
                                         or 3D global scene editing. This results in a lack of a unified approach to       3DitScene allows for manipulation at both the global and individual levels,
                                         effectively control and manipulate scenes at the 3D level with different levels   revolutionizing creative expression and empowering control over scenes and
                                         of granularity. In this work, we propose 3DitScene, a novel and unified           objects. Experimental results demonstrate the effectiveness and versatility
                                         scene editing framework leveraging language-guided disentangled Gaussian          of 3DitScene in scene image editing. Code and online demo can be found
                                         Splatting that enables seamless editing from 2D to 3D, allowing precise           at our project homepage: https://zqh0253.github.io/3DitScene/.
                                         control over scene composition and individual objects. We first incorporate
                                                                                                                           CCS Concepts: • Computing methodologies → Computer vision.
                                         3D Gaussians that are refined through generative priors and optimization
                                                                                                                           Additional Key Words and Phrases: Image editing, 3D scene generation

## Page 2

2 •   Zhang, Q. et al


1     INTRODUCTION                                                       GANs for various image editing tasks, including image-to-image
Editing scene images is of great importance in various fields, rang-     translation, latent manipulation [Jahanian et al. 2019; Shen et al.
ing from entertainment, professional photography and advertising         2020; Xu et al. 2021; Yang et al. 2021; Zhu et al. 2020], and text-guided
design. Content editing allows to create immersive and captivating       manipulation [Patashnik et al. 2021]. However, due to limitations
experiences for audiences, convey the artistic vision effectively and    in training on large-scale data, GANs often struggle to perform
achieve the desired aesthetic outcomes. With the rapid development       well on real-world scene images. As diffusion models make notable
of deep generative modeling, many attempts have been made to edit        progress, the community is increasingly focusing on harnessing the
an image effectively. However, they have encountered limitations         potent text-to-image diffusion model for real image editing [Chen
that hindered their potential.                                           et al. 2023a; Gal et al. 2022; Hertz et al. 2022, 2023; Kawar et al. 2023;
   Previous methods primarily concentrate on scene editing in 2D         Kim et al. 2022; Meng et al. 2021a; Ruiz et al. 2023; Su et al. 2022].
image space. They commonly rely on generative priors, such as            However, these methods are confined to the 2D domain and are
GANs and Diffusion Models (DM), and employ techniques like               limited in editing objects within a 3D space. Concurrently, other
modification of cross-attention mechanisms [Hertz et al. 2022, 2023],    research efforts [Yenphraphai et al. 2024a] attempt to address 3D-
and optimization of network parameters [Chen et al. 2023a; Gal           aware image editing, but they introduces inconsistency in the editing
et al. 2022; Kawar et al. 2023; Kim et al. 2022; Ruiz et al. 2023]       process, and cannot change the camera perspective of the entire
to edit the appearance and object identity within scene images.          scene. In contrast, our model leverages an explicit 3D Gaussian to
While some efforts have been made to extend these methods to 3D          convert 2D images into 3D space while disentangling objects with
editing, they ignore 3D cues and pose a challenge in maintaining 3D      language guidance. This approach enables our model not only to
consistency, especially when changing the camera pose. Moreover,         consistently perform 3D-aware object editing but also facilitates
these approaches typically focus on global scenes and lack the ability   scene-level novel-view synthesis.
to disentangle objects accurately, resulting in limited control over     Single-view 3D Scene Synthesis. Among 3D scenes generation [Chen
individual objects at the 3D level.                                      et al. 2023b,c; Chung et al. 2023; Epstein et al. 2024; Höllein et al.
   In order to edit any scene images and enable 3D control over both     2023; Mao et al. 2023; Zhang et al. 2023b], conditional generation on
scene and its individual objects, we propose 3DitScene, a novel          a single-view presents an unique challenge. Previous approaches
scene editing framework which leverage a new scene representation,       address this challenge by training a versatile model capable of
language-guided disentangled Gaussian Splatting. Concretely, the         inferring a 3D representation of a scene based on a single input
given image is first projected into 3D Gaussians which are further       image [Flynn et al. 2019; Han et al. 2022; Hong et al. 2023; Hu
refined and enriched through 2D generative prior [Poole et al. 2022;     et al. 2021; Li et al. 2021; Tucker and Snavely 2020; Wiles et al.
Rombach et al. 2022]. We thus obtain a comprehensive 3D scene            2020; Yu et al. 2021]. However, these methods demand extensive
representation that naturally enables novel view synthesis for a         datasets for training and tend to produce blurry textures when
given image. In addition, language features from CLIP are distilled      confronted with significant changes in camera viewpoints. Recently,
into the corresponding 3D Gaussians to introduce semantics into 3D       several works have embraced diffusion priors [Chan et al. 2023; Gu
geometry. These semantic 3D Gaussians help disentangle individual        et al. 2023; Liu et al. 2023; Qian et al. 2023; Tang et al. 2023; Xu
objects out of the entire scene representation, resulting in language-   et al. 2023] to acquire a probabilistic distribution for unseen views,
guided disentangled Gaussians for scene decomposition. They also         leading to better synthesis results. Nevertheless, these methods
allow for a more user-friendly interaction i.e., users could query       often concentrate on object-centric scenes or lack 3D consistency.
specific objects or interest via text. To this end, our 3DitScene        Our approach connect 2D images and 3D scenes with explicit 3D
enables seamless editing from 2D to 3D and allow for modifications       Gaussians and incorporate diffusion knowledge, which overcome
at both the global and individual levels, empowering creators to         the mentioned challenges.
have precise control over scene composition, and object-level edits.
   We dub our pipeline as 3DitScene. Different from previous works       3     METHOD
that focus on addressing a single type of editing, 3DitScene inte-       Our target is to propose a 3D-aware scene image editing framework
grates editing requirements within a unified framework. Our teaser       that allows simultaneous control over the camera and objects. To
figure demonstrates the versatility of 3DitScene by showcasing its       accomplish this, Sec. 3.1 introduces a novel scene representation
application to diverse scene images. We have conducted evaluations       called language-guided disentangled Gaussian splatting. In order
of 3DitScene under various settings, and the results demonstrate         to achieve object-level control, Sec. 3.2 further distills language
significant improvements over baseline methods.                          features into the Gaussian splatting representation, achieving dis-
                                                                         entanglement at the object level. We elaborate the optimization
2     RELATED WORK                                                       process in Sec. 3.3 and demonstrate the flexible user control enabled
                                                                         by our framework during inference in Sec. 3.4.
Image Editing with Generative Models. The field of 2D image
synthesis has advanced significantly with the development of gen-
erative models such as GANs [Karras et al. 2021, 2019] and diffusion     3.1   3D Gaussian Splatting from Single Image
models [Ho et al. 2020; Rombach et al. 2022; Song et al. 2020].          Preliminary. 3D Gaussian Splatting (3DGS) [Kerbl et al. 2023] has
Many studies capitalize on the rich prior knowledge embedded             been proved effective in both reconstructive [Luiten et al. 2023;
in generative models for image editing. Some endeavors utilize           Yang et al. 2023] and generative setting [Tang et al. 2023; Zou et al.

## Page 3

3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting • 3


                             Input View
                                                                                            RGB branch                                    If reference view
                                                           Initialize
                            Depth DM
                                                                                                                          f
                                                                                                                 Render                          Stable
                            Novel View                                                                                                          Di usion

                              Stable
                             Di usion
                                                                                            Semantic branch

                                                                                                                 Render                                CLIP
                                                        Expand
                            Depth DM                              Language-guided
                                                                 disentangled 3DGS


  ff

Fig. 2. 3DitScene training pipeline. Given input view, we first initialize 3DGS by lifting pixels to 3D space and then expand it over novel views by RGB and
depth inpainting. Semantic features are then distilled into 3D Gaussians to achieve object-level disentanglement.


                   1. Query with language                  2. Disentangled representation                                 3. Diverse editing results




       “a corgi”



             CLIP



Fig. 3. 3DitScene Inference pipeline. User can query object of interest via language prompt. Enabled by the disentangled 3D representation, user can
change camera viewpoint, and manipulate the object of interest in a flexible manner.


2023]. It represents a 3D scene via a set of explicit 3D Gaussians.                      the images rendered by the current 3DGS in the form of Score
Each 3D Gaussian describes its location by a center vector x ∈                           Distillation Sampling [Poole et al. 2022] loss, denoted as LSDS .
R3 , a scaling factor s ∈ R3 , a rotation quaternion q ∈ R4 , and                        3DGS expansion by inpainting. When camera perspectives changes,
also stores an opacity value 𝛼 ∈ R and spherical harmonics (SH)                          rendered views will contain holes due to occlusion or new region
coefficients c ∈ R𝑘 (𝑘 represents the degrees of freedom of SH) for                      outside the original view frustum. We use Stable Diffusion to inpaint
volumetric rendering. All the above parameters can be denoted as                         the uncovered regions. Then, the newly added pixels need to be
Θ = {x𝑖 , s𝑖 , q𝑖 , 𝛼𝑖 , c𝑖 |𝑖 ∈ [0, · · · , 𝑁 − 1]}, where 𝑁 is the number              accurately transformed into 3D space to align seamlessly with the
of 3D Gaussians. A tile-based rasterizer is used to render these                         existing 3D Gaussians.
Gaussians into 2D image.                                                                    Previous methods [Chung et al. 2023; Höllein et al. 2023; Yu
Image-to-3DGS initialization. Given an input image I ∈ R3×𝐻 ×𝑊 ,                         et al. 2023] first predict the depth values, and then use heuristic
an off-the-shelf depth prediction model is applied to estimate its                       methods to adjust the values to align with the existing 3D structure.
depth map D ∈ R𝐻 ×𝑊 . Then, we could transform image pixels into                         However, relying on heuristic methods often overlooked various
3D space, forming the corresponding 3D point clouds:                                     scenarios, leading to artifacts such as depth discontinuities or shape
                                                                                         deformations.
                              P = 𝜙 2→3 (I, D, K, T),                        (1)            Instead, we propose a novel method to lifted novel contents
                                                                                         to 3D while ensuring seamless alignment without any heuristic
where K and T are camera intrinsic and extrinsic matrices respec-
                                                                                         procedures. The key insight is to treat the problem as an image
tively. Such point clouds P are then used to initialize the 3DGS by
                                                                                         inpainting task, and utilize state-of-the-art diffusion-based depth
directly copying the location and color values, with other GS-related
                                                                                         estimation models [Fu et al. 2024; Yang et al. 2024] as a prior to solve
parameters randomly initialized. To refine the 3DGS’s appearance,
                                                                                         the task. During denoising steps, rather than using models to predict
we adopt a reconstruction loss:
                                                                                         the noise over the entire image, we employ the forward diffusion
                          Lrecon = ∥I − 𝑓 (P, K, T)∥ 22,                     (2)         process to determine the value of fixed areas [Meng et al. 2021b].
                                                                                         This approach guarantees the final result, after denoising, adheres
where 𝑓 is the rendering function.                                                       to the depth of original fixed parts, ensuring smooth expansion.
  We further enhance the rendered quality by leveraging prior                               After smooth 3DGS expansion via depth inpainting, we take the
knowledge from image generative foundation model, namely Stable                          imagined novel views as reference views, and apply reconstruc-
Diffusion [Rombach et al. 2022]. It provides update direction to                         tion loss Lrecon to supervise the updated 3DGS. SDS loss LSDS

## Page 4

4   •   Zhang, Q. et al


is adopted for views rendered from camera perspectives that are            Table 1. User study result. We report the percentage of favorite users for
interpolated between the user-provided viewpoint and the newly             the consistency and quality of images edited by each method
imagined views.
                                                                                                     AnyDoor      Ojbect 3DIT    Image Scuplting   Ours
3.2     Language-guided Disentangled Gaussian Splatting                      Consistency
                                                                                            Human        5.1          16.8            12.7         65.4

Based on the 3DGS built from single input image, users can generate                         GPT4-v       0.0          6.7             31.3         62.0
novel views. In this section, we further distill CLIP [Radford et al.          Quality
                                                                                            Human        10.4         0.5             25.1         64.0
2021] language feature to 3D Gaussians. This introduce semantics                            GPT4-v       6.7          13.3            39.2         40.8
into 3D geometry, which helps disentangle individual objects out of
the entire scene representation.
Language feature distillation. We augment each 3D Gaussian                 the text prompt e𝑙 as:
with a language embedding e ∈ R𝐶 , where 𝐶 denotes the number
                                                                                                                   exp(e · e𝑙 )
of the channels. Similar to RGB image I, a 2D semantic feature map                         score = min                                     ,          (5)
E ∈ R𝐶 ×𝐻 ×𝑊 can also be rendered by the rasterizer. To learn the
                                                                                                     𝑖    exp(e · e𝑙 ) + exp(e · e𝑖canon )
embedding, we first use Segment Anything Model (SAM) [Kirillov             where e𝑖canon is the CLIP embeddings of canonical phrases including
et al. 2023; Zhang et al. 2023a] to get semantic masks M𝑖 . Then,          “object”, “things”, “stuff ”, and “texture”. Gaussians that have relevance
we can obtain embedding of each object I ⊙ M𝑖 and supervise the            scores below a predefined threshold are excluded. The remaining
corresponding region on rendered feature map E, according to the           part is identified as the object of user interest.
distillation loss:                                                         Bounding box. Users can also select an object by drawing an ap-
                           ∑︁                       2                     proximate bounding box around it on the input image. 3D Gaussians
                Ldistill =    E − 𝑔 (I ⊙ M𝑖 ) ⊙ M𝑖 2,            (3)
                             𝑖
                                                                           within the bounding box are first identified, followed by K-Means
                                                                           clustering based on their language embeddings e. Assuming the
where 𝑔 is the CLIP’s image encoder, and ⊙ denotes element-wise            object is the most significant one within the bounding box, clusters
multiplication. Following LangSplat [Qin et al. 2024], we additionally     whose number of Gaussians does not exceed a threshold proportion
train an autoencoder to compress the embedding space to optimize           will be discarded.
the memory consumption of language embedding e.                               In the meantime, user can also adjust the camera viewpoint by
Scene decomposition. After distillation, we can decompose the              specifying intrinsic and extrinsic parameters.
scene into different objects. This enables user to query and ground
specific object, and perform editing over single object (e.g. transla-     4 EXPERIMENTS
tion, rotation, removal, re-stylizing).
                                                                           4.1 Settings
   It is worth noting that such scene decomposition property not
only enables more flexible edits during inference stage, but also          Implementation details. To lift an image to 3D, we use GeoWiz-
provides augmentation over scene layouts during the optimization           ard [Fu et al. 2024] to estimate its relative depth. Stable Diffu-
process. Since now we can query and render each object inde-               sion [Rombach et al. 2022]’s inpainting pipeline is adopted to gener-
pendently, we apply random translation, rotation, and removal              ate new content for 3DGS’s expansion. We leverage MobileSAM [Zhang
over objects. This augmentation over the scene layout leads to a           et al. 2023a] and OpenCLIP [Ilharco et al. 2021] to segment and
significant improvement in the appearance of occluded regions,             compute rendered views’ feature maps, which are further leveraged
ultimately enhancing the overall quality of the edited views (see          to supervise the language embedding of 3D Gaussians. We use Stable
Sec. 4.4).                                                                 Diffusion to perform Score Distillation Sampling [Poole et al. 2022]
                                                                           during optimization. Given the already decent image quality at the
3.3     Training                                                           start of optimization benefited from explicit 3DGS initialization, we
                                                                           adopt a low classifier-free guidance [Ho and Salimans 2022] scale.
The overall training objective can be expressed as:
                                                                           Baselines. We compare our method with following scene image
              L = 𝜆recon Lrecon + 𝜆SDS LSDS + 𝜆distill Ldistill,     (4)   editing works: (1) AnyDoor [Chen et al. 2023a] is a 2D diffusion-
                                                                           based model that can teleport target objects into given scene images.
where 𝜆recon , 𝜆SDS and 𝜆distill are coefficients that balance each loss   It leverages Stable Diffusion’s powerful image generative prior by
term.                                                                      finetuning upon it. (2) Object 3DIT [Michel et al. 2024] is designed
                                                                           for 3D-aware object-centric image editing via language instructions.
3.4     Inference                                                          It finetunes Stable Diffusion over a synthetic dataset containing pairs
Due to the disentangled nature of our representation, users can now        of original image, language instruction, and edited image. (3) Image
interact with and manipulate objects in a flexible manner. Here, we        Sculpting [Yenphraphai et al. 2024b] is also designed for 3D-aware
mainly discuss prompting objects via two different modalities:             object-centric image editing. It estimates a 3D model from an object
Text prompt. Users can query an object through text prompts as             in the input image to enable precise 3D control over the geometry.
shown in Fig. 3. Following LERF [Kerr et al. 2023] and LangSplat [Qin      It also uses Stable Diffusion to refine the edited image quality.
et al. 2024], we calculate the relevancy score score between the           (4) AdaMPI [Han et al. 2022] focuses on the control over camera
language embedding e in the 3D Gaussians and the embedding of              perspective. It leverages monocular depth estimation and color

## Page 5

3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting • 5




                view 1                                     view 2                              view 3                              disentangled object

Fig. 4. Visualization of rendered images and feature maps. For each sample, we show three views of rendered images and feature maps. To demonstrate
the disentangled scene representation, we use the language embedding to select a foreground object and render it exclusively.

      Input          AnyDoor      Object 3DIT   Image Sculpting     Ours
                                                                                  based on consistency with the original image and quality for each
                                                                                  sample. We collect feedback from 25 users, and report the result
                                                                                  in Tab. 1. Our method consistently outperforms previous baselines
                                                                                  in terms of both consistency and image quality. As recommended
                                                                                  in a previous study [Wu et al. 2024], GPT4-v has the ability to
                                                                                  evaluate 3D consistency and image quality. Therefore, we include
                                                                                  GPT-4v as an additional criterion. The preference of GPT4-v is well
                                                                                  aligned with human preference, which once again demonstrates the
                                                                                  superiority of 3DitScene.

                                                                                  4.3    Qualitative results
                                                                                  Fig. 4 showcases the generated novel views with their respective
                                                                                  feature maps produced by our framework. The feature maps demon-
                                                                                  strate remarkable accuracy in capturing the semantic content of the
Fig. 5. Comparison results of object-centric manipulation. We apply
translation, resizing, and removal over foreground objects. Two different         images. This ability to distinctly separate semantic information
edit results are shown for each method.                                           plays a crucial role in achieving precise object-level control In
                                                                                  the following, we demonstrate flexible editing over scene images
                                                                                  enabled by our framework, and also compare with baseline methods.
inpainting with learned adaptive layered depth representations. (5)               Object manipulation. Since different methods define object manip-
LucidDreamer [Chung et al. 2023] tackles novel view synthesis by                  ulation, particularly translation operations, in different coordinate
querying Stable Diffusion’s inpainting pipeline with dense camera                 systems1 , it becomes challenging to evaluate them under a unified
trajectories.                                                                     and fair setting. Therefore, we evaluate each method under its own
                                                                                  specific setting to achieve the best possible result. As shown in Fig. 5,
4.2    Quantitative results                                                       AnyDoor struggles to maintain object identity and 3D consistency
We conduct a user study to compare the edited results by our
method with the established baselines. We generate 20 samples for                 1 AnyDoor, Object 3DIT and Image Sculpting respectively employs 2D masks, language
each method and request users to vote for their preferred method                  prompts, and image coordinates for control. We use coordinates in 3D space instead.

## Page 6

6 •        Zhang, Q. et al


             Input                              AdaMPI                               LucidDreamer                                 Ours




                      Fig. 6. Comparison results of camera control. We show two views with different camera perspectives for each method.




Input




w/o aug.




w/ aug.



Fig. 7. Ablation results for layout augmentation during optimization. To evaluate the degree of object-level disentanglement, we conduct object removal
for each sample. The top row displays the input image, while the next two rows showcase the edited scene


when manipulating object layouts, primarily due to the absence                    occlusion relationships within the scene, such as moving the girl to
of 3D cues. Object 3DIT, trained on synthetic datasets, exhibits                  be partially occluded by a foreground object in the last row example.
limited generalization ability to real images. By leveraging a 3D                 Camera control. We compare our methods with AdaMPI and
model derived from the input image, Image Sculpting achieves better               LucidDreamer for camera control. As illustrated in Fig. 6, AdaMPI
results. Nonetheless, it encounters issues with inconsistency when                only focuses on scenarios where the camera zooms in, and does
manipulating objects. This arises from the fact that they solely rely             not consider novel view synthesis. Therefore, this approach is not
on the 3D model for providing rough guidance, resulting in the loss               suitable for 3D-aware image editing when large camera control is
of finer details during optimization.                                             required. LucidDreamer also leverages Stable Diffusion’s inpainting
   In contrast, our method delivers satisfactory 3D-aware object-                 capacity for novel view synthesis. However, it suffers from sudden
level editing results. It maintains accurate 3D consistency of edited             transitions in the content within the frame (see sample in the
objects after rearranging their layout. Additionally, it preserves                bottom line). It also requires dense camera poses. In contrast, our

## Page 7

3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting • 7


      Input                       w/o                          w/o        （CFG=50）                   w/o                                   Ours




Fig. 8. Ablation results for loss terms. We show rendered novel views under different loss settings. The left column lists the input image. In right columns,
two views are shown for each configuration. The quality degrades when reconstruction or SDS loss term is discarded


                                                                                  not only enables more flexible inference, but also contributes to the
                                                                                  optimization process.
(a)
                                                                                  Loss terms. During optimization, we adopt three loss terms: Lrecon ,
                                                                                  LSDS , and Ldistill . Ldistill plays a critical role in distilling language
                                                                                  embedding into 3D. The remaining two terms focus on enhancing
                                                                                  the visual quality of images. Here, we investigate the contribution
(b)                                                                               of these two items through an ablation study. As input images can
                                                                                  provide guidance of overall structure and detailed appearance, there
                                                                                  is no need of applying a large classifier free guidance (CFG) value
                                                                                  for SDS loss. Thus, by default, we choose 5 as the CFG value.
(c)                                                                                  As illustrated in Fig. 8, the image quality degrades severely with-
                                                                                  out Lrecon or LSDS . Without Lrecon , the image is only refined by the
                                                                                  SDS loss, which creates discrepancies with the original image. When
                                                                                  the CFG value is set low, 5 as default, the image appears lacking in
Fig. 9. Ablation results for depth inpainting. Row (a): images and                details and exhibits unusual texture patterns. Increasing the CFG
corresponding depth map (only available in the left half); Row (b): depth
                                                                                  value introduces more details, yet leads to inconsistencies with the
map predicted by heuristic alignment; Row (c): depth map predicted by our
depth inpainting method.
                                                                                  original image, while the issue of strange texture patterns persists.
                                                                                  Additionally, only applying Lrecon results to floating artifacts and
                                                                                  blurriness across the entire image. In conclusion, both SDS and
                                                                                  reconstruction loss are crucial for achieving decent image quality.
                                                                                  Depth inpainting. When expanding 3DGS at novel views, we need
method only needs as few as three camera poses and enables smooth
                                                                                  to estimate the depth map of unseen regions. Here, we compare
transitions from the input view to novel views, enhancing user
                                                                                  our inpainting-based depth estimation with heuristic-based method.
control over the camera perspective.
                                                                                  Fig. 9 show images with depth map available in the left part. The
                                                                                  task is to predict the depth map of the right part. Method relying
4.4   Ablation study                                                              on heuristic alignment results to artifacts like depth discontinuity.
Layout augmentation during optimization. As our representa-                       In contrast, our proposed method is capable of producing accurate
tion disentangles at object level, we could perform layout augmen-                depth maps that align well with the left known part.
tation during optimization. Here, we investigate whether disentan-
glement property benefits the optimization process. We use the task               5    CONCLUSION AND DISCUSSION
of removing objects to evaluate the degree of disentanglement.                    We present a novel framework, 3DitScene, for scene image editing.
   As illustrated in Fig. 7, when layout augmentation is disabled                 Our primary objective is to facilitate 3D-aware editing of both
during optimization, floating artifacts can be observed. We discover              objects and the entire scene within a unified framework. We achieve
that these Gaussians lie inside the object. They are occluded by                  this by leveraging a new scene representation, language-guided
Gaussians at the surface. As they do not contribute to the rendering              disentangled scene representation. This representation is learnt by
result, they are consequently not updated by gradient descent during              distilling CLIP’s language feature into 3D Gaussians. The seman-
optimization, leaving their language embeddings unsupervised.                     tic 3D Gaussians effectively disentangle individual objects out of
   In contrast, when applying layout augmentation during optimiza-                the entire scene, , thereby enabling localized object editing. We
tion, such Gaussians will be exposed when the foreground object is                test 3DitScene under different settings and prove its superiority
moved away, and hence updated. With this ablation, it is concluded                compared to previous methods.
that the disentanglement property of the proposed representation

## Page 8

8 •    Zhang, Q. et al


REFERENCES                                                                                    Ruoshi Liu, Rundi Wu, Basile Van Hoorick, Pavel Tokmakov, Sergey Zakharov, and
Eric R Chan, Koki Nagano, Matthew A Chan, Alexander W Bergman, Jeong Joon Park,                   Carl Vondrick. 2023. Zero-1-to-3: Zero-shot one image to 3d object. In Proceedings
    Axel Levy, Miika Aittala, Shalini De Mello, Tero Karras, and Gordon Wetzstein. 2023.          of the IEEE/CVF International Conference on Computer Vision. 9298–9309.
    Generative novel view synthesis with 3d-aware diffusion models. ICCV (2023).              Jonathon Luiten, Georgios Kopanas, Bastian Leibe, and Deva Ramanan. 2023. Dynamic
Dave Zhenyu Chen, Haoxuan Li, Hsin-Ying Lee, Sergey Tulyakov, and Matthias Nießner.               3d gaussians: Tracking by persistent dynamic view synthesis. arXiv preprint
    2023b. Scenetex: High-quality texture synthesis for indoor scenes via diffusion priors.       arXiv:2308.09713 (2023).
    arXiv preprint arXiv:2311.17261 (2023).                                                   Weijia Mao, Yan-Pei Cao, Jia-Wei Liu, Zhongcong Xu, and Mike Zheng Shou. 2023.
Xi Chen, Lianghua Huang, Yu Liu, Yujun Shen, Deli Zhao, and Hengshuang Zhao.                      ShowRoom3D: Text to High-Quality 3D Room Generation Using 3D Priors. arXiv
    2023a. Anydoor: Zero-shot object-level image customization. arXiv preprint                    preprint arXiv:2312.13324 (2023).
    arXiv:2307.09481 (2023).                                                                  Chenlin Meng, Yutong He, Yang Song, Jiaming Song, Jiajun Wu, Jun-Yan Zhu, and
Zhaoxi Chen, Guangcong Wang, and Ziwei Liu. 2023c. Scenedreamer: Unbounded 3d                     Stefano Ermon. 2021a. Sdedit: Guided image synthesis and editing with stochastic
    scene generation from 2d image collections. arXiv preprint arXiv:2302.01330 (2023).           differential equations. arXiv preprint arXiv:2108.01073 (2021).
Jaeyoung Chung, Suyoung Lee, Hyeongjin Nam, Jaerin Lee, and Kyoung Mu Lee.                    Chenlin Meng, Yutong He, Yang Song, Jiaming Song, Jiajun Wu, Jun-Yan Zhu, and
    2023. Luciddreamer: Domain-free generation of 3d gaussian splatting scenes. arXiv             Stefano Ermon. 2021b. Sdedit: Guided image synthesis and editing with stochastic
    preprint arXiv:2311.13384 (2023).                                                             differential equations. arXiv preprint arXiv:2108.01073 (2021).
Dave Epstein, Ben Poole, Ben Mildenhall, Alexei A Efros, and Aleksander Holynski.             Oscar Michel, Anand Bhattad, Eli VanderBilt, Ranjay Krishna, Aniruddha Kembhavi,
    2024. Disentangled 3D Scene Generation with Layout Learning. arXiv preprint                   and Tanmay Gupta. 2024. Object 3dit: Language-guided 3d-aware image editing.
    arXiv:2402.16936 (2024).                                                                      Advances in Neural Information Processing Systems 36 (2024).
John Flynn, Michael Broxton, Paul Debevec, Matthew DuVall, Graham Fyffe, Ryan                 Or Patashnik, Zongze Wu, Eli Shechtman, Daniel Cohen-Or, and Dani Lischinski. 2021.
    Overbeck, Noah Snavely, and Richard Tucker. 2019. Deepview: View synthesis with               Styleclip: Text-driven manipulation of stylegan imagery. In CVPR.
    learned gradient descent. In CVPR.                                                        Ben Poole, Ajay Jain, Jonathan T Barron, and Ben Mildenhall. 2022. Dreamfusion:
Xiao Fu, Wei Yin, Mu Hu, Kaixuan Wang, Yuexin Ma, Ping Tan, Shaojie Shen, Dahua                   Text-to-3d using 2d diffusion. arXiv preprint arXiv:2209.14988 (2022).
    Lin, and Xiaoxiao Long. 2024. GeoWizard: Unleashing the Diffusion Priors for 3D           Guocheng Qian, Jinjie Mai, Abdullah Hamdi, Jian Ren, Aliaksandr Siarohin, Bing
    Geometry Estimation from a Single Image. arXiv preprint arXiv:2403.12013 (2024).              Li, Hsin-Ying Lee, Ivan Skorokhodov, Peter Wonka, Sergey Tulyakov, et al. 2023.
Rinon Gal, Yuval Alaluf, Yuval Atzmon, Or Patashnik, Amit H Bermano, Gal Chechik,                 Magic123: One image to high-quality 3d object generation using both 2d and 3d
    and Daniel Cohen-Or. 2022. An image is worth one word: Personalizing text-to-                 diffusion priors. arXiv preprint arXiv:2306.17843 (2023).
    image generation using textual inversion. arXiv preprint arXiv:2208.01618 (2022).         Minghan Qin, Wanhua Li, Jiawei Zhou, Haoqian Wang, and Hanspeter Pfister. 2024.
Jiatao Gu, Alex Trevithick, Kai-En Lin, Joshua M Susskind, Christian Theobalt, Lingjie            LangSplat: 3D Language Gaussian Splatting. In CVPR.
    Liu, and Ravi Ramamoorthi. 2023. Nerfdiff: Single-image view synthesis with nerf-         Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini
    guided distillation from 3d-aware diffusion. In ICML.                                         Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al. 2021.
Yuxuan Han, Ruicheng Wang, and Jiaolong Yang. 2022. Single-view view synthesis in                 Learning transferable visual models from natural language supervision. In Interna-
    the wild with learned adaptive multiplane images. In ACM SIGGRAPH Conference                  tional conference on machine learning. PMLR, 8748–8763.
    Proceedings.                                                                              Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer.
Amir Hertz, Ron Mokady, Jay Tenenbaum, Kfir Aberman, Yael Pritch, and Daniel                      2022. High-Resolution Image Synthesis With Latent Diffusion Models. In CVPR.
    Cohen-Or. 2022. Prompt-to-prompt image editing with cross attention control.              Nataniel Ruiz, Yuanzhen Li, Varun Jampani, Yael Pritch, Michael Rubinstein, and Kfir
    arXiv preprint arXiv:2208.01626 (2022).                                                       Aberman. 2023. Dreambooth: Fine tuning text-to-image diffusion models for subject-
Amir Hertz, Andrey Voynov, Shlomi Fruchter, and Daniel Cohen-Or. 2023. Style aligned              driven generation. In CVPR.
    image generation via shared attention. arXiv preprint arXiv:2312.02133 (2023).            Yujun Shen, Ceyuan Yang, Xiaoou Tang, and Bolei Zhou. 2020. InterFaceGAN:
Jonathan Ho, Ajay Jain, and Pieter Abbeel. 2020. Denoising diffusion probabilistic                Interpreting the Disentangled Face Representation Learned by GANs. IEEE TPAMI
    models. (2020).                                                                               (2020).
Jonathan Ho and Tim Salimans. 2022. Classifier-free diffusion guidance. arXiv preprint        Yang Song, Jascha Sohl-Dickstein, Diederik P Kingma, Abhishek Kumar, Stefano Ermon,
    arXiv:2207.12598 (2022).                                                                      and Ben Poole. 2020. Score-based generative modeling through stochastic differential
Lukas Höllein, Ang Cao, Andrew Owens, Justin Johnson, and Matthias Nießner. 2023.                 equations. arXiv preprint arXiv:2011.13456 (2020).
    Text2room: Extracting textured 3d meshes from 2d text-to-image models. arXiv              Xuan Su, Jiaming Song, Chenlin Meng, and Stefano Ermon. 2022. Dual diffusion implicit
    preprint arXiv:2303.11989 (2023).                                                             bridges for image-to-image translation. arXiv preprint arXiv:2203.08382 (2022).
Yicong Hong, Kai Zhang, Jiuxiang Gu, Sai Bi, Yang Zhou, Difan Liu, Feng Liu, Kalyan           Jiaxiang Tang, Jiawei Ren, Hang Zhou, Ziwei Liu, and Gang Zeng. 2023. Dreamgaussian:
    Sunkavalli, Trung Bui, and Hao Tan. 2023. LRM: Large Reconstruction Model for                 Generative gaussian splatting for efficient 3d content creation. arXiv preprint
    Single Image to 3D. arXiv preprint arXiv:2311.04400 (2023).                                   arXiv:2309.16653 (2023).
Ronghang Hu, Nikhila Ravi, Alexander C Berg, and Deepak Pathak. 2021. Worldsheet:             Richard Tucker and Noah Snavely. 2020. Single-view view synthesis with multiplane
    Wrapping the world in a 3d sheet for view synthesis from a single image. In ICCV.             images. In CVPR.
Gabriel Ilharco, Mitchell Wortsman, Ross Wightman, Cade Gordon, Nicholas Carlini,             Olivia Wiles, Georgia Gkioxari, Richard Szeliski, and Justin Johnson. 2020. Synsin:
    Rohan Taori, Achal Dave, Vaishaal Shankar, Hongseok Namkoong, John Miller,                    End-to-end view synthesis from a single image. In CVPR.
    Hannaneh Hajishirzi, Ali Farhadi, and Ludwig Schmidt. 2021. OpenCLIP. https:              Tong Wu, Guandao Yang, Zhibing Li, Kai Zhang, Ziwei Liu, Leonidas Guibas, Dahua
    //doi.org/10.5281/zenodo.5143773 If you use this software, please cite it as below..          Lin, and Gordon Wetzstein. 2024. GPT-4V (ision) is a Human-Aligned Evaluator for
Ali Jahanian, Lucy Chai, and Phillip Isola. 2019. On the" steerability" of generative             Text-to-3D Generation. arXiv preprint arXiv:2401.04092 (2024).
    adversarial networks. arXiv preprint arXiv:1907.07171 (2019).                             Yinghao Xu, Yujun Shen, Jiapeng Zhu, Ceyuan Yang, and Bolei Zhou. 2021. Generative
Tero Karras, Miika Aittala, Samuli Laine, Erik Härkönen, Janne Hellsten, Jaakko                   Hierarchical Features from Synthesizing Images. In CVPR.
    Lehtinen, and Timo Aila. 2021. Alias-Free Generative Adversarial Networks.                Yinghao Xu, Hao Tan, Fujun Luan, Sai Bi, Peng Wang, Jiahao Li, Zifan Shi, Kalyan
Tero Karras, Samuli Laine, and Timo Aila. 2019. A style-based generator architecture              Sunkavalli, Gordon Wetzstein, Zexiang Xu, et al. 2023. Dmv3d: Denoising multi-
    for generative adversarial networks. In CVPR.                                                 view diffusion using 3d large reconstruction model. arXiv preprint arXiv:2311.09217
Bahjat Kawar, Shiran Zada, Oran Lang, Omer Tov, Huiwen Chang, Tali Dekel, Inbar                   (2023).
    Mosseri, and Michal Irani. 2023. Imagic: Text-based real image editing with diffusion     Ceyuan Yang, Yujun Shen, and Bolei Zhou. 2021. Semantic hierarchy emerges in deep
    models. In CVPR.                                                                              generative representations for scene synthesis. IJCV (2021).
Bernhard Kerbl, Georgios Kopanas, Thomas Leimkühler, and George Drettakis. 2023.              Lihe Yang, Bingyi Kang, Zilong Huang, Xiaogang Xu, Jiashi Feng, and Hengshuang
    3D Gaussian Splatting for Real-Time Radiance Field Rendering. ACM Transactions                Zhao. 2024. Depth anything: Unleashing the power of large-scale unlabeled data.
    on Graphics 42, 4 (2023).                                                                     arXiv preprint arXiv:2401.10891 (2024).
Justin Kerr, Chung Min Kim, Ken Goldberg, Angjoo Kanazawa, and Matthew Tancik.                Ziyi Yang, Xinyu Gao, Wen Zhou, Shaohui Jiao, Yuqing Zhang, and Xiaogang Jin. 2023.
    2023. Lerf: Language embedded radiance fields. In CVPR. 19729–19739.                          Deformable 3d gaussians for high-fidelity monocular dynamic scene reconstruction.
Gwanghyun Kim, Taesung Kwon, and Jong Chul Ye. 2022. Diffusionclip: Text-guided                   arXiv preprint arXiv:2309.13101 (2023).
    diffusion models for robust image manipulation. In CVPR.                                  Jiraphon Yenphraphai, Xichen Pan, Sainan Liu, Daniele Panozzo, and Saining Xie. 2024a.
Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura                    Image Sculpting: Precise Object Editing with 3D Geometry Control. arXiv preprint
    Gustafson, Tete Xiao, Spencer Whitehead, Alexander C Berg, Wan-Yen Lo, et al.                 arXiv:2401.01702 (2024).
    2023. Segment anything. arXiv preprint arXiv:2304.02643 (2023).                           Jiraphon Yenphraphai, Xichen Pan, Sainan Liu, Daniele Panozzo, and Saining Xie. 2024b.
Jiaxin Li, Zijian Feng, Qi She, Henghui Ding, Changhu Wang, and Gim Hee Lee. 2021.                Image Sculpting: Precise Object Editing with 3D Geometry Control. arXiv preprint
    Mine: Towards continuous depth mpi with nerf for novel view synthesis. In ICCV.               arXiv:2401.01702 (2024).

## Page 9

3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting • 9


Alex Yu, Vickie Ye, Matthew Tancik, and Angjoo Kanazawa. 2021. pixelnerf: Neural           Qihang Zhang, Chaoyang Wang, Aliaksandr Siarohin, Peiye Zhuang, Yinghao Xu,
   radiance fields from one or few images. In CVPR.                                           Ceyuan Yang, Dahua Lin, Bolei Zhou, Sergey Tulyakov, and Hsin-Ying Lee.
Hong-Xing Yu, Haoyi Duan, Junhwa Hur, Kyle Sargent, Michael Rubinstein, William T             2023b. Scenewiz3d: Towards text-guided 3d scene composition. arXiv preprint
   Freeman, Forrester Cole, Deqing Sun, Noah Snavely, Jiajun Wu, et al. 2023. Won-            arXiv:2312.08885 (2023).
   derJourney: Going from Anywhere to Everywhere. arXiv preprint arXiv:2312.03884          Jiapeng Zhu, Yujun Shen, Deli Zhao, and Bolei Zhou. 2020. In-domain gan inversion
   (2023).                                                                                    for real image editing. In ECCV.
Chaoning Zhang, Dongshen Han, Yu Qiao, Jung Uk Kim, Sung-Ho Bae, Seungkyu Lee,             Zi-Xin Zou, Zhipeng Yu, Yuan-Chen Guo, Yangguang Li, Ding Liang, Yan-Pei Cao, and
   and Choong Seon Hong. 2023a. Faster Segment Anything: Towards Lightweight                  Song-Hai Zhang. 2023. Triplane meets gaussian splatting: Fast and generalizable
   SAM for Mobile Applications. arXiv preprint arXiv:2306.14289 (2023).                       single-view 3d reconstruction with transformers. arXiv preprint arXiv:2312.09147
                                                                                              (2023).

## Page 10

10   •   Zhang, Q. et al



                                 “Remove the sheep and Rotate the camera”




                                 “Move the boy, then Rotate the camera”




                           “Rotate the camera, and Replace the rabbit with cat”




                                     Fig. 10. Image pairs edited by 3DitScene.

## Page 11

3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting •   11



               “Move the toy bear closer, and Rotate the camera”




“Replace the chicken made of clay with a ball of yarn, then Rotate the camera”




                “Rotate the camera, and Remove the woman”




                     Fig. 11. Image pairs edited by 3DitScene.
