# FlowAR: Scale-wise Autoregressive Image Generation Meets Flow Matching

Source: https://arxiv.org/pdf/2412.15205

## Page 1

FlowAR: Scale-wise Autoregressive Image Generation Meets Flow Matching

                                                Sucheng Ren1         Qihang Yu2 Ju He2 Xiaohui Shen2 Alan Yuille1                                   Liang-Chieh Chen2
                                                                            1
                                                                              Johns Hopkins University 2 ByteDance


                                                                  Abstract
                                                                                                                                 FID




arXiv:2412.15205v1 [cs.CV] 19 Dec 2024
                                                                                                                                                                VAR



                                                                                                               lower is better
                                         Autoregressive (AR) modeling has achieved remarkable
                                                                                                                                  6
                                         success in natural language processing by enabling mod-                                                                FlowAR (Ours)
                                         els to generate text with coherence and contextual under-
                                         standing through next token prediction. Recently, in image                                        -2.10
                                         generation, VAR proposes scale-wise autoregressive model-
                                         ing, which extends the next token prediction to the next scale                                              -0.65
                                         prediction, preserving the 2D structure of images. However,                             3
                                         VAR encounters two primary challenges: (1) its complex                                                                   -1.05
                                         and rigid scale design limits generalization in next scale
                                         prediction, and (2) the generator’s dependence on a dis-
                                         crete tokenizer with the same complex scale structure re-
                                         stricts modularity and flexibility in updating the tokenizer.
                                                                                                                                                                                -0.32
                                         To address these limitations, we introduce FlowAR, a gen-                               1.6
                                                                                                                                       ~100M   ~300M      ~600M           ~2B
                                         eral next scale prediction method featuring a streamlined
                                         scale design, where each subsequent scale is simply double                                                Parameters
                                         the previous one. This eliminates the need for VAR’s intri-
                                                                                                              Figure 1. Performance Comparison. The proposed FlowAR, a
                                         cate multi-scale residual tokenizer and enables the use of
                                                                                                              general next-scale prediction model enhanced with flow matching,
                                         any off-the-shelf Variational AutoEncoder (VAE). Our sim-
                                                                                                              consistently outperforms state-of-the-art VAR [44] variants across
                                         plified design enhances generalization in next scale predic-         different model sizes.
                                         tion and facilitates the integration of Flow Matching for
                                         high-quality image synthesis. We validate the effectiveness
                                         of FlowAR on the challenging ImageNet-256 benchmark,
                                         demonstrating superior generation performance compared               proaches, images are discretely tokenized, with tokens flat-
                                         to previous methods. Codes will be available at https:               tened into 1D sequences, enabling autoregressive models to
                                         //github.com/OliverRensu/FlowAR.                                     generate images token-by-token. This approach leverages
                                                                                                              the sequence modeling strengths of AR architectures to cap-
                                                                                                              ture intricate visual details. However, directly applying 1D
                                                                                                              token-wise autoregressive methods to images presents no-
                                         1. Introduction                                                      table challenges. Images are inherently two-dimensional
                                         Autoregressive (AR) models have significantly advanced               (2D), with spatial dependencies across height and width.
                                         natural language processing (NLP) by modeling the prob-              Flattening image tokens disrupts this 2D structure, poten-
                                         ability distribution of each token given its preceding tokens,       tially compromising spatial coherence and causing artifacts
                                         allowing for coherent and contextually relevant text gen-            in generated images. Recently, VAR [44] addresses these
                                         eration. Prominent models like GPT-3 [7] and its succes-             issues by introducing scale-wise autoregressive modeling,
                                         sors [29, 30] have demonstrated remarkable language un-              which progressively generates images from coarse to fine
                                         derstanding and generation capabilities, setting new stan-           scales, preserving the spatial hierarchies and dependencies
                                         dards across diverse NLP applications.                               essential for visual coherence. This scale-wise approach al-
                                            Building on the success of autoregressive modeling in             lows autoregressive models to retain the 2D structure dur-
                                         NLP, this paradigm has been adapted to computer vision,              ing image generation, capturing the layered complexity of
                                         particularly for generating high-fidelity images through se-         visual content more naturally.
                                         quential content prediction [14, 42, 52]. In these ap-                   Despite its effectiveness, VAR [44] faces two signif-


                                                                                                          1

## Page 2

icant limitations: (1) a complex and rigid scale design,              2. Related Work
and (2) a dependency between the generator and a tok-
enizer that shares this intricate scale structure. Specif-            Autoregressive Models. Autoregressive modeling [4, 7,
ically, VAR employs a non-uniform scale sequence,                     10, 13, 30, 34, 35, 43, 45, 46, 53] began in natural lan-
{1, 2, 3, 4, 5, 6, 8, 10, 13, 16}, where the coarsest scale to-       guage processing, where language Transformers [49] are
kenizes a 256 × 256 image into a single 1 × 1 token and               pretrained to predict the next word in a sequence. This
the finest scale into 16 × 16 tokens. This intricate sequence         concept was first introduced to computer vision by Pixel-
constrains both the tokenizer and generator to operate ex-            CNN [47], which utilized a CNN-based model to predict
clusively at these predefined scales, limiting adaptability to        raw pixel probabilities. With the advent of Transformers,
other resolutions or granularities. Consequently, the model           iGPT [9] extended this approach by modeling raw pixels us-
struggles to represent or generate features that fall outside         ing Transformer architectures. VQGAN [14, 50] further ad-
this fixed scale sequence. Additionally, the tight coupling           vanced the field by applying autoregressive learning within
between VAR’s generator and tokenizer restricts flexibil-             the latent space of VQ-VAE [48], thereby simplifying data
ity in independently updating the tokenizer, as both com-             representation for more efficient modeling [54]. Taking a
ponents must adhere to the same scale structure.                      different direction, Parti [52] framed image generation as
                                                                      a sequence-to-sequence task akin to machine translation,
    To address these limitations, we introduce FlowAR, a              using sequences of image tokens as targets instead of text
flexible and generalized approach to scale-wise autoregres-           tokens, and leveraging significant advancements in large
sive modeling for image generation, enhanced with flow                language models through data and model scaling. Llama-
matching [25]. Unlike VAR [44], which relies on a com-                Gen [42] expanded on this by applying the traditional “next
plex multi-scale VQGAN discrete tokenizer [23, 36], we                token prediction” paradigm of large language models to vi-
utilize any off-the-shelf VAE continuous tokenizer [22] with          sual generation, demonstrating that standard autoregressive
a simplified scale design, where each subsequent scale is             models like Llama [45] can achieve state-of-the-art image
simply double the previous one (e.g., {1, 2, 4, 8, 16}), and          generation performance when appropriately scaled, even
coarse scale tokens are obtained by directly downsampling             without specific inductive biases for visual signals. The
the finest scale tokens (i.e., the largest resolution token           work most similar to ours is VAR [44], which transitioned
map). This streamlined design eliminates the need for a spe-          from token-wise to scale-wise autoregressive modeling by
cially designed tokenizer and decouples the tokenizer from            developing a coarse-to-fine next scale prediction. However,
the generator, allowing greater flexibility to update the tok-        VAR faces significant challenges due to its complex scale
enizer with any modern VAE [8, 24].                                   designs and deep dependency on a scale residual discrete
                                                                      tokenizer. In contrast, our proposed FlowAR employs a
    To further enhance image quality, we incorporate the
                                                                      simple scale design and maintains compatibility with any
flow matching model [25] to learn the probability distribu-
                                                                      VAE tokenizer [22].
tion at each scale. Specifically, given the class token and to-
                                                                      Flow- and Diffusion-based Models. Diffusion mod-
kens from previous scales, we use an autoregressive Trans-
                                                                      els [18, 19, 24, 26, 31, 37, 41] have surpassed earlier im-
former [34] to generate continuous semantics that condi-
                                                                      age generation methods like GANs [16, 40] by utilizing
tion the flow matching model, progressively transforming
                                                                      multistep diffusion and denoising processes. Latent Diffu-
noise into the target latent representation for the current
                                                                      sion Models (LDMs) [37] advance this approach by transi-
scale. Conditioning is achieved through the proposed spa-
                                                                      tioning diffusion from pixel space to latent space, enhanc-
tially adaptive layer normalization (Spatial-adaLN), which
                                                                      ing efficiency and scalability. Building on this foundation,
adaptively adjusts layer normalization [3] on a position-by-
                                                                      DiT [31] and U-ViT [5] replace the traditional convolution-
position basis, capturing fine-grained details and improving
                                                                      based U-Net [38] with Transformer architectures within the
the model’s ability to generate high-fidelity images. This
                                                                      latent space, further improving performance. Flow match-
process is repeated across scales, capturing the hierarchical
                                                                      ing [1, 25, 27] redefines the forward process as direct paths
dependencies inherent in natural images. The final image is
                                                                      between the data distribution and a standard normal dis-
then produced by de-tokenizing the predicted latent repre-
                                                                      tribution, offering a more straightforward transition from
sentation at the finest scale.
                                                                      noise to target data compared to conventional diffusion
   The seamless integration of the scale-wise autoregressive          methods. SiT [2] leverages the backbone of DiT and em-
Transformer and scale-wise flow matching model enables                ploys flow matching to more directly connect these distri-
FlowAR to capture both the sequential and probabilistic as-           butions. Scaling this concept, SD3 [15] introduces a novel
pects of images with multi-scale information, resulting in            Transformer-based architecture trained with flow match-
improved image synthesis performance. We demonstrate                  ing for text-to-image generation. MAR [24] presents a
FlowAR’s effectiveness on the challenging ImageNet-256                diffusion-based strategy to model per-token probability dis-
benchmark [11], where it achieves state-of-the-art results.           tributions in a continuous space, enabling autoregressive

                                                                  2

## Page 3

VAR
                           Multi-scale
                           VQGAN
                                                                               Scale-wise               Discrete Tokens    Decoder
                                                                              Autoregressive
                                                Multi-Scale
                                                 Residual


               ×Bonded with Generator       Discrete
                                            Tokens                           ×Complex   and Rigid Scale Design
                                                                               {1, 2, 3, 4, 5, 6, 8, 10, 13, 16}



           FlowAR
                                                                                            Semantics
                        Any    Continuous                                Scale-wise                          Scale-wise
                                                                                                                            Decoder
                        VAE     Latents                                                                    Flow Matching
                                                                        Autoregressive
                               Downsample
                                                                                Simple and General Scale Design
                   √Off-the-shelf                                            √          {1, 2, 4, 8, 16}
                   (a) Tokenizer Comparison                                     (b) Generator Comparison



Figure 2. Comparison Between VAR and Our FlowAR in (a) Tokenizer and (b) Generator design. (a) VAR [44] utilizes a complex
multi-scale residual VQGAN discrete tokenizer, whereas FlowAR can leverage any off-the-shelf VAE continuous tokenizer, constructing
coarse scale token maps by directly downsampling the finest scale token map. (b) VAR’s generator is constrained by the same complex and
rigid scale design as its tokenizer, while FlowAR benefits from a simple and flexible scale design, enhanced by the flow matching model.


models without relying on discrete tokenizers and utilizing            3.1. Preliminary: Autoregressive Modeling
a specialized diffusion loss function instead of the tradi-
                                                                       Autoregressive Modeling in NLP. Consider a corpus rep-
tional categorical cross-entropy loss. In contrast to MAR,             resented as a sequence of words U = {w1 , w2 , . . . , wn }. In
our proposed FlowAR employs a scale-wise flow matching                 NLP, autoregressive models predict each word based on all
model to capture per-scale probabilities, utilizing coarse-to-         preceding words in the sequence:
fine scale-wise conditioning derived from a scale-wise au-
toregressive model.                                                                       n
                                                                                          Y
Discussion. Our FlowAR provides a more flexible frame-                          p(U) =          p(wk | w1 , w2 , . . . , wk−1 , Θ),   (1)
                                                                                          k=1
work for next scale prediction, enhanced with flow match-
ing. In Figure 2, we compare our FlowAR model with                     where the autoregressive model is parameterized by Θ.
VAR [44], highlighting key differences in both the tokenizer           The objective function to minimize is the negative log-
and generator components. For the tokenizer, VAR relies on             likelihood over the entire corpus:
a multi-scale VQGAN [14, 23, 36] that is tightly integrated
                                                                                                n
with its generator and trained on a complex set of scales                                       X
                                                                                      L=−               log p(wk | w<k , Θ),          (2)
({1, 2, 3, 4, 5, 6, 8, 10, 13, 16}). In contrast, FlowAR
                                                                                                k=1
can use any off-the-shelf VAE [22] as its tokenizer, offering
greater flexibility by constructing coarse scale token maps            where < k denotes all positions preceding k. This approach
through direct downsampling of the finest scale token map.             serves as the foundation for successful large-scale language
For the generator, VAR is constrained by a complex and                 models, as demonstrated in [29, 30, 45].
rigid scale structure, whereas FlowAR benefits from a sim-             Token-wise Autoregressive Modeling for Image Genera-
pler and more general scale design, allowing the integration           tion. Extending autoregressive modeling to images involves
of the modern flow matching model [25].                                tokenizing a 2D image X ∈ R3×H×W using vector quanti-
                                                                       zation [48]. This process converts the image into a grid of
                                                                       discrete tokens, which is subsequently flattened into a one-
3. Method
                                                                       dimensional sequence X = {t1 , t2 , . . . , tN }:
In this section, we begin with an overview of autoregressive                                     N
modeling in Sec. 3.1, followed by a detailed introduction of
                                                                                                 X
                                                                                       L=−               log p(tk | t<k , Θ).         (3)
the proposed method in Sec. 3.2.                                                                 k=1


                                                                   3

## Page 4

Semantics
                                                                                                  𝑠1
                                                                                                                                     Flow
    Any
                                               [C]                                                        1
                                                                                                                                    Matching
                                                                                                                                                Velocity
                                                                                                                                                  𝑉𝑡1
    VAE




                                                                  Autoregressive
                                                                                                                        Semantics
                                                                                                  𝑠2
                        𝑠1 Upsample

   Downsample
                                               1        2                                         1            2                     Flow
                    1                                                                                                                          Velocity
                                               3        4                                         3            4                    Matching      𝑉𝑡2


                                                                                                                        Semantics
                                                                                                  𝑠3
                        𝑠2
                                           1       2    3    4                               1        2       3    4
                1   2        Upsample      5       6    7    8                               5        6       7    8                 Flow      Velocity
                3   4
                                           9       10   11   12                              9     10         11   12
                                                                                                                                    Matching     𝑉𝑡3
                                          13       14   15   16                              13    14         15   16



Figure 3. Overview of The Proposed FlowAR. FlowAR consists of three main components: (1) an off-the-shelf VAE that extracts
a continuous latent representation of the image. We then create a set of coarse-to-fine scales by downsampling this latent, forming a
sequence of token maps s1 , s2 , · · · , sn , where each subsequent scale doubles in size from the previous one. (2) A scale-wise autoregressive
Transformer that takes as input the sequence {[C], Up(s1 , 2), . . . , Up(sn−1 , 2)}, where [C] is a condition token and Up(·, 2) denotes
upsampling by a factor of 2. This Transformer generates semantic representations for different scales, ŝ1 , . . . , ŝn . (3) A scale-wise flow
matching model, conditioned on the semantics ŝi at each scale i (time step conditions are not shown for simplicity), predicts the velocity
given a random time step t that moves the noises to the target data distribution.


However, flattening the token grid disrupts the intrinsic two-                               ing alternative scale configurations. Furthermore, VAR’s
dimensional spatial structure of the image. To preserve this                                 discrete tokenizer relies on a complex multi-scale residual
spatial information, VAR [44] introduces a scale-wise au-                                    structure, complicating the training process, with essential
toregressive modeling approach, as described below.                                          training code and details remaining publicly unavailable at
Scale-wise Autoregressive Modeling for Image Genera-                                         the time of our submission.
tion. Rather than flattening images into token sequences,
VAR [44] decomposes the image into a series of token maps
across multiple scales, S = {s1 , s2 , . . . , sn }. Each to-                                3.2. Proposed Method: FlowAR
ken map sk has dimensions hk × wk and is obtained by a
specially designed multi-scale VQGAN with residual struc-                                    Overview. To address the issues outlined above, we in-
ture [14, 23, 36, 44]. In contrast to single flattened to-                                   troduce FlowAR seen in Figure 3, a more general scale-
kens tk that lose spatial context, each sk maintains the two-                                wise autoregressive modeling, enhanced with flow match-
dimensional structure with hk × wk tokens. The autoregres-                                   ing [25]. Our method incorporates two primary improve-
sive loss function is then reformulated to predict each scale                                ments over existing next scale prediction [44]: (1) replacing
based on all preceding scales:                                                               the multi-scale VQGAN discrete tokenizer with any off-the-
                                                                                             shelf VAE continuous tokenizer [22], and (2) modeling the
                                   n
                                   X                                                         per-scale prediction (i.e., predicting all hk × wk tokens in
                             L=−         log p(sk | s<k , Θ).                      (4)       k-th scale sk ) using flow matching to learn the probabil-
                                   k=1                                                       ity distribution. The first change enables the flexibility to
In this framework, generating the k-th scale in VAR re-                                      leverage any existing VAE tokenizer, benefiting from recent
quires attending to all previous scales s<k (i.e., s1 to                                     advances in VAE technology without being constrained by
sk−1 ) and simultaneously predicting all hk × wk tokens                                      a complex scale sequence design. The second improvement
in sk via categorical distributions. The chosen scales,                                      enhances generation quality by utilizing the modern flow
S = {1, 2, 3, 4, 5, 6, 8, 10, 13, 16}, introduce significant                                 matching algorithm.
complexity to the scale design and constrain the model’s                                     Simple Scale Sequence with Any VAE Tokenizer. Given
generalization capabilities. This is due to the tight coupling                               an image, we extract its continuous latent representation
between the generator and tokenizer with the scale design,                                   F ∈ Rc×h×w using an off-the-shelf Variational Autoen-
reducing flexibility in updating the tokenizer or support-                                   coder (VAE) [22]. We then construct a set of coarse-to-fine


                                                                                         4

## Page 5

scales by downsampling the latent F as follows:                           training, given the scale latent si from the target data distri-
                                                                          bution, we sample a time step t ∈ [0, 1] and a source noise
S = {s1 , s2 , . . . , sn }                                               sample F0i from the source noisy distribution, typically set-
   = {Down(F, 2n−1 ), Down(F, 2n−2 ), . . . , Down(F, 1)},                ting F0i ∼ N (0, 1) to match the shape of conditioned latent
                                                       (5)                ŝi , analogous to the “noise” in diffusion models [37]. We
                                                                          then construct the interpolated input Fti as:
where Down(F, r) denotes downsampling the latent F by a
factor of r, and no downsampling is applied when r = 1.                                      Fti = tsi + (1 − t)F0i .                 (7)
   Notably, our multi-scale token maps S are derived by
                                                                          The model is trained to predict the velocity Vti using Fti :
directly downsampling the highest-resolution latent F , re-
moving the need for complex multi-scale residual VQGAN
                                                                                                       dFti
design [14, 23, 36, 44]. To distinguish our approach, we                                          Vti =
use the superscript i to denote our i-th scale token map, si .                                          dt                            (8)
We set n = 5 (i.e., S = {1, 2, 4, 8, 16}), making the scale                                          = si − F0i ,
design in FlowAR significantly simpler and more versatile
than that of VAR [44]. This design allows us to integrate                 where Vti indicates the direction to move from Fti toward
various off-the-shelf VAE tokenizers into our framework,                  si , guiding the transformation from the source to the target
eliminating the need for a multi-scale tokenizer trained on a             distribution at each scale. Unlike prior approaches [2, 15]
predefined scale sequence.                                                that condition velocity prediction on class or textual infor-
   With this simplified scale sequence and the flexibility                mation, we condition on the scale-wise semantics ŝi from
to use any off-the-shelf VAE tokenizer, we introduce our                  the autoregressive Transformer’s output. Notably, in prior
improvement for next scale prediction. Unlike VAR [44],                   methods [2, 15], the conditions and image latents often have
which models the categorical distribution of each scale us-               different lengths, whereas FlowAR shares the same length
ing an autoregressive Transformer, we utilize the Trans-                  (i.e., si and ŝi have the same shape, ∀i = 1, · · · , n). The
former to generate conditioning information for each scale,               training objective for scale-wise flow matching is:
while a scale-wise flow matching model captures the scale’s                                n
probability distribution based on this information. Below,
                                                                                           X                              2
                                                                                                 FM Fti , ŝi , t; θ − Vti ,
                                                                                                                    
                                                                                      L=                                              (9)
we outline how the autoregressive Transformer generates                                    i=1
conditioning information for each scale, followed by details
of the scale-wise flow matching module.                                   where FM denotes the flow matching model parameterized
Generating Conditioning Information via Scale-wise                        by θ. This approach allows the model to capture scale-wise
Autoregressive Transformer. To produce the conditioning                   information bi-directionally, enhancing flexibility and effi-
information for each subsequent scale, we utilize conditions              ciency in image generation within our framework.
obtained from all previous scales:                                        Scale-wise Injection of Semantics via Spatial-adaLN. A
                                                                          key design choice is determining how best to inject the
ŝi = T    C, Up(s1 , 2), . . . , Up(si−1 , 2) , ∀i = 1, · · · , n,
                                             
                                                                          semantic information ŝi , generated by the autoregressive
                                                                (6)       Transformer, into the flow matching module. A straight-
where T (·) represents the autoregressive Transformer                     forward approach would be to concatenate the semantics
model, C is the class condition, and Up(s, r) denotes the                 ŝi with the flattened input Fti , similar to in-context condi-
upsampling of latent s by a factor of r. For the initial scale            tioning [5] where the class condition is concatenated with
(i = 1), only the class condition C is used as input. We                  the input sequence. However, this approach has two main
set r = 2, following our simple scale design, where each                  drawbacks: (1) it increases the sequence length input to the
scale is double the size of the previous one. We refer to the             flow matching model, raising computational costs, and (2)
resulting output ŝi as the semantics for the i-th scale, which           it provides indirect semantic injection, potentially weak-
is then used to condition a flow matching module to learn                 ening the effectiveness of semantic guidance. To address
the per-scale probability distribution.                                   these issues, we propose using spatially adaptive layernorm
Scale-wise Flow Matching Model Conditioned by Au-                         for position-by-position semantic injection, resulting in the
toregressive Transformer Output. Flow matching [25]                       proposed Spatial-adaLN. Specifically, given the semantics
generates samples from the target data distribution by grad-              ŝi from the scale-wise autoregressive Transformer and the
                                                                                                   ′
ually transforming a source noisy distribution, such as a                 intermediate feature Fti in the flow matching model, we in-
Gaussian. For each i-th scale, FlowAR extends flow match-                 ject the semantics to the scale γ, shift β, and gate α param-
ing to generate the scale latent si , conditioned on the au-              eters of the adaptive normalization, following the standard
toregressive Transformer’s output ŝi . Specifically, during              adaptive normalization procedure [3, 31, 55]:


                                                                      5

## Page 6

Compared to the closely related VAR [44], FlowAR pro-
                                                                     vides superior image quality at similar model scales. For ex-
α1 , α2 , β1 , β2 , γ1 , γ2 = MLP(ŝi + t),                          ample, FlowAR-L, with 589M parameters, achieves an FID
                                                    
                           ′                  ′
                       F̂ti = Attn γ1 ⊙ LN(Fti ) + β1 ⊙ α1 ,         of 1.90—surpassing both VAR-d20 (FID 2.95) of compara-
                                                                   ble size and even largest VAR-d30 (FID 1.97), which has
                          ′′                   ′
                      Fti = MLP γ2 ⊙ LN(F̂ti ) + β2 ⊙ α2 ,           2B parameters. Furthermore, our largest model, FlowAR-
                                                                     H (1.9B parameters, FID 1.65), sets a new state-of-the-art
                                                         (10)
                                                                     benchmark for scale-wise autoregressive image generation.
where Attn denotes the attention mechanism, and LN de-               Visualization. We visualize samples generated by FlowAR
                           ′′
notes the layer norm, Fti is the block’s output, and ⊙ is            using different tokenizers in Figure 4, showing that FlowAR
the spatial-wise product. Unlike traditional adaptive nor-           is capable of producing high-quality images with impres-
malization, where the scale, shift, and gate parameters lack         sive visual fidelity and is compatible with various off-the-
spatial information, our spatial adaptive normalization pro-         shelf VAEs. More samples are provided in the appendix.
vides positional control, enabling dependency on semantics
from the autoregressive Transformer. We apply the Spatial-
                                                                     4.2. Ablation Studies
adaLN to every Transformer block within the flow matching            Tokenizer Compatibility. VAR [44] relies on a complex
module. Alternative design choices are explored in the ab-           multi-scale residual tokenizer that compresses images into
lation study.                                                        discrete tokens at different scales, with the scale structure of
Inference Pipeline. At the beginning of inference, the au-           the tokenizer directly mirroring VAR’s architectural scales.
toregressive Transformer generates the initial semantics ŝ1         This tight coupling between the tokenizer and VAR limits
using only the class condition C. This semantics ŝ1 con-            the framework’s flexibility and adaptability. In contrast,
ditions the flow matching module, which gradually trans-             our proposed FlowAR is compatible with a wide range of
forms a noise sample into the target distribution for s1 . The       variational autoencoders (VAEs), enhancing versatility and
resulting token map is upsampled by a factor of 2, combined          ease of integration. As shown in Table 2, FlowAR achieves
with the class condition, and fed back into the autoregres-          superior performance across various VAE architectures, in-
sive Transformer to generate the semantics ŝ2 , which con-          cluding DC-AE [8] (FID of 4.22), SD-VAE [37] (FID of
ditions the flow matching module for the next scale. This            3.94), and MAR-VAE [24] (FID of 3.61), compared to
process is iterated n scales until the final token map sn is         VAR’s multi-scale residual discrete tokenizer, which yields
estimated and subsequently decoded by the VAE decoder                an FID of 5.81. These results underscore FlowAR ’s ef-
to produce the generated image. Notably, we use the KV               fectiveness and adaptability, highlighting its advantage over
cache [32] in the autoregressive Transformer to efficiently          VAR’s more rigid tokenizer dependency.
generate each semantics ŝi .                                        Construction of Scale Sequence. Instead of using a multi-
                                                                     scale VQGAN with residual connections, as in VAR [44],
4. Experimental Results                                              we propose a simpler approach by directly downsampling
                                                                     the latent representations extracted by any off-the-shelf con-
In this section, we present our main results on the challeng-        tinuous VAE [22] tokenizer. An alternative design choice
ing ImageNet-256 generation benchmark [11] (Sec. 4.1),               would be to downsample the image before feeding it into
followed by ablation studies (Sec. 4.2).                             a VAE. We explore this design choice in Table 3, where
                                                                     downsampling the latents (FID 3.61) significantly outper-
4.1. Main Results                                                    forms downsampling the image (FID 12.19).
Following the settings in VAR [44], we train FlowAR                  Scale Configurations. To demonstrate FlowAR’s flexibil-
on ImageNet-256 for class-conditional image generation.              ity with respect to scale design, we perform an ablation
We evaluate the model using Fréchet Inception Dis-                  study by progressively reducing the number of scales used
tance (FID) [17] and inception score (IS) [39], Precision            in the model. Table 4 presents the results of this study.
(Pre.) [33] and Recall (rec.) [33] as metrics.                       VAR [44] relies on a complex scale configuration with ten
Quantitative Results. As shown in Table 1, when com-                 scales ({1, 2, 3, 4, 5, 6, 8, 10, 13, 16}) to achieve its re-
pared to previous generative adversarial models [6, 20, 40],         ported performance. Simplifying VAR’s scale configura-
autoregressive models [14, 23, 36, 42, 51], diffusion-based          tion to {1, 2, 4, 8, 16} leads to training failure, indicating a
methods [5, 12, 31, 37], and flow matching methods [2],              strong dependency between its tokenizer and generator. In
FlowAR achieves significant performance gains. Specifi-              contrast, FlowAR demonstrates strong robustness to scale
cally, our best model variant, FlowAR-H, attains an FID              reduction. With the simplified sequence {1, 2, 4, 8, 16},
of 1.65, outperforming StyleGAN [40] (2.30), LlamaGen-               FlowAR achieves an FID of 3.61, outperforming VAR even
3B [42] (2.18), DiT [31] (2.27), and SiT [2] (2.06).                 with its full scale sequence. Reducing the scales further to


                                                                 6

## Page 7

method                       type                params      FID ↓     IS ↑     Pre.↑      Rec.↑
                      BigGAN [6]                     GAN                 112M         6.95    224.5     0.89       0.38
                    GigaGAN [20]                     GAN                 569M         3.45    225.5     0.84       0.61
                    StyleGAN [40]                    GAN                 166M         2.30    265.1     0.78       0.53
                       ADM [12]                    diffusion             554M        10.94    101.0     0.69       0.63
                       LDM [37]                    diffusion             400M         3.60    247.7       -          -
                       U-ViT[5]                    diffusion             287M         3.40    219.9     0.83       0.52
                        DiT [31]                   diffusion             675M         2.27    278.2     0.83       0.57
                         SiT [2]                flow matching            675M         2.06    270.3     0.82       0.59
                    VQVAE-2 [36]          token-wise autoregressive      13.5B       31.11     45.0     0.36       0.57
                     VQGAN [14]           token-wise autoregressive       1.4B       15.78     74.3       -          -
                  RQTransformer [23]      token-wise autoregressive       3.8B        7.55    134.0       -          -
                   LlamaGen-B [42]        token-wise autoregressive      111M         5.46    193.6     0.83       0.45
                   ViT-VQGAN [51]         token-wise autoregressive       1.7B        4.17    175.1       -          -
                   LlamaGen-L [42]        token-wise autoregressive      343M         3.07    256.1     0.83       0.52
                  LlamaGen-XL [42]        token-wise autoregressive      775M         2.62    244.1     0.80       0.57
                  LlamaGen-3B [42]        token-wise autoregressive       3.1B        2.18    263.3     0.81       0.58
                     VAR-d12 [44]         scale-wise autoregressive      132M         5.81    201.3     0.81       0.45
                       FlowAR-S           scale-wise autoregressive      170M         3.61    234.1     0.83       0.50
                     VAR-d16 [44]         scale-wise autoregressive      310M         3.55    280.4     0.84       0.51
                      FlowAR-B            scale-wise autoregressive      300M         2.90    272.5     0.84       0.54
                     VAR-d20 [44]         scale-wise autoregressive      600M         2.95    302.6     0.83       0.56
                      FlowAR-L            scale-wise autoregressive      589M         1.90    281.4     0.83       0.57
                     VAR-d30 [44]         scale-wise autoregressive       2.0B        1.97    323.1     0.82       0.59
                      FlowAR-H            scale-wise autoregressive       1.9B        1.65    296.5     0.83       0.60

Table 1. Generation Results on ImageNet-256. Metrics reported include Fréchet Inception Distance (FID), inception score (IS), precision
(Pre.) and recall (Rec.). The proposed FlowAR demonstrates state-of-the-art generation performance. VAR is evaluated using code and
pretrained weights from their official GitHub repository.




MAR-VAE




SD-VAE


          ostrich (9)    macaw (88)        wallaby (104)        blenheim          lesser panda        barn (425)      stone wall (825)
                                                              spaniel (156)           (387)

Figure 4. Visualization of Samples Generated by FlowAR Using Different Tokenizers. FlowAR consistently produces high-quality
visual samples across various tokenizer configurations including VAE from MAR [24] and SD [37].


{1, 4, 8, 16}, FlowAR still maintains competitive perfor-              tion, predicting all hk × wk tokens in the k-th scale sk . We
mance with an FID of 4.88. Even with just three scales ({1,            consider two design alternatives. First, per-scale prediction
4, 16}), FlowAR achieves an FID of 6.10, comparable to                 could be replaced with per-token prediction using Multi-
VAR’s FID of 5.81.                                                     Layer Perceptrons (MLPs) [24], which, however, lacks the
Scale-wise Flow Matching Model. The flow matching                      ability to capture interactions between tokens. Second, we
model is used to learn the per-scale probability distribu-             could substitute the flow matching approach [25] with a dif-


                                                                   7

## Page 8

tokenizer                  generator    FID      IS                     injection of semantics         FID       IS
  multi-scale residual VQGAN [44]         VAR [44]     5.81    201.3                           adaLN                 14.28     111.9
              DC-AE [8]                   FlowAR       4.22    220.9                  sequence concatenation         9.22      146.9
            SD-VAE [37]                   FlowAR       3.94    231.0                          addition               6.22      188.2
           MAR-VAE [24]                   FlowAR       3.61    234.1
                                                                                           cross attention           5.37      202.5
Table 2. Ablation on Tokenizer Compatibility. While VAR [44]                           channel concatenation         4.85      210.9
depends heavily on a multi-scale residual discrete tokenizer,                              spatial-adaLN             3.61      234.1
FlowAR is compatible with a variety of continuous VAE tokeniz-
ers. The final setting is marked in gray.                                   Table 6. Ablation on Semantic Injection Schemes for the Flow
                                                                            Matching Module. The proposed Spatial-adaLN injects seman-
                                                                            tics in a spatially adaptive manner, achieving the best performance.
               scale construction        FID      IS
                                                                            The final setting is highlighted in gray.
                     image              12.19    118.2
                      latent             3.61    234.1

Table 3. Ablation on Construction of Scale Sequence. We com-                these methods in Table 6: (1) ‘addition’: Element-wise ad-
pare two approaches for constructing the scale sequence: down-              dition of the semantics and the flattened input. (2) ‘cross
sampling the input image before feeding it into the VAE, or down-           attention’: Using cross-attention where the flattened input
sampling the latents extracted by the VAE. The final setting is
                                                                            serves as the query and the semantics act as the key and
highlighted in gray.
                                                                            value. (3) ‘sequence concatenation’: Concatenating the se-
                                                                            mantics with the flattened input along the sequence dimen-
  method                     scales S                  FID       IS
                                                                            sion. (4) ‘channel concatenation’: Concatenating the se-
 VAR [44]        {1, 2, 3, 4, 5, 6, 8, 10, 13, 16}     5.81    201.3        mantics with the flattened input along the channel dimen-
 VAR [44]                {1, 2, 4, 8, 16}              N/A      N/A         sion. (5) ‘adaLN’: Adaptive LayerNorm conditioned on
 FlowAR                  {1, 2, 4, 8, 16}              3.61    234.1        the spatially averaged semantics. (6) ‘Spatial-adaLN’: The
 FlowAR                    {1, 4, 8, 16}               4.88    200.1        proposed spatial adaptive LayerNorm, injecting semantics
 FlowAR                     {1, 4, 16}                 6.10    194.2        position-by-position.
Table 4. Ablation on Scale Configurations. We compare VAR                       As shown in Table 6, the choice of semantic injection
and FlowAR under various scale configurations. VAR is con-                  method significantly impacts performance. The proposed
strained by its predefined scale sequence and fails to generalize           ‘Spatial-adaLN’ achieves the best results, with an FID of
to other configurations (2nd row), whereas FlowAR demonstrates              3.61 and an Inception Score (IS) of 234.1, outperforming all
flexibility across different scale setups. The final setting is high-       other methods. These results indicate that methods preserv-
lighted in gray.                                                            ing spatial structures and offering position-wise semantic
                                                                            guidance yield superior image generation quality. The ex-
   per-token   per-scale   diffusion   flow-matching   FID     IS
                                                                            ceptional performance of Spatial-adaLN can be attributed to
       ✓                       ✓                       6.85   155.6
       ✓                                    ✓          6.15   184.1         its ability to inject semantics directly into the normalization
                  ✓           ✓                        3.93   223.9         layers in a spatially adaptive manner, effectively capturing
                  ✓                         ✓          3.61   234.1         fine-grained details and enhancing the model’s capacity to
                                                                            generate high-fidelity images.
Table 5. Ablation on Scale-wise Flow Matching Model. We in-
vestigate two design choices in this module: (1) per-token vs. per-
scale prediction and (2) diffusion vs. flow-matching framework.
The final setting is highlighted in gray.                                   5. Conclusion
                                                                            In this work, we presented FlowAR, a flexible and general-
fusion framework [18]. These design choices are explored                    ized approach to scale-wise autoregressive modeling for im-
in Table 5, where per-scale prediction consistently out-                    age generation, enhanced with flow matching for improved
performs per-token prediction, regardless of whether flow                   quality. By adopting a streamlined scale design and compat-
matching or diffusion is used. Additionally, flow matching                  ible with any VAE tokenizer, FlowAR addresses limitations
provides marginal improvements over the diffusion frame-                    of prior models, offering greater adaptability and superior
work. Our final model configuration employs per-scale pre-                  image quality. With spatially adaptive layer normalization,
diction with the flow matching framework.                                   it effectively captures fine-grained details, achieving state-
Injection of Semantics. There are several methods to in-                    of-the-art results on ImageNet-256 generation benchmark.
ject the semantics ŝi , generated by the autoregressive Trans-             We hope FlowAR will inspire more future research in au-
former, into the flow matching module. We summarize                         toregressive image modeling.


                                                                        8

## Page 9

References                                                               [16] Ian Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing
                                                                              Xu, David Warde-Farley, Sherjil Ozair, Aaron Courville, and
 [1] Michael S Albergo and Eric Vanden-Eijnden. Building nor-                 Yoshua Bengio. Generative adversarial nets. NeurIPS, 2014.
     malizing flows with stochastic interpolants. arXiv preprint              2
     arXiv:2209.15571, 2022. 2                                           [17] Martin Heusel, Hubert Ramsauer, Thomas Unterthiner,
 [2] Sara Atito, Muhammad Awais, and Josef Kittler. Sit:                      Bernhard Nessler, and Sepp Hochreiter. Gans trained by a
     Self-supervised vision transformer.           arXiv preprint             two time-scale update rule converge to a local nash equilib-
     arXiv:2104.03602, 2021. 2, 5, 6, 7                                       rium. NeurIPS, 30, 2017. 6
 [3] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hin-                 [18] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffu-
     ton. Layer normalization. arXiv preprint arXiv:1607.06450,               sion probabilistic models. NeurIPS, 2020. 2, 8
     2016. 2, 5                                                          [19] Emiel Hoogeboom, Jonathan Heek, and Tim Salimans. sim-
 [4] Jinze Bai, Shuai Bai, Yunfei Chu, Zeyu Cui, Kai Dang,                    ple diffusion: End-to-end diffusion for high resolution im-
     Xiaodong Deng, Yang Fan, Wenbin Ge, Yu Han, Fei                          ages. In ICML, 2023. 2
     Huang, et al. Qwen technical report. arXiv preprint                 [20] Minguk Kang, Jun-Yan Zhu, Richard Zhang, Jaesik Park,
     arXiv:2309.16609, 2023. 2                                                Eli Shechtman, Sylvain Paris, and Taesung Park. Scaling up
 [5] Fan Bao, Shen Nie, Kaiwen Xue, Yue Cao, Chongxuan Li,                    gans for text-to-image synthesis. In CVPR, 2023. 6, 7
     Hang Su, and Jun Zhu. All are worth words: A vit backbone           [21] Diederik P Kingma and Jimmy Ba. Adam: A method for
     for diffusion models. In CVPR, 2023. 2, 5, 6, 7                          stochastic optimization. In ICLR, 2015. 11
 [6] Andrew Brock, Jeff Donahue, and Karen Simonyan. Large               [22] Diederik P Kingma and Max Welling. Auto-encoding varia-
     scale gan training for high fidelity natural image synthesis.            tional bayes. In ICLR, 2014. 2, 3, 4, 6
     arxiv 2018. arXiv preprint arXiv:1809.11096, 1809. 6, 7             [23] Doyup Lee, Chiheon Kim, Saehoon Kim, Minsu Cho, and
 [7] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Sub-                    Wook-Shin Han. Autoregressive image generation using
     biah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan,               residual quantization. In CVPR, 2022. 2, 3, 4, 5, 6, 7
     Pranav Shyam, Girish Sastry, Amanda Askell, et al. Lan-             [24] Tianhong Li, Yonglong Tian, He Li, Mingyang Deng, and
     guage models are few-shot learners. NeurIPS, 2020. 1, 2                  Kaiming He. Autoregressive image generation without vec-
 [8] Junyu Chen, Han Cai, Junsong Chen, Enze Xie, Shang Yang,                 tor quantization. NeurIPS, 2024. 2, 6, 7, 8
     Haotian Tang, Muyang Li, Yao Lu, and Song Han. Deep                 [25] Yaron Lipman, Ricky TQ Chen, Heli Ben-Hamu, Maximil-
     compression autoencoder for efficient high-resolution diffu-             ian Nickel, and Matt Le. Flow matching for generative mod-
     sion models. arXiv preprint arXiv:2410.10733, 2024. 2, 6,                eling. arXiv preprint arXiv:2210.02747, 2022. 2, 3, 4, 5,
     8                                                                        7
                                                                         [26] Qihao Liu, Zhanpeng Zeng, Ju He, Qihang Yu, Xiaohui
 [9] Mark Chen, Alec Radford, Rewon Child, Jeff Wu, Hee-
                                                                              Shen, and Liang-Chieh Chen. Alleviating distortion in image
     woo Jun, Prafulla Dhariwal, David Luan, and Ilya Sutskever.
                                                                              generation via multi-resolution diffusion models. NeurIPS,
     Generative pretraining from pixels. In ICML, 2020. 2
                                                                              2024. 2
[10] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin,
                                                                         [27] Xingchao Liu, Chengyue Gong, and Qiang Liu. Flow
     Maarten Bosma, Gaurav Mishra, Adam Roberts, Paul
                                                                              straight and fast: Learning to generate and transfer data with
     Barham, Hyung Won Chung, Charles Sutton, Sebastian
                                                                              rectified flow. arXiv preprint arXiv:2209.03003, 2022. 2
     Gehrmann, et al. Palm: Scaling language modeling with
                                                                         [28] Ilya Loshchilov and Frank Hutter. Decoupled weight decay
     pathways. Journal of Machine Learning Research, 24(240):
                                                                              regularization. In ICLR, 2019. 11
     1–113, 2023. 2
                                                                         [29] OpenAI. Introducing chatgpt. https://openai.com/
[11] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li,                   blog/chatgpt/, 2022. 1, 3
     and Li Fei-Fei. Imagenet: A large-scale hierarchical image
                                                                         [30] OpenAI.        Gpt-4 technical report.        arXiv preprint
     database. In CVPR, 2009. 2, 6
                                                                              arXiv:2303.08774, 2023. 1, 2, 3
[12] Prafulla Dhariwal and Alexander Nichol. Diffusion models            [31] William Peebles and Saining Xie. Scalable diffusion models
     beat gans on image synthesis. NeurIPS, 34, 2021. 6, 7                    with transformers. In ICCV, 2023. 2, 5, 6, 7
[13] Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Ab-                [32] Reiner Pope, Sholto Douglas, Aakanksha Chowdhery, Jacob
     hishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil                      Devlin, James Bradbury, Jonathan Heek, Kefan Xiao, Shiv-
     Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. The                  ani Agrawal, and Jeff Dean. Efficiently scaling transformer
     llama 3 herd of models. arXiv preprint arXiv:2407.21783,                 inference. Proceedings of Machine Learning and Systems, 5,
     2024. 2                                                                  2023. 6
[14] Patrick Esser, Robin Rombach, and Bjorn Ommer. Taming               [33] David MW Powers. Evaluation: from precision, recall and
     transformers for high-resolution image synthesis. In CVPR,               f-measure to roc, informedness, markedness and correlation.
     2021. 1, 2, 3, 4, 5, 6, 7                                                arXiv preprint arXiv:2010.16061, 2020. 6
[15] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim               [34] Alec Radford, Karthik Narasimhan, Tim Salimans, and
     Entezari, Jonas Müller, Harry Saini, Yam Levi, Dominik                  Ilya Sutskever. Improving language understanding by gen-
     Lorenz, Axel Sauer, Frederic Boesel, et al. Scaling recti-               erative pre-training. https : / / cdn . openai . com /
     fied flow transformers for high-resolution image synthesis.              research - covers / language - unsupervised /
     In ICML, 2024. 2, 5                                                      language_understanding_paper.pdf, 2018. 2


                                                                     9

## Page 10

[35] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya                    [51] Jiahui Yu, Xin Li, Jing Yu Koh, Han Zhang, Ruoming Pang,
     Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,                      James Qin, Alexander Ku, Yuanzhong Xu, Jason Baldridge,
     Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen                        and Yonghui Wu. Vector-quantized image modeling with
     Krueger, and Ilya Sutskever. Learning transferable visual                  improved vqgan. arXiv preprint arXiv:2110.04627, 2021. 6,
     models from natural language supervision. In ICML, 2021.                   7
     2                                                                     [52] Jiahui Yu, Yuanzhong Xu, Jing Yu Koh, Thang Luong, Gun-
[36] Ali Razavi, Aaron Van den Oord, and Oriol Vinyals. Gen-                    jan Baid, Zirui Wang, Vijay Vasudevan, Alexander Ku, Yin-
     erating diverse high-fidelity images with vq-vae-2. NeurIPS,               fei Yang, Burcu Karagol Ayan, et al. Scaling autoregres-
     2019. 2, 3, 4, 5, 6, 7                                                     sive models for content-rich text-to-image generation. arXiv
[37] Robin Rombach, Andreas Blattmann, Dominik Lorenz,                          preprint arXiv:2206.10789, 2022. 1, 2
     Patrick Esser, and Björn Ommer. High-resolution image syn-           [53] Qihang Yu, Ju He, Xueqing Deng, Xiaohui Shen, and Liang-
     thesis with latent diffusion models. In CVPR, 2022. 2, 5, 6,               Chieh Chen. Randomized autoregressive visual generation.
     7, 8                                                                       arXiv preprint arXiv:2411.00776, 2024. 2
[38] Olaf Ronneberger, Philipp Fischer, and Thomas Brox. U-net:            [54] Qihang Yu, Mark Weber, Xueqing Deng, Xiaohui Shen,
     Convolutional networks for biomedical image segmentation.                  Daniel Cremers, and Liang-Chieh Chen. An image is worth
     In MICCAI, 2015. 2                                                         32 tokens for reconstruction and generation. NeurIPS, 2024.
[39] Tim Salimans, Ian Goodfellow, Wojciech Zaremba, Vicki                      2
     Cheung, Alec Radford, and Xi Chen. Improved techniques                [55] Biao Zhang and Rico Sennrich. Root mean square layer nor-
     for training gans. NeurIPS, 29, 2016. 6                                    malization. NeurIPS, 2019. 5
[40] Axel Sauer, Katja Schwarz, and Andreas Geiger. Stylegan-
     xl: Scaling stylegan to large diverse datasets. arXiv preprint
     arXiv:2201.00273, 2022. 2, 6, 7
[41] Jiaming Song, Chenlin Meng, and Stefano Ermon.
     Denoising diffusion implicit models.           arXiv preprint
     arXiv:2010.02502, 2020. 2
[42] Peize Sun, Yi Jiang, Shoufa Chen, Shilong Zhang, Bingyue
     Peng, Ping Luo, and Zehuan Yuan. Autoregressive model
     beats diffusion: Llama for scalable image generation. arXiv
     preprint arXiv:2406.06525, 2024. 1, 2, 6, 7
[43] Gemini Team, Rohan Anil, Sebastian Borgeaud, Yonghui
     Wu, Jean-Baptiste Alayrac, Jiahui Yu, Radu Soricut, Johan
     Schalkwyk, Andrew M Dai, Anja Hauth, et al. Gemini: a
     family of highly capable multimodal models. arXiv preprint
     arXiv:2312.11805, 2023. 2
[44] Keyu Tian, Yi Jiang, Zehuan Yuan, Bingyue Peng, and Li-
     wei Wang. Visual autoregressive modeling: Scalable image
     generation via next-scale prediction. NeurIPS, 2024. 1, 2, 3,
     4, 5, 6, 7, 8, 11
[45] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier
     Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste
     Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al.
     Llama: Open and efficient foundation language models.
     arXiv preprint arXiv:2302.13971, 2023. 2, 3
[46] Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert,
     Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov,
     Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al.
     Llama 2: Open foundation and fine-tuned chat models. arXiv
     preprint arXiv:2307.09288, 2023. 2
[47] Aaron Van den Oord, Nal Kalchbrenner, Lasse Espeholt,
     Oriol Vinyals, Alex Graves, et al. Conditional image gen-
     eration with pixelcnn decoders. NeurIPS, 2016. 2
[48] Aaron Van Den Oord, Oriol Vinyals, et al. Neural discrete
     representation learning. NeurIPS, 2017. 2, 3
[49] A Vaswani. Attention is all you need. NeurIPS, 2017. 2, 11
[50] Mark Weber, Lijun Yu, Qihang Yu, Xueqing Deng, Xiao-
     hui Shen, Daniel Cremers, and Liang-Chieh Chen. Maskbit:
     Embedding-free image generation via bit tokens. arXiv
     preprint arXiv:2409.16211, 2024. 2


                                                                      10

## Page 11

Appendix
The appendix includes the following additional informa-
tion:
• Sec. A lists the hyper-parameters of FlowAR.
• Sec. B provides the architectural details of FlowAR
   model variants.
• Sec. C provides more visualization results.

A. Hyper-parameters
We list the hyper-parameters of our FlowAR in Table 7.

               training hyper-parameters
             optimizer                AdamW [21, 28]
             warmup epochs              100
             total epochs               400
             batch size                1024
             peak learning rate        2e-4
             minimal learning rate     1e-5
             learning rate schedule   cosine
             class label dropout rate   0.1
             max gradient norm          1.0
                                                                     Figure 5. Generated samples from FlowAR. FlowAR generate
            Table 7. Hyper-parameters of FlowAR.                     high-fidelity great grey owl (24) images.


B. Model Variants
In Table 8, we provide four kinds of different configurations
of FlowAR for a fair comparison under similar parameters
with VAR [44]. The proposed FlowAR contains two main
modules: Autoregressive Model and Flow Matching Model,
both build on top of Transformer architectures [49].

  variants      autoregressive model     flow matching model
 FlowAR-S          D=12, W=768              D=2, W= 1024
 FlowAR-B          D=16, W= 768              D=6, W=1024
 FlowAR-L         D=16, W= 1024             D=12, W= 1024
 FlowAR-H         D=30, W= 1536             D=18, W= 1536

Table 8. Model Variants. “D” and “W” represent model depth
and width, respectively.



C. More Visualization Results
Additional visualization results generated by FlowAR-H
are provided from Figure 5 to Figure 12.



                                                                     Figure 6. Generated samples from FlowAR. FlowAR generate
                                                                     high-fidelity macaw (88) images.




                                                                11

## Page 12

Figure 7. Generated samples from FlowAR. FlowAR generate        Figure 9. Generated samples from FlowAR. FlowAR generate
high-fidelity golden retriever (207) images.                    high-fidelity lesser panda (387) images.




Figure 8. Generated samples from FlowAR. FlowAR generate        Figure 10. Generated samples from FlowAR. FlowAR generate
high-fidelity otter (360) images.                               high-fidelity artichoke (944) images.




                                                           12

## Page 13

Figure 11. Generated samples from FlowAR. FlowAR generate
high-fidelity alp (970) images.




Figure 12. Generated samples from FlowAR. FlowAR generate
high-fidelity valley (979) images.




                                                            13
