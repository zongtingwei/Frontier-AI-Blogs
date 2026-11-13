# Point·E: A System for Generating 3D Point Clouds from Complex Prompts

Source: https://arxiv.org/pdf/2212.08751

## Page 1

Point·E: A System for Generating 3D Point Clouds from Complex Prompts


                                                          Alex Nichol * 1 Heewoo Jun * 1 Prafulla Dhariwal 1 Pamela Mishkin 1 Mark Chen 1


                                                                   Abstract                                  virtual reality, gaming, and industrial design.
                                               While recent work on text-conditional 3D ob-                  Recent methods for text-to-3D synthesis typically fall into
                                               ject generation has shown promising results, the              one of two categories:




arXiv:2212.08751v1 [cs.CV] 16 Dec 2022
                                               state-of-the-art methods typically require multi-
                                               ple GPU-hours to produce a single sample. This                  1. Methods which train generative models directly on
                                               is in stark contrast to state-of-the-art generative                paired (text, 3D) data (Chen et al., 2018; Mittal et al.,
                                               image models, which produce samples in a num-                      2022; Fu et al., 2022; Zeng et al., 2022) or unlabeled
                                               ber of seconds or minutes. In this paper, we ex-                   3D data (Sanghi et al., 2021; 2022; Watson et al., 2022).
                                               plore an alternative method for 3D object gen-                     While these methods can leverage existing generative
                                               eration which produces 3D models in only 1-2                       modeling approaches to produce samples efficiently,
                                               minutes on a single GPU. Our method first gener-                   they are difficult to scale to diverse and complex text
                                               ates a single synthetic view using a text-to-image                 prompts due to the lack of large-scale 3D datasets
                                               diffusion model, and then produces a 3D point                      (Sanghi et al., 2022).
                                               cloud using a second diffusion model which con-
                                               ditions on the generated image. While our method                2. Methods which leverage pre-trained text-image mod-
                                               still falls short of the state-of-the-art in terms of              els to optimize differentiable 3D representations (Jain
                                               sample quality, it is one to two orders of mag-                    et al., 2021; Poole et al., 2022; Lin et al., 2022a). These
                                               nitude faster to sample from, offering a prac-                     methods are often able to handle complex and diverse
                                               tical trade-off for some use cases. We release                     text prompts, but require expensive optimization pro-
                                               our pre-trained point cloud diffusion models, as                   cesses to produce each sample. Furthermore, due to the
                                               well as evaluation code and models, at https:                      lack of a strong 3D prior, these methods can fall into
                                               //github.com/openai/point-e.                                       local minima which don’t correspond to meaningful or
                                                                                                                  coherent 3D objects (Poole et al., 2022).

                                         1. Introduction                                                     We aim to combine the benefits of both categories by pairing
                                                                                                             a text-to-image model with an image-to-3D model. Our text-
                                         With the recent explosion of text-to-image generative mod-
                                                                                                             to-image model leverages a large corpus of (text, image)
                                         els, it is now possible to generate and modify high-quality
                                                                                                             pairs, allowing it to follow diverse and complex prompts,
                                         images from natural language descriptions in a number of
                                                                                                             while our image-to-3D model is trained on a smaller dataset
                                         seconds (Ramesh et al., 2021; Ding et al., 2021; Nichol
                                                                                                             of (image, 3D) pairs. To produce a 3D object from a text
                                         et al., 2021; Ramesh et al., 2022; Gafni et al., 2022; Yu
                                                                                                             prompt, we first sample an image using the text-to-image
                                         et al., 2022; Saharia et al., 2022; Feng et al., 2022; Balaji
                                                                                                             model, and then sample a 3D object conditioned on the
                                         et al., 2022). Inspired by these results, recent works have
                                                                                                             sampled image. Both of these steps can be performed in a
                                         explored text-conditional generation in other modalities,
                                                                                                             number of seconds, and do not require expensive optimiza-
                                         such as video (Hong et al., 2022; Singer et al., 2022; Ho
                                                                                                             tion procedures. Figure 1 depicts this two-stage generation
                                         et al., 2022b;a) and 3D objects (Jain et al., 2021; Poole et al.,
                                                                                                             process.
                                         2022; Lin et al., 2022a; Sanghi et al., 2021; 2022). In this
                                         work, we focus specifically on the problem of text-to-3D            We base our generative stack on diffusion (Sohl-Dickstein
                                         generation, which has significant potential to democratize          et al., 2015; Song & Ermon, 2020b; Ho et al., 2020), a re-
                                         3D content creation for a wide range of applications such as        cently proposed generative framework which has become
                                           *
                                                                                                             a popular choice for text-conditional image generation.
                                            Equal contribution 1 OpenAI, San Francisco, USA. Corre-          For our text-to-image model, we use a version of GLIDE
                                         spondence to: Alex Nichol <alex@openai.com>, Heewoo Jun
                                         <heewoo@openai.com>.                                                (Nichol et al., 2021) fine-tuned on 3D renderings (Section
                                                                                                             4.2). For our image-to-3D model, we use a stack of diffusion
                                                                                                             models which generate RGB point clouds conditioned on

## Page 2

Point·E: A System for Generating 3D Point Clouds from Complex Prompts




Figure 1. A high-level overview of our pipeline. First, a text prompt is fed into a GLIDE model to produce a synthetic rendered view.
Next, a point cloud diffusion stack conditions on this image to produce a 3D RGB point cloud.




          “a corgi wearing a                     “a multicolored rainbow
                                                                                “an elaborate fountain”             “a traffic cone”
            red santa hat”                              pumpkin”




                                                 “a small red cube is sitting    “a pair of 3d glasses,
                                                                                                               “an avocado chair, a chair
       “a vase of purple flowers”               on top of a large blue cube.      left lens is red right
                                                                                                                 imitating an avocado”
                                                red on top, blue on bottom”              is blue”




           “a pair of purple                                                       “a red mug filled            “a humanoid robot with
                                                  “a yellow rubber duck”
             headphones”                                                             with coffee”                    a round head”



Figure 2. Selected point clouds generated by Point·E using the given text prompts. For each prompt, we selected one point cloud out of
eight samples.

## Page 3

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

images (Section 4.3 and 4.4 detail our novel Transformer-          Diffusion sampling can be cast through the lens of differ-
based architecture for this task). For rendering-based eval-       ential equations (Song et al., 2020), allowing one to use
uations, we go one step further and produce meshes from            various SDE and ODE solvers to sample from these models.
generated point clouds using a regression-based approach           Karras et al. (2022) find that a carefully-designed second-
(Section 4.5).                                                     order ODE solver provides a good trade-off between quality
                                                                   and sampling efficiency, and we employ this sampler for our
We find that our system can often produce colored 3D point
                                                                   point cloud diffusion models.
clouds that match both simple and complex text prompts
(See Figure 2). We refer to our system as Point·E, since           To trade off sample diversity for fidelity in diffusion mod-
it generates point clouds efficiently. We release our point        els, several guidance strategies may be used. Dhariwal &
cloud diffusion models, as well as evaluation code and mod-        Nichol (2021) introduce classifier guidance, where gradi-
els, at https://github.com/openai/point-e.                         ents from a noise-aware classifier ∇xt pθ (y|xt ) are used
                                                                   to perturb every sampling step. They find that increasing
2. Background                                                      the scale of the perturbation increases generation fidelity
                                                                   while reducing sample diversity. Ho & Salimans (2021)
Our method builds off of a growing body of work on                 introduce classifier-free guidance, wherein a conditional
diffusion-based models, which were first proposed by Sohl-         diffusion model p(xt−1 |xt , y) is trained with the class label
Dickstein et al. (2015) and popularized more recently (Song        stochastically dropped and replaced with an additional ∅
& Ermon, 2020b;a; Ho et al., 2020).                                class. During sampling, the model’s output  is linearly ex-
                                                                   trapolated away from the unconditional prediction towards
We follow the Gaussian diffusion setup of Ho et al. (2020),
                                                                   the conditional prediction:
which we briefly describe here. We aim to sample from
some distribution q(x0 ) using a neural network approxima-
tion pθ (x0 ). Under Gaussian diffusion, we define a noising            guided := θ (xt , ∅) + s · (θ (xt , y) − θ (xt , ∅))
process
                                                                   for some guidance scale s ≥ 1. This approach is straight-
         q(xt |xt−1 ) := N (xt ;
                                   p
                                       1 − βt xt−1 , βt I)         forward to implement, requiring only that conditioning in-
                                                                   formation is randomly dropped during training time. We
                                                                   employ this technique throughout our models, using the
for integer timesteps t ∈ [0, T ]. Intuitively, this process
                                                                   drop probability 0.1.
gradually adds Gaussian noise to a signal, with the amount
of noise added at each timestep determined by some noise
schedule βt . We employ a noise schedule such that, by the         3. Related Work
final timestep t = T , the sample xT contains almost no
                                                                   Several prior works have explored generative models over
information (i.e. it looks like Gaussian noise). Ho et al.
                                                                   point clouds. Achlioptas et al. (2017) train point cloud auto-
(2020) note that it is possible to directly jump to a given
                                                                   encoders, and fit generative priors (either GANs (Goodfel-
timestep of the noising process without running the whole
                                                                   low et al., 2014) or GMMs) on the resulting latent repre-
chain:
                                                                   sentations. Mo et al. (2019) generate point clouds using
                                                                   a VAE (Kingma & Welling, 2013) on hierarchical graph
                        √              √                           representations of 3D objects. Yang et al. (2019) train a
                 xt =       ᾱt x0 +       1 − ᾱt 
                                                                   two-stage flow model for point cloud generation: first, a
                                  Qt                               prior flow model produces a latent vector, and then a second
where  ∼ N (0, I) and ᾱt :=          s=0 1 − βt .                flow model samples points conditioned on the latent vector.
To train a diffusion model, we approximate q(xt−1 |xt ) as         Along the same lines, Luo & Hu (2021); Cai et al. (2020)
a neural network pθ (xt−1 |xt ). We can then produce a sam-        both train two-stage models where the second stage is a
ple by starting at random Gaussian noise xT and gradually          diffusion model over individual points in a point cloud, and
reversing the noising process until arriving at a noiseless        the first stage is a latent flow model or a latent GAN, respec-
sample x0 . With enough small steps, pθ (xt−1 |xt ) can be         tively. Zeng et al. (2022) train a two-stage hierarchical VAE
parameterized as a diagonal Gaussian distribution, and Ho          on point clouds with diffusion priors at both stages. Most
et al. (2020) propose to parameterize the mean of this distri-     similar to our work, Zhou et al. (2021a) introduce PVD, a
bution by predicting , the effective noise added to a sample      single diffusion model that generates point clouds directly.
xt . While Ho et al. (2020) fix the variance Σ of pθ (xt−1 |xt )   Compared to previous point cloud diffusion methods such as
to a reasonable per-timestep heuristic, Nichol & Dhariwal          PVD, our Transformer-based model architecture is simpler
(2021) achieve better results by predicting the variance as        and incorporates less 3D-specific structure. Unlike prior
well as the mean.                                                  works, our models also produce RGB channels alongside

## Page 4

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

point cloud coordinates.                                          Fu et al. (2022) employ a VQ-VAE (van den Oord et al.,
                                                                  2017) with an autoregressive prior to sample 3D shapes
A growing body of work explores the problem of 3D model
                                                                  conditioned on text labels. More recently, Sanghi et al.
generation in representations other than point clouds. Sev-
                                                                  (2022) also employ a VQ-VAE approach, but leverage CLIP
eral works aim to train 3D-aware GANs from datasets of
                                                                  embeddings to avoid the need for explicit text labels in the
2D images (Chan et al., 2020; Schwarz et al., 2020; Chan
                                                                  dataset. While many of these works demonstrate promising
et al., 2021; Or-El et al., 2021; Gu et al., 2021; Zhou et al.,
                                                                  early results, they tend to be limited to simple prompts or a
2021b). These GANs are typically applied to the problem
                                                                  narrow set of object categories due to the limited availability
of novel view synthesis in forward-facing scenes, and do
                                                                  of 3D training data. Our method sidesteps this issue by
not attempt to reconstruct full 360-degree views of objects.
                                                                  leveraging a pre-trained text-to-image model to condition
More recently, Gao et al. (2022) train a GAN that directly
                                                                  our 3D generation procedure.
produces full 3D meshes, paired with a discriminator that
inputs differentiably-rendered (Laine et al., 2020) views         A large body of research focuses on reconstructing 3D mod-
of the generated meshes. Bautista et al. (2022) generates         els from single or few images. Notably, this is an underspec-
complete 3D scenes by first learning a representation space       ified problem, since the model must impute some details not
that decodes into NeRFs (Mildenhall et al., 2020), and then       present in the conditioning image(s). Nevertheless, some
training a diffusion prior on this representation space. How-     regression-based methods have shown promising results on
ever, none of these works have demonstrated the ability to        this task (Choy et al., 2016; Wang et al., 2018; Gkioxari
generate arbitrary 3D models conditioned on open-ended,           et al., 2019; Groueix et al., 2018; Yu et al., 2020; Lin et al.,
complex text-prompts.                                             2022b). A separate body of literature studies generative ap-
                                                                  proaches for single- or multi-view reconstruction. Fan et al.
Several recent works have explored the problem of text-
                                                                  (2016) predict point clouds of objects from single views us-
conditional 3D generation by optimizing 3D representations
                                                                  ing a VAE. Sun et al. (2018) use a hybrid of a flow predictor
according to a text-image matching objective. Jain et al.
                                                                  and a GAN to generate novel views from few images. Ko-
(2021) introduce DreamFields, a method which optimizes
                                                                  siorek et al. (2021) use a view-conditional VAE to generate
the parameters of a NeRF using an objective based on CLIP
                                                                  latent vectors for a NeRF decoder. Watson et al. (2022) em-
(Radford et al., 2021). Notably, this method requires no
                                                                  ploy an image-to-image diffusion model to synthesize novel
3D training data. Building on this principle, Khalid et al.
                                                                  views of an object conditioned on a single view, allowing
(2022) optimizes a mesh using a CLIP-guided objective,
                                                                  many consistent views to be synthesized autoregressively.
finding that the mesh representation is more efficient to
optimize than a NeRF. More recently, Poole et al. (2022)
extend DreamFields to leverage a pre-trained text-to-image        4. Method
diffusion model instead of CLIP, producing more coherent
                                                                  Rather than training a single generative model to directly
and complex objects. Lin et al. (2022a) build off of this tech-
                                                                  produce point clouds conditioned on text, we instead break
nique, but convert the NeRF representation into a mesh and
                                                                  the generation process into three steps. First, we generate
then refine the mesh representation in a second optimization
                                                                  a synthetic view conditioned on a text caption. Next, we
stage. While these approaches are able to produce diverse
                                                                  produce a coarse point cloud (1,024 points) conditioned on
and complex objects or scenes, the optimization procedures
                                                                  the synthetic view. And finally, we produce a fine point
typically require multiple GPU hours to converge, making
                                                                  cloud (4,096 points) conditioned on the low-resolution point
them difficult to apply in practical settings.
                                                                  cloud and the synthetic view. In practice, we assume that
While the above approaches are all based on optimization          the image contains the relevant information from the text,
against a text-image model and do not leverage 3D data,           and do not explicitly condition the point clouds on the text.
other methods for text-conditional 3D synthesis make use
                                                                  To generate text-conditional synthetic views, we use a 3-
of 3D data, possibly paired with text labels. Chen et al.
                                                                  billion parameter GLIDE model (Nichol et al., 2021) fine-
(2018) employ a dataset of text-3D pairs to train a GAN to
                                                                  tuned on rendered 3D models from our dataset (Section 4.2).
generate 3D representations conditioned on text. Liu et al.
                                                                  To generate low-resolution point clouds, we use a condi-
(2022) also leverage paired text-3D data to generate models
                                                                  tional, permutation invariant diffusion model (Section 4.3).
in a joint representation space. Sanghi et al. (2021) employ
                                                                  To upsample these low-resolution point clouds, we use a
a flow-based model to generate 3D latent representations,
                                                                  similar (but smaller) diffusion model which is additionally
and find some text-to-3D capabilities when conditioning
                                                                  conditioned on the low-resolution point cloud (Section 4.4).
their model on CLIP embeddings. More recently, Zeng
et al. (2022) achieve similar results when conditioning on        We train our models on a dataset of several million 3D
CLIP embeddings, but employ a hierarchical VAE on point           models and associated metadata. We process the dataset
clouds for their generative stack. Mittal et al. (2022) and       into rendered views, text descriptions, and 3D point clouds

## Page 5

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

with associated RGB colors for each point. We describe our
data processing pipeline in more detail in Section 4.1.

4.1. Dataset
We train our models on several million 3D models. We
found that data formats and quality varied wildly across our
dataset, prompting us to develop various post-processing
steps to ensure higher data quality.
To convert all of our data into one generic format, we ren-
dered every 3D model from 20 random camera angles as
RGBAD images using Blender (Community, 2018), which
supports a variety of 3D formats and comes with an opti-
mized rendering engine. For each model, our Blender script
normalizes the model to a bounding cube, configures a stan-     Figure 3. Our point cloud diffusion model architecture. Images
dard lighting setup, and finally exports RGBAD images           are fed through a frozen, pre-trained CLIP model, and the output
using Blender’s built-in realtime rendering engine.             grid is fed as tokens into the transformer. Both the timestep t
                                                                and noised input xt are also fed in as tokens. The output tokens
We then converted each object into a colored point cloud        corresponding to xt are used to predict  and Σ.
using its renderings. In particular, we first constructed a
dense point cloud for each object by computing points for
                                                                set, we only sample images from the 3D dataset 5% of the
each pixel in each RGBAD image. These point clouds typ-
                                                                time, using the original dataset for the remaining 95%. We
ically contain hundreds of thousands of unevenly spaced
                                                                fine-tune for 100K iterations, meaning that the model has
points, so we additionally used farthest point sampling to
                                                                made several epochs over the 3D dataset (but has never seen
create uniform clouds of 4K points. By constructing point
                                                                the same exact rendered viewpoint twice).
clouds directly from renders, we were able to sidestep vari-
ous issues that might arise from attempting to sample points    To ensure that we always sample in-distribution renders
directly from 3D meshes, such as sampling points which are      (rather than only sampling them 5% of the time), we add a
contained within the model or dealing with 3D models that       special token to every 3D render’s text prompt indicating
are stored in unusual file formats.                             that it is a 3D render; we then sample with this token at test
                                                                time.
Finally, we employed various heuristics to reduce the fre-
quency of low-quality models in our dataset. First, we
eliminated flat objects by computing the SVD of each point      4.3. Point Cloud Diffusion
cloud and only retaining those where the smallest singular      To generate point clouds with diffusion, we extend the frame-
value was above a certain threshold. Next, we clustered         work used by Zhou et al. (2021a) to include RGB colors
the dataset by CLIP features (for each object, we averaged      for each point in a point cloud. In particular, we represent
features over all renders). We found that some clusters con-    a point cloud as a tensor of shape K × 6, where K is the
tained many low-quality categories of models, while other       number of points, and the inner dimension contains (x, y, z)
clusters appeared more diverse or interpretable. We binned      coordinates as well as (R, G, B) colors. All coordinates
these clusters into several buckets of varying quality, and     and colors are normalized to the range [−1, 1]. We then
used a weighted mixture of the resulting buckets as our final   generate these tensors directly with diffusion, starting from
dataset.                                                        random noise of shape K × 6, and gradually denoising it.

4.2. View Synthesis GLIDE Model                                 Unlike prior work which leverages 3D-specific architectures
                                                                to process point clouds, we use a simple Transformer-based
Our point cloud models are conditioned on rendered views        model (Vaswani et al., 2017) to predict both  and Σ con-
from our dataset, which were all produced using the same        ditioned on the image, timestep t, and noised point cloud
renderer and lighting settings. Therefore, to ensure that       xt . An overview of our architecture can be seen in Figure
these models correctly handle generated synthetic views,        3. As input context to this model, we run each point in
we aim to explicitly generate 3D renders that match the         the point cloud through a linear layer with output dimen-
distribution of our dataset.                                    sion D, obtaining a K × D input tensor. Additionally, we
                                                                run the timestep t through a small MLP, obtaining another
To this end, we fine-tune GLIDE with a mixture of its origi-
                                                                D-dimensional vector to prepend to the context.
nal dataset and our dataset of 3D renderings. Since our 3D
dataset is small compared to the original GLIDE training        To condition on the image, we feed it through a pre-trained

## Page 6

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

ViT-L/14 CLIP model, take the last layer embeddings from         To convert point clouds into meshes, we use a regression-
this CLIP model (of shape 256 × D0 ), and linearly project it    based model to predict the signed distance field of an ob-
into another tensor of shape 256 × D before prepending it        ject given its point cloud, and then apply marching cubes
to the Transformer context. In Section 5.1, we find that this    (Lorensen & Cline, 1987) to the resulting SDF to extract
is superior to using a single CLIP image or text embedding,      a mesh. We then assign colors to each vertex of the mesh
as done by Sanghi et al. (2021); Zeng et al. (2022); Sanghi      using the color of the nearest point from the original point
et al. (2022).                                                   cloud. For details, see Appendix C.
The final input context to our model is of shape (K +257)×
D. To obtain a final output sequence of length K, we take        5. Results
the final K tokens of output and project it to obtain  and Σ
                                                                 In the following sections, we conduct a number of ablations
predictions for the K input points.
                                                                 and comparisons to evaluate how our method performs and
Notably, we do not employ positional encodings for this          scales. We adopt the CLIP R-Precision (Park et al., 2021)
model. As a result, the model itself is permutation-invariant    metric for evaluating text-to-3D methods end-to-end, using
to the input point clouds (although the output order is tied     the same object-centric evaluation prompts as Jain et al.
to the input order).                                             (2021). Additionally, we introduce a new pair of metrics
                                                                 which we refer to as P-IS and P-FID, which are point cloud
4.4. Point Cloud Upsampler                                       analogs for Inception Score (Salimans et al., 2016) and FID
                                                                 (Heusel et al., 2017), respectively.
For image diffusion models, the best quality is typically
achieved by using some form of hierarchy, where a low-           To construct our P-IS and P-FID metrics, we employ a mod-
resolution base model produces output which is then upsam-       ified PointNet++ model (Qi et al., 2017) to extract features
pled by another model (Nichol & Dhariwal, 2021; Saharia          and predict class probabilities for point clouds. For details,
et al., 2021; Ho et al., 2021; Rombach et al., 2021). We em-     see Appendix B.
ploy this approach to point cloud generation by first generat-
ing 1K points with a large base model, and then upsampling       5.1. Model Scaling and Ablations
to 4K points using a smaller upsampling model. Notably,
                                                                 In this section, we train a variety of base diffusion models
our models’ compute requirements scale with the number
                                                                 to study the effect of scaling and to ablate the importance
of points, so it is four times more expensive to generate 4K
                                                                 of image conditioning. We train the following base models
points than 1K points for a fixed model size.
                                                                 and evaluate them throughout training:
Our upsampler uses the same architecture as our base model,
with extra conditioning tokens for the low-resolution point         • 40M (uncond.): a small model without any condition-
cloud. To arrive at 4K points, the upsampler conditions on            ing information.
1K points and generates an additional 3K points which are
added to the low-resolution pointcloud. We pass the con-            • 40M (text vec.): a small model which only conditions
ditioning points through a separate linear embedding layer            on text captions, not rendered images. The text caption
than the one used for xt , allowing the model to distinguish          is embedded with CLIP, and the CLIP embedding is
conditioning information from new points without requiring            appended as a single extra token of context. This model
the use of positional embeddings.                                     depends on the text captions present in our 3D dataset,
                                                                      and does not leverage the fine-tuned GLIDE model.
4.5. Producing Meshes                                               • 40M (image vec.): a small model which conditions on
For rendering-based evaluations, we do not render generated           CLIP image embeddings of rendered images, similar
point clouds directly. Rather, we convert the point clouds            to Sanghi et al. (2021). This differs from the other
into textured meshes and render these meshes using Blender.           image-conditional models in that the image is encoded
Producing meshes from point clouds is a well-studied, some-           into a single token of context, rather than as a sequence
times difficult problem. Point clouds produced by our mod-            of latents corresponding to the CLIP latent grid.
els often have cracks, outliers, or other types of noise that       • 40M: a small model with full image conditioning
make the problem particularly challenging. We briefly tried           through a grid of CLIP latents.
using pre-trained SAP models (Peng et al., 2021) for this
purpose, but found that the resulting meshes sometimes lost         • 300M: a medium model with full image conditioning
large portions or important details of the shape that were            through a grid of CLIP latents.
present in the point clouds. Rather than training new SAP
                                                                    • 1B: a large model with full image conditioning through
models, we opted to take a simpler approach.
                                                                      a grid of CLIP latents.

## Page 7

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

                                                           40M (uncond.)
                             20                            40M (text vec.)
                                                           40M (image vec.)
                             15                            40M
                         P-FID                             300M
                             10                            1B

                                 5
                                         0.25    0.50 0.75 1.00        1.25                    (a) Image to point cloud sample for the prompt “a very
                                                training iterations      1e6                   realistic 3D rendering of a corgi”.
                                                (a) P-FID

                    13                                                40M (uncond.)
                                                                      40M (text vec.)
                    12                                                40M (image vec.)
                                                                      40M
    P-IS            11                                                300M
                                                                      1B
                    10
                     9
                                                                                               (b) Image to point cloud sample for the prompt “a traffic
                         0.25         0.50 0.75 1.00       1.25                                cone”.
                                     training iterations     1e6
                                                 (b) P-IS                                 Figure 5. Two common failure modes of our model. In the top
                                                                                          example, the model incorrectly interprets the relative proportions
                                                                       1B                 of different parts of the depicted object, producing a tall dog instead
                0.4                                                    300M               of a short, long dog. In the bottom example, the model cannot


 CLIP R-Precision
                                                                       40M
                0.3                                                    40M (image vec.)   see underneath the traffic cone, and incorrectly infers a second
                                                                       40M (text vec.)    mirrored cone.
                0.2                                                    40M (uncond.)
                0.1
                0.0                                                                       5.2. Qualitative Results
                         0.25         0.50 0.75 1.00        1.25
                                     training iterations      1e6
                                                                                          We find that Point·E can often produce consistent and high-
                                          (c) CLIP R-Precision
                                                                                          quality 3D shapes for complex prompts. In Figure 2, we
Figure 4. Sample-based evaluations computed throughout train-                             show various point cloud samples which demonstrate our
ing across different base model runs. The same upsampler and                              model’s ability to infer a variety of shapes while correctly
conditioning images are used for all runs.                                                binding colors to the relevant parts of the shapes.
                                                                                          Sometimes the point cloud diffusion model fails to under-
                                                                                          stand or extrapolate the conditioning image, resulting in
                                                                                          a shape that does not match the original prompt. We find
In order to isolate changes to the base model, we use the                                 that this is usually due to one of two issues: 1) the model
same (image conditional) upsampler model for all evalua-                                  incorrectly interprets the shape of the object depicted in the
tions, and use the same 306 pre-generated synthetic views                                 image, or 2) the model incorrectly infers some part of the
for the CLIP R-Precision evaluation prompts. Here we use                                  shape that is occluded in the image. In Figure 5, we present
the ViT-L/14 CLIP model to compute CLIP R-Precision,                                      an example of each of these two failure modes.
but we report results with an alternative CLIP model in
Section 5.3.
                                                                                          5.3. Comparison to Other Methods
In Figure 4, we present the results of our ablations. We find
                                                                                          As text-conditional 3D synthesis is a fairly new area of re-
that using only text conditioning with no text-to-image step
                                                                                          search, there is not yet a standard set of benchmarks for this
results in much worse CLIP R-Precision (see Appendix E
                                                                                          task. However, several other works evaluate 3D generation
for more details). Furthermore, we find that using a single
                                                                                          using CLIP R-Precision, and we compare to these methods
CLIP embedding to condition on images is worse than using
                                                                                          in Table 1. In addition to CLIP R-Precision, we also note the
a grid of embeddings, suggesting that the point cloud model
                                                                                          reported sampling compute requirements for each method.
benefits from seeing more (spatial) information about the
conditioning image. Finally, we find that scaling our model                               While our method performs worse than the current state-of-
improves the speed of P-FID convergence, and increases                                    the-art, we note two subtleties of this evaluation which may
final CLIP R-Precision.                                                                   explain some (but likely not all) of this discrepancy:

## Page 8

Point·E: A System for Generating 3D Point Clouds from Complex Prompts


Table 1. Comparison of Point·E to other 3D generative techniques
as measured by CLIP R-Precision (with two different CLIP base
models) on COCO evaluation prompts. ∗ 50 P100-minutes con-
verted to V100-minutes using conversion rate 13 . † Assuming 2
V100 minutes = 1 A100 minute and 1 TPUv4-minute = 1 A100-
minute. We report DreamFields results from Poole et al. (2022).

     Method         ViT-B/32    ViT-L/14         Latency
                                                                                         “a 3D printable gear, a single
  DreamFields        78.6%        82.9%     ∼ 200 V100-hr†                                 gear 3 inches in diameter
   CLIP-Mesh         67.8%        74.5%     ∼ 17 V100-min∗                                   and half inch thick”
  DreamFusion        75.1%        79.7%     ∼ 12 V100-hr†
  Point·E (40M,
                     15.4%        16.2%        16 V100-sec         Figure 6. Example of a potential misuse of our model, where it
    text-only)
 Point·E (40M)       36.5%        38.8%       1.0 V100-min         could be used to fabricate objects in the real world without external
 Point·E (300M)      40.3%        45.6%       1.2 V100-min         validation.
   Point·E (1B)      41.1%        46.8%       1.5 V100-min
                                                                   including bias, as our DALL·E 2 system where many of
   Conditioning
                     69.6%        86.6%              -             the biases are inherited from the dataset (Mishkin et al.,
     images
                                                                   2022). In addition, this model has the ability to support the
   • Unlike multi-view optimization-based methods like             creation of point clouds that can then be used to fabricate
     DreamFusion, Point·E does not explicitly optimize ev-         products in the real world, for example through 3D printing
     ery view to match the text prompt. This could result in       (Walther, 2014; Neely, 2016; Straub & Kerlin, 2016). This
     lower CLIP R-Precision simply because certain objects         has implications both when the models are used to create
     are not easy to identify from all angles.                     blueprints for dangerous objects and when the blueprints are
                                                                   trusted to be safe despite no empirical validation (Figure 6).
   • Our method produces point clouds which must be pre-
     processed before rendering. Converting point clouds
                                                                   7. Conclusion
     into meshes is a difficult problem, and the approach
     we use can sometimes lose information present in the          We have presented Point·E, a system for text-conditional
     point clouds themselves.                                      synthesis of 3D point clouds that first generates synthetic
                                                                   views and then generates colored point clouds conditioned
While our method performs worse on this evaluation than            on these views. We find that Point·E is capable of efficiently
state-of-the-art techniques, it produces samples in a small        producing diverse and complex 3D shapes conditioned on
fraction of the time. This could make it more practical for        text prompts. We hope that our approach can serve as a
certain applications, or could allow for the discovery of          starting point for further work in the field of text-to-3D
higher-quality 3D objects by sampling many objects and             synthesis.
selecting the best one according to some heuristic.
                                                                   8. Acknowledgements
6. Limitations and Future Work
                                                                   We would like to thank everyone behind ChatGPT for creat-
While our model is a meaningful step towards fast text-to-         ing a tool that helped provide useful writing feedback.
3D synthesis, it also has several limitations. Currently, our
pipeline requires synthetic renderings, but this limitation        References
could be lifted in the future by training 3D generators that
condition on real-world images. Furthermore, while our             Achlioptas, P., Diamanti, O., Mitliagkas, I., and Guibas, L.
method produces colored three-dimensional shapes, it does            Learning representations and generative models for 3d
so at a relatively low resolution in a 3D format (point clouds)      point clouds. arXiv:1707.02392, 2017.
that does not capture fine-grained shape or texture. Extend-
ing this method to produce high-quality 3D representations         Balaji, Y., Nah, S., Huang, X., Vahdat, A., Song, J., Kreis,
such as meshes or NeRFs could allow the model’s outputs              K., Aittala, M., Aila, T., Laine, S., Catanzaro, B., Karras,
to be used for a variety of applications. Finally, our method        T., and Liu, M.-Y. ediff-i: Text-to-image diffusion models
could be used to initialize optimization-based techniques to         with an ensemble of expert denoisers, 2022.
speed up initial convergence.
                                                                   Bautista, M. A., Guo, P., Abnar, S., Talbott, W., Toshev,
We expect that this model shares many of the limitations,            A., Chen, Z., Dinh, L., Zhai, S., Goh, H., Ulbricht, D.,

## Page 9

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

  Dehghan, A., and Susskind, J. Gaudi: A neural architect      Gao, J., Shen, T., Wang, Z., Chen, W., Yin, K., Li, D.,
  for immersive 3d scene generation. arXiv:2207.13751,           Litany, O., Gojcic, Z., and Fidler, S. Get3d: A generative
  2022.                                                          model of high quality 3d textured shapes learned from
                                                                 images. arXiv:2209.11163, 2022.
Cai, R., Yang, G., Averbuch-Elor, H., Hao, Z., Belongie, S.,
  Snavely, N., and Hariharan, B. Learning gradient fields      Gkioxari, G., Malik, J., and Johnson, J.         Mesh r-cnn.
  for shape generation. arXiv:2008.06520, 2020.                  arXiv:1906.02739, 2019.
Chan, E. R., Monteiro, M., Kellnhofer, P., Wu, J.,             Goodfellow, I. J., Pouget-Abadie, J., Mirza, M., Xu, B.,
  and Wetzstein, G. pi-gan: Periodic implicit genera-           Warde-Farley, D., Ozair, S., Courville, A., and Bengio, Y.
  tive adversarial networks for 3d-aware image synthesis.        Generative adversarial networks. arXiv:1406.2661, 2014.
  arXiv:2012.00926, 2020.
                                                               Groueix, T., Fisher, M., Kim, V. G., Russell, B. C., and
Chan, E. R., Lin, C. Z., Chan, M. A., Nagano, K., Pan, B.,       Aubry, M. Atlasnet: A papier-mâché approach to learning
  Mello, S. D., Gallo, O., Guibas, L., Tremblay, J., Khamis,     3d surface generation. arXiv:1802.05384, 2018.
  S., Karras, T., and Wetzstein, G. Efficient geometry-aware
  3d generative adversarial networks. arXiv:2112.07945,        Gu, J., Liu, L., Wang, P., and Theobalt, C. Stylenerf: A
  2021.                                                          style-based 3d-aware generator for high-resolution image
                                                                 synthesis. arXiv:2110.08985, 2021.
Chen, K., Choy, C. B., Savva, M., Chang, A. X., Funkhouser,
  T., and Savarese, S. Text2shape: Generating shapes           Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., and
  from natural language by learning joint embeddings.            Hochreiter, S. Gans trained by a two time-scale update
  arXiv:1803.08495, 2018.                                        rule converge to a local nash equilibrium. Advances in
                                                                 Neural Information Processing Systems 30 (NIPS 2017),
Choy, C. B., Xu, D., Gwak, J., Chen, K., and Savarese, S.        2017.
  3d-r2n2: A unified approach for single and multi-view 3d
  object reconstruction. arXiv:1604.00449, 2016.               Ho, J. and Salimans, T. Classifier-free diffusion guidance.
                                                                 In NeurIPS 2021 Workshop on Deep Generative Models
Community, B. O. Blender - a 3D modelling and ren-               and Downstream Applications, 2021. URL https://
  dering package. Blender Foundation, Stichting Blender          openreview.net/forum?id=qw8AKxfYbI.
  Foundation, Amsterdam, 2018. URL http://www.
  blender.org.                                                 Ho, J., Jain, A., and Abbeel, P. Denoising diffusion proba-
                                                                 bilistic models. arXiv:2006.11239, 2020.
Dhariwal, P. and Nichol, A. Diffusion models beat gans on
  image synthesis. arXiv:2105.05233, 2021.                     Ho, J., Saharia, C., Chan, W., Fleet, D. J., Norouzi, M., and
                                                                 Salimans, T. Cascaded diffusion models for high fidelity
Ding, M., Yang, Z., Hong, W., Zheng, W., Zhou, C., Yin,          image generation. arXiv:2106.15282, 2021.
  D., Lin, J., Zou, X., Shao, Z., Yang, H., and Tang, J.
  Cogview: Mastering text-to-image generation via trans-       Ho, J., Chan, W., Saharia, C., Whang, J., Gao, R., Gritsenko,
  formers. arXiv:2105.13290, 2021.                               A., Kingma, D. P., Poole, B., Norouzi, M., Fleet, D. J.,
                                                                 and Salimans, T. Imagen video: High definition video
Fan, H., Su, H., and Guibas, L. A point set generation           generation with diffusion models. arXiv:2210.02303,
  network for 3d object reconstruction from a single image.      2022a.
  arXiv:1612.00603, 2016.
                                                               Ho, J., Salimans, T., Gritsenko, A., Chan, W., Norouzi,
Feng, Z., Zhang, Z., Yu, X., Fang, Y., Li, L., Chen, X., Lu,     M., and Fleet, D. J.         Video diffusion models.
  Y., Liu, J., Yin, W., Feng, S., Sun, Y., Tian, H., Wu, H.,     arXiv:2204.03458, 2022b.
  and Wang, H. Ernie-vilg 2.0: Improving text-to-image
  diffusion model with knowledge-enhanced mixture-of-          Hong, W., Ding, M., Zheng, W., Liu, X., and Tang, J.
  denoising-experts. arXiv:2210.15257, 2022.                     Cogvideo: Large-scale pretraining for text-to-video gen-
                                                                 eration via transformers. arXiv:2205.15868, 2022.
Fu, R., Zhan, X., Chen, Y., Ritchie, D., and Sridhar, S.
  Shapecrafter: A recursive text-conditioned 3d shape gen-     Jain, A., Mildenhall, B., Barron, J. T., Abbeel, P., and Poole,
  eration model. arXiv:2207.09446, 2022.                          B. Zero-shot text-guided object generation with dream
                                                                  fields. arXiv:2112.01455, 2021.
Gafni, O., Polyak, A., Ashual, O., Sheynin, S., Parikh, D.,
  and Taigman, Y. Make-a-scene: Scene-based text-to-           Karras, T., Aittala, M., Aila, T., and Laine, S. Elucidating
  image generation with human priors. arXiv:2203.13131,          the design space of diffusion-based generative models.
  2022.                                                          arXiv:2206.00364, 2022.

## Page 10

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

Khalid, N. M., Xie, T., Belilovsky, E., and Popa, T. Clip-     Neely, E. L. The risks of revolution: Ethical dilemmas
  mesh: Generating textured meshes from text using pre-          in 3d printing from a us perspective. Science and Engi-
  trained image-text models. arXiv:2203.13333, 2022.             neering Ethics, 22(5):1285–1297, Oct 2016. ISSN 1471-
                                                                 5546. doi: 10.1007/s11948-015-9707-4. URL https:
Kingma, D. P. and Welling, M. Auto-encoding variational         //doi.org/10.1007/s11948-015-9707-4.
  bayes. arXiv:1312.6114, 2013.
                                                               Nichol, A. and Dhariwal, P. Improved denoising diffusion
Kosiorek, A. R., Strathmann, H., Zoran, D., Moreno, P.,          probabilistic models. arXiv:2102.09672, 2021.
  Schneider, R., Mokrá, S., and Rezende, D. J. NeRF-
  VAE: A geometry aware 3D scene generative model.             Nichol, A., Dhariwal, P., Ramesh, A., Shyam, P., Mishkin,
  arXiv:2104.00587, April 2021.                                  P., McGrew, B., Sutskever, I., and Chen, M. Glide: To-
                                                                 wards photorealistic image generation and editing with
Laine, S., Hellsten, J., Karras, T., Seol, Y., Lehtinen, J.,     text-guided diffusion models. arXiv:2112.10741, 2021.
  and Aila, T. Modular primitives for high-performance
  differentiable rendering. arXiv:2011.03277, 2020.            Or-El, R., Luo, X., Shan, M., Shechtman, E., Park,
                                                                 J. J., and Kemelmacher-Shlizerman, I. Stylesdf: High-
Lin, C.-H., Gao, J., Tang, L., Takikawa, T., Zeng, X.,           resolution 3d-consistent image and geometry generation.
  Huang, X., Kreis, K., Fidler, S., Liu, M.-Y., and Lin,         arXiv:2112.11427, 2021.
  T.-Y. Magic3d: High-resolution text-to-3d content cre-
  ation. arXiv:2211.10440, 2022a.                              Park, D. H., Azadi, S., Liu, X., Darrell, T., and Rohrbach, A.
                                                                 Benchmark for compositional text-to-image synthesis. In
Lin, K.-E., Yen-Chen, L., Lai, W.-S., Lin, T.-Y., Shih,          Thirty-fifth Conference on Neural Information Process-
  Y.-C., and Ramamoorthi, R. Vision transformer for              ing Systems Datasets and Benchmarks Track (Round 1),
  nerf-based view synthesis from a single input image.           2021. URL https://openreview.net/forum?
  arXiv:2207.05736, 2022b.                                       id=bKBhQhPeKaF.
Liu, Z., Wang, Y., Qi, X., and Fu, C.-W. Towards im-           Peng, S., Jiang, C. M., Liao, Y., Niemeyer, M., Pollefeys,
  plicit text-guided 3d shape generation. arXiv:2203.14622,      M., and Geiger, A. Shape as points: A differentiable
  2022.                                                          poisson solver. arXiv:2106.03452, 2021.
Lorensen, W. E. and Cline, H. E. Marching cubes: A             Poole, B., Jain, A., Barron, J. T., and Mildenhall, B. Dream-
  high resolution 3d surface construction algorithm.             fusion: Text-to-3d using 2d diffusion. arXiv:2209.14988,
  In Stone, M. C. (ed.), SIGGRAPH, pp. 163–169.                  2022.
  ACM, 1987. ISBN 0-89791-227-6. URL http:
  //dblp.uni-trier.de/db/conf/siggraph/                        Qi, C. R., Yi, L., Su, H., and Guibas, L. J. Pointnet++: Deep
  siggraph1987.html#LorensenC87.                                 hierarchical feature learning on point sets in a metric
                                                                 space. arXiv:1706.02413, 2017.
Luo, S. and Hu, W. Diffusion probabilistic models for 3d
  point cloud generation. arXiv:2103.01458, 2021.              Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G.,
                                                                 Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark,
Mildenhall, B., Srinivasan, P. P., Tancik, M., Barron,           J., Krueger, G., and Sutskever, I. Learning transfer-
 J. T., Ramamoorthi, R., and Ng, R. Nerf: Represent-             able visual models from natural language supervision.
 ing scenes as neural radiance fields for view synthesis.        arXiv:2103.00020, 2021.
 arXiv:2003.08934, 2020.
                                                               Ramesh, A., Pavlov, M., Goh, G., Gray, S., Voss, C., Rad-
Mishkin, P., Ahmad, L., Brundage, M., Krueger, G.,               ford, A., Chen, M., and Sutskever, I. Zero-shot text-to-
 and Sastry, G. Dall·e 2 preview - risks and limi-               image generation. arXiv:2102.12092, 2021.
 tations.    2022.  URL https://github.com/
 openai/dalle-2-preview/blob/main/                             Ramesh, A., Dhariwal, P., Nichol, A., Chu, C., and Chen,
 system-card.md.                                                 M. Hierarchical text-conditional image generation with
                                                                 clip latents. arXiv:2204.06125, 2022.
Mittal, P., Cheng, Y.-C., Singh, M., and Tulsiani, S. Au-
 tosdf: Shape priors for 3d completion, reconstruction and     Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and
 generation. arXiv:2203.09516, 2022.                             Ommer, B. High-resolution image synthesis with latent
                                                                 diffusion models. arXiv:2112.10752, 2021.
Mo, K., Guerrero, P., Yi, L., Su, H., Wonka, P., Mitra,
 N., and Guibas, L. J. Structurenet: Hierarchical graph        Saharia, C., Ho, J., Chan, W., Salimans, T., Fleet, D. J.,
 networks for 3d shape generation. arXiv:1908.00575,             and Norouzi, M. Image super-resolution via iterative
 2019.                                                           refinement. arXiv:arXiv:2104.07636, 2021.

## Page 11

Point·E: A System for Generating 3D Point Clouds from Complex Prompts

Saharia, C., Chan, W., Saxena, S., Li, L., Whang, J., Den-         self-learned confidence. In Ferrari, V., Hebert, M., Smin-
  ton, E., Ghasemipour, S. K. S., Ayan, B. K., Mahdavi,            chisescu, C., and Weiss, Y. (eds.), Computer Vision –
  S. S., Lopes, R. G., Salimans, T., Ho, J., Fleet, D. J., and     ECCV 2018, pp. 162–178, Cham, 2018. Springer Interna-
  Norouzi, M. Photorealistic text-to-image diffusion mod-          tional Publishing. ISBN 978-3-030-01219-9.
  els with deep language understanding. arXiv:2205.11487,
  2022.                                                          van den Oord, A., Vinyals, O., and Kavukcuoglu, K. Neural
                                                                   discrete representation learning. arXiv:1711.00937, 2017.
Salimans, T., Goodfellow, I., Zaremba, W., Cheung, V.,
  Radford, A., and Chen, X. Improved techniques for              Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,
  training gans. arXiv:1606.03498, 2016.                           L., Gomez, A. N., Kaiser, L., and Polosukhin, I. Attention
                                                                   is all you need. arXiv:1706.03762, 2017.
Sanghi, A., Chu, H., Lambourne, J. G., Wang, Y.,
  Cheng, C.-Y., Fumero, M., and Malekshan, K. R.                 Walther, G. Printing insecurity? the security implications of
  Clip-forge: Towards zero-shot text-to-shape generation.         3d-printing of weapons. Science and engineering ethics,
  arXiv:2110.02624, 2021.                                         21, 12 2014. doi: 10.1007/s11948-014-9617-x.

Sanghi, A., Fu, R., Liu, V., Willis, K., Shayani, H., Khasah-    Wang, N., Zhang, Y., Li, Z., Fu, Y., Liu, W., and Jiang, Y.-G.
  madi, A. H., Sridhar, S., and Ritchie, D. Textcraft: Zero-      Pixel2mesh: Generating 3d mesh models from single rgb
  shot generation of high-fidelity and diverse shapes from        images. arXiv:1804.01654, 2018.
  text. arXiv:2211.01427, 2022.                                  Watson, D., Chan, W., Martin-Brualla, R., Ho, J., Tagliasac-
Schwarz, K., Liao, Y., Niemeyer, M., and Geiger, A. Graf:         chi, A., and Norouzi, M. Novel view synthesis with
  Generative radiance fields for 3d-aware image synthesis.        diffusion models. arXiv:2210.04628, 2022.
  2020.                                                          Wu, Z., Song, S., Khosla, A., Yu, F., Zhang, L., Tang, X.,
Singer, U., Polyak, A., Hayes, T., Yin, X., An, J., Zhang,        and Xiao, J. 3d shapenets: A deep representation for volu-
  S., Hu, Q., Yang, H., Ashual, O., Gafni, O., Parikh, D.,        metric shapes. In Proceedings of the IEEE Conference on
  Gupta, S., and Taigman, Y. Make-a-video: Text-to-video          Computer Vision and Pattern Recognition (CVPR), June
  generation without text-video data. arXiv:2209.14792,           2015.
  2022.                                                          Yang, G., Huang, X., Hao, Z., Liu, M.-Y., Belongie, S., and
Sohl-Dickstein, J., Weiss, E. A., Maheswaranathan, N., and         Hariharan, B. Pointflow: 3d point cloud generation with
  Ganguli, S. Deep unsupervised learning using nonequi-            continuous normalizing flows. arXiv:1906.12320, 2019.
  librium thermodynamics. arXiv:1503.03585, 2015.                Yu, A., Ye, V., Tancik, M., and Kanazawa, A. pixel-
Song, Y. and Ermon, S. Improved techniques for train-              nerf: Neural radiance fields from one or few images.
  ing score-based generative models. arXiv:2006.09011,             arXiv:2012.02190, 2020.
  2020a.                                                         Yu, J., Xu, Y., Koh, J. Y., Luong, T., Baid, G., Wang, Z.,
Song, Y. and Ermon, S.           Generative modeling               Vasudevan, V., Ku, A., Yang, Y., Ayan, B. K., Hutchinson,
  by estimating gradients of the data distribution.                B., Han, W., Parekh, Z., Li, X., Zhang, H., Baldridge, J.,
  arXiv:arXiv:1907.05600, 2020b.                                   and Wu, Y. Scaling autoregressive models for content-
                                                                   rich text-to-image generation. arXiv:2206.10789, 2022.
Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar,
  A., Ermon, S., and Poole, B. Score-based genera-               Zeng, X., Vahdat, A., Williams, F., Gojcic, Z., Litany, O.,
  tive modeling through stochastic differential equations.         Fidler, S., and Kreis, K. Lion: Latent point diffusion
  arXiv:2011.13456, 2020.                                          models for 3d shape generation. arXiv:2210.06978, 2022.

Straub, J. and Kerlin, S. Evaluation of the use of 3D            Zhou, L., Du, Y., and Wu, J. 3d shape generation and com-
  printing and imaging to create working replica keys.             pletion through point-voxel diffusion. arXiv:2104.03670,
  In Javidi, B. and Son, J.-Y. (eds.), Three-Dimensional           2021a.
  Imaging, Visualization, and Display 2016, volume 9867,         Zhou, P., Xie, L., Ni, B., and Tian, Q. Cips-3d: A 3d-aware
  pp. 98670E. International Society for Optics and Pho-            generator of gans based on conditionally-independent
  tonics, SPIE, 2016. doi: 10.1117/12.2223858. URL                 pixel synthesis. arXiv:2110.09788, 2021b.
  https://doi.org/10.1117/12.2223858.

Sun, S.-H., Huh, M., Liao, Y.-H., Zhang, N., and Lim, J. J.
  Multi-view to novel view: Synthesizing novel views with

## Page 12

Point·E: A System for Generating 3D Point Clouds from Complex Prompts


Table 2. Training hyper-parameters for our point cloud diffusion   Table 4. Sampling performance for various components of our
models. Width and depth refer to the size of the transformer       model. We use the Karras sampler for our base and upsampler
backbone.                                                          models, but not for GLIDE.

       Model         Width      Depth    LR            # Params                         Model              V100 seconds
   Base (40M)        512         12      1e-4      40,466,956                        GLIDE                    46.28
   Base (300M)       1024        24      7e-5      311,778,316                   Upsampler (40M)              12.58
    Base (1B)        2048        24      5e-5     1,244,311,564                    Base (40M)                  3.35
    Upsampler         512        12      1e-4       40,470,540                     Base (300M)                12.78
                                                                                    Base (1B)                 28.67


Table 3. Sampling hyperparameters for figures and CLIP R-
Precision evaluations.                                             rotations to each point cloud, and we add Gaussian noise to
                                                                   the points with standard deviation sampled from U [0, 0.01].
             Hyperparameter       Base    Upsampler                To compute P-FID, we extract features for each point cloud
                 Timesteps         64            64                from the layer before the final ReLU activation. To compute
               Guidance scale      3.0           3.0               P-IS, we use the predicted class probabilities for the 40
                   Schurn           3             0                classes from ModelNet40. We note that our generative
                   σmin           1e-3          1e-3
                   σmax           120           160                models are trained on a dataset which only has P-IS 12.95,
                                                                   so our best reported P-IS score of ∼ 13 is near the expected
                                                                   upper bound.

A. Hyperparameters                                                 C. Mesh Extraction
We train all of our diffusion models with batch size 64 for        To convert point clouds into meshes, we train a model which
1,300,000 iterations. In Table 2, we enumerate the training        predicts SDFs from point clouds and apply marching cubes
hyperparameters that were varied across model sizes. We            to the resulting SDFs. We parametrize our SDF model as
train all of our models with 1024 diffusion timesteps. For         an encoder-decoder Transformer. First, an 8-layer encoder
our upsampler model, we use the linear noise schedule from         processes the input point cloud as an unordered sequence,
Ho et al. (2020), and for our base models, we use the cosine       producing a sequence of hidden representations. Then, a
noise schedule proposed by Nichol & Dhariwal (2021).               4-layer cross-attention decoder takes 3D coordinates and
For P-FID and P-IS evaluations, we produce 10K samples             the sequence of latent vectors, and predicts an SDF value.
using stochastic DDPM with the full noise schedule. For            Each input query point is processed independently, allowing
CLIP R-Precision and figures in the paper, we use 64 steps         for efficient batching. Using more layers in the encoder and
(128 function evaluations) of the Heun sampler from Karras         fewer in the decoder allows us to amortize the encoding cost
et al. (2022) for both the base and upsampler models. Table        across many query points.
3 enumerates the hyperparameters used for Heun sampling.           We train our SDF regression model on a subset of 2.4 mil-
When sampling from GLIDE, we use 150 diffusion steps for           lion manifold meshes from our dataset, and add Gaussian
the base model, and 50 diffusion steps for the upsampling          noise with σ = 0.005 to the point clouds as data augmenta-
model. We report sampling time for each component of our           tion. We train the model fθ (x) to predict the SDF y with a
stack in Table 4.                                                  weighted L1 objective:

B. P-FID and P-IS Metrics
                                                                                 (
                                                                                     1 · ||fθ (x) − y||1     fθ (x) > y
To evaluate P-FID and P-IS, we train a PointNet++ model                              4 · ||fθ (x) − y||1     fθ (x) ≤ y
on ModelNet40 (Wu et al., 2015) using an open source im-
plementation.1 We modify the baseline model in several             Here, we define the SDF such that points outside of the sur-
ways. First, we double the width of the model, resulting in        face have negative sign. Therefore, in the face of uncertainty,
roughly 16 million parameters. Next, we apply some addi-           the model is encouraged predict that points are inside the
tional data augmentations to make the model more robust to         surface. We found this to be helpful in initial experiments,
out-of-distribution samples. In particular, we apply random        likely because it helps prevent the resulting meshes from
  1
                                                                   effectively ignoring thin or noisy parts of the point cloud.
    https://github.com/yanx27/Pointnet_
Pointnet2_pytorch                                                  When producing meshes for evaluations, we use a grid size

## Page 13

Point·E: A System for Generating 3D Point Clouds from Complex Prompts




Figure 7. Examples of point clouds (left) and corresponding ex-   Figure 8. Examples of point clouds reconstructed from DALL·2
tracted meshes (right). We find that our method often produces    generations. The top image was produced using the prompt “a
smooth meshes and removes outliers (middle row), but can some-    3d rendering of an avocado chair, chair imitating an avocado, full
times miss thin/sparse parts of objects (bottom row).             view, white background”. The middle image was produced using
                                                                  the prompt “a simple full view of a 3d rendering of a corgi in front
                                                                  of a white background”. The bottom image is the same as the
of 128 × 128 × 128, resulting in 1283 queries to the SDF
                                                                  middle image, but with an additional white border.
model. In Figure 7, we show examples of input point clouds
and corresponding output meshes from our model. We
observe that our method works well in many cases, but             E. Pure Text-Conditional Generation
sometimes fails to capture thin or sparse parts of a point        In Section 5.1, we train a pure text-conditional point cloud
cloud.                                                            model without an additional image generation step. While
                                                                  we find that this model performs worse on evaluations than
D. Conditioning on DALL·E 2 Samples                               our full system, it still achieves non-trivial results. In this
                                                                  section, we explore the capabilities and limitations of this
In our main experiments, we use a specialized text-to-image       model.
model to produce in-distribution conditioning images for
our point cloud models. In this section, we explore what          In Figure 9, we show examples where our text-conditional
happens if we use renders from a pre-existing text-to-image       model is able to produce point clouds matching the pro-
model, DALL·E 2.                                                  vided text prompt. Notably, these examples include simple
                                                                  prompts that describe single objects. In Figure 10, we show
In Figure 8, we present three image-to-3D examples where          examples where this model struggles with prompts that com-
the conditioning images are generated by DALL·E 2. We             bine multiple concepts.
find that DALL·E 2 tends to include shadows under objects,
and our point cloud model interprets these as a dark ground       Finally, we expect that this model has inherited biases from
plane. We also find that our point cloud model can misinter-      our 3D dataset. We present one possible example of this in
pret shapes from the generated images when the objects take       Figure 11, wherein the model produces longer and narrower
up too much of the image. In these cases, adding a border         objects for the prompt “a woman” than for the prompt “a
around the generated images can improve the reconstructed         man” when using a fixed diffusion noise seed.
shapes.

## Page 14

Point·E: A System for Generating 3D Point Clouds from Complex Prompts




                                                                 (a) Prompt: “a small red cube is sitting on top of a large blue
                                                                 cube. red on top, blue on bottom”




           “a motorbike”                  “a dog”




                                                                         (b) Prompt: “a corgi wearing a red santa hat”
                                                                Figure 10. Sample grids where our small, pure text-conditional
                                                                model fails to understand complex prompts.




           “a desk lamp”                 “a guitar”




                                                                                      (a) Prompt: “a man”

           “an ambulance”            “a laptop computer”



Figure 9. Selected point clouds generated by our pure text-
conditional 40M parameter point cloud diffusion model.




                                                                                    (b) Prompt: “a woman”
                                                                Figure 11. Sample grids from our pure text-conditional 40M pa-
                                                                rameter model. Samples in the top grid use the same noise seed as
                                                                the corresponding samples in the bottom grid.
