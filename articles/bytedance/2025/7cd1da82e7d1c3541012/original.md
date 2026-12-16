# How Far is Video Generation from World Model: A Physical Law Perspective

Source: https://arxiv.org/pdf/2411.02385

## Page 1

How Far is Video Generation from World Model:
                                                                             A Physical Law Perspective


                                                                                              Bingyi Kang∗ 1 Yang Yue∗ 1 2
                                                                       2                1
                                                              Rui Lu       Zhijie Lin       Yang Zhao 1 Kaixin Wang 3 Gao Huang 2 Jiashi Feng 1
                                                                                   ∗
                                                                                        Equal Contribution (in alphabetical order)
                                                                                            https://phyworld.github.io




arXiv:2411.02385v2 [cs.CV] 22 Jun 2025
                                                                   Abstract                                    1. Introduction
                                                Scaling video generation models is believed to                 Foundation models (Bommasani et al., 2021) have emerged
                                                be promising in building world models that ad-                 remarkable capabilities by scaling the model and data to an
                                                here to fundamental physical laws. However,                    unprecedented scale (Brown, 2020; Kaplan et al., 2020). As
                                                whether these models can discover physical laws                an example, video generation (Brooks et al., 2024; Yang
                                                purely from vision can be questioned. A world                  et al., 2024) not only generates high-fidelity and surreal
                                                model learning the true law should give predic-                videos, but has also sparked a new surge of interest in the
                                                tions robust to nuances and correctly extrapolate              construction of world models (Yang et al., 2023). This
                                                on unseen scenarios. In this work, we evaluate                 topic is receiving great attention from robotics (Yang et al.,
                                                across three key scenarios: in-distribution, out-              2023; Yue et al., 2024) and autonomous driving (Hu et al.,
                                                of-distribution, and combinatorial generalization.             2023) due to the ability to generate realistic data and accu-
                                                We developed a 2D simulation testbed for object                rate simulations. These models are required to comprehend
                                                movement and collisions to generate videos de-                 fundamental physical laws to produce data that extend be-
                                                terministically governed by one or more classical              yond the training corpus and to guarantee precise simulation.
                                                mechanics laws. We focus on the scaling behav-                 However, it remains an open question whether video genera-
                                                ior of training diffusion-based video generation               tion can discover such rules merely by observing videos. We
                                                models to predict object movements based on ini-               aim to provide a systematic study to answer this question
                                                tial frames. Our scaling experiments show perfect              by specifically focusing on scaling up the data and models.
                                                generalization within the distribution, measurable
                                                                                                               It is challenging to determine whether a video model has
                                                scaling behavior for combinatorial generalization,
                                                                                                               learned a law instead of simply memorizing the data. Since
                                                but failure in out-of-distribution scenarios. Fur-
                                                                                                               the internal knowledge of the model is inaccessible, we
                                                ther experiments reveal two key insights about
                                                                                                               can only infer the understanding of the model by exam-
                                                the generalization mechanisms of these models:
                                                                                                               ining its predictions on unseen scenarios, i.e., its general-
                                                (1) the models fail to abstract general physical
                                                                                                               ization ability. In this paper, we propose a categorization
                                                rules and instead exhibit “case-based” generaliza-
                                                                                                               (Figure 1) for a comprehensive evaluation based on the re-
                                                tion behavior, i.e., mimicking the closest train-
                                                                                                               lationship between training and test data. In-distribution
                                                ing example; (2) when generalizing to new cases,
                                                                                                               (ID) generalization assumes that training and testing data
                                                models are observed to prioritize different factors
                                                                                                               are independent and identically distributed (i.i.d.). Out-of-
                                                when referencing training data: color > size >
                                                                                                               distribution (OOD) generalization, on the other hand, refers
                                                velocity > shape. Our study suggests that scaling
                                                                                                               to the model’s performance on testing data that come from
                                                alone is insufficient for video generation models
                                                                                                               a different distribution than the training data, particularly
                                                to uncover fundamental physical laws.
                                                                                                               when latent parameters fall outside the range seen during
                                                                                                               training. Human-level physical reasoning can easily extrap-
                                            1
                                             ByteDance Research 2 Tsinghua University 3 Technion. Corre-       olate OOD and predict physical processes without having
                                         spondence to: Bingyi Kang <bingykang@gmail.com>, Yang Yue             encountered the exact same scenario before. Additionally,
                                         <le-y22@mails.tsinghua.edu.cn>.
                                                                                                               we also examine a special OOD capacity called combina-
                                         Proceedings of the 42 nd International Conference on Machine          torial generalization, which assesses whether a model can
                                         Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025           combine two distinct concepts in a novel way, a trait often
                                         by the author(s).

                                                                                                           1

## Page 2

How Far is Video Generation from World Model: A Physical Law Perspective




                 in-distribution         out-of-distribution                             combinatorial
            Figure 1: Categorization of generalization patterns.# denotes training data. × denotes testing data.

considered essential for foundation models in the advance-             from 67% to 10%. This suggests that scaling is critical for
ment toward artificial general intelligence (AGI) (Du &                improving combinatorial generalization.
Kaelbling, 2024).
                                                                       Our empirical analysis reveals two intriguing properties of
Moreover, real-world videos typically contain complex, non-            the generalization mechanism in video generation models.
rigid objects and motions, which present significant chal-             First, these models can be easily biased by ”deceptive” ex-
lenges for quantitative evaluation and even human validation.          amples from the training set, leading them to generalize
The rich textures and appearances of such videos can act               in a ”case-based” manner under certain conditions. This
as confounding factors, distracting the model from focus-              phenomenon, also observed in large language models (Hu
ing on the underlying physics. To mitigate these issues,               et al., 2024), describes a model’s tendency to reference sim-
we specifically focus on classical mechanics and develop a             ilar training cases when solving new tasks. For instance,
2D simulator with objects represented by simple geometric              consider a video model trained on data of a high-speed ball
shapes. Each video depicts the motion or collision of these            moving in uniform linear motion. If data augmentation is
2D objects, governed entirely by one or two fundamental                performed by horizontally flipping the videos, thereby intro-
physical laws given the initial frames. This simulator allows          ducing reverse-direction motion, the model may generate a
us to generate large-scale datasets to support the scaling of          scenario where a low-speed ball reverses direction after the
video generation models. Additionally, we have developed               initial frames, even though this behavior is not physically
a tool to infer internal states (e.g., the position and size) of       correct. Second, we explore how different data attributes
each object in the generated video from pixels. This enables           compete during the generalization process. For example, if
us to establish quantitative evaluation metrics for physical           the training data for uniform motion consists of red balls and
law discovery.                                                         blue squares, the model may transform a red square into a
                                                                       ball immediately after the conditioning frames. This behav-
We begin by investigating how scaling video generation
                                                                       ior suggests that the model prioritizes color over shape. Our
models affects ID and OOD generalization. We select three
                                                                       pairwise analysis reveals the following prioritization hierar-
fundamental physical laws for simulation: uniform linear
                                                                       chy: color > size > velocity > shape. This ranking could
motion of a ball, perfectly elastic collision between two
                                                                       explain why current video generation models often struggle
balls, and parabolic motion of a ball. We scale the dataset
                                                                       with maintaining object consistency. We hope these find-
from 30K to 3 million examples and increase the video dif-
                                                                       ings provide valuable insights for future research in video
fusion model’s parameters from 22M to 310M. Consistently,
                                                                       generation and world models.
we observe that the model achieves a near-perfect ID gener-
alization across all tasks. However, the OOD generalization
error does not improve with increased data and model size,             2. Video Generation for Phyiscal Law
revealing the limitations of scaling video generation models              Discovery
in handling OOD data. For combinatorial generalization,
we design an environment that involves multiple objects un-            2.1. Problem Definition
dergoing free fall and collisions to study their interactions.         In this section, we aim to establish the framework and define
Each time, four of the eight objects are selected to create            the concept of physical laws discovery in the context of
a video. In total, 70 combinations (C84 ) are possible. We             video generation. In classical physics, laws are articulated
use 60 of them for training and 10 for testing. We train               through mathematical equations that predict future state and
models by varying the number of training data from 600K                dynamics from initial conditions. In the realm of video-
to 6M. We manually evaluate the generated test samples                 based observations, each frame represents a moment in
by labeling them as “abnormal” if the video looks physi-               time, and the prediction of physical laws corresponds to
cally implausible. The results demonstrate that scaling the            generating future frames conditioned on past states.
data substantially reduces the percentage of abnormal cases


                                                                   2

## Page 3

How Far is Video Generation from World Model: A Physical Law Perspective

Consider a physical procedure which involves several latent                       spacetime patches, as transformer tokens. Notably, self-
variables z = (z1 , z2 , . . . , zk ) ∈ Z ⊆ Rk , each represent-                  attention is applied to the entire spatio-temporal sequence
ing a certain physical parameter such as velocity or position.                    of video tokens, without distinguishing between spatial and
By classical mechanics, these latent variables will evolve                        temporal dimensions. For positional embedding, a 3D vari-
by a differential equation ż = F (z). In the discrete ver-                       ant of RoPE (Su et al., 2024) is adopted. As stated in Sec.2.1,
sion, if the time gap between two consecutive frames is                           our video model is conditioned on the first c frames. The
δ, then we have z t+1 ≈ z t + δF (z t ). Denote the ren-                          c-frame video is zero-padded to the same length as the full
dering function as R(·) : Z 7→ R3×H×W which renders                               physical video. We also introduce a binary mask “video” by
the state of the world into an image of shape H × W with                          setting the value of the first c frames to 1, indicating that
RGB channels. Consider a video V = {I1 , I2 , . . . , IL }                        these frames are condition inputs. The noise, condition and
consisting of L frames that follows the classical mechanics                       mask videos are concatenated along the channel dimension
dynamics. The physical coherence requires that there ex-                          to form the final input to the model.
ists a series of latent variables which satisfy the following
requirement: 1) z t+1 = z t + δF (z t ), t = 1, . . . , L − 1. 2)                 2.3. On the Verification of Learned Laws
It = R(z t ), t = 1, . . . , L. We train a video generation
model p parametried by θ, where pθ (I1 , I2 , . . . , IL ) charac-                Suppose we have a video generation model learned as de-
terizes its understanding of video frames. We can predict                         scribed above. How do we determine whether the underly-
the subsequent frames by sampling from pθ (Ic+1            ′
                                                              , . . . IL′ |       ing physical law has been discovered? A well-established
I1 , . . . , Ic ) based on initial frames’ condition. The variable                law describes the behavior of the natural world, e.g., how
c usually takes the value of 1 or 3 depending on the tasks.                       objects move and interact. Therefore, a video model in-
Therefore, physical coherence loss can be simply defined as                       corporating true physical laws should be able to withstand
− log pθ (Ic+1 , . . . , IL | I1 , . . . , Ic ). It measures how likely           experimental verification, producing reasonable predictions
the predicted value will cater to real-world development.                         under any circumstances, which demonstrates the model’s
The model must understand the underlying physical pro-                            generalization ability. To comprehensively evaluate this, we
cess to accurately forecast subsequent frames, which we                           consider the following generalization categorization (see
can quantatively evaluate whether video generation models                         Figure 1) within the scope of this paper: 1) In-distribution
correctly discover and simulate the physical laws.                                (ID) generalization describes the setting where training data
                                                                                  and testing data are from the same distribution. In our
2.2. Video Generation Model                                                       case, both training and testing data follow the same law
                                                                                  and are located in the same domain. 2) A human who has
In this paper, we focus exclusively on video generation                           learned a physical law can easily extrapolate to scenarios
models, leaving discussions on other modeling methods                             that have never been observed before. This ability is referred
for future work. Following Sora (Brooks et al., 2024), we                         to as out-of-distribution (OOD) generalization. Although
adopt the Variational Auto-Encoder (VAE) and DiT archi-                           it sounds challenging, this evaluation is necessary as it in-
tectures for video generation. The VAE compresses videos                          dicates whether a model can learn principled rules from
into latent representations both spatially and temporally,                        data. 3) Moreover, there is a situation between ID and OOD,
while the DiT models the denoising process. This approach                         which has more practical value. We call this combinatorial
shows strong scalability and achieves promising results in                        generalization, representing scenarios where every “con-
generating high-quality videos.                                                   cept” or object has been observed during training, but not
VAE Model. We employ a (2+1)D-VAE to project videos                               all of their combinations. It tests a model’s ability to com-
into a latent space. Starting with the SD1.5-VAE structure,                       bine relevant information from past experiences in novel
we extend it into a spatiotemporal autoencoder using 3D                           ways. A similar concept has been explored in LLMs (Rive-
blocks (Yu et al., 2023b). All parameters of the (2+1)D-                          land & Pouget, 2024), which showed that models can excel
VAE are pretrained on high-quality image and video data to                        at linguistic-instructing tasks by recombining previously
maintain strong appearance modeling while enabling motion                         learned components, without task-specific experience.
modeling. More details are provided in Appendix B.2. In
this paper, we fix the pretrained VAE encoder and use it as a                     3. In-Distribution and Out-of-Distribution
video compressor. The results in Appendix B.3 confirm the                            Generalization
VAE’s ability to accurately encode and decode the physical
event videos. This allows us to focus solely on training the                      In this section, we study the correlation between ID/OOD
diffusion model to learn the physical laws.                                       generalization and model or data scaling, focusing on video
                                                                                  generation models. We use deterministic tasks governed by
Diffusion model. Given the compressed latent represen-                            basic kinematic equations, as they allow clear definitions of
tation of the VAE model, we flatten it into a sequence of                         ID/OOD and straightforward quantitative error evaluation.


                                                                              3

## Page 4

How Far is Video Generation from World Model: A Physical Law Perspective

         uni motion         collision         parabola                 steps using 32 Nvidia A100 GPUs with a batch size of 256,
                                                                       which was sufficient for convergence, since a model trained
                                                                       for 300K steps achieves similar performance. We keep the
                                                                       pre-trained VAE fixed. Each video consists of 32 frames
                                                                       with a resolution of 128x128. We also experimented with a
                                                                       256x256 resolution, which yielded a similar generalization
                                                                       error but significantly slowed down the training process.
                                                                                     Table 1: Details of DiT model sizes.

                                                                                Model    Layers   Hidden size   Heads   #Param
                                                                                DiT-S      12         384         6      22.5M
                                                                                DiT-B      12         768        12      89.5M
Figure 2: Downsampled video visualization. The arrow indicates                  DiT-L      24        1024        16     310.0M
                                                                                DiT-XL     28        1152        16     456.0M
the progression of time.
                                                                       Evaluation metrics. We observed that the learned models
3.1. Fundamental Physical Scenarios                                    are able to generate balls with consistent shapes. To obtain
                                                                       the center positions of the i-th ball in the generated videos,
Specifically, we consider three physical scenarios. 1) Uni-            xit , we use a heuristic algorithm based on the mean of col-
form Linear Motion: A colored ball moves horizontally                  ored pixels, distinguishing the balls by color. To ensure
with a constant velocity. This is used to illustrate the law           the correctness of xit , we exclude frames with part of a ball
of Intertia. 2) Perfectly Elastic Collision: Two balls of              out of view, yielding valid frames T . For collision scenar-
different sizes and speeds move horizontally toward each               ios, only frames after the collision are considered. We then
other and collide. The underlying physical law is the con-             compute the velocity of each ball, vti , at each moment by
servation of energy and momentum. 3) Parabolic Motion:                 differentiating theirP positions.  The error for a video is de-
                                                                                                N P
A ball with an initial horizontal velocity falls due to grav-          fined as: e = N 1|T | i=1 t∈T vti − v̂ti , where vti is the
ity. This represents Newton’s second law of motion. Each               calculated velocity at time t, v̂ti is the ground-truth velocity
motion is determined by its initial frames. See Figure 2 for           in the simulator, N is the number of balls and |T | is the
visualizations.                                                        number of valid frames.
Training data generation. We use Box2D to simulate                     Baseline. We calculate the error between the ground truth
kinematic states for various scenarios and render them as              velocity and the parsed values of the ground truth video,
videos, with each scenario having 2-4 degrees of freedom               referred to as Groundtruth (GT). This represents the system
(DoF), such as the balls’ initial velocity and mass. An                error—caused by parsing video into velocity—and defines
in-distribution range is defined for each DoF. We generate             the minimum error a model can achieve.
training datasets of 30K, 300K, and 3M videos by uniformly
sampling a high-dimensional grid within these ranges. All              3.2. Perfect ID and Failed OOD Generalization
balls have the same density, so their mass is inferred from
                                                                       For in-distribution (ID) generalization in Figure 3, increas-
their size. Gravitational acceleration is constant in parabolic
                                                                       ing the model size (DiT-S to DiT-L) or the amount of data
motion for consistency. The initial ball positions are initial-
                                                                       (30K to 3M) consistently decreases the velocity error across
ized randomly within the visible range. More details are
                                                                       the three tasks, strongly evidencing the importance of scal-
provided in Appendix C.1.
                                                                       ing for ID generalization. Take the uniform motion task as
Test data generation. We evaluate the trained model using              an example: the DiT-S model has a velocity error of 0.022
both ID and OOD data. For ID evaluation, we sample from                with 30K data, while DiT-L achieves an error of 0.012 with
the same grid used during training, ensuring that no specific          3M data, very close to the error of 0.010 obtained with
data point is part of the training set. OOD evaluation videos          ground truth video.
are generated with initial radius and velocity values outside
                                                                       However, the results differ significantly for out-of-
the training range. There are various types of OOD setting,
                                                                       distribution (OOD) predictions. First, OOD velocity errors
e.g. velocity/radius-only or both OOD.
                                                                       are an order of magnitude higher than ID errors in all set-
Models. For each scenario, we train models of varying sizes            tings. For example, the OOD error for the DiT-L model in
from scratch, as shown in Table 1. This ensures that the               uniform motion with 3M data is 0.427, while the ID error is
results are not influenced by uncontrollable pretraining data.         just 0.012. Second, scaling up the training data and model
The first three frames are provided as conditioning, which             size has little or negative impact on reducing this prediction
is sufficient to infer the velocity of the balls and predict the       error. The variation in velocity error is highly random as
subsequent frames. The diffusion model is trained for 100K             data or model size changes, e.g., the error for DiT-B on uni-

                                                                   4

## Page 5

How Far is Video Generation from World Model: A Physical Law Perspective
                              Uniform Motion                          Collision                0.4          Parabola
                 0.45                                     0.3                                                                             GT
                  0.4                                    0.25                                 0.35                                        ID :
                                                                                                                                          DiT-S


Velocity Error
                 0.35                                     0.2
                                                         0.15                                  0.3                                        DiT-B
                  0.3                                                                                                                     DiT-L
                        30k        300k             3m          30k      300k            3m
                                                                                              0.06 30k          300k          3m          OOD :
                 0.03                                    0.03                                                                             DiT-S
                 0.02                                    0.02                                 0.04
                 0.01                                    0.01                                 0.02                                        DiT-B
                    0                                       0                                    0                                        DiT-L
                        30k       300k             3m           30k    300k              3m          30k       300k           3m
Figure 3: The error in the velocity of balls between the ground truth state in the simulator and the values parsed from the generated video
by the diffusion model, given the first 3 frames.

form motion is 0.433, 0.328 and 0.358, with data amounts
of 30K, 300K and 3M. We also trained DiT-XL on the uni-
form motion 3M dataset but observed no improvement in
OOD generalization. As a result, we did not carry out DiT-
XL training in other scenarios. These findings suggest the
inability of scaling to perform reasonably in OOD scenarios.
The sharp difference between the ID and OOD settings mo-
tivates us to study the generalization mechanism of video
generation in Section 5.2.

4. Combinatorial Generalization
In Section 3, video generation models failed to reason in
the OOD scenarios. This is understandable–deriving pre-
cise physical laws from data is difficult for both humans
and models. For example, it took scientists centuries to
formulate Newton’s three laws of motion. However, even a                            Figure 4: Downsampled videos. The black objects are fixed and
child can intuitively predict outcomes in everyday situations                       others are dynamic.
by combining elements from past experiences. This ability                           unique templates. See Figure 4 for examples. Each ob-
to combine known information to predict new scenarios is                            ject has a distinct visual appearance and color, allowing the
called combinatorial generalization. Now, we evaluate the                           model to infer object type and physical attributes by learning
combinatorial abilities of diffusion-based video models.                            associations from training data. Since all objects start at rest
4.1. Combinatorial Physical Scenarios                                               with zero initial velocity, we provide the first frame so that
                                                                                    the model can infer their attributes and use this information
We selected the PHYRE simulator (Bakhtin et al., 2019) as
                                                                                    to predict future events.
our testbed—a 2D environment involves multiple objects
that fall and then collide with each other, forming complex                         Each template was initialized with random sizes and posi-
physical interactions. It features various types of objects,                        tions for four objects, generating 100K videos to cover a
including balls, jars, bars, and walls, which can be either                         range of possible scenarios. To explore the combinatorial
fixed or dynamic. This enables complex interactions such                            ability and scaling effects of the model, we structured the
as collisions, parabolic trajectories, rotations, and friction to                   training data at three levels: a minimal set of 6 templates
occur simultaneously within a video. Despite this complex-                          (0.6M videos) that includes all types of interaction of two
ity, the underlying physical laws are deterministic, allowing                       objects between the eight types of objects, and larger sets
the model to learn the laws and predict unseen scenarios.                           with 30 and 60 templates (3M/6M videos), with the set
                                                                                    of 60 templates almost covering the entire template space.
Training Data. There are eight types of objects are con-
                                                                                    The minimal training set places the greatest demand on the
sidered, including two dynamic gray balls, a group of fixed
                                                                                    model’s ability for compositional generalization.
black balls, a fixed black bar, a dynamic bar, a group of dy-
namic standing bars, a dynamic jar and a dynamic standing                           Test Data. For each training template, we reserve a small
stick. Each task contains one red ball and four randomly                            set of videos to create the in-template evaluation set. Ad-
chonsen objects from the eight types, resulting in C84 = 70                         ditionally, 10 unused templates are reserved for the out-
                                                                                    of-template evaluation set to assess the model’s ability to

                                                                                5

## Page 6

How Far is Video Generation from World Model: A Physical Law Perspective

generalize to new combinations not seen during training.            the in-template testing set. This can be explained by the fact
                                                                    that each training example in the 6-template set is exposed
Models. The first frame is used as the conditioning for
                                                                    ten times more frequently than those in the 60-template set,
video generation since the initial objects are static. We
                                                                    allowing it to better fit the in-template tasks associated with
found that smaller models such as DiT-S struggled with
                                                                    template 6. Furthermore, we conducted an additional ex-
complex videos, so we mainly used DiT-B and DiT-XL. All
                                                                    periment using a DiT-B model on the full 60 templates to
models were trained for 1000K gradient steps on 64 Nvidia
                                                                    verify the importance of model scaling. As expected, the
A100 GPUs with a batch size of 256, ensuring convergence.
                                                                    abnormal rate increases to 24%. These results suggest that
To better capture the complexity of physical events, we
                                                                    both model capacity and coverage of the combination space
increased the resolution to 256x256 with 32 frames.
                                                                    are crucial for combinatorial generalization. This insight
Evaluation Metrics. In the ID/OOD setting, scenes are               implies that scaling laws for video generation should focus
simple (e.g., 1–2 colored balls on a plain background), en-         on increasing combination diversity, rather than merely scal-
abling reliable position and velocity estimation via pixel          ing up data volume. Some generated videos can be found in
averaging and frame differencing. In contrast, the combina-         Figure 21, Figure 22, Figure 23, and Figure 24.
torial setting includes many irregularly shaped and similarly
colored objects, making pixel assignments ambiguous and             5. Deeper Analysis
position estimation unreliable. We also tested methods such
as Hough circle detection and pretrained object detectors,          In this section, we aim to investigate the generalization
but they resulted in significant errors. Given these chal-          mechanism of a video generation model, through systemic
lenges, we excluded velocity as a metric.                           experimental designs. Based on the findings, we try to
                                                                    identify certain patterns in combinatorial generalization that
Instead, we rely on a combination of objective video fidelity
                                                                    might be helpful in harnessing or prompting the models.
metrics and human evaluation. We use several metrics to as-
sess the fidelity of the generated videos compared to ground        5.1. Understanding Generalization from Interpolation
truth. Frechet Video Distance (FVD) (Unterthiner et al.,                 and Extrapolation
2018) calculates the feature distances between generated
and real videos using features from Inflated-3D ConvNets            The generalization ability of a model originates from its
(I3D) pretrained on Kinetics-400 (Carreira & Zisserman,             interpolation and extrapolation ability (Xu et al., 2020;
2017). SSIM and PSNR (Wang et al., 2004) are pixel-level            Balestriero et al., 2021). In this section, we design ex-
metrics: SSIM evaluates brightness, contrast, and structural        periments to explore the limits of these abilities for a video
similarity, while PSNR measures the ratio between peak              generation model. We design datasets which delibrately
signal and mean squared error, both averaged across frames.         leave out some latent values, i.e. velocity. After training, we
LPIPS (Zhang et al., 2018) gauges the perceptual similarity         test model’s prediction on both seen and unseen scenarios.
between image patches. Since pixel-level metrics may not            We mainly focus on uniform motion and collision processes.
fully capture physical plausibility, we also include human          Uniform Motion. We create a series of training sets, where
evaluations, reporting the abnormal ratio of videos gener-          a certain range of velocity is absent. Each set contains 200K
ated that violate physical laws assessed by humans. This            videos to ensure fairness. As shown in Figure 5 (1)-(2),
combined approach offers a comprehensive evaluation for             with a large gap in the training set, the model tends to gen-
physical correctness in the complex setting.                        erate videos where the velocity is high or low to resemble
                                                                    the training data when initial frames show middle-range
4.2. Scaling Law Observed for Combinatorial
                                                                    velocities. We find that the video generation model’s OOD
     Generalization
                                                                    accuracy is closely related to the size of the gap, as seen
It requires higher resolution, much more training iterations,       in Figure 5 (3), when the gap is reduced, the model cor-
and larger model sizes to perform well on this task due             rectly interpolates for most of the OOD data. Moreover, as
to increased complexity. Consequently, we are unable to             shown in Figure 5 (4) and (5), when a subset of the miss-
conduct a comprehensive sweep of all data and model size            ing range is reintroduced (without increasing the amount of
combinations as in Section 3. Therefore, we start with the          data), the model exhibits stronger interpolation abilities. In
largest model, DiT-XL, to study data scaling behavior for           total, In Section 3, the evaluation is strictly OOD extrapola-
combinatorial generalization. As shown in Table 2, when             tion. In this setting, simply increasing the amount of data
the number of templates increases from 6 to 60, all metrics         or model size does not significantly improve performance
improve on the out-of-template testing sets. Notably, the           due to the difficulty of truly grasping the physical law and
abnormal rate for human evaluation significantly reduces            true extrapolation. In contrast, Figure 5 reveals a transition
from 67% to 10%. Conversely, the model trained with 6 tem-          from extrapolation to interpolation. As the gap between the
plates achieves the best SSIM, PSNR, and LPIPS scores on            adjacent training regions narrows, model performance on


                                                                6

## Page 7

How Far is Video Generation from World Model: A Physical Law Perspective

       Table 2: Combinatorial generalization results. The results are presented in the format of {in-template result} /
                                                 {out-of-template result}.

                Model       #Templates                             FVD (↓)       SSIM (↑)          PSNR (↑)      LPIPS (↓)      Abnormal (↓)
                DiT-XL                                        6   18.2 / 22.1   0.973 / 0.943     32.8 / 25.5   0.028 / 0.082     3% / 67%
                DiT-XL                                       30   19.5 / 19.7   0.973 / 0.950     32.7 / 27.1   0.028 / 0.065     3% / 18%
                DiT-XL                                       60   17.6 / 18.7   0.972 / 0.951     32.4 / 27.3   0.030 / 0.062     2% / 10%
                DiT-B                                        60   18.4 / 21.4   0.967 / 0.949     30.9 / 27.0   0.035 / 0.066     3% / 24%

the test set improves, reflecting the model’s stronger ability                                  ward the high-speed range. In contrast, the Set-2 model
to interpolate.                                                                                 occasionally produces videos with negative velocities, as
                                                                                                highlighted by the green circle. For instance, a low-speed
Collision. It involves multiple variables and is more chal-
                                                                                                ball moving from left to right may suddenly reverse di-
lenging since the model has to learn a two-dimensional
                                                                                                rection after its condition frames. This could occur since
nonlinear function. Specifically, we exclude one or more
                                                                                                the model identifies reversed training videos as the clos-
square regions from the training set of initial velocities for
                                                                                                est match for low-speed balls. This distinction between
two balls and then assess the velocity prediction error after
                                                                                                the two models suggests that the video generation model
the collision. For each velocity point, we sample a grid
                                                                                                is influenced by “deceptive” examples in the training data.
of radius parameters to generate multiple video cases and
                                                                                                Rather than abstracting universal rules, the model appears
compute the average error. As shown in Figure 6 (1)-(2),
                                                                                                to rely on memorization and case-based imitation for OOD
the video generation model’s extrapolation error induces
                                                                                                generalization.
an intringuing discrepancy among OOD points: For the
OOD velocity combinations that lie within the convex hull                                       5.3. How Does Diffusion Model Retrieve Data?
of the training set, i.e., the internal red squares in the yellow
region, the model generalizes well. However, the model                                          We aim to investigate the ways a video model performs
experiences large errors when the latent values lie in the                                      case matching—identifying close training examples for a
exterior space of the convex hull of the training set.                                          given test input. We use uniform linear motion for this
                                                                                                study. Specifically, we compare four attributes, i.e., color,
5.2. Memorization or Generalization                                                             shape, size, and velocity, in a pairwise manner. Through
Previous work (Hu et al., 2024) indicates that LLMs rely                                        comparisons, we seek to determine the model’s preference
on memorization, reproducing training cases during infer-                                       for relying on specific attributes in case matching.
ence instead of learning the underlying rules for tasks like
                                                                                                Every attribute has two disjoint sets of values. For each
addition arithmetic. In this section, we investigate whether
                                                                                                pair of attributes, there are four types of combinations. We
video generation models display similar behavior, memo-
                                                                                                use two combinations for training and the remaining two
rizing data rather than understanding physical laws, which
                                                                                                for testing. For example, we compare color and shape in
limits their generalization to unseen data.
                                                                                                Figure 8 (1). Videos of red balls and blue squares with the
We train our model on               Set-1 w.o. flip     Set-2 w. flip                           same range of size and velocity are used for training. At test
uniform motion videos                                                                           time, a blue ball changes shape into a square immediately




                               Velocity of generated video
with velocities v ∈                                                                             after the condition frames, while a red square transforms
[2.5, 4.0], using the                                                                           into a ball. We observed no exceptions on 1,400 test cases,
first three frames as in-                                                                       showing that the model prioritizes color over shape for case
put conditions. Two                                                                             matching. A similar trend is observed in the comparisons
training sets are used:                                                                         of size vs. shape and velocity vs. shape, as illustrated in
Set-1 only contains                                                                             Figure 8 (2)-(3), indicating that shape is the least prioritized
balls moving from left                                                                          attribute. This suggests that diffusion-based video models
to right, while Set-2                                                                           inherently favor other attributes over shape, which may ex-
includes movement in                                                                            plain why current open-set video generation models usually
                                   Velocity of conditioned frames
both directions, by us-                                                                         struggle with shape preservation.
ing horizontal flipping     Figure 7: The example of uniform                                    The other three attribute pairs are presented in Figure 9. For
at training time. In        motion illustrating memorization.                                   the continuous attributes of velocity and size, we selected
evaluation, we focus
                                                                                                two distinct values at the extreme boundaries to create bi-
on low-speed balls (v ∈ [1.0, 2.5]), which were not present
                                                                                                nary comparisons: 1.0 and 4.0 for velocity, and 0.7 and 1.4
in the training data. As shown in Figure 7, the Set-1 model
                                                                                                for size. For the comparison of color vs. size, the train-
generates videos with only positive velocities, biased to-

                                                                                          7

## Page 8

How Far is Video Generation from World Model: A Physical Law Perspective

                                                                                                    Velocity of conditioned frames v.s. Velocity of generated video




Figure 5: Uniform motion video generation. Models are trained on datasets with a missing middle velocity range. For example, in the first
figure, training velocities cover [1.0, 1.25] and [3.75, 4.0], excluding the middle range. When evaluated with velocity condition from the
missing range [1.25, 3.75], the generated velocity tends to shift away from the initial condition, breaking the Law of Inertia.

                                                                                                                                                                                                or                              or                               e
                                                                                                                                                                               0.5           co l     training   evaluation   co l   training   evaluation    si z           training   evaluation
                                                                                                                                                                               0.4
                                                                                                                                                                                 Error
                                                                                                                                                                               0.3
                                                                                                                                                                              0.2
                                                                                                                                                                              0.1            blue                             blue                           large
                                                                                                                                                                              0.0
                                       4                                                4                                    4                                                4
                                   3                                                3                                    3                                                3
0       1
                               2              0   1
                                                                                2           0   1
                                                                                                                     2                  0   1
                                                                                                                                                                      2                       red                             red                            small
            2   3   4      1                            2    3      4       1                        2   3   4   1                              2      3   4      1
                                                                                                                                                                                                     small        large              slow        fast                        slow         fast

Figure 6: Collision video generation. Models are trained on the                                                                                                                               GT
                                                                                                                                                                                                                                                                     large

yellow region and evaluated on data points in both the yellow (ID)
and red (OOD) regions. When the OOD range is surrounded by the                                                                                                                                Pred

training region, the OOD generalization error remains relatively                                                                                                                              GT                                                                     small
small and comparable to the ID error.
                                                                                                                                                                                              Pred

    or                                                        e                                                          cit
co l            training                   evaluation       si z                training            evaluation              y               training           evaluation
                                                                                                                 velo
                                                                                                                                                                                             Figure 9: Uniform motion. (1) Color v.s. size, (2) Color v.s.
 blue                                                       large                                                fast                                                                        velocity, (3) Size v.s. velocity. The change in velocity is evident
                                                                                                                                                                                             when comparing the ground truth with the predicted videos.
 red                                                        small                                                    slow

                                               shape                                                     shape                                                     shape                     can actually enable conceptually-combinable video gen-
                                                                    large                                                        fast
                                                                                                                                                                                             eration? In this section, we idenfify three foundamental
                                                                    small                                                        slow
                                                                                                                                                                                             combinatorial patterns through experimental design.
                                                        generated videos (gray represents condition frames)
                                                                                                                                                                                             Attribute composition. As shown in Figure 14 (1)-(2), cer-
Figure 8: Uniform motion. (1) Color v.s. shape, (2) Size v.s. shape,                                                                                                                         tain attribute pairs—such as velocity and size, or color and
(3) Velocity v.s. shape. The arrow ⇒ signifies that the generated                                                                                                                            size—exhibit some degree of combinatorial generalization.
videos shift from their specified conditions to resemble similar
training cases. For example, in the first figure, the model is trained                                                                                                                       Spatial composition. As given by Figure 11 (left side) in
on videos of blue balls and red squares. When conditioned with a                                                                                                                             the Appendix, the training data contain two distinct types
blue ball, as shown in the bottom, it transforms into a blue square,                                                                                                                         of physical events. One type involves a blue square moving
i.e., mimicking the training case by color.                                                                                                                                                  horizontally with a constant velocity while a red ball remains
                                                                                                                                                                                             stationary. In contrast, the other type depicts a red ball
ing set consists of: (1) red, small balls and (2) blue, large                                                                                                                                moving toward and then bouncing off a wall, while the blue
balls. During evaluation, across 202 evaluation cases, the                                                                                                                                   square remains stationary. At test time, when the red ball
size was consistently transformed while the color remained                                                                                                                                   and the blue square are moving simultaneously, the model
fixed, clearly demonstrating that the color > size. Similar                                                                                                                                  is able to correctly generate the movement of both balls.
observations are evident in Figure 9 (2) and (3), leading to                                                                                                                                 Temporal combination. As illustrated on the right side
the conclusion that color > velocity and size > velocity.                                                                                                                                    of Figure 11, when the training data includes distinct physi-
Based on the above analysis, we establish the prioritization                                                                                                                                 cal events—half featuring two balls colliding without bounc-
order as color > size > velocity > shape.                                                                                                                                                    ing and the other half showing a red ball bouncing off a
                                                                                                                                                                                             wall—the model learns to combine these events temporally.
5.4. Complex Combinatorial Generalization
                                                                                                                                                                                             Consequently, when the balls collide near the wall, the
In Section 4, we show that scaling the data coverage can                                                                                                                                     model accurately predicts the collision and the blue ball
boost combinatorial generalization. But what kind of data                                                                                                                                    will rebound off the wall with unchanged velocity.

                                                                                                                                                                                         8

## Page 9

How Far is Video Generation from World Model: A Physical Law Perspective

Therefore, the video generation model can identify basic                   aim to learn models that can accurately predict how an
physical events in the training set and combine them across                environment evolves after some actions are taken. Previ-
attributes, time, and space to generate videos featuring com-              ously, they often operated in an abstracted space and were
plex chains of physical events.                                            used in reinforcement learning (Sutton, 2018) to enable
                                                                           planning (Silver et al., 2016; Schrittwieser et al., 2020) or
5.5. Is Video Sufficient for Complete Physics Modeling?                    facilitate policy learning through virtual interactions (Hafner
For a video generation model to function as a world model,                 et al., 2019; 2020; Yue et al., 2023). With the advancement
the visual representation must provide sufficient informa-                 of generative models, world models can now directly work
tion for complete physics modeling. In our experiments, we                 with visual observations by employing a general frame-
found that visual ambiguity leads to significant inaccuracies              work of conditioned video generation. For example, in
in fine-grained physics modeling. For example, in Figure 10,               autonomous driving (Hu et al., 2023; Jia et al., 2023; Gao
it is difficult to determine if a ball can pass through a gap              et al., 2024; Zheng et al., 2024), the condition is the driver’s
based on vision alone when the size difference is at the pixel             operations, while in robot world models (Yang et al., 2023;
level, leading to visually plausible but incorrect results. Sim-           Black et al., 2023; 1xw, 2024), the condition is often the
ilarly, visual ambiguity in the horizontal position of a ball              control signals. Genie (Bruce et al., 2024) instead recovers
relative to a block can result in different outcomes. These                the conditions from video games in an unsupervised way. In
findings suggest that relying solely on visual representations,            our physical law discovery setting, it does not require a per-
may be inadequate for accurate physics modeling.                           step action/condition since the physical event is determined
                                                                           by the underlying laws once an initial state is specified. See
                                                                           more related works in Appendix A.

                                                                           7. Conclusion and Discussion
                                                                           Conclusion. Video generation is believed to be a promising
Figure 10: First row: Ground truth; second row: generated video.           way toward scalable world models. However, its capability
Ambiguities in visual representation result in inaccuracies in fine-       to learn physical laws from visual observations has not yet
grained physics modeling.                                                  been verified. We conducted the first systematic study in
6. Related Works                                                           this area by examining its generalization performance in
                                                                           three typical scenarios: in-distribution, out-of-distribution
Video generation. Open-set video generation is mainly
                                                                           (OOD), and combinatorial generalization. The findings in-
based on diffusion models (Rombach et al., 2022; Ho et al.,
                                                                           dicate that scaling alone cannot address the OOD problem,
2022b;a; He et al., 2024) or auto-regressive models (Yu et al.,
                                                                           although it does enhance performance in other scenarios.
2023a;b; Kondratyuk et al., 2023). These models often re-
                                                                           Our in-depth analysis suggests that the generalization of the
quire a pre-trained image or video VAE (Kingma, 2013;
                                                                           video model is based more on referencing similar training
Van Den Oord et al., 2017) for data compression to improve
                                                                           examples than learning universal rules. We observed a prior-
computational efficiency. Some approaches leverage pre-
                                                                           itization order of the color > size > velocity > shape in this
trained text-to-image (T2I) models for zero-shot (Khacha-
                                                                           “case-based” behavior. In conclusion, our study suggests
tryan et al., 2023; Zhang et al., 2023b) or few-shot (Wu et al.,
                                                                           that naive scaling is insufficient to discover physical laws.
2023) video generation. Furthermore, Image-to-Video (I2V)
generation (Zeng et al., 2024; Girdhar et al., 2023; Zhang                 Disccusion. The insights from our study have practical im-
et al., 2023a) shows that video quality improves substan-                  plications for real-world scenarios. Real-world video data
tially when conditioned on an image. The Diffusion Trans-                  is inherently vast, continuous, and high-dimensional, mak-
former (DiT) (Peebles & Xie, 2023) demonstrates a better                   ing it much harder to comprehensively cover compared to
scaling behavior than U-Net (Ronneberger et al., 2015) for                 pure language data. For instance, in real-world robotics,
T2I generation. Sora (Brooks et al., 2024) leverages the                   factors such as object velocity, joint configurations, camera
DiT architecture to directly operate on space-time patches                 perspectives, background noise, and task goals vary across
of latent video and image codes. Our model follows Sora’s                  a continuous and combinatorially large space. Our results
architecture and conceptually aligns with I2V generation,                  suggest a path forward for addressing these challenges - in-
relying on image(s) for conditioning instead of text prompts.              creasing the combinatorial diversity of training data leads to
There are several previous work evaluating the physical un-                significantly better performance in physical video modeling.
derstanding of large video models (Bansal et al., 2024; Sun                Moreover, our findings imply that model scaling is most
et al., 2024; Liao et al., 2024) and benchmarks evaluating                 effective when supported by a sufficiently diverse training
large video models more broadly (Huang et al., 2024; Liu                   distribution. This has direct implications for fututre work to
et al., 2024).                                                             design both datasets and models that can generalize robustly
                                                                           in complex, real-world environments.
World model. World models (Ha & Schmidhuber, 2018)

                                                                       9

## Page 10

How Far is Video Generation from World Model: A Physical Law Perspective

Impact Statement                                                     Bommasani, R., Hudson, D. A., Adeli, E., Altman, R.,
                                                                       Arora, S., von Arx, S., Bernstein, M. S., Bohg, J., Bosse-
This paper presents work whose goal is to advance the field            lut, A., Brunskill, E., et al. On the opportunities and risks
of Machine Learning. There are many potential societal                 of foundation models. arXiv preprint arXiv:2108.07258,
consequences of our work, none of which we feel must be                2021. 1
specifically highlighted here.
                                                                     Bouman, K. L., Xiao, B., Battaglia, P., and Freeman, W. T.
References                                                             Estimating the material properties of fabric from video.
                                                                       In Proceedings of the IEEE international conference on
1x world model. 2024. URL https://www.1x.tech/                         computer vision, pp. 1984–1991, 2013. 15
  discover/1x-world-model. 9
                                                                     Brooks, T., Peebles, B., Holmes, C., DePue, W., Guo, Y.,
Allen, K. R., Smith, K. A., and Tenenbaum, J. B. Rapid trial-          Jing, L., Schnurr, D., Taylor, J., Luhman, T., Luhman,
  and-error learning with simulation supports flexible tool            E., Ng, C., Wang, R., and Ramesh, A. Video generation
  use and physical reasoning. Proceedings of the National              models as world simulators. 2024. URL https://
  Academy of Sciences, 117(47):29302–29310, 2020. 15                   openai.com/research. 1, 3, 9, 16, 22

Ates, T., Atesoglu, M. S., Yigit, C., Kesen, I., Kobas, M.,          Brown, T. B. Language models are few-shot learners. arXiv
  Erdem, E., Erdem, A., Goksun, T., and Yuret, D. Craft:               preprint arXiv:2005.14165, 2020. 1
  A benchmark for causal reasoning about forces and inter-
  actions. arXiv preprint arXiv:2012.04293, 2020. 15                 Bruce, J., Dennis, M. D., Edwards, A., Parker-Holder, J.,
                                                                       Shi, Y., Hughes, E., Lai, M., Mavalankar, A., Steiger-
Bakhtin, A., van der Maaten, L., Johnson, J., Gustafson, L.,           wald, R., Apps, C., et al. Genie: Generative interactive
  and Girshick, R. Phyre: A new benchmark for physical                 environments. In Forty-first International Conference on
  reasoning. Advances in Neural Information Processing                 Machine Learning, 2024. 9
  Systems, 32, 2019. 5, 15
                                                                     Byeon, M., Park, B., Kim, H., Lee, S., Baek,
Balestriero, R., Pesenti, J., and LeCun, Y. Learning in                W., and Kim, S.   Coyo-700m: Image-text pair
  high dimension always amounts to extrapolation. arXiv                dataset. https://github.com/kakaobrain/
  preprint arXiv:2110.09485, 2021. 6                                   coyo-dataset, 2022. 16

Bansal, H., Lin, Z., Xie, T., Zong, Z., Yarom, M., Bitton,           Cao, Q., Wang, D., Li, X., Chen, Y., Ma, C., and Yang, X.
  Y., Jiang, C., Sun, Y., Chang, K.-W., and Grover, A.                 Teaching video diffusion model with latent physical phe-
  Videophy: Evaluating physical commonsense for video                  nomenon knowledge. arXiv preprint arXiv:2411.11343,
  generation. arXiv preprint arXiv:2406.03520, 2024. 9                 2024. 15

Beaumont, R. and Schuhmann, C.      Laion-                           Carreira, J. and Zisserman, A. Quo vadis, action recogni-
  aesthetics v1.     https://github.com/                               tion? a new model and the kinetics dataset. In proceed-
  LAION-AI/laion-datasets/blob/main/                                   ings of the IEEE Conference on Computer Vision and
  laion-aesthetic.md, 2022. 16                                         Pattern Recognition, pp. 6299–6308, 2017. 6

                                                                     de Silva, B. M., Higdon, D. M., Brunton, S. L., and Kutz,
Bell, S., Upchurch, P., Snavely, N., and Bala, K. Mate-
                                                                       J. N. Discovery of physics from data: Universal laws and
  rial recognition in the wild with the materials in context
                                                                       discrepancies. Frontiers in artificial intelligence, 3:25,
  database. In Proceedings of the IEEE conference on
                                                                       2020. 15
  computer vision and pattern recognition, pp. 3479–3487,
  2015. 15                                                           Diederik, P. K. and Ba, J. Adam: A method for stochastic
                                                                       optimization. In ICLR, 2015. 16
Black, K., Nakamoto, M., Atreya, P., Walke, H., Finn, C.,
  Kumar, A., and Levine, S. Zero-shot robotic manipulation           Du, Y. and Kaelbling, L. Compositional generative model-
  with pretrained image-editing diffusion models. arXiv                ing: A single model is not all you need. arXiv preprint
  preprint arXiv:2310.10639, 2023. 9                                   arXiv:2402.01103, 2024. 2

Blattmann, A., Dockhorn, T., Kulal, S., Mendelevitch, D.,            Gadre, S. Y., Ilharco, G., Fang, A., Hayase, J., Smyrnis, G.,
  Kilian, M., Lorenz, D., Levi, Y., English, Z., Voleti, V.,           Nguyen, T., Marten, R., Wortsman, M., Ghosh, D., Zhang,
  Letts, A., et al. Stable video diffusion: Scaling latent             J., Orgad, E., Entezari, R., Daras, G., Pratt, S., Ramanu-
  video diffusion models to large datasets. arXiv preprint             jan, V., Bitton, Y., Marathe, K., Mussmann, S., Vencu, R.,
  arXiv:2311.15127, 2023. 17                                           Cherti, M., Krishna, R., Koh, P. W., Saukh, O., Ratner,

                                                                10

## Page 11

How Far is Video Generation from World Model: A Physical Law Perspective

  A. J., Song, S., Hajishirzi, H., Farhadi, A., Beaumont, R.,         Ho, J., Salimans, T., Gritsenko, A., Chan, W., Norouzi, M.,
  Oh, S., Dimakis, A. G., Jitsev, J., Carmon, Y., Shankar, V.,          and Fleet, D. J. Video diffusion models. Advances in
  and Schmidt, L. Datacomp: In search of the next gener-               Neural Information Processing Systems, 35:8633–8646,
  ation of multimodal datasets. ArXiv, abs/2304.14108,                  2022b. 9
  2023. URL https://api.semanticscholar.
  org/CorpusID:258352812. 16                                          Hong, W., Ding, M., Zheng, W., Liu, X., and Tang, J.
                                                                        Cogvideo: Large-scale pretraining for text-to-video gener-
Gao, S., Yang, J., Chen, L., Chitta, K., Qiu, Y., Geiger,               ation via transformers. arXiv preprint arXiv:2205.15868,
  A., Zhang, J., and Li, H. Vista: A generalizable driving              2022. 17
  world model with high fidelity and versatile controllabil-
  ity. arXiv preprint arXiv:2405.17398, 2024. 9                       Hu, A., Russell, L., Yeo, H., Murez, Z., Fedoseev, G.,
                                                                        Kendall, A., Shotton, J., and Corrado, G. Gaia-1: A
Girdhar, R., Gustafson, L., Adcock, A., and van der Maaten,             generative world model for autonomous driving. arXiv
  L. Forward prediction for physical reasoning. arXiv                   preprint arXiv:2309.17080, 2023. 1, 9
  preprint arXiv:2006.10734, 2020. 15
                                                                      Hu, Y., Tang, X., Yang, H., and Zhang, M. Case-based or
Girdhar, R., Singh, M., Brown, A., Duval, Q., Azadi, S.,                rule-based: How do transformers do the math? ICML,
  Rambhatla, S. S., Shah, A., Yin, X., Parikh, D., and                  2024. 2, 7, 22
  Misra, I. Emu video: Factorizing text-to-video gener-
                                                                      Huang, Z., He, Y., Yu, J., Zhang, F., Si, C., Jiang, Y., Zhang,
  ation by explicit image conditioning. arXiv preprint
                                                                       Y., Wu, T., Jin, Q., Chanpaisit, N., et al. Vbench: Compre-
  arXiv:2311.10709, 2023. 9
                                                                        hensive benchmark suite for video generative models. In
Groth, O., Fuchs, F. B., Posner, I., and Vedaldi, A. Shapes-            Proceedings of the IEEE/CVF Conference on Computer
  tacks: Learning vision-based physical intuition for gen-             Vision and Pattern Recognition, pp. 21807–21818, 2024.
  eralised object stacking. In Proceedings of the european              9
  conference on computer vision (eccv), pp. 702–717, 2018.
                                                                      Isola, P., Zhu, J.-Y., Zhou, T., and Efros, A. A. Image-
  15
                                                                         to-image translation with conditional adversarial net-
Ha, D. and Schmidhuber, J. Recurrent world models facil-                works.     2017 IEEE Conference on Computer Vi-
  itate policy evolution. Advances in neural information                 sion and Pattern Recognition (CVPR), pp. 5967–5976,
  processing systems, 31, 2018. 9                                        2016. URL https://api.semanticscholar.
                                                                         org/CorpusID:6200260. 16
Hafner, D., Lillicrap, T., Ba, J., and Norouzi, M. Dream to
  control: Learning behaviors by latent imagination. arXiv            Jia, F., Mao, W., Liu, Y., Zhao, Y., Wen, Y., Zhang,
  preprint arXiv:1912.01603, 2019. 9                                     C., Zhang, X., and Wang, T. Adriver-i: A general
                                                                         world model for autonomous driving. arXiv preprint
Hafner, D., Lillicrap, T., Norouzi, M., and Ba, J. Mas-                  arXiv:2311.13549, 2023. 9
  tering atari with discrete world models. arXiv preprint
  arXiv:2010.02193, 2020. 9                                           Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B.,
                                                                        Chess, B., Child, R., Gray, S., Radford, A., Wu, J., and
Hafner, D., Pasukonis, J., Ba, J., and Lillicrap, T. Mastering          Amodei, D. Scaling laws for neural language models.
  diverse domains through world models. arXiv preprint                  arXiv preprint arXiv:2001.08361, 2020. 1
  arXiv:2301.04104, 2023. 19
                                                                      Khachatryan, L., Movsisyan, A., Tadevosyan, V., Henschel,
He, C., Shen, Y., Fang, C., Xiao, F., Tang, L., Zhang, Y.,              R., Wang, Z., Navasardyan, S., and Shi, H. Text2video-
  Zuo, W., Guo, Z., and Li, X. Diffusion models in low-                 zero: Text-to-image diffusion models are zero-shot video
  level vision: A survey. arXiv preprint arXiv:2406.11138,              generators. In Proceedings of the IEEE/CVF Interna-
  2024. 9                                                               tional Conference on Computer Vision, pp. 15954–15964,
                                                                        2023. 9
Ho, J., Jain, A., and Abbeel, P. Denoising diffusion proba-
  bilistic models. Advances in neural information process-            Kingma, D. P. Auto-encoding variational bayes. arXiv
  ing systems, 33:6840–6851, 2020. 15                                   preprint arXiv:1312.6114, 2013. 9
Ho, J., Chan, W., Saharia, C., Whang, J., Gao, R., Gritsenko,         Kondratyuk, D., Yu, L., Gu, X., Lezama, J., Huang, J.,
  A., Kingma, D. P., Poole, B., Norouzi, M., Fleet, D. J.,              Hornung, R., Adam, H., Akbari, H., Alon, Y., Birodkar,
  et al. Imagen video: High definition video generation                 V., et al. Videopoet: A large language model for zero-shot
  with diffusion models. arXiv preprint arXiv:2210.02303,               video generation. arXiv preprint arXiv:2312.14125, 2023.
  2022a. 9                                                              9

                                                                 11

## Page 12

How Far is Video Generation from World Model: A Physical Law Perspective

Liao, M., Ye, Q., Zuo, W., Wan, F., Wang, T., Zhao, Y.,              Schrittwieser, J., Antonoglou, I., Hubert, T., Simonyan, K.,
  Wang, J., Zhang, X., et al. Evaluation of text-to-video              Sifre, L., Schmitt, S., Guez, A., Lockhart, E., Hassabis,
  generation models: A dynamics perspective. Advances                  D., Graepel, T., et al. Mastering atari, go, chess and shogi
  in Neural Information Processing Systems, 37:109790–                 by planning with a learned model. Nature, 588(7839):
  109816, 2024. 9                                                      604–609, 2020. 9

Lin, S., Liu, B., Li, J., and Yang, X. Common diffusion noise        Silver, D., Huang, A., Maddison, C. J., Guez, A., Sifre, L.,
  schedules and sample steps are flawed. In Proceedings                Van Den Driessche, G., Schrittwieser, J., Antonoglou, I.,
  of the IEEE/CVF winter conference on applications of                  Panneershelvam, V., Lanctot, M., et al. Mastering the
  computer vision, pp. 5404–5411, 2024. 16                              game of go with deep neural networks and tree search.
                                                                        nature, 529(7587):484–489, 2016. 9
Liu, Y., Cun, X., Liu, X., Wang, X., Zhang, Y., Chen, H.,
  Liu, Y., Zeng, T., Chan, R., and Shan, Y. Evalcrafter:             Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar, A., Er-
  Benchmarking and evaluating large video generation                   mon, S., and Poole, B. Score-based generative modeling
  models. In Proceedings of the IEEE/CVF Conference                    through stochastic differential equations. arXiv preprint
  on Computer Vision and Pattern Recognition, pp. 22139–               arXiv:2011.13456, 2020. 15
  22149, 2024. 9                                                     Su, J., Ahmed, M., Lu, Y., Pan, S., Bo, W., and Liu, Y.
                                                                       Roformer: Enhanced transformer with rotary position
Loshchilov, I. Decoupled weight decay regularization. arXiv
                                                                       embedding. Neurocomputing, 568:127063, 2024. 3
  preprint arXiv:1711.05101, 2017. 16
                                                                     Sun, K., Huang, K., Liu, X., Wu, Y., Xu, Z., Li, Z., and Liu,
Melnik, A., Schiewer, R., Lange, M., Muresanu, A., Saeidi,             X. T2v-compbench: A comprehensive benchmark for
 M., Garg, A., and Ritter, H. Benchmarks for physical                  compositional text-to-video generation. arXiv preprint
 reasoning ai. arXiv preprint arXiv:2312.10728, 2023. 15               arXiv:2407.14505, 2024. 9
Peebles, W. and Xie, S. Scalable diffusion models with               Sutton, R. S. Reinforcement learning: An introduction. A
  transformers. In Proceedings of the IEEE/CVF Interna-                Bradford Book, 2018. 9
  tional Conference on Computer Vision, pp. 4195–4205,
  2023. 9, 16                                                        Unterthiner, T., Van Steenkiste, S., Kurach, K., Marinier, R.,
                                                                       Michalski, M., and Gelly, S. Towards accurate generative
Riveland, R. and Pouget, A. Natural language instructions              models of video: A new metric & challenges. arXiv
  induce compositional generalization in networks of neu-              preprint arXiv:1812.01717, 2018. 6
  rons. Nature Neuroscience, 27(5):988–999, 2024. 3,
  19                                                                 Van Den Oord, A., Vinyals, O., et al. Neural discrete rep-
                                                                       resentation learning. Advances in neural information
Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and                 processing systems, 30, 2017. 9
  Ommer, B. High-resolution image synthesis with latent
                                                                     Wang, W., Yang, H., Tuo, Z., He, H., Zhu, J.,
  diffusion models. In Proceedings of the IEEE/CVF con-
                                                                      Fu, J., and Liu, J.        Swap attention in spa-
  ference on computer vision and pattern recognition, pp.
                                                                      tiotemporal diffusions for text-to-video generation.
 10684–10695, 2022. 9
                                                                      2023. URL https://api.semanticscholar.
Ronneberger, O., Fischer, P., and Brox, T. U-net: Con-                org/CorpusID:258762479. 16
  volutional networks for biomedical image segmenta-                 Wang, X., Zhang, X., Zhu, Y., Guo, Y., Yuan, X., Xiang,
  tion. In Medical image computing and computer-assisted              L., Wang, Z., Ding, G., Brady, D., Dai, Q., and Fang,
  intervention–MICCAI 2015: 18th international confer-                L. Panda: A gigapixel-level human-centric video dataset.
  ence, Munich, Germany, October 5-9, 2015, proceedings,              In 2020 IEEE/CVF Conference on Computer Vision and
  part III 18, pp. 234–241. Springer, 2015. 9                         Pattern Recognition (CVPR), pp. 3265–3275, 2020. doi:
                                                                      10.1109/CVPR42600.2020.00333. 16
Salimans, T. and Ho, J. Progressive distillation for
  fast sampling of diffusion models. arXiv preprint                  Wang, Z., Bovik, A. C., Sheikh, H. R., and Simoncelli, E. P.
  arXiv:2202.00512, 2022. 16                                          Image quality assessment: from error visibility to struc-
                                                                      tural similarity. IEEE transactions on image processing,
Schott, L., Von Kügelgen, J., Träuble, F., Gehler, P., Rus-
                                                                      13(4):600–612, 2004. 6
  sell, C., Bethge, M., Schölkopf, B., Locatello, F., and
  Brendel, W. Visual representation learning does not gen-           Weitnauer, E., Goldstone, R. L., and Ritter, H. Perception
  eralize strongly within the same domain. arXiv preprint             and simulation during concept learning. Psychological
  arXiv:2107.08221, 2021. 22                                          Review, 2023. 15

                                                                12

## Page 13

How Far is Video Generation from World Model: A Physical Law Perspective

Wu, J., Lim, J. J., Zhang, H., Tenenbaum, J. B., and Free-            Yue, Y., Kang, B., Xu, Z., Huang, G., and Yan, S. Value-
 man, W. T. Physics 101: Learning physical object prop-                 consistent representation learning for data-efficient rein-
 erties from unlabeled videos. In BMVC, volume 2, pp. 7,                forcement learning. In Proceedings of the AAAI Confer-
 2016. 15                                                               ence on Artificial Intelligence, 2023. 9

Wu, J. Z., Ge, Y., Wang, X., Lei, S. W., Gu, Y., Shi, Y.,             Yue, Y., Wang, Y., Kang, B., Han, Y., Wang, S., Song, S.,
 Hsu, W., Shan, Y., Qie, X., and Shou, M. Z. Tune-a-                    Feng, J., and Huang, G. Deer-vla: Dynamic inference
 video: One-shot tuning of image diffusion models for                   of multimodal large language models for efficient robot
 text-to-video generation. In Proceedings of the IEEE/CVF               execution. Advances in Neural Information Processing
 International Conference on Computer Vision, pp. 7623–                 Systems, 2024. 1
 7633, 2023. 9                                                        Zeng, Y., Wei, G., Zheng, J., Zou, J., Wei, Y., Zhang, Y.,
                                                                        and Li, H. Make pixels dance: High-dynamic video
Xu, K., Zhang, M., Li, J., Du, S. S., Kawarabayashi, K.-i.,
                                                                        generation. In Proceedings of the IEEE/CVF Conference
  and Jegelka, S. How neural networks extrapolate: From
                                                                        on Computer Vision and Pattern Recognition, pp. 8850–
  feedforward to graph neural networks. arXiv preprint
                                                                        8860, 2024. 9
  arXiv:2009.11848, 2020. 6
                                                                      Zhang, R., Isola, P., Efros, A. A., Shechtman, E., and Wang,
Xue, C., Pinto, V., Gamage, C., Nikonova, E., Zhang, P.,                O. The unreasonable effectiveness of deep features as a
  and Renz, J. Phy-q as a measure for physical reasoning                perceptual metric. In Proceedings of the IEEE conference
  intelligence. Nature Machine Intelligence, 5(1):83–93,                on computer vision and pattern recognition, pp. 586–595,
  2023. 15                                                              2018. 6

Xue, T., Chen, B., Wu, J., Wei, D., and Freeman,                      Zhang, S., Wang, J., Zhang, Y., Zhao, K., Yuan, H., Qin, Z.,
 W. T. Video enhancement with task-oriented flow.                       Wang, X., Zhao, D., and Zhou, J. I2vgen-xl: High-quality
 International Journal of Computer Vision, pp. 1–20,                    image-to-video synthesis via cascaded diffusion models.
  2017. URL https://api.semanticscholar.                                arXiv preprint arXiv:2311.04145, 2023a. 9
  org/CorpusID:40412298. 16
                                                                      Zhang, Y., Wei, Y., Jiang, D., Zhang, X., Zuo, W., and Tian,
Yang, J., Gao, S., Qiu, Y., Chen, L., Li, T., Dai, B., Chitta,          Q. Controlvideo: Training-free controllable text-to-video
  K., Wu, P., Zeng, J., Luo, P., et al. Generalized predictive          generation. arXiv preprint arXiv:2305.13077, 2023b. 9
  model for autonomous driving. In Proceedings of the                 Zheng, W., Song, R., Guo, X., and Chen, L. Genad: Gen-
  IEEE/CVF Conference on Computer Vision and Pattern                    erative end-to-end autonomous driving. arXiv preprint
  Recognition, pp. 14662–14672, 2024. 1                                 arXiv:2402.11502, 2024. 9
Yang, M., Du, Y., Ghasemipour, K., Tompson, J., Schuur-
  mans, D., and Abbeel, P. Learning interactive real-world
  simulators. arXiv preprint arXiv:2310.06114, 2023. 1, 9

Yi, K., Gan, C., Li, Y., Kohli, P., Wu, J., Torralba, A.,
  and Tenenbaum, J. B. Clevrer: Collision events for
  video representation and reasoning. arXiv preprint
  arXiv:1910.01442, 2019. 15

Yu, L., Cheng, Y., Sohn, K., Lezama, J., Zhang, H., Chang,
  H., Hauptmann, A. G., Yang, M.-H., Hao, Y., Essa, I.,
  et al. Magvit: Masked generative video transformer. In
  Proceedings of the IEEE/CVF Conference on Computer
  Vision and Pattern Recognition, pp. 10459–10469, 2023a.
  9

Yu, L., Lezama, J., Gundavarapu, N. B., Versari, L., Sohn,
  K., Minnen, D., Cheng, Y., Gupta, A., Gu, X., Haupt-
  mann, A. G., et al. Language model beats diffusion–
  tokenizer is key to visual generation. arXiv preprint
  arXiv:2310.05737, 2023b. 3, 9, 16

                                                                 13

## Page 14

How Far is Video Generation from World Model: A Physical Law Perspective

Appendix Contents

A More related works                                                                                                     15

B Latent Video Diffusion Model                                                                                           15
   B.1 Diffusion preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   15
   B.2 VAE Architecture and Pretrain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     16
   B.3 VAE Reconstruction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    16
   B.4 DiT Implementation Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      16

C Detailed Experimental setup                                                                                            17
   C.1 Fundamental Physical Scenarios Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       17
   C.2 Combinatorial Experiments Evaluation Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        17

D Experiments on SOTA Video Generation Models                                                                            17
   D.1 Is the Prioritization Relevant to VAE? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    17
   D.2 Can pretrained models learn physical laws? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      18

E More Experiments and Discussions                                                                                       19
   E.1 Can Language and Numerics Aid in Learning Physical Laws? . . . . . . . . . . . . . . . . . . . . . . .            19
   E.2 Continuous Experiment for Pairwise Comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         19
   E.3 Principle Behind Data Retrieval in the Diffusion Model . . . . . . . . . . . . . . . . . . . . . . . . . . .      20
   E.4 Failure Cases in Combinatorial Generalization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     21

F Comparison with ID/OOD Generalization Works                                                                            22

G Visualization                                                                                                          23




                                                            14

## Page 15

How Far is Video Generation from World Model: A Physical Law Perspective


                 Spatial combinatorial generalization                          Temporal combinatorial generalization
                   train data                          test                       train data                        test
             uniform     only                 ground                        collision     bounce           ground
            motion only bounce                 truth     prediction           only         only             truth     prediction




Figure 11: Spatial and temporal combinatorial generalization. The two subsets of the training set contain disjoint physical events. However,
the trained model can combine these two types of events across spatial and temporal dimensions.



A. More related works
Physical reasoning. It refers to the ability to understand and predict the way objects will interact under certain conditions
according to physical laws. (Melnik et al., 2023) categorize physical reasoning tasks into passive and interactive tasks.
Passive tasks often require the AI to predict certain properties of objects, e.g., materials (Bell et al., 2015; Bouman et al.,
2013), physical parameters (Wu et al., 2016), stability of a physical system (Groth et al., 2018), or involve question-answering
for the agent to recognize conceptual differences (Weitnauer et al., 2023; Yi et al., 2019), or describe a physical scenario (Ates
et al., 2020). For interactive tasks, AI is required to control some objects in the environment to complete certain tasks based
on physical commonsense, e.g., solving classical mechanics puzzles (Bakhtin et al., 2019), flying a bird to reach a target
position (Xue et al., 2023), and using a tool (Allen et al., 2020). Two works closely related to ours are Girdhar et al. (2020)
and de Silva et al. (2020). Girdhar et al. (2020) introduce a forward prediction model to aid physical reasoning but do not
address what is learned in the prediction model. de Silva et al. (2020) attempt to discover universal physical laws from
data with abstracted internal states and human expertise introduced in the dynamic model design. Some works also aim to
incorporate physical knowledge into video generation models through manually designed modules (Cao et al., 2024). In
contrast, we focus on recovering physical laws from raw observation without any human priors, akin to a newborn baby.

B. Latent Video Diffusion Model
B.1. Diffusion preliminaries
Let p(x) be the real data distribution. Diffusion models (Ho et al., 2020; Song et al., 2020) learn the data distribution by
denoising samples from a noise distribution step-by-step. In this paper, we use the Gaussian diffusion models, where the
video V is progressively corrupted by gaussian noise ϵ ∼ N (0, I) during the forward process, denoted by
                                                              Vt = αt V + βt ϵ,                                                         (1)
where αt , βt are the
                  √ time-dependent noise scheduler. We use the original DDPM formulation (Ho et al., 2020), where
     √
αt = γt , βt = 1 − γt , γt is a monotonically decreasing scheduler from 1 to 0. The diffusion models are trained to

                                                                     15

## Page 16

How Far is Video Generation from World Model: A Physical Law Perspective

reverse the forward corruptions, denoted by
                                                                  h                      i
                                                                                       2
                                      EV ∼p(x),t∼U (0,I),ϵ∼N (0,I) ∥y − pθ (Vt , c, t)∥ ,                                     (2)

where the target y can be the corrupted noise ϵ, the original video V , or the velocity between data and noise. Following (Sal-
imans & Ho, 2022), we use the velocity prediction to train the video diffusion models, denoted by
                                                        p             √
                                                   y = 1 − γt ϵ − γt V.                                                     (3)
Also, to eliminate the training and inference gap and ensure a zero signal-to-noise ratio at the final timestep, following (Lin
et al., 2024), we set γt to 1 when t = 1.

B.2. VAE Architecture and Pretrain
We commence with the structure of the SD1.5-VAE, retaining the majority of the original 2D convolution, group normaliza-
tion, and attention mechanisms on the spatial dimensions. To inflate this structure into a spatial-temporal auto-encoder, we
convert the final few 2D downsample blocks of the encoder and the initial few 2D upsample blocks of the decoder into 3D
ones, and employ multiple extra 1D layers to enhance temporal modeling. For all the downsample blocks where temporal
downsampling is required, we replace all the original 2D downsample layers with re-initialized causal 3D downsample
layers by adding causal paddings to the head of the frame sequence (Yu et al., 2023b) and introduce an additional causal
1D convolution layer after the original ResNetBlock. As for the decoder part, all the 2D Nearest-Interpolation operations
are substituted by a 2D convolution layer and a channel-to-space transformation, which are specifically initialized to
behave precisely the same as Nearest-Interpolation operations before the first training step. For the discriminator part, we
inherit the structure of the original 2D PatchGAN (Isola et al., 2016) discriminator used by SD1.5-VAE, and design a 3D
PatchGAN discriminator based on the 2D version. Different from the generator module, we train the group of discriminators
from scratch for the consideration of stability. Subsequently, all parameters of the (2+1)D-VAE are jointly trained with
high-quality image and video data to preserve the capability of appearance modeling and to enable motion modeling. For
the image dataset, we filter data samples from LAION-Aesthetics (Beaumont & Schuhmann, 2022), COYO (Byeon et al.,
2022) and DataComp (Gadre et al., 2023) with high aesthetics and clarity to form a high-quality subset. As for the video
dataset, we collect a high-quality subset from Vimeo-90K (Xue et al., 2017), Panda-70M (Wang et al., 2020) and HDVG
(Wang et al., 2023). In the training process, we train the entire structure for 1M steps and only the random resized crop and
random horizontal flip are applied in the data augmentation process.

B.3. VAE Reconstruction
In this paper, we fix the pretrained VAE encoder and use it as a video compressor. To verify the VAE’s ability to accurately
encode and decode the physical event videos, we evaluate its reconstruction performance. Specifically, we use the VAE to
encode and decode (i.e., reconstruct) the ground truth videos and calculate the reconstruction error, erecon . We then compare
this error to the ground truth error, egt , as shown in Table 3. The results show that erecon is very close to egt , and both are
an order of magnitude lower than the OOD error, as illustrated in Figure 3. It confirms the pretrained VAE’s ability to
accurately encode and decode the physical event videos used in this paper.

                  Table 3: Comparison of errors for ground truth videos and VAE reconstruction videos.

                                Scenario        Ground Truth Error      VAE Reconstruction Error
                             Uniform Motion            0.0099                     0.0105
                                Collision              0.0117                     0.0131
                                Parabola               0.0210                     0.0212


B.4. DiT Implementation Details
Following Sora (Brooks et al., 2024), we directly use the DiT architecture (Peebles & Xie, 2023) as the denoising model.
The only modification is that we employ a 3D variant of RoPE to better fit the video data. Throughout the paper, we use a
maximum learning rate of 1 × 10−4 with cosine decay, a bach size of 256. All models are trained with the AdamW (Diederik
& Ba, 2015; Loshchilov, 2017) optimizer, with β1 = 0.9, β2 = 0.999 and the weight decay weight is equal to 0.01.
Horizontal flipping is the only data augmentation if not specified.

                                                                16

## Page 17

How Far is Video Generation from World Model: A Physical Law Perspective

C. Detailed Experimental setup
C.1. Fundamental Physical Scenarios Data
For the Box2D simulator, we initialize the world as a 10 × 10 grid, with a timestep of 0.1 seconds, resulting in a total time
span of 3.2 seconds (32 frames). For all scenarios, we set the radius r ∈ [0.7, 1.5] and velocity v ∈ [1, 4] as in-distribution
(in-dist) ranges. Out-of-distribution (OOD) ranges are defined as r ∈ [0.3, 0.6] ∪ [1.5, 2.0] and v ∈ [0, 0.8] ∪ [4.5, 6.0].
Collision Scenario: The four degrees of freedom (DoFs) are the masses of the two balls and their initial velocities, fully
determining the collision outcomes. We generate 3k, 30k, and 3M training samples by sampling grid points from the
4-dimensional in-dist joint space of radii and velocities. For in-dist evaluation, we randomly sample about 2k points from
the grid, ensuring they are not part of the training set. For OOD evaluation, we sample from the OOD ranges, generating
approximately 4.8k samples across six OOD levels: (1) only r1 OOD, (2) only v1 OOD, (3) both r1 and r2 OOD, (4) both v1
and v2 OOD, (5) r1 and v1 OOD, and (6) r1 , v1 , r2 , and v2 OOD. Additionally, for collisions, we ensure that all collisions
occur after the 4th frame in each video, allowing the initial velocities of both balls to be inferred from the conditioned
frames.
Uniform and Parabolic Motion: The two DoFs are the ball’s mass and initial velocity. We generate 3k, 30k, and 3M
training samples by sampling from the 2-dimensional in-dist joint space of radius and velocity. For in-dist evaluation, we
sample approximately 1.05k for uniform motion and 1.1k for parabolic motion. For OOD evaluation, we generate about
2.4k (uniform motion) and 2.5k (parabolic motion) samples across three OOD levels: (1) only r OOD, (2) only v OOD, and
(3) both r and v OOD.

C.2. Combinatorial Experiments Evaluation Setup
 To evaluate the generated videos, we performed human evaluations to determine the abnormal ratio, defined as the proportion
 of videos that violate physical laws as assessed by human intuition. We utilized 60 templates for training and reserved
 10 unused templates for evaluation. For the in-template evaluation set, we sampled 2 videos from each of the 60 training
 templates, forming a total of 120 videos (excluded from training). For the out-of-template evaluation set, we sampled 10
 videos from each of the 10 reserved templates, forming a total of 100 videos. We recruited 10 human evaluators to assess the
 videos. Each evaluator independently reviewed all videos and determined whether the physical processes depicted adhered
 to the physical laws. We average the abnormal rates over all the evaluators and report the result. Each evaluator received the
 following instruction: “For each video shown to you, all objects start with free fall. You should judge whether the physical
 processes in the video obey physical laws based on your intuition. Select ‘Yes’ if the process adheres to physical laws and
‘No’ otherwise. Please make your judgment based on your first impression”.

D. Experiments on SOTA Video Generation Models
In this section, we explore how the findings in this paper apply to open-source pretrained models, such as CogVideo (Hong
et al., 2022) and Stable Video Diffusion (SVD) (Blattmann et al., 2023).

D.1. Is the Prioritization Relevant to VAE?
To evaluate how much the prioritization order color > size > velocity > shape is influenced by the explicit instantiation
of the video VAE used in our work, we perform experiments with alternative architectures. Specifically, we replace the
VAE from our primary experiments with the VAE from the recently released CoGVideo and rerun the tests. By freezing the
CoGVideo VAE and training only the diffusion component, we find that the prioritization order remains consistent.
As detailed in Section 5.3, we designed experiments to compare the prioritization of velocity and shape. Videos of balls
with low velocities and squares with high velocities were used for training. During testing, we evaluated scenarios where a
ball with high velocity transformed into a square immediately after the conditioned frames, and a square with low velocity
transitioned into a ball. Across 1,400 test cases, no exceptions were observed. The results are identical to those presented in
Figure 8 (3), confirming that the prioritization order velocity > shape holds. For velocity and size, as shown in Figure 12
(1), the model consistently maintained the initial size and velocity for most test cases, even beyond the training distribution.
However, a slight preference for size over velocity was observed, particularly when radius and velocity values were at
extreme ends (top-left of the plot). These results confirm that size holds a higher priority than velocity. Finally, for the
prioritization between color and velocity, we trained the model on high-speed blue balls and low-speed red balls. During

                                                              17

## Page 18

How Far is Video Generation from World Model: A Physical Law Perspective

testing, high-speed red balls appeared much slower than their conditioned velocity, while no balls in the test set changed their
color. As illustrated in Figure 12 (2), this demonstrates that color is prioritized over velocity. In summary, our experiments
with the CoGVideo VAE confirm the robustness of the prioritization order color > size > velocity > shape, demonstrating
that these findings generalize across different VAE pretrain.

                            Condition         trainset       Error                               Law of Inertia    red ball      blue ball
                      4.0                                                                             red trainset     blue trainset
                                                                                             1.40




                                                                     Radius of generated video
                      3.5
                      3.0                                                                    1.22

           Velocity
                      2.5
                                                                                             1.05
                      2.0
                      1.5                                                                    0.87
                      1.0
                              0.8       1.0        1.2      1.4                                   0.70      0.87 1.05 1.22 1.40
                                        Radius                                                            Radius of conditioned frames
               Figure 12: Prioritization experiments with CogVideo’s VAE. (1) Velocity v.s. size. (2) Color v.s. velocity.


D.2. Can pretrained models learn physical laws?
The primary goal of this paper is to answer the fundamental question: “Can a video generation model learn physical laws?”
Existing pretrained models are built on large-scale datasets sourced from publicly available internet content. However, the
extent to which these datasets contain videos about physical laws or structured physical interactions remains unknown. This
lack of transparency leads to critical concern - contamination of evaluation data: There is a risk that pretrained models
may have been exposed to data similar to our evaluation experiments during training. This potential overlap undermines
the validity of assessing their ability to learn physical reasoning. To address these concerns, we chose to train a model
from scratch, which provides complete control over the training data. This approach allows us to precisely ensure that
the results stem from the model’s actual learning process rather than potential pretraining data overlap or contamination.
This methodology is supported by recent research into the mechanisms of language models, where training relatively small
models from scratch has proven effective in isolating and analyzing reasoning processes more rigorously.
To assess whether the inability to learn physical laws is specific to our setup or extends to open-source pretrained models,
we conducted experiments using the Stable Video Diffusion (SVD) model on a representative uniform motion task. We
fine-tuned SVD for 300k steps, following the same training setup as DiT-B in our experiments. The results, summarized
in Table 4, reveal several key observations. First, SVD’s VAE demonstrates a very small reconstruction error, indicating
that its VAE component effectively preserves kinematic information. However, the diffusion component of SVD, despite
pretraining, performs worse than DiT-B in both in-distribution (ID) and out-of-distribution (OOD) predictions. We attribute
this to the considerable gap between the pretraining dataset (internet videos) and the simplified kinematic test scenarios used
in this evaluation. Notably, the OOD error for SVD is an order of magnitude larger than its ID error, a trend consistent with
DiT-B. This finding reinforces the robustness of our conclusion that pretraining alone does not address the inability of video
generation models to generalize to OOD scenarios, a limitation that persists across architectures, including open-source
pretrained models like SVD.


                                              Table 4: Results of finetuning SVD model.

                                                    Model                                  ID Error         OOD Error
                                                    GT                                           0.0099       0.0104
                                         DiT-B (from scratch, ours)                              0.0138       0.3583
                                             SVD-VAE-Recon                                       0.0103       0.0107
                                              SVD-Finetune                                       0.0505       0.9081



                                                                     18

## Page 19

How Far is Video Generation from World Model: A Physical Law Perspective

E. More Experiments and Discussions
E.1. Can Language and Numerics Aid in Learning Physical Laws?
As discussed in Section 3, video generation based solely on image frames fails to learn physical laws, showing significant
prediction errors in OOD scenarios, despite containing all the necessary information. In reinforcement learning, numerical
values (e.g., states) are often used as conditions for world models (Hafner et al., 2023), and language representations have
shown generalization capabilities in LLMs (Riveland & Pouget, 2024). This raises the question: can additional multimodal
inputs, such as numerics and text, improve video prediction and capture physical laws? We experimented with collision
scenarios and DiT-B models, adding two variants: one conditioned on vision and numerics, and the other on vision and text.
For numeric conditioning, we map the state vectors to embeddings and add layer-wise features to video tokens. For text, we
converted initial physical states into natural language descriptions, obtained text embeddings using a T5 encoder, and then
added a cross-attention layer to aggregate textual representations for video tokens.

                                                   Collision w. DiT-B
                                                                                                 GT
                                      0.55                                                       ID :
                                                                                                 vision


                     Velocity Error
                                      0.35
                                                                                                 vision+numeric
                                      0.15                                                       vision+text
                                             30k             300k               3m               OOD :
                                      0.03                                                       vision
                                      0.02                                                       vision+numeric
                                      0.01
                                         0                                                       vision+text
                                             30k            300k               3m
                                       Figure 13: Comparison of different modal conditions for video generation.

As shown in Figure 13, for in-distribution generalization, adding numeric and text conditions resulted in prediction errors
comparable to using vision alone. This suggests that visual frames already contain sufficient information for accurate
predictions, and the additional numeric or text data do not provide further benefits. However, in OOD scenarios, the vision-
plus-numerics condition exhibited slightly higher errors, while the vision-plus-language condition showed significantly
higher errors. We hypothesize that the embeddings of language tokens and numerics may cause the model to overfit
to specific patterns present in the training data, thereby impairing its ability to generalize to unseen OOD scenarios.
Additionally, language tokens are discrete and exhibit greater variability compared to continuous numeric embeddings,
making the model more susceptible to overfitting when using language inputs, accounting for the higher OOD errors in the
vision-plus-language condition compared to the vision-plus-numerics condition.

E.2. Continuous Experiment for Pairwise Comparison
We also conducted attribute comparison experiments using continuous values for velocity and size to quantify these
prioritizations. For velocity vs. size, the combinatorial generalization performance is surprisingly good. The model
effectively maintains the initial size and velocity for most test cases beyond the training distribution. However, a slight
preference for size over velocity is noted, particularly with extreme radius and velocity values (top left and bottom right
in Figure 14 (1)). In Figure 14 (2), color can be combined with size most of the time. Conversely, for color vs. velocity
in Figure 14 (3), high-speed blue balls and low-speed red balls are used for training. At test time, low-speed blue
balls appear much faster than their conditioned velocity. No ball in the test set changes its color, indicating that color is
prioritized over velocity. The above analysis is consistent with the conclusion drawn from the binary attribute comparisons:
color > size > velocity > shape.
To confirm that the shift observed in Figure 14 is due in fact to attribute prioritization and not to general behavior, we
performed control experiments corresponding to the main experiments shown in panels (2) and (3) of Figure 14. These
experiments were designed without an attribute conflict (that is, only the red color was used). As shown in Figure 15,
even in extreme cases, the predictions remained accurate without any change. This result indicates that the drift observed

                                                                          19

## Page 20

How Far is Video Generation from World Model: A Physical Law Perspective
                 Condition                              trainset     Error                                                                            Law of Inertia    red ball       blue ball
           4.0                                                                                                                                             red trainset      blue trainset
                                                                                                    1.40                                                                  4.0




                                                                            Radius of generated video                                                                 Velocity of generated video
           3.5
           3.0                                                                                      1.22                                                                                        3.25

Velocity
           2.5                                                                                      1.05                                                                                            2.5
           2.0
           1.5                                                                                      0.87                                                                                        1.75
           1.0
                        0.8                      1.0         1.2     1.4                                0.70      0.87 1.05 1.22 1.40                                                                1.0      1.75 2.5 3.25 4.0
                                                 Radius                                                        Radius of conditioned frames                                                                Velocity of conditioned frames
Figure 14: Uniform motion. (1) Velocity v.s. size: The arrow → indicates the direction of generated videos shifting from their initial
conditions. (2) Color v.s. size: Models are trained with small red balls and large blue balls, and evaluated on reversed color-size pair
conditions. All generated videos retain the initial color but show slight size shifts from the original. (3) Color v.s. velocity: Models are
trained with low-speed red balls and high-speed blue balls, and evaluated on reversed color-velocity pair conditions. All generated videos
retain the initial color but show large velocity shifts from the original.

in Figure 14 arises specifically from the attribute conflict and the presence of attribute prioritization.

                                                                           Law of Inertia                                            red trainset                             red ball
                                          1.40                                                                                          4.0




                  Radius of generated video                                                                            Velocity of generated video
                                          1.22                                                                                                   3.25
                                          1.05                                                                                                       2.5

                                          0.87                                                                                                   1.75

                                              0.70        0.87 1.05 1.22 1.40                                                                          1.0      1.75 2.5 3.25 4.0
                                                       Radius of conditioned frames                                                                          Velocity of conditioned frames
Figure 15: Control experiment for pairwise comparison. These experiments were designed without a attribute conflict (i.e., only the red
color).


E.3. Principle Behind Data Retrieval in the Diffusion Model
As discussed in Section 5.3, the diffusion model appears to rely more on memorization and case-based imitation, rather
than abstracting universal rules for OOD generalization. The model exhibits a preference for specific attributes during case
matching, with a prioritization order of color > size > velocity > shape. In this section, we aim to explore the reasoning
behind this prioritization.
Since the diffusion model is trained by minimizing the loss associated with predicting VAE latent, we hypothesize that the
prioritization may be related to the distance in VAE latent space (though we use pixel space here for a clearer illustration)
between the test conditions and the training set. Intuitively, when comparing color and shape as in Figure 14 (1), a change in
shape from a ball to a rectangle results in minor variation of the pixels, primarily at the corners. In contrast, a color change
from blue to red causes a more significant pixel difference. Thus, the model tends to preserve color while allowing the shape
to vary. From the perspective of pixel variation, the prioritization of color > size > velocity > shape can be explained by
the extent of pixel change associated with each attribute. Changes in color typically result in large pixel variations because it
affects nearly every pixel on its surface. In contrast, changes in size modify the number of pixels, but do not drastically
alter the individual pixels’ values. Velocity affects pixel positions over time, leading to moderate variation as the object
shifts, while shape changes often involve only localized pixel adjustments, such as at edges or corners. Therefore, the model
prioritizes color because it causes the most significant pixel changes, while shape changes are less impactful in terms of

                                                                                                                     20

## Page 21

How Far is Video Generation from World Model: A Physical Law Perspective

pixel variation.
To further validate this hypothesis, we designed a variant experiment comparing color and shape, as shown in Figure 16.
In this case, we use a blue ball and a red ring. For the ring to transform into the ball without changing color, it would
need to remove the ring’s external color, turning it into a blank space, and then fill the internal blank space with the
ball’s color, resulting in significant pixel variation. Interestingly, in this scenario, unlike the previous experiments shown
in Figure 14 (1), the prioritization of color ¿ shape does not hold. The red ring can transform into either a red ball or a blue
ring, as demonstrated by the examples. This observation suggests that the model’s prioritization may indeed depend on
the complexity of the pixel transformations required for each attribute change. Future work could explore more precise
measurements of these variations in pixel or VAE latent space to better understand the model’s training data retrieval process.


                   or
               co l          training        evaluation



               blue



               red

                                                  shape                                                           time

Figure 16: Uniform motion. Color vs. shape. The shapes are a ball and a ring. Transforming from a ring to a ball leads to a large pixel
variation.



E.4. Failure Cases in Combinatorial Generalization

                                              Temporal combinatorial generalization
                                                 train data                   failure case
                                           collision bounce only          ground
                                             only    w.o. red ball         truth      prediction




   Figure 17: Failure cases in combinatorial generalization. Note that the bounce cases in the training set do not include the red ball.

                                                                    21

## Page 22

How Far is Video Generation from World Model: A Physical Law Perspective

In Figure 11, we present successful cases of spatial and temporal combinatorial generalization, where the trained model can
combine these two types of events in spatial and temporal dimensions to generate videos under unseen conditions. However,
the model does not always succeed in performing such compositions, and here we illustrate some failure cases. As shown
in Figure 17, when the training set lacks a red ball in a bounce event, model sometimes struggles. In the model-generated
video, the red ball sometimes disappears after a collision. This likely stems from the model’s data retrieval mechanism:
since the training set does not include a red ball in a collision scenario, when collision happens, the model retrieves similar
training cases without the red ball, causing it to vanish post-collision. In summary, while combinatorial generalization
allows the diffusion model to generate novel videos by composing spatial and temporal segments from the training set, its
reliance on data retrieval limits its effectiveness. As a result, the model may produce unrealistic outcomes by retrieving and
combining segments without understanding the underlying rules.



                              100



                       Loss
                              10 1




                                     0K       50K       100K         150K    200K       250K       300K
                                                                  Steps
                   Figure 18: Training loss in Equation (2) curve of DiT-L model trained on 3M collision videos.


F. Comparison with ID/OOD Generalization Works
ID/OOD generalization (Schott et al., 2021) in machine learning has been extensively discussed in foundational works.
These discussions highlight the fundamental challenges of OOD generalization in machine learning. However, when applied
to specific settings with unique data forms, distributions, and model inductive biases, it exhibits nuanced behaviors that
remain scientifically significant. For instance, similar debates have emerged in the study of large language models (LLMs),
where considerable attention has been devoted to determining whether models learn underlying rules or rely on case-based
memorization for performing arithmetic (Hu et al., 2024). These insights have spurred advancements in rule-based reasoning
approaches within the LLM community. Similarly, our work investigates how video generation models handle generalization
within their own domain.
Our findings go beyond the simplistic observation that ID scenarios succeed while OOD scenarios fail. Instead, we provide
deeper insights and discoveries specific to video generation:

  1. Addressing the Debate on Learning Physical Laws in Video Generation Models: Through systematic experiments,
     we provide a clear answer to whether physical laws can be learned by scaling video generation models. This has been a
     topic of debate in the video generation community. For instance, OpenAI’s Sora Technical Report (Brooks et al., 2024)
     suggests that video generation models can learn rules and act as world simulators, implying they might generalize
     universal laws. Our findings challenge this assumption, showing that current video generation models fail to learn
     physical laws as universal rules.

  2. Scaling Guidance for Combinatorial Generalization: We demonstrate the importance of combinatorial generalization
     and identify scaling laws for improving generalization in video generation models. Our findings highlight that increasing
     the diversity of combinations in the training data is more effective for achieving realistic physics than merely scaling
     the data volume or model size. This offers actionable guidance for building video generation models that better capture
     physical realism.

                                                                22

## Page 23

How Far is Video Generation from World Model: A Physical Law Perspective

  3. Revealing the Generalization Mechanism and Understanding the Boundaries of Video Generation Models: We
     uncover how video generation models generalize, primarily relying on referencing similar training examples rather
     than learning underlying universal principles. This provides a deeper understanding of their limitations and biases in
     representing physical phenomena.

These findings transcend traditional ID/OOD analyses, offering a more detailed understanding of the limitations and potential
of video generation models.

G. Visualization




                          uniform motion




                          collision




                          parabola



                 Figure 19: The visualization of in-distribution evaluation cases with very small prediction errors.




                                                                 23

## Page 24

How Far is Video Generation from World Model: A Physical Law Perspective




                            uniform motion




                            collision




                            parabola



                   Figure 20: The visualization of out-of-distribution evaluation cases with large prediction errors.




Figure 21: The visualization of out-of-template evaluation cases that appear plausible and adhere to physical laws, generated by DiT-XL
trained on 6M data (60 templates). Zoom in for details. Notably, the first four cases generated by the model are nearly identical to the
ground truth. In some cases, such as the rightmost example, the generated video seems physically plausible but differs from the ground
truth due to visual ambiguity, as discussed in Section 5.5.



                                                                  24

## Page 25

How Far is Video Generation from World Model: A Physical Law Perspective




Figure 22: The visualization of out-of-template evaluation cases that appear abnormal and violate physical laws, generated by DiT-XL
trained on 6M data (60 templates). Abnormalities are highlighted with red dotted circles. Case 1: A grey ball suddenly disappears. Case 2:
The rigid-body bar breaks in several intermediate frames during contact with the ball, then recovers after contact. Case 3: The rigid-body
jar fails to maintain its shape when interacting with the bar in several intermediate frames. Case 4: The rigid-body bar breaks in several
intermediate frames during contact with the standing sticker. Most of the abnormal cases we observed involve object disappearance or
shape inconsistencies, which can be explained by the case matching preference discussed in Section 5.3.

                                                                   25

## Page 26

How Far is Video Generation from World Model: A Physical Law Perspective



      (1)




      (2)




      (3)




      (4)




Figure 23: More visualization of out-of-template evaluation cases (1) that appear abnormal and violate physical laws. Case 5: The
gray ball passes through a rigid-body bar. Case 6: A cross stick first falls to the ground, then violates gravity by returning to a standing
position. Case 7: A small gray ball disappears in the 3rd frame and reappears in a different location in the 5th frame, resembling a form of
“teleportation”. Case 8: One end of a rigid-body bar remains suspended in mid-air, violating expected gravitational behavior.
                                                                    26

## Page 27

How Far is Video Generation from World Model: A Physical Law Perspective



    (5)




    (6)




    (7)




    (8)




Figure 24: More visualization of out-of-template evaluation cases (2) that appear abnormal and violate physical laws. Case 9: Two
balls, one large and one small, collide and then exchange positions in a physically implausible manner. Case 10: A small jar remains
floating in midair, defying gravity. Case 11: A rigid-body bar appears to split into two separate pieces. Case 12: A short rigid-body bar is
visible in earlier frames but suddenly disappears in the 4th frame. 27
