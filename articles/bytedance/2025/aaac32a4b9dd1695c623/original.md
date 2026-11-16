# SeedEdit 3.0: Fast and High-Quality Generative Image Editing

Source: https://arxiv.org/pdf/2506.05083

## Page 1

SeedEdit 3.0: Fast and High-Quality Generative Image
                                                                   Editing

                                        Peng Wang∗† , Yichun Shi∗ , Xiaochen Lian , Zhonghua Zhai , Xin Xia , Xuefeng Xiao ,
                                                                 Weilin Huang , Jianchao Yang
                                                                                            ByteDance Seed




arXiv:2506.05083v2 [cs.CV] 6 Jun 2025
                                                                                 ∗
                                                                                     Equal Contribution, † Project Lead



                                                                                               Abstract
                                              We introduce SeedEdit 3.0, in companion with our T2I model Seedream 3.0 [22], which significantly
                                              improves over our previous version [27] in both aspects of edit instruction following and image
                                              content (e.g., ID/IP) preservation on real image inputs. Additional to model upgrading with T2I,
                                              in this report, we present several key improvements. First, we develop an enhanced data curation
                                              pipeline with a meta-info paradigm and meta-info embedding strategy that help mix images from
                                              multiple data sources. This allows us to scale editing data effectively, and meta information is
                                              helpfult to connect VLM with diffusion model more closely. Second, we introduce a joint learning
                                              pipeline for computing a diffusion loss and a reward loss. Finally, we evaluate SeedEdit3.0 on our
                                              testing benchmarks, for real image editing, where it achieves a best trade-off between multiple
                                              aspects, yielding a high usability rate of 56.1%, compared to SeedEdit 1.6 [27] (38.4%), GPT4o [12]
                                              (37.1%) and Gemini 2.0 [8] (30.3%). SeedEdit 3.0 will be online in Jimeng a , Doubaob and other
                                              Bytedance Apps.

                                              Page: https://seed.bytedance.com/tech/seededit
                                                a https://jimeng.jianying.com/
                                                b https://www.doubao.com/




                                        1    Introduction
                                        As the size of the Text-to-Image (T2I) generation model increases, the performance of the model has become
                                        increasingly dependent on the quantity and quality of the available data. This is particularly important for
                                        tasks involving instructive editing of real images, which is the focus of this work.
                                        Previous works [1, 11, 37] have introduced various methods for data generation, encompassing both real images
                                        and synthetic data, resulting in numerous datasets of varying quality. Some datasets feature high-quality
                                        images with minimal expert editing [34], while others [1] exhibit substantial and diverse changes accompanied
                                        by noise. Therefore, determining the optimal approach to leverage different datasets and extract the best
                                        components from each in a unified model is crucial to develop a robust, general-purpose instructive editing
                                        model.
                                        One potential strategy is to utilize a quality score derived from a Vision-Language Model (VLM) for each data
                                        point and subsequently incorporate these scores as conditions within the diffusion framework. During inference,
                                        the highest quality score is used as the primary condition, as proposed in methods like HIVE [36]. However,


                                                                                                    1

## Page 2

What happened 1 minute and 5 seconds ago ?

                                                                                    Curly rainbow short hair




                                                                                 Show me what I can make with it




 Change it to a full-body, wear a red cheongsam and red wedding shoes,
                  and match them nicely. Image Ratio 1:2




               She looks at the camera and seems happy
                                                                                      Make the girl realistic




                       Change ”LOVE” to “SEED”                                   Change “中秋月饼” to “正月元宵”




                    The cat is held in its owner's arm




                                                                 Under the sea


Figure 1 Example images edited by SeedEdit3.0 with real and generated images as input, which provides high detail
in ID preservation and strong edit intention understanding.




                                                                         2

## Page 3

Usability Rate

                                                                                                              SeedEdit 3.0
                                                                                                  55


               lmage Quality                           Satisfaction Rate
                                                                                                  50




                                                                              Usability Rate(%)
                                                                                                  45



                                                                                                  40
              lmage Consistency                    Instruction Response                                             SeedEdit 1.6
                                                                                                                                                 GPT-4o
                                                                                                  35



                                                                                                  30   Gemini 2.0
       SeedEdit 3.0     SeedEdit 1.6         GPT-4o              Gemini 2.0                            10             20           30       40            50
                                                                                                                           Speed(seconds)



                               (a) Performance                                                                             (b) Speed

Figure 2 Overview of SeedEdit3.0 human evaluation. Left Spider Graph of ours vs. other methods on various metrics.
Details in Sec. 4. Right: Speed and usability rate comparison. Dot size represent roughly the model size. We illustrate
hypothesized size of GPT4o and Gemini2.0 based on their speed. For SeedEdit, although the model size increases, the
pipeline is simplified, so the speed improves as well.


due to the feature gap between VLMs and diffusion models, this quality score can introduce particular biases
from the VLM, leading to suboptimal results in the diffusion model. To address this, in this paper we
propose a meta-information strategy that annotates data with labels or captions of multiple granularity, which
significantly helps the diffusion model distinguish different datasets and find the best trade-off of mixing the
datasets.
For data curation, we proposed multiple data sources, including using our internal T2I [22] and SeedVLM [24]
which will be introduced in Sec. 3.1. Then, we are able to generate images with resolutions greater than
1024×1024 with rich captions, facilitating high-resolution image editing and understanding while preserving
intricate details from the input images, such as facial identification and hair textures. Last but not least,
to enhance the quality of certain preferable features–such as face alignment, text rendering–we additionally
develop several specialized models that can be jointly trained with diffusion models. In Fig. 1, we present
several examples demonstrating our model’s ability to handle real images, by following complex instructions
and preserving details.
We compare our results with those of the state-of-the-art (SoTA) products, such as our online version
SeedEdit1.6 [27], Gemini 2.0 [8] and GPT-4o [12], and show that our method achieves the best trade-off in
terms of human preference, demonstrating its effectiveness. In Fig. 2, we show the comparison of human
evaluation against other SoTA commercial models using an internal evaluation benchmark that includes
real images and more diverse instructions than existing public benchmarks. Although GPT-4o has the best
instruction response, SeedEdit3.0 achieves the best trade-off among multiple evaluation metrics, including
editing instruction following, content preservation and image quality. In addition, our model is significantly
faster than GPT-4o (e.g., 15 s vs. 50 s per query).

2   Related Work
We briefly review a few recent methods for instructive editing, covering the two most important topics:
diffusion model methods and data set creation.

Instruct Editing Methods      Existing methods using diffusion models for image editing can be primarily
categorized into two groups: training-free approaches and training approaches. The training-free method
controls the generation of images in the denoising process, by inverting the diffusion process [7, 15, 17, 18]
and attention crontrol [3, 9, 28]. Although fast and low-cost, they all suffer from inferior content preservation


                                                                      3

## Page 4

and low editing accuracy, e.g., inconsistency with either the input image or the target descriptions.
To achieve the best editing quality, it is widely acknowledged that retraining a diffusion model is necessary.
Early training-based approaches [1, 27, 29, 35] train diffusion-based editing models on synthesized image
editing datasets. Later works focus on novel model architectures for better instruction-image interaction [10,
32, 33, 37]. Recently, unified image generation and editing framework has attracted more and more attention.
OmniGen [31], Transfusion [38], and Mogao [14] jointly model text and images within a single transformer
to achieve unified representations. DreamEngine [4], MetaQueries [20] and Step1X-Edit [16] connect the
text and image latent features of Multimodal LLM (MLLM) to the diffusion decoder, leveraging MLLM’s
strong capabilities in understanding and reasoning. By joint vision-language training, Gemini 2.0 [8] and
GPT-4o [12] have demonstrated strong performance in following instruction and generating consistent images.
In this paper, we will compare model with SeedEdit, GPT-4o and Gemini on real image editing tasks.

Dataset Creation     One of the major challenges in training an instruction-based image editing model is the
lack of large-scale datasets that have high-quality image editing pairs with corresponding instructions. Early
approaches like Magicbrush [35] construct datasets by manually labeling image pairs, which is not scalable
and can hardly cover all types of image editing. InstructPix2Pix [1] and HIVE [36] leverage GPT-3 [2] and
Prompt2Prompt [9] to generate image editing pairs. HQ-EDIT [11] and UltraEdit [37] further push the
quality of this data synthesis pipeline by using more powerful foundation models such as GPT-4V [12] and
DALL-E 3 [19]. To ensure the diversity and quality of the synthesized data, Seed-Edit [27] combines different
regeneration techniques and sampling hyperparameters and applies importance sampling to obtain diverse
and high-quality training examples. Synthesized data has a strong bias towards the underlying generative
models. To handle real images, [26, 30] train multiple expert models, each specializing in a different editing
task, to generate a large, high-resolution, multi-aspect ratio dataset. Our data curation pipeline, as described
in Sect. 3.1, inherits all the merits of existing pipelines, e.g., including both synthesized and real images of
high quality, multiple sources, and different sizes, utilizing LLM/VLM to enrich the editing instructions and to
ensure precise alignment between the paired images and their corresponding instructions, designing a reliable
data assessment process to control the data quality, etc.

3     Approach
3.1     Data Curation
In this section, we elaborate on the data curation strategies illustrated in Fig. 3 and Fig. 4, beginning with an
introduction to several data sources which we paid attention to, followed by the data merging strategies with
meta-information.

3.1.1   Data Sources.
Specifically, we primarily collect data from the following sources, which help the diffusion model interleave the
space of image editing for real and synthetic input output.
Synthesized dataset. From earlier work, e.g. HQEdit [11], we first noticed that modern diffusion models,
such as DALLE3, exhibit strong in-context ability. Inspired by this orbservation, in our previous version,
SeedEdit [27], we extended this ability to our internal models by designing a novel pair data sampling strategy
given the T2I and VLM models. In order to construct a general dataset with good coverage, our sampling
includes both prompt sampling given the LLM/VLM [24] and noise sampling given the T2I [22].
In this work, we further incorporate an importance sampling strategy that makes the sampled distribution
aware of important and long-tail editing classes and subjects. This helps the synthesized data to achieve
significantly broader coverage of different input and edit sample spaces.
However, from observations in previous work [26, 27], synthesized data have special biases towards the
generated image domain, resulting in a performance gap between real images and synthetic data. In the
following, we introduce how we handle and mitigate such a domain gap by carefully organizing the datasets.



                                                       4

## Page 5

Add c lock on the desk                   Add decorate lines       Move the knife and hand holding it slightly downward




       Change Material of sm aller one to Woode n    Add “Happy New Year” at Top        Tilt the monke y's head downwar d slightly.

                   (a) Synthesis                    (b) Traditional Operators                     (c) Video Frames

Figure 3 Few data examples from our data curation pipeline. Each example, we will have task label, optimized caption
and meta edit tagging information.


Editing specialists. The first type of data that uses a real image as input comes from editor specialists, as also
mentioned in recent work such as OmniEdit [30]. In our internal community, there already exists a significant
number of image editing specialists, such as those from ComfyUI [5] workflows and pipelines, in-house specially
optimized stylization, background modification, lighting adjustment, identity-aware DreamBooth, text editing,
and more. These workflows typically take real images as input and produce outputs from well-designed
generative models.
Therefore, we collaborated with our in-house image generation specialists to build multiple data-creation
pipelines that well cover the design editing specialists. This synthesized dataset is particularly helpful for
ensuring our dataset covers real-image input scenarios. Additionally, it also enables us to quickly address
missing capabilities with our product design.
Traditional Edit Operators. To better support realistic and accurate image outputs after editing, we consider
high-quality real image editing operations from traditional editing tools and software, such as lens blur,
lighting adjustment, cropping, and template poster printing. As introduced in PromptFix [34], such types of
datasets provide accurate loss directions in the real-image domain. Therefore, we also synthesized data from
traditional editing operators, where the edited images are based on multiple shots of a single item or through
template-based editing operations, as shown in Fig. 3(b). In our experiments, we found that although these
data cover a limited editing domain, they enable the model to produce realistic and accurate image rendering
results.
Video Frames and Multi Shorts In addition to the aforementioned datasets, we recognize that large-scale and
diverse real image data are crucial for improving the generalization ability of the editing model. Videos serve
as a natural source of related pairs or groups of images, which can be captioned for image editing tasks. To
sample such image-editing pairs from videos, we first randomly sample several key frames from each video
clip. These key frames are then coarsely filtered based on CLIP image similarity and optical flow metrics.
Finally, a VLM is applied to recapture and annotate the data, as described in Sect. 3.2.

3.2   Data Merging
We propose a multi-granularity label strategy to effectively combine different sources of image editing data,
i.e., data-level task label, text-level recaption, and pixel-level tagging, which we elaborate on in the following:

Task Label.   We find that directly adding different sources of editing data to the original synthesized image
pairs can lead to degraded performance. This degradation occurs because the data have very different editing
styles. For example, the instruction “change to Paris” might imply a simple background replacement in


                                                                  5

## Page 6

. ..
             D0           D1         D2

                                                                                                   T2I Loss


                                         Meta-Info                                               Reward Loss
                                Data Label, Edit Tags, Caption

                                                                                                   Edit Loss

      Change the bubble into
       a heart-shaped one      SeedEdit Causal Diffusion Model




Figure 4 Training pipeline for SeedEdit3.0. We collect meta-info from multiple data sources and insert it in training
by fusion multiple losses.


traditional editing tasks, but it might also imply changing all pixels in the image in IP/ID preservation tasks, .
Such diversity causes increased randomness in the test cases, most of which correspond to traditional editing
scenarios. To address this, we distinguish between different data sources using task labels. High-quality data
corresponding to traditional instruction-based editing are assigned a default editing label, which is also applied
to all test inputs.

Re-captioning.    We note that the main source of randomness introduced by diverse data sources is the
ambiguity of the task condition, i.e., prompt description. Thus, another way to distinguish between different
tasks while enabling knowledge transfer across them is to describe the tasks more clearly. In our data
collection stage, many editing data contain incorrect or missing captions. For example, due to the biases
in T2I models, synthesized prompt-to-prompt image pairs often include unintended changes that are not
described in the original prompts. Similarly, video frames typically only have clip-level captions instead of
inter-frame instructions.
To address these issues, we design a novel recaptioning pipeline for image editing, where we decompose the
task into two steps: (1) identifying all differences and similarities between the images, and (2) generating
captions/instructions based on these differences. We find that this decomposed approach leads to improved
accuracy with more details of the re-captioned descriptions.

Tagging.   To further improve the controllability of the editing models, we annotate the data with editing tags
in addition to task labels and detailed prompts. These tags include local editing, face preservation, structure
preservation, and style preservation, and are computed using VLMs or specialized models. During training,
the editing model is conditioned on task labels, editing tags, and the re-captioned editing prompts.
To ensure balanced performance in bilingual settings, we perform prompt sampling and re-captioning using
VLM [24] in both English and Chinese. In Fig. 3, we illustrate several collected examples for each category,
along with their corresponding captions and tags.
Finally, to fully leverage these datasets, we observe that all data can be trained with forward and backward
editing operations after recaptioning, filtering, and alignment. This approach enables a good overall balance
and well-covered data curation.

3.3    Models
In this section, we introduce our model, including model architecture and training strategies:


                                                           6

## Page 7

VAE           SeedEdit Causal Diffusion
                                                                                                  MLP

                                  ViT
                                                                                                 MM Attn
                                                       Meta Info




        What happened after                                                     Time Embed     Meta Embed
                                 Prefix                SeedVLM
          1 hr and 5 min?




      Figure 5 Model architecture with meta info embedding that connect VLM and the causal diffusion models.


3.3.1    Models Architecture
Our model generally builds upon the architecture proposed in SeedEdit [27], where a Vision-Language Model
(VLM) at the bottom infers high-level semantic information from the image, and a causal diffusion network
at the top reuses the diffusion process as an image encoder to capture fine-grained details. Between these
components, a connector module is introduced to align the editing intent—such as task type and editing tag
information—with the diffusion model, as discussed in Sect. 3.2.
In this work, we first replace the diffusion network from Seedream 2.0 [23] with Seedream 3.0 [22], which can
natively generate images at approximately 1024×1024 resolution without requiring any refiner. This upgrade
significantly benefits the editing performance in terms of preserving input image details such as face and
object identity. In addition, we leverage the model’s improved text-rendering capabilities for bilingual text
and character-level editing.
To more effectively combine task labels and tagging information from our labeled dataset, we introduce
independent task embeddings for task label and tag injection. Compared with injection methods such as
prompt-based ones [36], we find that task embeddings enable the model to better distinguish between different
dataset properties. Furthermore, classifier-free guidance (CFG) tricks can be optionally applied to further
improve performance. Fig. 5 illustrates our model architecture, which can also be easily generalized to
multimodal image generation tasks.

3.4      Model Training.
To train this architecture, we adopt a multi-stage training strategy consisting of a pretraining stage that fuses
all collected image pairs, and a fine-tuning stage that refines the outputs to stabilize editing performance.

Multi-Aspect Ratio Training.    Since our dataset in this version contains significantly more images with varying
aspect ratios and resolutions, we modified the training pipeline to use NaViT [6], which supports batching
images of different resolutions. In addition, we group images by resolution, enabling the model to progressively
train from low to high resolution. For each resolution group, we dynamically adjust the maximum token
length to maintain consistent batch sizes during training. This strategy helps preserve performance and retain
information from previous stages.
During the fine-tuning stage, we re-sample a large amount of high-quality, high-resolution data from our
curated datasets as the fine-tuning data. These samples are selected using a set of filter models and human
filters together, to ensure both high quality and good coverage of editing classes.

Diffusion with Reward Models.    In general, we adopt diffusion losses to finetune the model, which treats every
part of the image equally important; however, certain attributes are especially high-value to users, such as
face identity , some detailed structures and aesthetics, etc.


                                                         7

## Page 8

Therefore, we propose jointly training the model with a set of reward models that account for these attributes.
Formally, let the rewards provided by these models be Ri (x0 , x1 |c), where I0 and I1 are input/output images,
and c is the condition indicating whether the reward should be considered. Our modified diffusion loss is
defined as:

                                                                         X
                           L = Et,q ∥ vθ xt1 , t|c, x0 − (ϵ − x1 ) ∥22 +   λi Ri (x0 , x∗1 |c, t)            (1)
                                                      
                                                                            i

Here, we also adopt the rectified flow matching [13] as the diffusion loss. In addition, most of our rewards can
only be calculated when the output image x∗1 can be reliably estimated at a given timestep t, and under the
right instruction context c. For example, if the editing instruction requests a face change, there is no need to
apply a reward for facial identity preservation.
One might consider using a unified model with paired image inputs; however, we find that current VLM-based
models are not good at detail partition, resulting in lower performance compared to a set of expert reward
models. We believe that as VLMs continue to improve in understanding image details, the reward models
used in this work could eventually be merged and replaced.

Joint training with T2I. Last but not least, we notice that the quality of editing data is considerably lower
than that of the best text-to-image (T2I) datasets, it is important to jointly train the model on both editing
and T2I data, which brings two key benefits. First, by injecting high-quality, high-resolution images, we
observe a significant improvement in the model’s editing ability on high-resolution images. Second, using T2I
data helps preserve the model’s original T2I ability, which also contributes to better generalization in editing
tasks.

3.5     Inference Efficiency
3.5.1   Distillation
Our acceleration framework builds upon Hyper-SD [21] and RayFlow [25]. We rethink the diffusion process
by assigning each sample its own tailored generative path, rather than routing all examples through the
same trajectory toward a fixed Gaussian prior. In traditional methods, all inputs are gradually transformed
into isotropic Gaussian noise, leading to overlapping paths in probability space. These overlaps introduce
additional randomness, weaken fine-grained control, and destabilize the reverse denoising process. In contrast,
our approach assigns each sample a unique target distribution, greatly reducing path overlap and boosting
both the stability of generation and the diversity of outputs.
CFG Distillation.   Classifier-Free Guidance (CFG) entails two network evaluations per time step-—one
conditional and one unconditional–nearly doubling inference cost. To remedy this, we encode the guidance
scale as a learnable embedding fused with the timestep encoding. Through targeted CFG distillation on this
joint embedding, our model learns to deliver guided outputs in a single forward pass, achieving approximately
two times faster inference while while preserving the ability to adjust guidance strength on demand.
Unified Noise Reference. To ensure smooth transitions throughout sampling, we employ a single noise reference
vector predicted by a pre-trained network. This vector acts as a constant guide at each timestep, helping
to align the denoising process over time. By maintaining a steady noise expectation, we reduce the total
number of sampling steps without compromising fidelity. Our theoretical analysis further shows that this
design maximizes the joint likelihood of the forward (data-to-noise) and reverse (noise-to-data) trajectories,
resulting in stronger sampling performance and more faithful reconstructions.
Adaptive Timestep Sampling. We also streamline training by concentrating effort where it matters most.
Conventional diffusion training samples timesteps uniformly at random, resulting in high variance in the loss
and wasted computation on less informative intervals. To address this, we introduce an adaptive sampling
strategy that concentrates on the most impactful timesteps. We combine the Stochastic Stein Discrepancy
(SSD) criterion with a lightweight neural module that learns a data-driven timestep distribution. During
training, this module identifies the timesteps that yield the greatest loss reduction, allowing more targeted



                                                             8

## Page 9

0.86                                                                                           0.8
                                                                                   SeedEdit 3.0                                                                                    SeedEdit 3.0
                                                         SeedEdit 1.5
                            0.84                                                                                           0.7
                                                                        SeedEdit 1.6




    CLIP lmage Similarity
                                                                                                         Face Similarity
                            0.82                                                                                           0.6   Step1X-Edit_1024        Gemini 2.0
                                    Step1X-Edit_1024          Gemini 2.0                                                                                                SeedEdit 1.6
                            0.80
                                                                                                                           0.5
                                                    SeedEdit 1.0
                            0.78                                                                                                                         SeedEdit 1.5
                                                                                                                           0.4
                                                                                                                                           SeedEdit 1.0
                            0.76
                                                                                            GPT-4o                         0.3                                                              GPT-4o
                            0.74
                                      65       70        75        80       85         90                                         65      70        75         80          85          90

                                                       GPT Mean Score                                                                           GPT Mean Score



Figure 6 Quatitative comparisons with our previous versions and other SoTA methods. Left: GPT Mean Score vs.
CLIP Image Similarity. Right: GPT Mean Score vs. Face Similarity. Different points for SeedEdit are obtained by
changing the image CFG and text CFG, as proposed in [1], to observe its trade-off on image consistency and prompt
following.


updates. As a result, our method converges faster and utilizes computational resources more efficiently,
significantly reducing the training cost.
Few-Step, High-Fidelity Sampling. Our framework supports very low-step sampling without compromising
output quality. We adopt a tightly compressed denoising schedule that uses far fewer steps than standard
baselines. Despite this compression, our method matches or outperforms approaches that require up to 75
function evaluations (NFE) across key metrics such as aesthetic quality, text–image alignment, and structural
accuracy. These results demonstrate that our instance-aware trajectories and unified noise reference enable
top-tier image synthesis with minimal computational overhead.

3.5.2                              Quantization and Overall Speedup
Considering the architecture and scale of the DiT model, we optimize the performance of specific operators
through techniques such as kernel fusion and memory access coalescing. As a result, the performance of
certain operators more than doubles compared to their original implementations. Furthermore, we enhance
performance and reduce memory usage through low-bit quantization of GEMM and Attention modules. On
one hand, we propose an adaptive hybrid quantization approach to improve quantization accuracy. Specifically,
we design an offline smoothing method to handle outliers in quantization layers. For sensitive layers in the
model, we employ a search-based strategy to determine the optimal quantization granularity and scaling
factors, which maximizes the quantization effectiveness. Finally, we fine-tune the model using post-training
quantization to identify the optimal quantization parameters for each layer. On the other hand, we develop
efficient quantized operators supporting various granularities and bit widths, which, when integrated with our
quantization algorithms, achieve optimal performance. Excluding the VLM stage, our combined distillation and
quantization pipeline delivers an 8× end-to-end inference speedup, reducing total runtime from approximately
64 s to 8 s.

4                    Experiments
In this section, we elaborate on our setup of experiments, including evaluation sets and metrics.

4.1                          Evaluation.
We first collected a few hundred testing images, based on both real and generated images. These test image
sets include a wide range of editing operations. To be specific, in addition to common stylization, add, replace,
and delete, we also include many instructive motions from camera, object shift, scene shot change, etc. which



                                                                                                     9

## Page 10

Input                 Step1x               Gemini2.0                GPT4o               SeedEdit3.0




                                             Make a heart gesture




       Holding a sunflower, standing in a lavender field, wearing a pastoral-style outfit and a headscarf.




           Restore them to their original form and place them back into the dish in the current order




                                           Remove back of the chair




                             Change the text “淡茶飯” con blue cloth to “卖拉面”




                                       Change the scene to a night view.
Figure 7 Qualitative comparisons. Notice the advantage of SeedEdit3.0 in face, object/human foreground and image
detail preservation and alignment.

                                                       10

## Page 11

provide us a good guide on how well the model is performed in general user usage, rather than biased towards
a few cases.
For evaluation metrics, we consider the CLIP image simlairty and CLIP direction score metric proposed in
InstructPix2Pix [1], and the GPT scores with the same GPT-4o model mentioned in HQEdit [11] for quick
machine-based evaluation. To make the evaluation more solid for product applications, we also adopt a set
of human evaluations for the final quality check, shown in Fig. 2, including a 0-5 scoring standard in three
aspects: 1) instruction response, which evaluates whether the model responded to the instruction; 2) image
consistency, whether the model preserved the identity after change; 3) image quality, which evaluates whether
the model generates images with good quality without artifacts. To summarize, we also provide satisfactory
rates from 0-100, e.g. Usability Rate and Satisfaction Rate, as the percentage of satisfied edited images for a
final summarization of model performance to benchmark different methods. Usability Rate means the results
have minor non-satisfaction points (<3), and Satisfactory Rate means having 0 non-satisfaction points. In
Fig. 2, we set the max rate for Usability and Satisfaction to 60% and 30% respectively for better visualization
due to our strict standards. This metric aligns the standards from our T2I [22] models and user feedback
from our previous release versions, which has proven to be effective in online user performance evaluation.

4.2    Comparisons
As shown in Fig. 6, we show the quantitative comparison results of auto-machine evaluation with a few SoTA
algorithms such as Step1x [16], Gemini [8] and GPT4o [12]. The better models are located at the right top of
the figure. To be fair on numbers, we run the open-source model with 1024 resolution for Step1x, and run
others with their website chatting window with 4 times and choose the visually best one. For non-responded
image queries, especially GPT4o and Gemini, we omit the score in evaluation. We have conducted extensive
experiments with comparisons, and found that such evaluation metrics are well aligned with human feeling.
We compare the current version with our multiple previous versions: SeedEdit1.0 [27], SeedEdit1.5 (by adding
more data sources), and SeedEdit1.6 which were the data merging strategy and reward modeling added. This
ablates different strategies as discussed in Sec. 3.1. Our final model is represented by the yellow dots, namely
SeedEdit3.0, which significantly improves over our previous versions and also outperforms other methods such
as Gemini and Step1x in both metrics. For GPT-4o, it is located at the right bottom, which demonstrates that
it has better prompt and instruction-following ability, while we find it has relatively weak image consistency, as
demonstrated by CLIP image similarity and face similarity, which significantly impacts its human satisfaction
rate as evaluated previously.
The overall performance curve based on human evaluation has been illustrated in Fig. 2, which shows that
SeedEdit3.0 has the best trade-off across multiple metrics, yielding the highest satisfaction rate for users.
More importantly, we are comparably much faster, as it takes only 10-15s per image, compared to 50-60s per
image for GPT-4o.
Fig. 7 illustrates more comparison examples between our SeedEdit3.0 and SoTA models, where we further
confirm the conclusion of our evaluation; we use results from single set of CFGs rather than picking from
multiple ones. Additionally, we also notice a recent open source model: Step1X [16], and find that it is difficult
to compare directly with these commercial models, especially in real image quality, editing intention following,
and understanding.

5     Conclusion
In this report, we have introduced SeedEdit3.0, which significantly improves our previous versions in terms of
real image performance, face/id preservation, text editing quality, prompt understanding, dynamic motion,
etc. We presented an efficient data curation pipeline that allows it to scale editing data effectively; while a
joint learning method was introduced to further enhance image consistency, which is particularly important
for real-world applications. This results in a high-performance image editing system, which hopefully can be
well used and adopted by all users to enrich their creativity.




                                                       11

## Page 12

References
 [1] Tim Brooks, Aleksander Holynski, and Alexei A Efros. Instructpix2pix: Learning to follow image editing
     instructions. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages
     18392–18402, 2023.
 [2] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind
     Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners.
     Advances in neural information processing systems, 33:1877–1901, 2020.
 [3] Mingdeng Cao, Xintao Wang, Zhongang Qi, Ying Shan, Xiaohu Qie, and Yinqiang Zheng. Masactrl: Tuning-
     free mutual self-attention control for consistent image synthesis and editing. In Proceedings of the IEEE/CVF
     international conference on computer vision, pages 22560–22570, 2023.
 [4] Liang Chen, Shuai Bai, Wenhao Chai, Weichu Xie, Haozhe Zhao, Leon Vinci, Junyang Lin, and Baobao Chang.
     Multimodal representation alignment for image generation: Text-image interleaved control is easier than you
     think. arXiv preprint arXiv:2502.20172, 2025.
 [5] comfyanonymous et al. Comfyui: The most powerful and modular stable diffusion gui. https://github.com/
     comfyanonymous/ComfyUI, 2023. Accessed: May 15, 2025.
 [6] Mostafa Dehghani, Basil Mustafa, Josip Djolonga, Jonathan Heek, Matthias Minderer, Mathilde Caron, Andreas
     Steiner, Joan Puigcerver, Robert Geirhos, Ibrahim M Alabdulmohsin, et al. Patch n’pack: Navit, a vision
     transformer for any aspect ratio and resolution. Advances in Neural Information Processing Systems, 36:2252–
     2274, 2023.
 [7] Kunyu Feng, Yue Ma, Bingyuan Wang, Chenyang Qi, Haozhe Chen, Qifeng Chen, and Zeyu Wang. Dit4edit:
     Diffusion transformer for image editing. In Proceedings of the AAAI Conference on Artificial Intelligence,
     volume 39, pages 2969–2977, 2025.
 [8] Google Gemini2. Experiment with gemini 2.0 flash native image generation, 2024. https://developers.
     googleblog.com/en/experiment-with-gemini-20-flash-native-image-generation/.
 [9] Amir Hertz, Ron Mokady, Jay Tenenbaum, Kfir Aberman, Yael Pritch, and Daniel Cohen-Or. Prompt-to-prompt
     image editing with cross attention control. arXiv preprint arXiv:2208.01626, 2022.
[10] Yuzhou Huang, Liangbin Xie, Xintao Wang, Ziyang Yuan, Xiaodong Cun, Yixiao Ge, Jiantao Zhou, Chao
     Dong, Rui Huang, Ruimao Zhang, et al. Smartedit: Exploring complex instruction-based image editing with
     multimodal large language models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern
     Recognition, pages 8362–8371, 2024.
[11] Mude Hui, Siwei Yang, Bingchen Zhao, Yichun Shi, Heng Weng, Peng Wang, Yuyin Zhou, and Cihang Xie.
     Hq-edit: Ahigh-quality dataset for instruc-tion based image editing. arXiv preprint arXiv:2404.09990, 2024.
[12] Aaron Hurst, Adam Lerer, Adam P Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila
     Welihinda, Alan Hayes, Alec Radford, et al. Gpt-4o system card. arXiv preprint arXiv:2410.21276, 2024.
[13] Black Forest Labs. Flux. https://github.com/black-forest-labs/flux, 2024.
[14] Chao Liao, Liyang Liu, Xun Wang, Zhengxiong Luo, Xinyu Zhang, Wenliang Zhao, Jie Wu, Liang Li, Zhi Tian,
     and Weilin Huang. Mogao: An omni foundation model for interleaved multi-modal generation. arXiv preprint
     arXiv:2505.05472, 2025.
[15] Haonan Lin, Yan Chen, Jiahao Wang, Wenbin An, Mengmeng Wang, Feng Tian, Yong Liu, Guang Dai, Jingdong
     Wang, and Qianying Wang. Schedule your edit: A simple yet effective diffusion noise schedule for image editing.
     Advances in Neural Information Processing Systems, 37:115712–115756, 2024.
[16] Shiyu Liu, Yucheng Han, Peng Xing, Fukun Yin, Rui Wang, Wei Cheng, Jiaqi Liao, Yingming Wang, Honghao Fu,
     Chunrui Han, et al. Step1x-edit: A practical framework for general image editing. arXiv preprint arXiv:2504.17761,
     2025.
[17] Ron Mokady, Amir Hertz, Kfir Aberman, Yael Pritch, and Daniel Cohen-Or. Null-text inversion for editing
     real images using guided diffusion models. In Proceedings of the IEEE/CVF conference on computer vision and
     pattern recognition, pages 6038–6047, 2023.




                                                          12

## Page 13

[18] Shen Nie, Hanzhong Allan Guo, Cheng Lu, Yuhao Zhou, Chenyu Zheng, and Chongxuan Li. The blessing of
     randomness: Sde beats ode in general diffusion-based image editing. arXiv preprint arXiv:2311.01410, 2023.
[19] OpenAI. Dall·e 3 system card, 2023. https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf.
[20] Xichen Pan, Satya Narayan Shukla, Aashu Singh, Zhuokai Zhao, Shlok Kumar Mishra, Jialiang Wang, Zhiyang Xu,
     Jiuhai Chen, Kunpeng Li, Felix Juefei-Xu, et al. Transfer between modalities with metaqueries. arXiv preprint
     arXiv:2504.06256, 2025.
[21] Yuxi Ren, Xin Xia, Yanzuo Lu, Jiacheng Zhang, Jie Wu, Pan Xie, Xing Wang, and Xuefeng Xiao. Hyper-sd:
     Trajectory segmented consistency model for efficient image synthesis. Advances in Neural Information Processing
     Systems, 37:117340–117362, 2025.
[22] ByteDance Seed Vision T2I Team. Seedream 3.0 technical report. arXiv preprint arXiv:2504.11346, 2025.
[23] ByteDance Seed Vision Team. Seedream 2.0: A native chinese-english bilingual image generation foundation
     model. arXiv preprint arXiv:2503.07703, 2025.
[24] Bytedance Seed Vision Understanding Team. Seed1.5-vl technical report, 2025. URL https://arxiv.org/abs/
     2505.07062.
[25] Huiyang Shao, Xin Xia, Yuhong Yang, Yuxi Ren, Xing Wang, and Xuefeng Xiao. Rayflow: Instance-aware
     diffusion acceleration via adaptive flow trajectories. arXiv preprint arXiv:2503.07699, 2025.
[26] Shelly Sheynin, Adam Polyak, Uriel Singer, Yuval Kirstain, Amit Zohar, Oron Ashual, Devi Parikh, and Yaniv
     Taigman. Emu edit: Precise image editing via recognition and generation tasks. In Proceedings of the IEEE/CVF
     Conference on Computer Vision and Pattern Recognition, pages 8871–8879, 2024.
[27] Yichun Shi, Peng Wang, and Weilin Huang. Seededit: Align image re-generation to image editing. arXiv preprint
     arXiv:2411.06686, 2024.
[28] Narek Tumanyan, Michal Geyer, Shai Bagon, and Tali Dekel. Plug-and-play diffusion features for text-driven
     image-to-image translation. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern
     Recognition, pages 1921–1930, 2023.
[29] Qian Wang, Biao Zhang, Michael Birsak, and Peter Wonka. Instructedit: Improving automatic masks for
     diffusion-based image editing with user instructions. arXiv preprint arXiv:2305.18047, 2023.
[30] Cong Wei, Zheyang Xiong, Weiming Ren, Xeron Du, Ge Zhang, and Wenhu Chen. Omniedit: Building image
     editing generalist models through specialist supervision. In The Thirteenth International Conference on Learning
     Representations, 2024.
[31] Shitao Xiao, Yueze Wang, Junjie Zhou, Huaying Yuan, Xingrun Xing, Ruiran Yan, Chaofan Li, Shuting Wang,
     Tiejun Huang, and Zheng Liu. Omnigen: Unified image generation. arXiv preprint arXiv:2409.11340, 2024.
[32] Ling Yang, Zhaochen Yu, Chenlin Meng, Minkai Xu, Stefano Ermon, and Bin Cui. Mastering text-to-image
     diffusion: Recaptioning, planning, and generating with multimodal llms. In Forty-first International Conference
     on Machine Learning, 2024.
[33] Qifan Yu, Wei Chow, Zhongqi Yue, Kaihang Pan, Yang Wu, Xiaoyang Wan, Juncheng Li, Siliang Tang, Hanwang
     Zhang, and Yueting Zhuang. Anyedit: Mastering unified high-quality image editing for any idea. arXiv preprint
     arXiv:2411.15738, 2024.
[34] Yongsheng Yu, Ziyun Zeng, Hang Hua, Jianlong Fu, and Jiebo Luo. Promptfix: You prompt and we fix the photo,
     2024. URL https://arxiv.org/abs/2405.16785.
[35] Kai Zhang, Lingbo Mo, Wenhu Chen, Huan Sun, and Yu Su. Magicbrush: A manually annotated dataset for
     instruction-guided image editing. Advances in Neural Information Processing Systems, 36:31428–31449, 2023.
[36] Shu Zhang, Xinyi Yang, Yihao Feng, Can Qin, Chia-Chih Chen, Ning Yu, Zeyuan Chen, Huan Wang, Silvio
     Savarese, Stefano Ermon, et al. Hive: Harnessing human feedback for instructional visual editing. In Proceedings
     of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 9026–9036, 2024.
[37] Haozhe Zhao, Xiaojian Shawn Ma, Liang Chen, Shuzheng Si, Rujie Wu, Kaikai An, Peiyu Yu, Minjia Zhang,
     Qing Li, and Baobao Chang. Ultraedit: Instruction-based fine-grained image editing at scale. Advances in Neural
     Information Processing Systems, 37:3058–3093, 2024.




                                                         13

## Page 14

[38] Chunting Zhou, Lili Yu, Arun Babu, Kushal Tirumala, Michihiro Yasunaga, Leonid Shamis, Jacob Kahn, Xuezhe
     Ma, Luke Zettlemoyer, and Omer Levy. Transfusion: Predict the next token and diffuse images with one
     multi-modal model. arXiv preprint arXiv:2408.11039, 2024.




                                                     14

## Page 15

Appendix
A    Other Contributors
Here, we also thank many other team members who largely contributed to a successful deployment of the
model, provided suggestions, and supported this work, including Yameng Li, Meng Guo for help with the data
evaluation, Tianyu Zhao, Huafeng Kuang, Hao Li, Yawei Wen for model acceleration engineering, Haoshen
Chen, Liang Li, Zuxi Liu, Bibo He for model deployment engineering.

B   Ethical Claims
The images presented in the paper are from our lisenced ones, and public license-free websites such as Unsplash
and Pixabay. In addition, note that the technique proposed in this paper aims to facilitate the user’s common
tasks that are widely demanded in industry for ethical purposes. It SHOULD NOT be applied to unwanted
scenarios such as generating violent and sexual content. It might also inherit the biases and limitations of T2I
models. Therefore, we believe that the images or models synthesized using our approach should be carefully
examined and presented as synthetic.




                                                      15
