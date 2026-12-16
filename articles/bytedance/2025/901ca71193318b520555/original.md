# Diffusion Adversarial Post-Training for One-Step Video Generation

Source: https://arxiv.org/pdf/2501.08316

## Page 1

Diffusion Adversarial Post-Training for One-Step Video Generation


                                                        Shanchuan Lin 1 Xin Xia 1 Yuxi Ren 1 Ceyuang Yang 1 Xuefeng Xiao 1 Lu Jiang 1


                                                                Abstract                                     challenges. It deviates from the fundamental principle of
                                             The diffusion models are widely used for image                  diffusion models, which rely on iterative denoising steps to
                                             and video generation, but their iterative genera-               uncover the data distribution. While previous research has
                                             tion process is slow and expansive. While ex-                   demonstrated notable advancements for generating images
                                                                                                             in a single step with promising results (Ren et al., 2024; Yin




arXiv:2501.08316v3 [cs.CV] 1 Oct 2025
                                             isting distillation approaches have demonstrated
                                             the potential for one-step generation in the image              et al., 2024a; Sauer et al., 2025; Lin et al., 2024), producing
                                             domain, they still suffer from significant quality              high-quality images in one step remains challenging, partic-
                                             degradation. In this work, we propose Adver-                    ularly in achieving fine-grained details, minimizing artifacts,
                                             sarial Post-Training (APT) against real data fol-               and preserving the structural integrity.
                                             lowing diffusion pre-training for one-step video                Accelerated video generation, however, has seen limited
                                             generation. To improve the training stability and               progress in the literature. Early efforts utilizing generative
                                             quality, we introduce several improvements to                   adversarial networks (GANs) (Goodfellow et al., 2014), e.g.,
                                             the model architecture and training procedures,                 StyleGAN-V (Skorokhodov et al., 2021) can only generate
                                             along with an approximated R1 regularization ob-                domain-specific data with poor quality in modern standards.
                                             jective. Empirically, our experiments show that                 With the rise of diffusion methods, recent studies have be-
                                             our adversarial post-trained model can generate                 gun exploring the extension of image distillation techniques
                                             two-second, 1280×720, 24fps videos in real-time                 to video diffusion models. However, existing works have
                                             using a single forward evaluation step. Addition-               only explored distillation on small-scale and low-resolution
                                             ally, our model is capable of generating 1024px                 video models that only generate 512×512 videos for a total
                                             images in a single step, achieving quality com-                 of 16 frames (Lin & Yang, 2024; Zhai et al., 2024). A con-
                                             parable to state-of-the-art methods. Our project                current work (Yin et al., 2024b) has attempted distillation of
                                             page: https://seaweed-apt.com/                                  large-scale video models at 640×352 12fps. These methods
                                                                                                             still generally need 4 diffusion steps. Given the prohibitive
                                                                                                             computational cost associated with high-resolution video
                                        1. Introduction                                                      generation, e.g., generating just a few seconds of 1280×720
                                                                                                             24fps videos can take multiple minutes even on the state-
                                        The diffusion model (Ho et al., 2020; Song et al., 2020) has
                                                                                                             of-the-art GPUs like the H100, our work aims at generating
                                        become the de facto method for large-scale image and video
                                                                                                             high-resolution videos in a single step.
                                        generation. Reducing the generation cost is an important
                                        research area. Among the various methods, diffusion step             In this paper, we introduce a new approach for one-step
                                        distillation has emerged as an effective approach to reduce          image and video generation. Our method utilizes a pre-
                                        the inference cost. Generally, these methods start with a pre-       trained diffusion model, specifically the diffusion trans-
                                        trained diffusion model as a teacher that generates targets          former (DiT) (Peebles & Xie, 2023), as initialization, and
                                        through multiple diffusion inference steps. They then apply          continues training the DiT using the adversarial training
                                        knowledge distillation (Hinton, 2015) to train a student             objective against real data. It is important to notice the
                                        model that can replicate the teacher’s output using much             contrast to existing diffusion distillation methods, which
                                        fewer diffusion inference steps.                                     use a pre-trained diffusion model as a distillation teacher
                                                                                                             to generate the target. Instead, our method performs ad-
                                        One-step generation is often considered the pinnacle of dif-
                                                                                                             versarial training of the DiT directly on real data, using
                                        fusion step distillation, yet it presents the most significant
                                                                                                             the pre-trained diffusion model only for initialization. We
                                           1
                                             ByteDance Seed. Correspondence to: Shanchuan Lin <peter-        term this method Adversarial Post-Training or APT, as it
                                        lin@bytedance.com>.                                                  parallels supervised fine-tuning commonly performed dur-
                                                                                                             ing the post-training stage. Empirically, we observe that
                                        Proceedings of the 42 nd International Conference on Machine         APT provides two benefits. First, APT eliminates the sub-
                                        Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025
                                        by the author(s).                                                    stantial cost associated with pre-computing video samples

                                                                                                         1

## Page 2

Diffusion Adversarial Post-Training for One-Step Video Generation

from the diffusion teacher. Second, unlike diffusion distil-           On the other hand, distributional methods only aim to ap-
lation, where the quality is inherently constrained by the             proximate the same distribution of the diffusion teacher.
diffusion teacher, APT demonstrates the ability to surpass             Most existing methods are researched for image generation.
the teacher by a large margin in some evaluation criteria,             They have severe artifacts for one-step generation and still
in particular, improving realism, resolving exposure issues,           require multiple steps to obtain desirable results. Notably,
and enhancing fine details.                                            LADD (Sauer et al., 2024) and others (Kang et al., 2024;
                                                                       Luo et al., 2024b; Chen et al., 2024) use pre-generated
Direct adversarial training on diffusion models is highly un-
                                                                       teacher images as the adversarial target. Lightning (Lin
stable and prone to collapse, particularly in our case, where
                                                                       et al., 2024) and others (Ren et al., 2024; Kohler et al., 2024;
both the generator and discriminator are large transformer
                                                                       Wang et al., 2024a) learn the teacher trajectory with the
models containing billions of parameters. To tackle this
                                                                       adversarial objective in the loop. DMD (Yin et al., 2023)
issue, our method introduces several key designs to stabilize
                                                                       and others (Luo et al., 2024a) apply score distillation (Wang
training. It incorporates a generator initialized through deter-
                                                                       et al., 2023b) from the teacher model. The above methods
ministic distillation and introduces several enhancements to
                                                                       set the teacher as the upper bound for quality. DMD2 (Yin
the discriminator, including transformer-based architectural
                                                                       et al., 2024a) and others (Sauer et al., 2025; Chadebec et al.,
changes, a discriminator ensemble across timesteps, and an
                                                                       2024) apply both adversarial against real data and score
approximated R1 regularization loss to stabilize training.
                                                                       distillation from the teacher model. The closest to our work
By virtue of APT, we have trained what may be one of the               is UFO-Gen (Xu et al., 2023b) which also only applies
largest GAN ever reported to date (∼16B), capable of gener-            adversarial training on real data. However, its discrimina-
ating both images and videos with a single forward evalua-             tor adopts the DiffusionGAN (Wang et al., 2022) approach
tion. Our experiments demonstrate that our model achieves              which takes the corrupted data as input. Our method feeds
overall performance comparable to state-of-the-art one-step            the discriminator with real, uncorrupted data. Hence, our ap-
image generation methods. More importantly, to the best                proach follows the standard adversarial training as in GAN
of our knowledge, our model is the first to demonstrate                more closely. Additionally, UFO-Gen’s image generator and
high-resolution video generation in a single step (1280×720            discriminator are convolutional models under 1B parame-
24fps), surpassing the previous state-of-the-art, which gen-           ters, while ours are transformer models with 8B parameters
erates 512×512 or 640×352 up to 12fps videos in four                   and generate both image and video.
steps. On a H100 GPU, our model can generate a two-
second 1280×720 24fps video latent using a single step in              One-Step Video Generation. One-step video generation
two seconds. On 8×H100 GPUs with parallelization, the                  works may trace back to the use of generative adversarial
entire pipeline with text encoder and latent decoder runs in           networks (Skorokhodov et al., 2021; Clark et al., 2019; Tian
real-time.                                                             et al., 2021; Yu et al., 2022b). They can generate up to
                                                                       1024px resolution videos but are trained only on domain-
                                                                       restricted data, e.g., talking head videos, and the quality is
2. Related Works                                                       poor by modern standards. More recently, some distilla-
Accelerating Diffusion Models. Diffusion step distilla-                tion works (Lin & Yang, 2024; Wang et al., 2024b; Zhai
tion is a common and effective approach to accelerate diffu-           et al., 2024) have attempted to distill small-scale and low-
sion models. Existing methods address this problem using               resolution video models, i.e., AnimateDiff (Guo et al., 2024)
either deterministic or distributional methods.                        and ModelScope (Wang et al., 2023a). These models only
                                                                       generate low-resolution 256px or 512px videos of 16 frames
Deterministic methods exploit the fact that diffusion models           and have substantial quality degradation for one-step gener-
learn a deterministic probability flow with exact noise-to-            ation. For image-to-video generation (I2V), SF-V (Zhang
sample mappings and aim to predict the exact teacher output            et al., 2024) and OSV (Mao et al., 2024) explore one-step
using fewer steps. Prior works include progressive distilla-           generation of 1024×576 14 frames videos. For text-to-video
tion (Salimans & Ho, 2022), consistency distillation (Song             (T2V) generation, a concurrent work (Yin et al., 2024b) has
et al., 2023; Song & Dhariwal, 2024; Lu & Song, 2024;                  demonstrated the generation of 640×352 12fps videos in
Luo et al., 2023a;b), and rectified flow (Liu et al., 2023a;b;         four steps. To the best of our knowledge, our work is the
Yan et al., 2024). Deterministic methods are easy to train             first to demonstrate one-step T2V generation of 1280×720
using simple regression loss, but the results of few-step gen-         24fps videos with a duration of 2 seconds (49 frames).
eration are very blurry, due to optimization inaccuracy and
reduced Lipschitz constant in the student model (Lin et al.,           Stable Adversarial Training. R1 regularization (Roth
2024). For large-scale text-to-image generation, determinis-           et al., 2017) has been shown effective for GAN convergence
tic methods generally require more steps, e.g., eight steps,           (Mescheder et al., 2018). It has been used by many prior
to generate desirable samples (Luo et al., 2023a;b).                   GANs to improve performance (Karras et al., 2018; 2019;
                                                                       2021; Kang et al., 2023; Brock et al., 2019; Huang et al.,

                                                                   2

## Page 3

Diffusion Adversarial Post-Training for One-Step Video Generation

2024a). However, many recent distillation works have ei-
ther completely not used R1 or only used it for parts of the                                                            Linear
                                                                                                                    LayerNorm
discriminator network. This is likely due to its higher-order                                                           Concat

gradient computation is computationally expensive and is
                                                                                                                                  MLP
not supported by modern deep learning software stacks, i.e.,                                                     Cross Attention

FSDP (Zhao et al., 2023), gradient checkpointing (Chen                                                          Layer 36




et al., 2016), and FlashAttention (Dao et al., 2022; Dao,                                                                         MLP                        MLP


2023; Shah et al., 2024). Our paper proposes an approxima-                                                       Cross Attention                                     +

                                                                                                                Layer 26                                           Linear
tion method to address this issue and we find our approxi-                                                                                                         GeLU

mated R1 loss is critical for preventing training collapse.                                                                       MLP                              Linear

                                                                                                                 Cross Attention                                   Norm

                                                                                                                Layer 16



3. Method                                                                       Generator
                                                                               Transformer
                                                                                                       Discriminator
                                                                                                       Transformer
                                                                                                                                        Cross Attention
                                                                                                                                                                     +

                                                                                                                                                                   Proj O

                                                                                 (36 Layers)               (36 Layers)                               Attention
Our objective is to convert a text-to-video diffusion model                                                                                               QK RMSNorm

to a one-step generator. We achieve this by fine-tuning the                    Initialized from          Initialized from                  Proj V         Proj K   Proj Q
                                                                              consistency model         diffusion model                     Pre-RMSNorm            Emb
diffusion model with the generative adversarial objective
against real data. We refer to this process as Adversarial
                                                                             Noise     T    Text       v to x       t      Text
Post-Training or APT, due to its resemblance to supervised
fine-tuning in the conventional post-training stage.                   Figure 1: Architecture overview. Both the generator and
                                                                       the discriminator backbone share the diffusion transformer
3.1. Overview                                                          architecture (blue). We add additional output heads on the
We build our method on a pre-trained text-to-video diffusion           discriminator network to produce the scalar logit (green).
model (Seawead et al., 2025) capable of generating both                36 layers of transformer blocks, amounting to a total of 8
images and videos through T diffusion steps. The training              billion parameters.
follows adversarial optimization that alternates through a
min-max game. The discriminator D classifies real samples
                                                                       3.2. Generator
from generated ones, maximizing −LD , while the genera-
tor G aims to generate samples that fool the discriminator,            We find direct adversarial training on the diffusion model
minimizing LG . Formerly, we have:                                     leads to collapse. To tackle this, we first employ consistency
                                                                   distillation (Song et al., 2023; Song & Dhariwal, 2024)
  LD = E             fD (D(x, c)) + E fG (D(G(z, c), c)) , (1)
       x,c∼T                       z∼N                                 with mean squared error loss. The model is distilled with
                                   c∼T
                                                                     a constant classifier-free guidance (Ho & Salimans, 2021)
  LG = E         gG (D(G(z, c), c)) ,                        (2)
       z∼N                                                             scale of 7.5 and a fixed negative prompt.
       c∼T
                                                                       Let Ĝ denote the distilled model. Given noise sample z and
 where N denotes the standard Gaussian distribution, and               text condition c, the model Ĝ predicts the velocity field v̂,
T represents the training data comprising a paired latent              which can be converted to sample prediction x̂:
sample x and text condition c. The latent and noise sam-
                            ′   ′  ′  ′
ples are of size x, z ∈ Rt ×h ×w ×c , where t′ , h′ , w′ ,                                             v̂ = Ĝ(z, c, T ),                                                   (3)
c′ represent the dimensions of time, height, width, and                                                x̂ = z − v̂.                                                         (4)
channel. The functions fD , fG , and gG are the output
functions. Here, we use the simple non-saturating vari-                Although the generated sample x̂ is very blurry, Ĝ pro-
ant (Goodfellow et al., 2014): fD (x) = gG (x) = log σ(x)              vides an effective initialization for the subsequent adversar-
and fG (x) = log(1 − σ(x)), where σ(x) is the sigmoid                  ial training. Therefore, we initialize our generator G with
function.                                                              the weights of Ĝ, defined as:

Figure 1 illustrates the overall architecture. Both the gen-                                      G(z, c) := z − Ĝ(z, c, T ).                                              (5)
erator and the discriminator backbone use the diffusion                For the subsequent training, we primarily focus on one-step
model architecture but are initialized with different strate-          generation capability and always feed the final timestep T
gies which will be discussed later in this section. Concretely,        to the underlying model.
our diffusion model uses the MMDiT architecture (Esser
et al., 2024) and is trained with the flow-matching objective
                                                                       3.3. Discriminator
(Lipman et al., 2023) over a mixture of images and videos
at their native resolutions (Dehghani et al., 2024) in the             The discriminator is trained to produce a logit that effec-
latent space (Rombach et al., 2021). The model comprises               tively distinguishes between real samples x and generated

                                                                   3

## Page 4

Diffusion Adversarial Post-Training for One-Step Video Generation

samples x̂. In this subsection, we discuss several effective          is an effective technique in facilitating the convergence of
designs that contribute to stable training and quality im-            adversarial training. It penalizes the discriminator gradient
provement. Refer to the detailed results presented in our             ▽x on real data x, preventing the adversarial training from
ablation studies.                                                     deviating from the Nash-equilibrium:
First, following prior works (Lin et al., 2024; Lin & Yang,                                  LR1 = ∥▽x D(x, c)∥22 .             (8)
2024; Xu et al., 2023a; Sauer et al., 2024), we initialize
the discriminator backbone using the pre-trained diffusion            Training with R1 requires higher-order gradient computa-
network and let it operate directly in the latent space. There-       tion. The first backward computes the discriminator gradient
fore, the discriminator backbone also comprises 36 layers             on input ▽x as the R1 loss. The second backward computes
of transformer blocks and 8 billion parameters. We find               the gradient of the R1 loss regarding the discriminator pa-
that training all parameters without freezing improves the            rameter for the discriminator updates. However, PyTorch
quality. Additionally, we find that initializing it with the          FSDP (Zhao et al., 2023), gradient checkpointing (Chen
original diffusion model weights, as opposed to the distilled         et al., 2016), FlashAttention (Dao et al., 2022; Dao, 2023;
model weights used by the generator, yields better results.           Shah et al., 2024), and other fused operators (Nvidia-Apex)
                                                                      do not support higher-order gradient computation or double
Second, we modify the diffusion transformer architecture              backward at the time of writing, preventing the use of R1 in
to produce logits. Specifically, we introduce new cross-              large-scale transformer models.
attention-only transformer blocks at the 16th, 26th, and
36th layers of the transformer backbone. Each block uses              We propose an approximated R1 loss, written as:
a single learnable token as the query to cross-attend to all
                                                                                LaR1 = ∥D(x, c) − D(N (x, σI), c)∥22 .          (9)
the visual tokens from the backbone as the key and value,
producing a single token output. These tokens are then                Specifically, we perturb the real data with Gaussian noise of
channel-concatenated, normalized, and projected to yield a            small variance σ. The loss encourages the discriminator’s
single scalar logit output. We find that using features from          predictions to be close between the real data and its pertur-
multiple layers enhances the structure and composition of             bation, thereby reducing the discriminator gradient on real
the generated samples.                                                data and achieving a consistent objective as the original R1
Third, we directly provide the discriminator the raw sample           regularization. Thus, the final discriminator loss LD is:
x, x̂ without any noise corruptions. This avoids the introduc-                                             
                                                                       LD = E fD (D(x, c)) + E fG (D(G(z, c), c))
                                                                                                                                 
tion of artifacts to our generated samples. However, since                    x,c∼T                       z∼N
                                                                                                          c∼T
our discriminator backbone is initialized from the diffusion
                                                                                            ∥D(x, c) − D(N (x, σI), c)∥22 .
                                                                                                                        
                                                                           +λ     E                                            (10)
model, and the diffusion pre-training objective at t = 0 is                     x,c∼T
not meaningful, we find using t = 0 for our discriminator
leads to collapse. Therefore, we propose to use an ensemble           In our experiments, we use λ = 100, σ = 0.01 for images
of different timestep values as input. Specifically, let D̂           and σ = 0.1 for videos. The approximated R1 is applied on
denote the underlying discriminator model, we define the              every discriminator step.
D(x, c) in Equation (2) as:
                                                                    3.5. Training Details
          D(x, c) :=         E         D̂(x, t, c) ,       (6)
                      t∼shift(U (0,T ),s)                             We first train the model on only 1024px images. We use
where t is sampled uniformly from the interval [0, T ] and            128∼256 H100 GPUs with a batch size of 9062. The learn-
then shifted by transformation function:                              ing rate is 5e−6 for both the generator and the discriminator.
                                  s×t                                 We find the model adapts quickly. We use an Exponential
              shift(t, s) :=                 .          (7)           Moving Average (EMA) decay rate of 0.995 and adopt the
                             1 + (s − 1) × t
                                                                      EMA checkpoint after 350 updates on the generator before
The shifting factor s is a hyperparameter determined by the           the quality starts to degrade.
latent dimension t′ , h′ , and w′ . We use s = 1 for images
and s = 12 for videos for our experiment. For efficiency,             We then train the model on only 1280×720 24fps videos.
we sample a single t per training sample x to compute                 The videos are clipped to 2 seconds. The generator is initial-
Equation (6).                                                         ized from the image EMA checkpoint. The discriminator is
                                                                      re-initialized from the diffusion weights. We use 1024 H100
                                                                      GPUs with gradient accumulation to reach a batch size of
3.4. Regularized Discriminator
                                                                      2048. We lower the learning rate to 3e−6 for stability and
Our discriminator, comprising billions of parameters, is              train it for 300 updates. We find that the one-step model can
prone to collapse. Ensuring stable training is therefore cru-         also perform zero-shot two-step inference with improved
cial to our problem. The R1 regularization (Roth et al., 2017)        details, but more steps lead to artifacts.

                                                                  4

## Page 5

Diffusion Adversarial Post-Training for One-Step Video Generation

Diffusion       APT             Diffusion      APT                    structural integrity.
                                                                      For video generation, Figure 4 compares our APT one-step
                                                                      and two-step results with the original diffusion’s 25-step
                                                                      results. Both the good and the bad cases of the APT method
                                                                      are displayed. For good cases, APT improves details and
                                                                      realism. The one- or two-step APT models still perform
Figure 2: Our 1-step APT model can sometimes generate                 worse in terms of structural integrity and text alignment
more realistic tones and better details compared to 25-step           compared to 25-step diffusion. Videos are in supplementary
diffusion with CFG.                                                   materials.

RMSProp optimizer is used with α = 0.9, which is equiva-              4.2. User Study
lent to Adam (Kingma & Ba, 2014) with β1 = 0, β2 = 0.9                Evaluation Protocol. We conduct a series of user stud-
with reduced memory consumption. We do not use weight                 ies with respect to three criteria: visual fidelity, structural
decay or gradient clipping. The entire training is conducted          integrity, and text alignment. Specifically, visual fidelity
in BF16 mixed precision. We use the same datasets as the              accounts for texture, details, color, exposure, and realism;
original diffusion model.                                             structural integrity focuses on the structural correctness of
                                                                      the objects and body parts; text alignment measures close-
4. Experimental Results                                               ness to the conditional prompts. Human raters are shown
                                                                      pairs of samples generated by different models and asked
This section empirically verifies the proposed Adversarial            to choose their preferences regarding each criterion or to
Post-Training (APT) method. Section 4.1 provides a qualita-           indicate no preference if a decision cannot be made.
tive comparison of our method against other one-step image
generation baselines and an analysis of the characteristics of        Afterward, the preference score is calculated as (G −
the results generated by our approach. Section 4.2 presents           B)/(G + S + B), where G denotes the number of good
several user studies that quantitatively assess our method.           samples preferred, B denotes the number of bad samples
More results are in supplementary materials.                          not preferred, and S denotes the number of similar samples
                                                                      without preference. Thus, a score of 0% represents equal
Baseline. For comparison with one-step image genera-                  preference between the two models. +100% represents the
tion methods, we select FLUX-Schnell (FLUX-Schnell),                  model is preferred over all evaluated samples, and vice versa
SD3.5-Turbo (Sauer et al., 2024), SDXL-DMD2 (Yin et al.,              for −100%.
2024a), SDXL-Hyper (Ren et al., 2024), SDXL-Lightning
                                                                      For image evaluation, we follow the evaluation protocol
(Lin et al., 2024), SDXL-Nitro (Chen et al., 2024), and
                                                                      in previous diffusion distillation works (Sauer et al., 2024;
SDXL-Turbo (Sauer et al., 2025) as the comparison base-
                                                                      2025) and generate samples using 300 randomly selected
lines. These models are selected because they are either the
                                                                      prompts from PartiPrompt (Yu et al., 2022a) and DrawBench
latest research publications or commonly available open-
                                                                      (Saharia et al., 2022). We generate 3 images per prompt.
source distilled models. We also compare their original
                                                                      For video evaluation, we generate one video per 96 custom
diffusion models, i.e., FLUX (FLUX), SD3 (Esser et al.,
                                                                      prompts. We have 3 raters to evaluate each comparison pair.
2024), and SDXL (Podell et al., 2023), against ours in 25
                                                                      The entire user study takes 50,328 sample comparisons.
Euler steps. We use the default classifier-free guidance
(CFG) (Ho & Salimans, 2021) setting of each model as con-             Additionally, following the previous works (Lin et al., 2024;
figured in diffusers (von Platen et al., 2022), while ours uses       Sauer et al., 2024; 2025), we also report the FID (Heusel
CFG 7.5. All models are 1024px, except SDXL-Turbo is                  et al., 2017), PFID (Lin et al., 2024), and CLIP (Radford
512px.                                                                et al., 2021) metrics on COCO dataset (Lin et al., 2014).
                                                                      Note that we find these automatic metrics to be less ac-
4.1. Qualitative Evaluation                                           curate than user studies for assessing the model’s actual
                                                                      performance. We provide the results and discussion in
For image generation, we first compare our APT’s one step             Section A. We also provide video quantitative metrics on
with our original diffusion model’s 25 steps in Figure 2.             VBench (Huang et al., 2024b) in Section B.
We observe that the diffusion model with CFG often gen-
erates over-exposed images, rendering the images appear
synthetic. In comparison, the APT model tends to generate             Image Generation: One-Step v.s. 25-Step. We first com-
images with a more realistic tone. Figure 3 further compares          pare all one-step model against their corresponding original
our method with other one-step image generation methods.              diffusion model in 25 steps in Table 1. The table shows
Our method shows advantages in preserving details and                 that all existing one-step methods have degradation in all

                                                                  5

## Page 6

Diffusion Adversarial Post-Training for One-Step Video Generation


 Ours                     FLUX                        SD3.5                  SDXL
 Diffusion APT            Dev           Schnell       Diffusion Turbo        Diffusion DMD2       Hyper      Lightning Nitro
 25 Steps 1 Step          25 Steps      1 Step        25 Steps 1 Step        25 Steps 1 Step      1 Step     1 Step    1 Step




(a) A frustrated child.




(b) The city of London.




(c) A close-up of the eyes of an owl.
Figure 3: Image generation comparison across methods and models. We show results of 1-step generation and the
corresponding diffusion model 25-step generation. Our method is significantly better in image details and is among the best
in structural integrity. More results are in ??.


 Diffusion                                        Adversarial Post-Trained
 25 Steps (50NFE)                                 2 Steps (2NFE)                         1 Step (1NFE)




(a) Good case: Adversarial post-training enhances details and realism. A Western princess, with sunlight shining through the leaves
on her face, facial close-up.




(b) Average case: Adversarial post-training can produce the scene but with degradation in structure and text alignment.
First-person perspective, the camera passes through a classroom entering the school playground.




(c) Failure case: Adversarial post-training can fail at some prompts. A terracotta warrior holds a white paper in one hand, and the
paper flutters in the wind. The background is a museum.

Figure 4: Video generation results. Adversarial post-training can improve visual fidelity, i.e., details and realism, but
few-step generation still has degradation in structure and text alignment. More full videos are provided in ??.


                                                                    6

## Page 7

Diffusion Adversarial Post-Training for One-Step Video Generation

Table 1: One-step image generation compared to their cor-              Table 3: Comparison of other base diffusion models with
responding original diffusion models in 25 steps.                      our base model for image generation. All models are evalu-
                                                                       ated using 25 steps. Since our model is designed to handle
Image One-Step v.s. Diffusion      Visual Structural    Text
1 Step v.s. 25 Steps              Fidelity Integrity    Align          both video and image generation, its image generation per-
                                                                       formance is slightly inferior to FLUX and SD3.5.
FLUX-Schnell                       -36.6%     -24.4% -2.8%
SD3.5-Large-Turbo                  -94.4%     -30.1% -20.4%            Image Ours v.s. Others                 Visual Structural   Text
SDXL-DMD2                           -9.3%     -16.8% -4.6%             25 Steps                              Fidelity Integrity   Align
SDXL-Hyper                          -8.8%     -12.3% -2.1%
SDXL-Lightning                      -7.7%     -15.1% -17.4%            FLUX                                  -41.4%     -32.9% -18.9%
SDXL-Nitro-Realism                 -21.6%     -22.7% -5.6%             SD3.5-Large                           -36.2%     -25.6% -14.2%
SDXL-Turbo                         -80.1%     -14.9% -1.2%             SDXL                                  +12.1%      +1.2% +0.2%

APT (Ours)                        +37.2%      -13.1%    -8.1%
                                                                       Table 4: Comparison of one-step (and two-step) video gen-
Table 2: Comparison to the state-of-the-art one-step image             eration with the original 25-step diffusion models.
generation. Both absolute and relative preference scores
(adjusted for base model performance) are presented. The               Video                                   Visual Structural Text
                                                                                                     Steps
                                                                       1 and 2 Steps v.s. 25 Steps            Fidelity Integrity Align
methods are sorted by average preference.
                                                                                                       2      +32.3%     -31.3% -9.4%
Image Ours v.s. Others       Visual Structural Text                    APT (Ours)
                                                     Average                                           1      +10.4%     -38.5% -8.3%
1 Step                      Fidelity Integrity Align
Absolute
FLUX-Schnell                +35.7%    -21.5% -28.1% -4.6%
SDXL-DMD2                   +34.7%    +10.3% -11.8% +11.1%             performance comparable to the state-of-the-art in one-step
SDXL-Nitro-Realism          +24.6%    +16.7% -4.9% +12.1%
SDXL-Hyper                  +43.6%     +4.1% -6.7% +13.7%              image generation. On average, it ranks second in absolute
SDXL-Lightning              +34.1%    +14.1% +11.4% +19.9%             preference, trailing FLUX-Schnell, and ranks first in relative
SDXL-Turbo                  +68.9%    +14.9% -7.9% +25.3%              preference. Compared to the baseline methods, our model is
SD3.5-Large-Turbo           +97.8%     +7.7% -16.7% +29.6%             preferred for its visual fidelity and structural integrity but is
Relative                                                               less preferred in text alignment. The weaker text alignment
SDXL-DMD2                   +22.6%     +9.1% -12.0% +6.6%              is a limitation of the APT method. Further discussion on
SDXL-Nitro-Realism          +12.5%    +15.5% -5.1% +7.6%               the causes can be found in Section 5.5.
SDXL-Hyper                  +31.5%     +2.9% -6.9% +9.2%
SDXL-Lightning              +22.0%    +12.9% +11.2% +15.4%             The relative preference score is introduced to reduce the
SDXL-Turbo                  +56.8%    +13.7% -8.1% +20.8%              bias that a strong base model can unfairly influence the eval-
FLUX-Schnell                +77.1%    +11.4% -9.2% +26.4%
                                                                       uation of the one-step acceleration method. Thus we report
SD3.5-Large-Turbo          +134.0%    +33.3% -2.5% +54.9%
                                                                       the base model rates in Table 3. Because our base model
                                                                       handles both video and image generation, uses different
                                                                       training data, and has not undergone human-preference tun-
three criteria. In terms of structural integrity, our method
                                                                       ing, our diffusion model is weaker compared to FLUX and
has degradation but is less than almost all existing methods
                                                                       SD3.5. We highlight these differences in the base model for
except for SDXL-Hyper. Our method is weaker in text align-
                                                                       interpreting the comparison of one-step image generation in
ment but is still mid-tier. It is worth noting that our model is
                                                                       Table 2.
the only one to achieve a more favorable evaluation criterion
(visual fidelity), aligning with our qualitative observation
that APT enhances details and realism. The improvement                 One-step Video Generation. Table 4 compares the one-
over the original diffusion model can be attributed to our             step and two-step video generation results compared to the
method’s approach, which forgoes using the diffusion model             original diffusion baseline using 25 steps. The trend is simi-
as a teacher and instead performs direct adversarial training          lar to the image performance, where our model outperforms
on real data. More discussions are provided in Section 5.3.            the original diffusion model in visual fidelity, but has degra-
                                                                       dation in structural integrity and text alignment. Despite
One-Step Image Generation: Comparison to the State-
                                                                       the degradation, the videos generated in one step maintain
of-the-Art. In Table 2, we compare our one-step gen-
                                                                       decent quality at 1280×720 resolution. We refer readers to
eration to the state-of-the-art one-step image generation
                                                                       view the videos on our website. The degradation in struc-
models. We show both the absolute preference score and
                                                                       tural integrity appears to be more severe in videos compared
the adjusted relative change based on their corresponding
                                                                       to images since it now involves motions. Our work is a
diffusion model baseline, which will be described later.
                                                                       preliminary proof of concept. We emphasize the need for
The results in Table 2 demonstrate that our method achieves            further research to advance one-step video generation.

                                                                   7

## Page 8

Diffusion Adversarial Post-Training for One-Step Video Generation

5. Ablation Study and Discussion                                     5.3. The Reason for Visual Improvement
5.1. The Effect of Approximated R1 Regularization                    We find our APT model mainly resolves the over-exposure
                                                                     and over-saturating tone issue resulting from CFG. We find
We find that the approximated R1 regularization is critical          APT can help the generator learn distributions closer to the
for maintaining stable training. Without this regularization,        real data. More discussions are in Section H.
training collapses rapidly. As shown in Figure 5, the black
curve represents the discriminator loss without regulariza-
                                                                     5.4. The Cause of Structural Degradation
tion, which quickly approaches zero compared to the green
curve that includes the regularization. When the discrimi-           We take the one-step image model and interpolate the input
nator loss approaches zero, the generator produces colored           noise z to generate latent traversal visualizations. We find
plates, as depicted on the right side of Figure 5.                   structural incorrectness often occurs during the smooth tran-
                                                                     sition between modes, where the diffusion model switches
                                                                     between modes more sharply. We hypothesize the generator
                                                                     being under-capacitated is one of the main causes of the
                                                                     degradation in structural integrity. More discussions are in
                                                                     Section I.
                                                                     Mode A               Transitioning       Mode B
Figure 5: Without approximated R1 regularization, the dis-
criminator loss reaches zero (black) and the training col-
lapses. With approximated R1 regularization, the discrimi-
nator loss does not reach zero (green).

5.2. Discriminator Design
We first experiment with using different depths of the pre-          Figure 8: One-step generator has limited capacity to make
trained diffusion model as our discriminator. Figure 6 shows         sharp switches between modes.
that a deeper discriminator leads to better image quality.
                                                                     5.5. Analysis of Text Alignment Degradation
 Half-Depth           Two-Third-Depth      Full-Depth
 Discriminator        Discriminator        Discriminator             Previous research has found CFG can force the generated
 Layer 14, 16, 18th   Layer 18, 22, 26th   Layer 16, 26, 36th        distribution to have even stronger text alignment than the
                                                                     real data distribution, i.e., samples looking canonical (Kar-
                                                                     ras et al., 2024; Lin & Yang, 2023). APT learns from the real
                                                                     distribution without CFG’s boosting effect. Our dataset has
                                                                     been re-captioned, so our APT model still has acceptable
                                                                     text alignment, though not as strong as CFG. Furthermore,
                                                                     the problem in Section 5.4 also has a negative impact on the
                                                                     alignment of the text. We have conducted additional experi-
Figure 6: A deeper discriminator that includes the full depth        ments and have provided more discussions in Section J.
of the pre-trained network leads to better quality.

We then verify the effectiveness of using multilayer features.       6. Conclusion and Limitations
Figure 7 shows that using multilayer features can improve            We propose Adversarial Post-Training (APT) for single-step
structural correctness.                                              generation of both image and video. Our method incorpo-
                                                                     rates several architectural enhancements and an approximate
 Last-Layer Discriminator       Multi-Layer Discriminator            R1 regularization, which are crucial for training stability.
 Layer 36th                     Layer 16, 26, 36th
                                                                     To the best of our knowledge, we present the first proof of
                                                                     concept for generating high-resolution videos (1280×720
                                                                     24fps) in a single step. However, we identify several limi-
                                                                     tations in the current approach. First, due to computational
                                                                     constraints, we were only able to train the model to gen-
                                                                     erate videos for up to two seconds. Second, the one-step
Figure 7: The multi-layer discriminator improves structural          generation still has degradation in structural integrity and
integrity.                                                           text alignment, which we aim to address in future works.

                                                                 8

## Page 9

Diffusion Adversarial Post-Training for One-Step Video Generation

Acknowledgment                                                        transformer for any aspect ratio and resolution. Advances
                                                                      in Neural Information Processing Systems, 36, 2024.
We thank Jiashi Li, Zuquan Song, and Junru Zheng for
managing the compute infrastructure. We thank Yanzuo Lu,            Esser, P., Kulal, S., Blattmann, A., Entezari, R.,
Meng Guo, Weiying Sun, Shanshan Liu and Yameng Li for                 Muller, J., Saini, H., Levi, Y., Lorenz, D., Sauer,
image evaluation. We thank Ruiqi Xia, Donglei Ji, Juntian             A., Boesel, F., Podell, D., Dockhorn, T., English,
Chen, and Songyan Yao for video evaluation.                           Z., Lacey, K., Goodwin, A., Marek, Y., and Rom-
                                                                      bach, R. Scaling rectified flow transformers for high-
                                                                      resolution image synthesis. ArXiv, abs/2403.03206,
Impact Statement
                                                                      2024. URL https://api.semanticscholar.
This paper presents work whose goal is to advance the field           org/CorpusID:268247980.
of Machine Learning. There are many potential societal
                                                                    FLUX. FLUX.1-dev. https://huggingface.co/
consequences of our work, none which we feel must be
                                                                      black-forest-labs/FLUX.1-dev.
specifically highlighted here.
                                                                    FLUX-Schnell.     FLUX.1-schnell. https:
References                                                            //huggingface.co/black-forest-labs/
                                                                      FLUX.1-schnell.
Brock, A., Donahue, J., and Simonyan, K. Large scale
  GAN training for high fidelity natural image synthesis. In        Goodfellow, I. J., Pouget-Abadie, J., Mirza, M.,
  International Conference on Learning Representations,              Xu, B., Warde-Farley, D., Ozair, S., Courville,
  2019. URL https://openreview.net/forum?                            A. C., and Bengio, Y.        Generative adversarial
  id=B1xsqj09Fm.                                                      nets.   In Neural Information Processing Systems,
                                                                      2014. URL https://api.semanticscholar.
Chadebec, C., Tasar, O., Benaroche, E., and Aubin, B. Flash           org/CorpusID:261560300.
  diffusion: Accelerating any conditional diffusion model
  for few steps image generation. ArXiv, abs/2406.02347,            Guo, Y., Yang, C., Rao, A., Liang, Z., Wang, Y., Qiao, Y.,
  2024. URL https://api.semanticscholar.                             Agrawala, M., Lin, D., and Dai, B. Animatediff: Animate
  org/CorpusID:270226425.                                            your personalized text-to-image diffusion models without
                                                                      specific tuning. International Conference on Learning
Chen, D.-Y., Bandyopadhyay, H., Zou, K., and Song,                   Representations, 2024.
  Y.-Z. Nitrofusion: High-fidelity single-step diffusion
                                                                    Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., and
  through dynamic adversarial training. arXiv preprint
                                                                      Hochreiter, S. Gans trained by a two time-scale update
  arXiv:2412.02030, 2024.
                                                                      rule converge to a local nash equilibrium. Advances in
Chen, T., Xu, B., Zhang, C., and Guestrin, C. Training deep           neural information processing systems, 30, 2017.
  nets with sublinear memory cost. ArXiv, abs/1604.06174,
                                                                    Hinton, G. Distilling the knowledge in a neural network.
  2016. URL https://api.semanticscholar.
                                                                      arXiv preprint arXiv:1503.02531, 2015.
  org/CorpusID:15865278.
                                                                    Ho, J. and Salimans, T. Classifier-free diffusion guidance.
Clark, A., Donahue, J., and Simonyan, K. Efficient video              In NeurIPS 2021 Workshop on Deep Generative Models
  generation on complex datasets. ArXiv, abs/1907.06571,              and Downstream Applications, 2021.
  2019. URL https://api.semanticscholar.
  org/CorpusID:196621560.                                           Ho, J., Jain, A., and Abbeel, P. Denoising diffusion proba-
                                                                      bilistic models. Advances in neural information process-
Dao, T. Flashattention-2: Faster attention with better paral-         ing systems, 33:6840–6851, 2020.
  lelism and work partitioning. ArXiv, abs/2307.08691,
  2023. URL https://api.semanticscholar.                            Huang, N., Gokaslan, A., Kuleshov, V., and Tompkin, J. The
  org/CorpusID:259936734.                                             GAN is dead; long live the GAN! a modern GAN base-
                                                                      line. In The Thirty-eighth Annual Conference on Neural
Dao, T., Fu, D., Ermon, S., Rudra, A., and Ré, C. Flashat-           Information Processing Systems, 2024a. URL https:
  tention: Fast and memory-efficient exact attention with            //openreview.net/forum?id=OrtN9hPP7V.
  io-awareness. Advances in Neural Information Process-
  ing Systems, 35:16344–16359, 2022.                                Huang, Z., He, Y., Yu, J., Zhang, F., Si, C., Jiang, Y., Zhang,
                                                                     Y., Wu, T., Jin, Q., Chanpaisit, N., et al. Vbench: Compre-
Dehghani, M., Mustafa, B., Djolonga, J., Heek, J., Minderer,          hensive benchmark suite for video generative models. In
  M., Caron, M., Steiner, A., Puigcerver, J., Geirhos, R.,            Proceedings of the IEEE/CVF Conference on Computer
  Alabdulmohsin, I. M., et al. Patch n’pack: Navit, a vision         Vision and Pattern Recognition, pp. 21807–21818, 2024b.

                                                                9

## Page 10

Diffusion Adversarial Post-Training for One-Step Video Generation

Kang, M., Zhu, J.-Y., Zhang, R., Park, J., Shechtman, E.,            Lin, S., Liu, B., Li, J., and Yang, X.         Com-
  Paris, S., and Park, T. Scaling up gans for text-to-image            mon diffusion noise schedules and sample steps are
  synthesis. In Proceedings of the IEEE Conference on                  flawed. 2024 IEEE/CVF Winter Conference on Appli-
  Computer Vision and Pattern Recognition (CVPR), 2023.                cations of Computer Vision (WACV), pp. 5392–5399,
                                                                       2023. URL https://api.semanticscholar.
Kang, M., Zhang, R., Barnes, C., Paris, S., Kwak, S., Park,            org/CorpusID:258714883.
  J., Shechtman, E., Zhu, J.-Y., and Park, T. Distilling
  Diffusion Models into Conditional GANs. In European                Lin, S., Wang, A., and Yang, X. Sdxl-lightning: Progressive
  Conference on Computer Vision (ECCV), 2024.                          adversarial diffusion distillation. ArXiv, abs/2402.13929,
                                                                       2024. URL https://api.semanticscholar.
Karras, T., Laine, S., and Aila, T. A style-based
                                                                       org/CorpusID:267770548.
  generator architecture for generative adversarial net-
  works. 2019 IEEE/CVF Conference on Computer Vi-                    Lin, T.-Y., Maire, M., Belongie, S. J., Hays, J., Perona, P.,
  sion and Pattern Recognition (CVPR), pp. 4396–4405,                  Ramanan, D., Dollár, P., and Zitnick, C. L. Microsoft
  2018. URL https://api.semanticscholar.                               coco: Common objects in context. In European Confer-
  org/CorpusID:54482423.                                               ence on Computer Vision, 2014. URL https://api.
Karras, T., Laine, S., Aittala, M., Hellsten, J., Lehtinen, J.,        semanticscholar.org/CorpusID:14113767.
  and Aila, T. Analyzing and improving the image quality             Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M., and
  of stylegan. 2020 IEEE/CVF Conference on Computer                    Le, M. Flow matching for generative modeling. In The
 Vision and Pattern Recognition (CVPR), pp. 8107–8116,                 Eleventh International Conference on Learning Repre-
  2019. URL https://api.semanticscholar.                               sentations, 2023.
  org/CorpusID:209202273.
                                                                     Liu, X., Gong, C., and qiang liu. Flow straight and
Karras, T., Aittala, M., Laine, S., Härkönen, E., Hellsten, J.,
                                                                       fast: Learning to generate and transfer data with rec-
  Lehtinen, J., and Aila, T. Alias-free generative adversar-
                                                                       tified flow. In The Eleventh International Conference
  ial networks. In Neural Information Processing Systems,
                                                                       on Learning Representations, 2023a. URL https:
  2021. URL https://api.semanticscholar.
                                                                       //openreview.net/forum?id=XVjTT1nw5z.
  org/CorpusID:235606261.
                                                                     Liu, X., Zhang, X., Ma, J., Peng, J., et al. Instaflow: One
Karras, T., Aittala, M., Kynkäänniemi, T., Lehtinen, J.,
                                                                       step is enough for high-quality diffusion-based text-to-
  Aila, T., and Laine, S. Guiding a diffusion model with
                                                                       image generation. In The Twelfth International Confer-
  a bad version of itself. In The Thirty-eighth Annual
                                                                       ence on Learning Representations, 2023b.
  Conference on Neural Information Processing Systems,
  2024. URL https://openreview.net/forum?                            Lu, C. and Song, Y.         Simplifying, stabilizing
  id=bg6fVPVs3s.                                                       and scaling continuous-time consistency mod-
Kingma, D. P. and Ba, J.        Adam: A method                         els. ArXiv, abs/2410.11081, 2024. URL https:
  for stochastic optimization. CoRR, abs/1412.6980,                    //api.semanticscholar.org/CorpusID:
  2014. URL https://api.semanticscholar.                               273350750.
  org/CorpusID:6628106.                                              Luo, S., Tan, Y., Huang, L., Li, J., and Zhao, H. Latent
Kohler, J., Pumarola, A., Schönfeld, E., Sanakoyeu,                   consistency models: Synthesizing high-resolution im-
  A., Sumbaly, R., Vajda, P., and Thabet, A. K.                        ages with few-step inference. ArXiv, abs/2310.04378,
  Imagine flash: Accelerating emu diffusion models                     2023a. URL https://api.semanticscholar.
  with backward distillation. ArXiv, abs/2405.05224,                   org/CorpusID:263831037.
  2024. URL https://api.semanticscholar.
                                                                     Luo, S., Tan, Y., Patil, S., Gu, D., von Platen, P., Pas-
  org/CorpusID:269626045.
                                                                       sos, A., Huang, L., Li, J., and Zhao, H. Lcm-lora:
Lin, S. and Yang, X. Diffusion model with perceptual                   A universal stable-diffusion acceleration module.
  loss. ArXiv, abs/2401.00110, 2023. URL https:                        ArXiv, abs/2311.05556, 2023b.          URL https:
  //api.semanticscholar.org/CorpusID:                                  //api.semanticscholar.org/CorpusID:
  266693789.                                                           265067414.

Lin, S. and Yang, X. Animatediff-lightning: Cross-                   Luo, W., Hu, T., Zhang, S., Sun, J., Li, Z., and Zhang,
  model diffusion distillation. ArXiv, abs/2403.12706,                 Z. Diff-instruct: A universal approach for transferring
  2024. URL https://api.semanticscholar.                               knowledge from pre-trained diffusion models. Advances
  org/CorpusID:268532527.                                              in Neural Information Processing Systems, 36, 2024a.

                                                                10

## Page 11

Diffusion Adversarial Post-Training for One-Step Video Generation

Luo, Y., Chen, X., and Tang, J. You only sample                     Roth, K., Lucchi, A., Nowozin, S., and Hofmann, T. Stabi-
  once: Taming one-step text-to-image synthesis by self-              lizing training of generative adversarial networks through
  cooperative diffusion gans. ArXiv, abs/2403.12931,                  regularization. In Neural Information Processing Systems,
  2024b. URL https://api.semanticscholar.                             2017. URL https://api.semanticscholar.
  org/CorpusID:268531322.                                             org/CorpusID:23519254.
Mao, X., Jiang, Z., Wang, F.-Y., Zhang, J., Chen, H., Chi,          Saharia, C., Chan, W., Saxena, S., Li, L., Whang,
 M., Wang, Y., and Luo, W. Osv: One step is enough for                J., Denton, E. L., Ghasemipour, S. K. S., Ayan,
 high-quality image to video generation. arXiv preprint               B. K., Mahdavi, S. S., Lopes, R. G., Salimans,
 arXiv:2409.11367, 2024.                                              T., Ho, J., Fleet, D. J., and Norouzi, M. Pho-
                                                                      torealistic text-to-image diffusion models with deep
Mescheder, L. M., Geiger, A., and Nowozin, S. Which                   language understanding.        ArXiv, abs/2205.11487,
 training methods for gans do actually converge?                      2022. URL https://api.semanticscholar.
 In International Conference on Machine Learning,                     org/CorpusID:248986576.
 2018. URL https://api.semanticscholar.
 org/CorpusID:3345317.                                              Salimans, T. and Ho, J. Progressive distillation for
                                                                      fast sampling of diffusion models. arXiv preprint
Nvidia-Apex. Nvidia Apex. https://github.com/                         arXiv:2202.00512, 2022.
  NVIDIA/apex.
                                                                    Sauer, A., Karras, T., Laine, S., Geiger, A., and
Parmar, G., Zhang, R., and Zhu, J.-Y. On buggy                        Aila, T.     Stylegan-t: Unlocking the power of
  resizing libraries and surprising subtleties in fid calcu-          gans for fast large-scale text-to-image synthesis.
  lation. ArXiv, abs/2104.11222, 2021. URL https:                     In International Conference on Machine Learning,
  //api.semanticscholar.org/CorpusID:                                 2023. URL https://api.semanticscholar.
  246077260.                                                          org/CorpusID:256105441.
Peebles, W. and Xie, S. Scalable diffusion models with              Sauer, A., Boesel, F., Dockhorn, T., Blattmann, A., Esser,
  transformers. In Proceedings of the IEEE/CVF Interna-               P., and Rombach, R. Fast high-resolution image synthe-
  tional Conference on Computer Vision, pp. 4195–4205,                sis with latent adversarial diffusion distillation. In SIG-
  2023.                                                               GRAPH Asia 2024 Conference Papers, pp. 1–11, 2024.
Podell, D., English, Z., Lacey, K., Blattmann, A., Dock-            Sauer, A., Lorenz, D., Blattmann, A., and Rombach, R. Ad-
  horn, T., Muller, J., Penna, J., and Rombach, R.                    versarial diffusion distillation. In European Conference
  Sdxl: Improving latent diffusion models for high-                   on Computer Vision, pp. 87–103. Springer, 2025.
  resolution image synthesis. ArXiv, abs/2307.01952,
  2023. URL https://api.semanticscholar.                            Seawead, T., Yang, C., Lin, Z., Zhao, Y., Lin, S., Ma, Z.,
  org/CorpusID:259341735.                                             Guo, H., Chen, H., Qi, L., Wang, S., et al. Seaweed-7b:
                                                                      Cost-effective training of video generation foundation
Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh,                model. arXiv preprint arXiv:2504.08685, 2025.
  G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P.,
  Clark, J., Krueger, G., and Sutskever, I. Learning trans-         Shah, J., Bikshandi, G., Zhang, Y., Thakkar, V., Ra-
  ferable visual models from natural language supervi-                mani, P., and Dao, T.         Flashattention-3: Fast
  sion. In International Conference on Machine Learning,              and accurate attention with asynchrony and low-
  2021. URL https://api.semanticscholar.                              precision. ArXiv, abs/2407.08608, 2024. URL https:
  org/CorpusID:231591445.                                             //api.semanticscholar.org/CorpusID:
                                                                      271098045.
Ren, Y., Xia, X., Lu, Y., Zhang, J., Wu, J., Xie, P., Wang,
  X., and Xiao, X. Hyper-SD: Trajectory segmented consis-           Skorokhodov, I., Tulyakov, S., and Elhoseiny, M.
  tency model for efficient image synthesis. In The Thirty-           Stylegan-v: A continuous video generator with
  eighth Annual Conference on Neural Information Pro-                 the price, image quality and perks of stylegan2.
  cessing Systems, 2024. URL https://openreview.                      2022 IEEE/CVF Conference on Computer Vision
  net/forum?id=O5XbOoi0x3.                                            and Pattern Recognition (CVPR), pp. 3616–3626,
                                                                      2021. URL https://api.semanticscholar.
Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and                org/CorpusID:245537141.
  Ommer, B. High-resolution image synthesis with la-
  tent diffusion models. 2022 IEEE/CVF Conference on                Song, Y. and Dhariwal, P. Improved techniques for train-
  Computer Vision and Pattern Recognition (CVPR), pp.                 ing consistency models. In The Twelfth International
 10674–10685, 2021.                                                   Conference on Learning Representations, 2024.

                                                               11

## Page 12

Diffusion Adversarial Post-Training for One-Step Video Generation

Song, Y., Sohl-Dickstein, J. N., Kingma, D. P., Ku-                Wang, Z., Lu, C., Wang, Y., Bao, F., Li, C.,
  mar, A., Ermon, S., and Poole, B. Score-based                     Su, H., and Zhu, J.           Prolificdreamer: High-
  generative modeling through stochastic differential               fidelity and diverse text-to-3d generation with vari-
  equations. ArXiv, abs/2011.13456, 2020. URL https:                ational score distillation.   ArXiv, abs/2305.16213,
  //api.semanticscholar.org/CorpusID:                               2023b. URL https://api.semanticscholar.
  227209335.                                                        org/CorpusID:258887357.

Song, Y., Dhariwal, P., Chen, M., and Sutskever, I. Consis-        Xu, Y., Zhao, Y., Xiao, Z., and Hou, T. Ufogen: You
  tency models. In International Conference on Machine               forward once large scale text-to-image generation via dif-
  Learning, 2023.                                                    fusion gans. 2024 IEEE/CVF Conference on Computer
                                                                    Vision and Pattern Recognition (CVPR), pp. 8196–8206,
Szegedy, C., Vanhoucke, V., Ioffe, S., Shlens, J., and Wo-           2023a. URL https://api.semanticscholar.
  jna, Z. Rethinking the inception architecture for com-             org/CorpusID:265221033.
  puter vision. 2016 IEEE Conference on Computer Vi-
  sion and Pattern Recognition (CVPR), pp. 2818–2826,              Xu, Y., Zhao, Y., Xiao, Z., and Hou, T. Ufogen: You
  2015. URL https://api.semanticscholar.                             forward once large scale text-to-image generation via dif-
  org/CorpusID:206593880.                                            fusion gans. 2024 IEEE/CVF Conference on Computer
                                                                    Vision and Pattern Recognition (CVPR), pp. 8196–8206,
Tian, Y., Ren, J., Chai, M., Olszewski, K., Peng,                    2023b. URL https://api.semanticscholar.
  X., Metaxas, D. N., and Tulyakov, S.            A                  org/CorpusID:265221033.
  good image generator is what you need for high-
  resolution video synthesis. ArXiv, abs/2104.15069,               Yan, H., Liu, X., Pan, J., Liew, J. H., Liu, Q., and
  2021. URL https://api.semanticscholar.                             Feng, J. Perflow: Piecewise rectified flow as univer-
  org/CorpusID:232275342.                                            sal plug-and-play accelerator. ArXiv, abs/2405.07510,
                                                                     2024. URL https://api.semanticscholar.
von Platen, P., Patil, S., Lozhkov, A., Cuenca, P., Lam-             org/CorpusID:269758053.
  bert, N., Rasul, K., Davaadorj, M., Nair, D., Paul, S.,
  Berman, W., Xu, Y., Liu, S., and Wolf, T. Diffusers:             Yin, T., Gharbi, M., Zhang, R., Shechtman, E., Du-
  State-of-the-art diffusion models. https://github.                 rand, F., Freeman, W. T., and Park, T.         One-
  com/huggingface/diffusers, 2022.                                   step diffusion with distribution matching distilla-
                                                                     tion. 2024 IEEE/CVF Conference on Computer Vi-
Wang, F.-Y., Huang, Z., Bergman, A., Shen, D., Gao, P.,              sion and Pattern Recognition (CVPR), pp. 6613–6623,
 Lingelbach, M., Sun, K., Bian, W., Song, G., Liu, Y.,               2023. URL https://api.semanticscholar.
 et al. Phased consistency models. Advances in neural                org/CorpusID:265506768.
 information processing systems, 37:83951–84009, 2024a.
                                                                   Yin, T., Gharbi, M., Park, T., Zhang, R., Shechtman,
Wang, F.-Y., Huang, Z., Bian, W., Shi, X., Sun,                      E., Durand, F., and Freeman, W. T.           Improved
 K., Song, G., Liu, Y., and Li, H. Animatelcm:                       distribution matching distillation for fast image syn-
 Computation-efficient personalized style video genera-              thesis. ArXiv, abs/2405.14867, 2024a. URL https:
 tion without personalized video data. In SIGGRAPH                   //api.semanticscholar.org/CorpusID:
 Asia Technical Communications, 2024b. URL https:                    269982921.
 //api.semanticscholar.org/CorpusID:
 267365327.                                                        Yin, T., Zhang, Q., Zhang, R., Freeman, W. T., Durand,
                                                                     F., Shechtman, E., and Huang, X. From slow bidirec-
Wang, J., Yuan, H., Chen, D., Zhang, Y., Wang, X.,                   tional to fast causal video generators. arXiv preprint
 and Zhang, S. Modelscope text-to-video technical                    arXiv:2412.07772, 2024b.
 report. ArXiv, abs/2308.06571, 2023a. URL https:
 //api.semanticscholar.org/CorpusID:                               Yu, J., Xu, Y., Koh, J. Y., Luong, T., Baid, G.,
 260887737.                                                          Wang, Z., Vasudevan, V., Ku, A., Yang, Y., Ayan,
                                                                     B. K., Hutchinson, B., Han, W., Parekh, Z., Li,
Wang, Z., Zheng, H., He, P., Chen, W., and Zhou,                     X., Zhang, H., Baldridge, J., and Wu, Y. Scal-
 M.    Diffusion-gan: Training gans with diffusion.                  ing autoregressive models for content-rich text-to-
 ArXiv, abs/2206.02262, 2022.       URL https:                       image generation. Trans. Mach. Learn. Res., 2022,
 //api.semanticscholar.org/CorpusID:                                 2022a. URL https://api.semanticscholar.
 249395201.                                                          org/CorpusID:249926846.

                                                              12

## Page 13

Diffusion Adversarial Post-Training for One-Step Video Generation

Yu, S., Tack, J., Mo, S., Kim, H., Kim, J., Ha, J.-W., and
  Shin, J. Generating videos with dynamics-aware implicit
  generative adversarial networks. ArXiv, abs/2202.10571,
  2022b. URL https://api.semanticscholar.
  org/CorpusID:247025714.
Zhai, Y., Lin, K. Q., Yang, Z., Li, L., Wang,
  J., Lin, C.-C., Doermann, D., Yuan, J., and
  Wang, L.      Motion consistency model: Accel-
  erating video diffusion with disentangled motion-
  appearance distillation.   ArXiv, abs/2406.06890,
  2024. URL https://api.semanticscholar.
  org/CorpusID:270379579.

Zhang, Z., Li, Y., Wu, Y., Kag, A., Skorokhodov, I., Mena-
  pace, W., Siarohin, A., Cao, J., Metaxas, D., Tulyakov,
  S., et al. Sf-v: Single forward video generation model.
  Advances in Neural Information Processing Systems, 37:
  103599–103618, 2024.

Zhao, Y., Gu, A., Varma, R., Luo, L., chin Huang,
  C., Xu, M., Wright, L., Shojanazeri, H., Ott, M.,
  Shleifer, S., Desmaison, A., Balioglu, C., Nguyen,
  B., Chauhan, G., Hao, Y., and Li, S.           Py-
  torch fsdp: Experiences on scaling fully sharded
  data parallel. Proc. VLDB Endow., 16:3848–3860,
  2023. URL https://api.semanticscholar.
  org/CorpusID:258297871.




                                                             13

## Page 14

Diffusion Adversarial Post-Training for One-Step Video Generation

A. Image Quantitative Metrics                                         Table 5: Quantitative metrics on COCO5K across different
                                                                      models and methods for image generation. We find the
Following the previous works (Sauer et al., 2025; Chen                metrics inaccurately capture the actual performance of the
et al., 2024; Yin et al., 2024a; Lin et al., 2024), we calcu-         model. Discussion are provided in Section A.
late Fréchet Inception Distance (FID) (Heusel et al., 2017),
Patch Fréchet Inception Distance (PFID) (Lin et al., 2024),          Method                           Steps FID↓ PFID↓ CLIP↑
and CLIP score (Radford et al., 2021) on COCO dataset                 FLUX-Dev                          25     31.8    38.7    32.9
(Lin et al., 2014). We notice some of the works use COCO-             FLUX-Schnell                      1      24.9    30.0    33.7
5K (Sauer et al., 2025; Chen et al., 2024) while others use           SD3.5-Large                       25     25.1    30.8    33.8
COCO-10K (Lin et al., 2024; Yin et al., 2024a). We provide            SD3.5-Turbo                        1     61.6   174.5    30.4
both in Tables 5 and 6. Specifically, we take the first 5,000         SDXL                              25     25.1    28.7    33.9
and 10,000 captions from the COCO 2014 validation dataset             SDXL-DMD2                         1      24.1    33.0    34.1
as the generation prompts. FID is calculated between the              SDXL-Hyper                        1      36.9    41.8    33.1
generated images and the ground-truth COCO images. The                SDXL-Lightning                     1     28.9    36.9    31.9
                                                                      SDXL-Nitro-Realism                1      26.4    32.8    33.9
ground-truth images are cropped to a square aspect ratio              SDXL-Turbo (512px)                 1     28.4    66.0    33.8
before resizing to 299px for the inception network (Szegedy
                                                                      Our Diffusion                     25     26.9    30.6    33.2
et al., 2015). Resizing is done properly with established
                                                                      Our Consistency                   1     119.6   164.6    22.3
library (Parmar et al., 2021). Patch FID (PFID) metrics (Lin          Our APT                           1      27.9    34.6    32.3
et al., 2024; Yin et al., 2024a) center-crops 299px patches
without resizing to measure image details. For 512px mod-
els, the results are bilinear upsampled to 1024px before              Table 6: Quantitative metrics on COCO10K for image gen-
center-crop following prior work (Lin et al., 2024). For              eration. The metrics also inaccurately capture the actual
the CLIP score, we follow the previous works (Sauer et al.,           performance of the model. Discussion are provided in Sec-
2025) to use the laion/CLIP-ViT-g-14-laion2B-s12B-b42K                tion A.
model. We use each model’s default CFG (Ho & Salimans,                Method                           Steps FID↓ PFID↓ CLIP↑
2021) as configured in diffusers (von Platen et al., 2022),
                                                                      FLUX-Dev                          25     26.3    32.8    32.9
e.g., FLUX uses 3.5 baked-in CFG. Our diffusion model
                                                                      FLUX-Schnell                      1      18.8    23.7    33.7
uses 7.5 CFG. We also verify that our metric calculations
match what was reported in the original publications, e.g.,           SD3.5-Large                       25     19.2    23.7    33.8
                                                                      SD3.5-Turbo                        1     55.7   170.9    30.4
DMD2’s reported FID 19.01 is close to our report of 18.10.
SDXL-Lightning’s reported FID 22.61 is close to our re-               SDXL                              25     19.2    22.5    33.9
                                                                      SDXL-DMD2                         1      18.1    26.2    34.0
port of 23.40, etc. The difference can be attributed to the
                                                                      SDXL-Hyper                        1      31.4    35.3    33.2
randomness of the seed and the selection of prompts.                  SDXL-Lightning                     1     23.4    30.4    31.9
                                                                      SDXL-Nitro-Realism                1      20.2    26.2    33.9
We find that the metrics can be far off from the model’s
                                                                      SDXL-Turbo (512px)                 1     22.8    35.7    33.8
actual performance. For example, FLUX 1-step surpasses
FLUX 25-step in all metrics. However, this strongly contra-           Our Diffusion                     25     20.7    24.7    33.1
                                                                      Our Consistency                   1     114.1   161.3    22.3
dicts our human perception and evaluation in Table 1, and             Our APT                           1      22.1    28.5    32.3
our observation that FLUX 1-step has visible degradation in
visual quality and structural integrity. Furthermore, the met-
rics suggest that SDXL 25-step is better than FLUX 25-step            carefully, and we leave the exploration for better metrics to
in all metrics. This also contradicts our human evaluation            future works.
in Table 3 and our observation that SDXL should have a
weaker performance than FLUX.
                                                                      B. Video Quantitative Metrics
We notice that most previous diffusion distillation publica-
tions (Sauer et al., 2024; 2025; Lin et al., 2024; Ren et al.,        For video generation, we also provide VBench (Huang
2024; Chen et al., 2024) are conducted on the SDXL model.             et al., 2024b) quantitative metrics in VBench in Table 7.
The metrics within the SDXL family of models appear more              Specifically, we generate 5 videos for each of VBench’s
reasonable, potentially concealing the issue. Yet, this does          946 prompts and report the VBench scores. As the table
not mean that the metrics are valid within the same archi-            shows, APT significantly outperforms the baseline consis-
tecture family of models, as the metrics wrongly identify             tency distillation 1NFE, 2NFE, and 4NFE. We observe that
FLUX 1-step as being better than FLUX 25-step.                        the consistency 1NFE baseline generates lower-quality re-
                                                                      sults (e.g., blurry videos), and these issues persist even when
Therefore, we primarily rely on human evaluations for our             increasing to 4NFE. These metrics verify the effectiveness
work. We caution researchers to interpret these metrics               of APT post-training compared to the baseline. Even when

                                                                 14

## Page 15

Diffusion Adversarial Post-Training for One-Step Video Generation

compared to our base model at 50NFE (25 steps + CFG),                   0        50      150     250     350     450     550     650
despite this being an unfair comparison, our APT 1NFE
achieves a comparable total score (82.00 vs. 82.15).


Table 7: Quantitative metrics on VBench for video gener-
ation. Comparison between our APT model and the diffu-
                                                                        Figure 9: Training progression measured by generator up-
sion/consistency baselines.
                                                                        dates. (EMA top, non-EMA bottom)
                                     Total Quality Semantic
 Method                      Steps
                                     Score Score    Score               E. The Effect of the Batch Size
 Diffusion                     25    82.15       84.36   73.31
                                                                        For images, our early experiments suggest that a larger batch
                               4     77.97       81.93   62.10          size improves stability and structural integrity, confirming
 Consistency                   2     74.20       78.83   55.69
                               1     67.05       73.78   40.15          with previous research (Xu et al., 2023b; Kang et al., 2023).
                                                                        For videos, we find that using a small batch size of 256
                               2     81.85       84.39   71.70
 APT                                                                    leads to mode collapse as shown in Figure 10 whereas a
                               1     82.00       84.21   73.15
                                                                        large batch size of 1024 does not. Therefore, our final
                                                                        training adopts a large batch size of 9062 for images and a
                                                                        batch size of 2048 for videos.
C. Inference Speed                                                      Video Batch Size 256             Video Batch Size 1024
                                                                        Seed A        Seed B             Seed A        Seed B
Table 8 shows the inference speed of our model on different
numbers of H100 GPUs with parallelization. Our model
can generate a 1280×720 24fps 2-second video in 6.03s
on a single H100 GPU. With 8 H100 GPUs, it can achieve
real-time. More optimization can be applied to make it more
efficient.
                                                                        Figure 10: A large batch size prevents mode collapse. A
Table 8: Inference speed under different numbers of H100                small batch size has mode-collapsed across prompts and
GPUs for one-step two-second 1280×720 24fps video gen-                  seeds.
eration.
# of H100 Component                                      Seconds
                                                                        F. The Effect of the Learning Rate
             Text Encoder                                   0.28        We first search for learning rates in image settings. We
             DiT                                            2.65        find that 1e-6 and 1e-5 are either too small or too large
1
             VAE                                            3.10        and settle on 5e-6 for stable training. Then we experiment
             Total                                          6.03
                                                                        with freezing or lowering the learning rate for the discrim-
             Text Encoder (no parallelization)              0.28        inator backbone but find that it is best to train the entire
             DiT                                            0.73        discriminator network, as shown in Figure 11.
4
             VAE                                            1.19
             Total                                          2.20
                                                                        Freeze Backbone Low Backbone LR             Full LR
             Text Encoder (no parallelization)              0.28        0, 5e-6 (new param) 1e-6, 5e-6              5e-6, 5e-6
             DiT                                            0.50
8
             VAE (only 4-GPU parallelization)               1.19
             Total                                          1.97



D. The Effect of Training Iterations and EMA
Figure 9 shows the model adapts fast. For the non-EMA                   Figure 11: It is better to train the entire discriminator than to
model, even after 50 updates, it is able to generate sharp              freeze or lower the learning rate of the backbone. Freezing
images. The EMA model generally performs better than the                the backbone produces undesirable artifacts (zoom in for
non-EMA. We find the quality peaks at 350 updates for the               detail). Lowering the backbone learning rate causes slow
EMA model, and training it longer leads to more structural              convergence.
degradation.

                                                                   15

## Page 16

Diffusion Adversarial Post-Training for One-Step Video Generation

G. Understanding the Model Internals                                    transition between modes. This is likely because the one-
                                                                        step model effectively is much shallower in depth, has less
We freeze the model and add an additional linear projection             nonlinearity, and has a lower capacity for making drastic
on every layer. It is trained to match the final layer’s latent         changes. This effect has also been observed by a prior
prediction with mean squared error loss. This helps us                  work (Lin et al., 2024). We hypothesize the generator being
visualize the internals of our model. As Figure 12 shows,               under-capacitated is one of the main causes of the degrada-
the network’s shallow layers generate the coarse structure              tion in structural integrity. As Figure 8 shows, we find that
and the deeper layers generate the high-frequency details.              structural incorrectness often occurs during the transition
This is similar to the iterative generation process of diffusion        between modes. This negatively affects the text alignment,
models, except in our model the entire generation process               as hallucinations may occur, e.g., one object might appear
is compressed within the 36 transformer layers in a single              as two during the transition phase. The training loss sup-
forward pass.                                                           ports this hypothesis, where the discriminator can always
                                                                        differentiate before convergence. We aim to address this
 Layer 6   Layer 12 Layer 18 Layer 24 Layer 30 Layer 36
                                                                        issue in future works.

                                                                        J. Additional Explorations on Text Alignment
                                                                        We have explored several techniques to improve text align-
                                                                        ment but found them to be ineffective. These include: (1)
                                                                        providing the discriminator with unmatched conditional
                                                                        pairs to penalize misalignment, as proposed by (Kang et al.,
Figure 12: The intermediate result of each transformer layer            2023; Sauer et al., 2023). However, we choose not to adopt
inside the one-step image generation model.                             this approach because our early experiments showed min-
                                                                        imal improvements; (2) incorporating CLIP loss (Radford
H. More Discussion on Visual Improvement                                et al., 2021). Our experiments indicate that it could nega-
Diffusion models without classifier-free guidance (CFG)                 tively impact visual fidelity, leading to poorer details and
(Ho & Salimans, 2021) generate very poor samples (Lin &                 artifacts. We leave further investigation to future research.
Yang, 2023). CFG is used ubiquitously to boost perceptual
quality and text alignment, but recent works have shown
that it can push the generated distribution away from the
training distribution, resulting in samples that appear syn-
thetic, over-saturated, and canonical (Lin et al., 2023; Karras
et al., 2024). A recent work (Lin & Yang, 2023) has elu-
cidated that the cause of diffusion models generating poor
samples without CFG may be rooted in the mean squared
error (MSE) loss objective. It has also demonstrated the use
of perceptual loss can better learn the real data distribution.
We hypothesize that adversarial training can be viewed as
an extension of this work, where it does not have the MSE
issue and the discriminator is a learnable, in-the-loop, per-
ceptual critic. This helps the generator to learn distributions
closer to the real training data.

I. More Discussion on Structural Degradation
We take the one-step image model and interpolate the input
noise z to generate latent traversal videos. The videos are
available on the webpage described in ??. Unlike GAN
models which normally have a low-dimensional noise z,
                                                ′  ′   ′  ′
our model has a very high-dimensional z ∈ Rt ×h ×w ×c .
We find interpolation on the high-dimensional z still pro-
duces traversal videos with semantic morphing. Compared
to the diffusion model which switches between modes very
quickly, our one-step generation model has a much smoother

                                                                   16
