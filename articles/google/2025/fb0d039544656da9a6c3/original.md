# Gemma Scope 2 - Technical Paper

Source: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf

## Page 1

2025-09-16




Gemma Scope 2 - Technical Paper
Callum McDougall1 , Arthur Conmy1 , János Kramár1 , Tom Lieberum1 , Senthooran Rajamanoharan1 and Neel
Nanda1
1 Google




In response to a surge of recent work using SAEs to study model biology and to analyze circuits
that explain complex, multi-step behaviors, we train and release an open suite of JumpReLU sparse
autoencoders (SAEs) and skip-transcoders on all layers and sub-layers of Gemma 3 models at 270M,
1B, 4B, 12B, and 27B, as well as a set of multi-layer models to enable circuit-level analyses that span
across layers. In this way, we hope to not only enable interpretability research on the Gemma 3 model
series (more advanced than the previous Gemma 2 series) but also to enable analysis of multi-layer
representations and circuits, which allows the study of more complex and potentially harmful behaviors.
We are encouraged by the quality of open-source research enabled by our prior release, and aim to
further accelerate this work by releasing updated weights, evaluations, and tooling.

Keywords: gemma scope, sparse autoencoders, transcoders


1. Introduction                                        circuit-style work.

A growing body of work suggests many inter-               Recent work from Anthropic on cross-layer
nal activations of language models can be well-        transcoders (CLTs) highlights the value of mod-
approximated by sparse, linear combinations of         eling interactions among latents across layers,
dictionary vectors ((Elhage et al., 2022); (Gurnee     rather than treating latents as isolated, single-
et al., 2023); (Mikolov et al., 2013); (Nanda          layer objects. Cross-layer approaches can synthe-
et al., 2023a); (Olah et al., 2020); (Park et al.,     size information flowing through multiple trans-
2023)). Sparse autoencoders (SAEs) provide an          former blocks, enabling new forms of understand-
unsupervised route to discover such directions         ing and control for complex behaviors such as jail-
and have repeatedly yielded causally relevant, in-     breaks and unfaithful chain-of-thought reasoning
terpretable latents ((Bricken et al., 2023); (Cun-     (Lindsey et al., 2025). Together with transcoders
ningham et al., 2023); (Gao et al., 2024); (Marks      (Dunefsky et al., 2024) and multi-layer SAE mod-
et al., 2024); (Templeton et al., 2024)). Realiz-      els, this points toward circuit-level analyses that
ing this promise requires maturing the method-         capture multi-step computations spanning several
ology, validating reliability, and scaling training    layers and modules.
and evaluation to modern models, so SAEs can              To better enable this kind of analysis, we have
support applications like detecting hallucinations,    trained and released the weights of Gemma Scope
debugging unexpected behaviors, and increasing         2: an open suite of models which builds on
reliability and safety ((Hubinger, 2022); (Nanda,      our previous Gemma Scope release (Lieberum
2022); (Olah, 2021)).                                  et al., 2024). This new release includes SAEs
   Despite rapid progress, training comprehen-         and transcoders for every layer and sublayer of
sive, high-quality SAE suites remains costly com-      Gemma 3 270M, 1B, 4B, 12B, and 27B. We re-
pared to techniques such as steering vectors ((Li      lease these weights under a permissive CC-BY-4.0
et al., 2023); (Turner et al., 2024)) or probing       license on HuggingFace to enable and acceler-
(Belinkov, 2022). Much prior work has focused on       ate research by other members of the research
single-layer settings ((Engels et al., 2024); (Gao     community.
et al., 2024); (Templeton et al., 2024)), leaving        Engineering challenges for this work were
open how best to scale to multilayer analyses and      greater than our previous Gemma Scope release,


© 2025 Google. All rights reserved

## Page 2

Gemma Scope 2 - Technical Paper



owing to not only the greater scope of single-               We will refer to these learned directions as latents
layer models in the release, but also the added              to disambiguate between learned ’features’ and
difficulty of training and evaluating multi-layer            the conceptual features which are hypothesized
models. Increasing the number of SAE layers                  to comprise the language model’s representation
directly impacts compute and memory: input                   vectors.
batch sizes scale as O (layers), naive FLOPs scale
                                                                The decomposition f (x) is made non-negative
as O (layers2 ) (since the decoder is dense over
                                                             and sparse through the choice of activation func-
every pair of layers), and parameter counts also
                                                             tion 𝜎 and appropriate regularization, such that
scale as O (layers2 ). We mitigate the computa-
                                                             f (x) typically has much fewer than 𝑛 non-zero
tional overhead by employing a variant of Leo
                                                             entries. Initial work ((Bricken et al., 2023); (Cun-
Gao’s sparse kernels so that effective FLOPs scale
                                                             ningham et al., 2023)) used a ReLU activation
approximately linearly, O (layers), and we ad-
                                                             function to enforce non-negativity, and an L1
dress the parameter scaling via extreme model
                                                             penalty on the decomposition f (x) to encourage
sharding—splitting decoder weights across many
                                                             sparsity. TopK SAEs (Gao et al., 2024) enforce
devices—while using minimal data sharding to
                                                             sparsity by zeroing all but the top K entries of
avoid costly all-reduces. This setup allows com-
                                                             f (x), whereas the JumpReLU SAEs (Rajamanoha-
prehensive multi-layer training and evaluation
                                                             ran et al., 2024b) enforce sparsity by zeroing out
while maintaining practical throughput and sta-
                                                             all entries of f (x) below a positive threshold. Both
bility.
                                                             TopK and JumpReLU SAEs allow for greater sep-
   In Section 2 we provide background on SAEs                aration between the tasks of determining which
and transcoders, covering the context relevant for           latents are active, and estimating their magni-
this updated release. Section 3 contains details             tudes.
of our training procedure, hyperparameters and
computational infrastructure. We run extensive
                                                             2.2. Transcoders
evaluations on the trained SAEs in Section 4 and a
list of open problems that Gemma Scope 2 could               Transcoders are closely related to SAEs but tar-
help tackle in Section 5.                                    get a different objective: rather than sparsely
                                                             reconstructing their inputs, they are trained to
                                                             sparsely reconstruct the computation of an MLP
2. Preliminaries                                             sublayer. Concretely, a transcoder takes as input
                                                             the pre-MLP residual stream (just after the pre-
2.1. Sparse autoencoders                                     MLP RMSNorm) and learns to approximate the
Given activations x ∈ ℝ𝑛 from a language model,              MLP’s output. This makes transcoders particu-
a sparse autoencoder (SAE) decomposes and re-                larly useful for circuit analysis: if we freeze (or
constructs the activations using a pair of encoder           otherwise control) attention patterns, the direct
and decoder functions ( f , x̂ ) defined by:                 connections between two transcoder latents be-
                                                             come linear, so both upstream attributions to a
                                                             latent and downstream effects from that latent
                                                             can be analyzed with far fewer confounders.
              f (x) := 𝜎 (Wenc x + benc )            (1)
              x̂(f) := Wdec f + bdec .               (2)        Formally, letting x denote the pre-MLP resid-
                                                             ual and yMLP (x) the MLP output, a standard
                                                             transcoder has encoder and decoder
   These functions are trained to map x̂(f (x))
back to x, making them an autoencoder. Thus,
f (x) ∈ ℝ𝑀 is a set of linear weights that specify
                                                                              fTC (x) := 𝜎 (Wenc x + benc )
how to combine the 𝑀 ≫ 𝑛 columns of Wdec to
reproduce x. The columns of Wdec , which we de-                               ŷTC (f) := Wdec f + bdec ,
note by d𝑖 for 𝑖 = 1 . . . 𝑀 , represent the dictionary
of directions into which the SAE decomposes x.                  and is trained to minimize a reconstruction loss

                                                                                                                2

## Page 3

Gemma Scope 2 - Technical Paper



                                                            otherwise. Intuitively, the JumpReLU leaves the
                                             2
       LTC := yMLP (x) − ŷTC (fTC (x))      2
                                               .            pre-activations unchanged above the threshold,
                                                            but sets them to zero below the threshold, with a
   Skip transcoders Despite their nonlinearity, it          different learned threshold per latent.
has been theorized that MLP sublayers exhibit
                                                              Loss function As loss function we use a
some degree of linear behavior (Dunefsky et al.,
                                                            squared error reconstruction loss, and directly
2024). To capture such structure explicitly, we
                                                            regularize the number of active (non-zero) la-
follow the approach in the aforementioned work
                                                            tents using the L0 penalty:
and train skip transcoders that include an affine
skip connection from the input directly to the
output:                                                                L := ∥x − x̂(f (x)) ∥ 22 + 𝜆 ∥f (x) ∥ 0 ,               (4)

                                                               where 𝜆 is the sparsity penalty coefficient.
      ŷskip (f , x) := Wdec f + bdec + Wskip x .           Since the L0 penalty and JumpReLU activation
                                                            function are piecewise constant with respect to
                                                            threshold parameters 𝜽, we use straight-through
   Another motivation for this choice comes from
                                                            estimators (STEs) to train 𝜽, using the approach
the phenomena of cross-layer superposition, as
                                                            described in (Rajamanoharan et al., 2024b). This
described in e.g. Anthropic’s circuit tracing work
                                                            introduces an additional hyperparameter, the ker-
(Lindsey et al., 2024). This term describes when
                                                            nel density estimator bandwidth 𝜀, which controls
a single feature is distributed over latents in sev-
                                                            the quality of the gradient estimates used to train
eral layers, so just training SAEs on each layer
                                                            the threshold parameters 𝜽.
independently can give an incomplete picture.
In such cases, asking a transcoder to model this               Quadratic L0 penalty To target a specific ex-
component as a learned linear map Wskip is more             pected sparsity, we also consider replacing the
faithful and leads to cleaner attributions: the de-         linear L0 term with a quadratic penalty around a
coder Wdec focuses on genuinely new or nonlinear            target number of active latents 𝐿★0 :
structure, while the skip term captures direct lin-
ear carry-through of latents such as rotations or                                                      
other affine mappings.                                                                             2                           2
                                                            Lquad := ∥x − x̂(f (x)) ∥ 22 + 𝜆       ★        ∥f (x) ∥ 0 − 𝐿★0        .
                                                                                                   𝐿0
                                                                                                                               (5)
2.3. JumpReLU SAEs
                                                               The factor 𝐿2★ scales gradients so that, when
As in the previous release, we focus heavily on                             0
                                                            ∥f (x) ∥ 0 ≈ 2 𝐿★0 , the magnitude of the spar-
JumpReLU SAEs as they have been shown to be a
                                                            sity gradient roughly matches that of the linear
slight Pareto improvement over other approaches,
                                                            JumpReLU objective (Eq. (4)) at the same effec-
and have additional beneficial properties for train-
                                                            tive sparsity. This stabilizes training around the
ing which will be discussed later in this section.
                                                            target 𝐿★0 while providing a smooth force toward
   JumpReLU activation The JumpReLU activa-                 the desired activation frequency.
tion is a shifted Heaviside step function as a gating
                                                               Direct frequency penalization One other ad-
mechanism together with a conventional ReLU:
                                                            vantage of JumpReLU SAEs is that we can di-
                                                            rectly target high-density latents by using their
                                                            frequency in our sparsity penalty. We do this by
   𝜎 (z) = JumpReLU𝜽 (z) := z ⊙ 𝐻 (z − 𝜽) .         (3)     using the STE approximation for L0, since the
                                                            frequency of a given latent is simply the aver-
   Here, 𝜽 > 0 is the JumpReLU’s vector-valued              age L0 across a batch of data. This method was
learnable threshold parameter, ⊙ denotes elemen-            described in (Rajamanoharan et al., 2024), but
twise multiplication, and 𝐻 is the Heaviside step           we modify it slightly for the models trained in
function, which is 1 if its input is positive and 0         this release: rather than replacing the sparsity

                                                                                                                                    3

## Page 4

Gemma Scope 2 - Technical Paper



penalty with one directly targeting frequency, we          than sampling from the same pretraining distri-
use the quadratic L0 penalty as our primary spar-          bution, we construct training data from actual
sity penalty but add a secondary penalty which             model rollouts (specifically, we take open-source
specifically targets high-frequency latents.               datasets of user prompts and generate responses
                                                           from the corresponding Gemma models). Second,
2.4 End-to-End SAEs                                        we do not train IT SAEs from scratch: we initial-
                                                           ize from the corresponding PT SAEs and finetune
After training our JumpReLU SAEs with MSE as               on the rollout-derived datasets. This approach is
our reconstruction loss, we finetune a select few          consistent with prior DeepMind results indicating
using the end-to-end finetuning method intro-              that PT-to-IT transfer typically does not require re-
duced in (Braun et al., 2024) and further refined          sampling a large fraction of latents, and preserves
in (Karvonen, 2025). These methods propagate               both reconstruction quality and interpretability
gradients through the base model during a short            of learned latents (cf. (Kissane et al., 2024b)).
finetuning phase, with the goal of learning latents        In practice, initializing from PT SAEs accelerates
which are functionally important for the model’s           convergence, stabilizes sparsity calibration, and
predictions rather than just for reconstructing ac-        yields IT SAEs that can be directly compared to
tivations.                                                 their PT counterparts for circuit-level analyses.
   Concretely, we finetune our SAEs and
transcoders by optimizing the following finetun-
                                                           2.6 Multi-layer SAEs
ing objective:
                   MSE + 𝛼 𝛽 KL(p(x) , p(x̂))              We release two different types of multi-layer au-
    Lfinetune :=                              .    (6)     toencoder models: weakly causal crosscoders
                            1+𝛽
                                                           and cross-layer transcoders.
where MSE denotes the SAE reconstruction loss,
KL(p(x) , p(x̂)) is the KL divergence between the             Weakly causal crosscoders Crosscoders were
base model’s distribution 𝑝 (x) and the distribu-          first introduced in (Lindsey et al., 2024). They are
tion with SAE reconstructions injected into the            variants of regular sparse autoencoders which are
model’s forward pass p(x̂), and 𝛽 is a user-defined        trained not on a single activation site but on the
hyperparameter (e.g. if 𝛽 = 0 this reduces to reg-         concatenation of activations from multiple sites.
ular MSE training). Following the general moti-            This could mean the concatenation of activations
vation of KL-regularized E2E training in (Braun            from different base models, or from the same base
et al., 2024; Karvonen, 2025), we use a dynami-            model at different layers. In this paper, we refer
cally adjusted scaling factor                              only to the latter. Much like skip transcoders,
                                                           the motivation for these models is to recover fea-
                            MSE
                   𝛼 :=             .              (7)     tures which have been distributed across multiple
                          KL + 10−8                        layers, due to linear components of MLP or at-
                                                           tention layers, or other effects. There are many
  which is treated as a constant with respect to
                                                           variants of multi-layer crosscoders, depending
gradients. This normalization ensures that 𝛽 can
                                                           on which layers are trained on and which archi-
be interpreted as the intended relative weight of
                                                           tectural restrictions are imposed on the model.
the KL penalty compared to the reconstruction
                                                           In this paper we focus on crosscoders which are
error, independent of their absolute magnitudes.
                                                           only trained on a partial subset of layers rather
This stabilizes training and simplifies hyperpa-
                                                           than the full model, and assume weak causality:
rameter selection across different layers, widths,
                                                           in other words, a latent’s encoder weights are
and sparsity targets.
                                                           restricted to a single layer and its decoder may re-
                                                           construct activations from that layer or any future
2.5. Instruction-tuned (IT) SAEs                           layer. This ensures latents cannot use future-layer
                                                           information to encode past activations.
For instruction-tuned models, we depart from the
pretraining (PT) setup in two ways. First, rather             Cross-layer transcoders The cross-layer

                                                                                                              4

## Page 5

Gemma Scope 2 - Technical Paper



transcoder (CLT) architecture was introduced            training especially when we initialize our multi-
in (Lindsey et al., 2024). Much like crosscoders        layer models from the concatenated weights of
generalize SAEs by training on the concatenation        single-layer models (see Section 3.3).
of multiple layers, cross-layer transcoders gener-
alize transcoders by training to reconstruct the
map from concatenated pre-MLP activations to
concatenated MLP outputs. Note that cross-layer
transcoders can also be combined with affine
skip connections in exactly the same way as skip
transcoders, with each affine skip connection
only mapping from a layer’s MLP input to that
same layer’s MLP output.


3. Training details
For this release, we largely kept to the same train-
ing methodology as (Lieberum et al., 2024). In
particular, the topology and sharding configu-
ration for our single-layer models was identical
to the description given in the original Gemma
Scope technical report, as is our shuffling method.
In this report, we will only discuss an attribute
of our training in detail when it differs from our
methodology in the original release.


3.1. Data

We train SAEs on the activations of Gemma 3 mod-
els generated using text data from the same dis-        Figure 1 | Illustration of the three locations per
tribution as the pretraining text data for Gemma        layer where SAEs are trained: attention head out-
3 (Gemma Team, 2025). For the instruction-              puts, MLP outputs, and post-MLP residual stream.
tuned models, we finetuned our SAEs using chat
data: the user prompts were taken from the open-
                                                           Location As in the previous Gemma Scope re-
source datasets OpenAssistant/oasst1 (Köpf et al.,
                                                        lease, we train SAEs on three locations per layer.
2023) and LMSYS-Chat-1M (Zheng et al., 2023).
                                                        We train on the attention head outputs before the
   During training, activation vectors are normal-      final linear transformation 𝑊𝑂 and RMSNorm has
ized by a fixed scalar to have unit mean squared        been applied (Kissane et al., 2024a), on the MLP
norm. This allows more reliable transfer of hyper-      outputs after the RMSNorm has been applied and
parameters between layers and sites, as the raw         on the post MLP residual stream. For the attention
activation norms can vary over multiple orders of       output SAEs, we concatenate the outputs of the
magnitude, changing the scale of the reconstruc-        individual attention heads and learn a joint SAE
tion loss in Eq. (4). Once training is complete,        for the full set of heads. We zero-index the layers,
we rescale the trained SAE parameters so that no        so layer 0 refers to the first transformer block after
input normalization is required for inference (see      the embedding layer. We also train a full suite of
Appendix A in (Lieberum et al., 2024) for more          skip transcoders on every layer. This is illustrated
details). This process is similar for multi-layer       in Fig. 1. Additionally, for each model we train a
models; the only difference is that we normalize        partial weakly causal crosscoder on 4 layers cho-
each layer separately. This increases stability of      sen at fixed-depth percentiles (25%, 50%, 65%

                                                                                                            5

## Page 6

Gemma Scope 2 - Technical Paper




      Gemma 3 Model     SAE Type           Layers                SAE Widths              L0s
                        SAE a              All                   {16k, 256k}             {10, 100}
                        SAE a,c            {5, 9, 12, 15}        {16k, 64k, 256k, 1m}    {10, 50, 150}
                        transcoder b       All                   {16k, 256k}             {10, 100}
                        transcoder b,c     {5, 9, 12, 15}        {16k, 64k, 256k}        {10, 50, 150}
                        crosscoder c       {5, 9, 12, 15}        {64k, 256k, 512k, 1m}   {50, 150}
                        CLT b,c            All                   {256k, 512k}            {50, 150}
                        SAE a              All                   {16k, 256k}             {10, 100}
                        SAE a,c            {7, 13, 17, 22}       {16k, 64k, 256k, 1m}    {10, 50, 150}
                        transcoder b       All                   {16k, 256k}             {10, 100}
                        transcoder b,c     {7, 13, 17, 22}       {16k, 64k, 256k}        {10, 50, 150}
                        crosscoder c       {7, 13, 17, 22}       {64k, 256k, 512k, 1m}   {50, 150}
                        CLT b,c            All                   {256k, 512k}            {50, 150}
                        SAE a              All                   {16k, 256k}             {10, 100}
                        SAE a,c            {9, 17, 22, 29}       {16k, 64k, 256k, 1m}    {10, 50, 150}
                        transcoder b       All                   {16k, 256k}             {10, 100}
                        transcoder b,c     {9, 17, 22, 29}       {16k, 64k, 256k}        {10, 50, 150}
                        crosscoder c       {9, 17, 22, 29}       {64k, 256k, 512k, 1m}   {50, 150}
                        SAE a              All                   {16k, 256k}             {10, 100}
                        SAE a,c            {12, 24, 31, 41}      {16k, 64k, 256k, 1m}    {10, 50, 150}
                        transcoder b       All                   {16k, 256k}             {10, 100}
                        transcoder b,c     {12, 24, 31, 41}      {16k, 64k, 256k}        {10, 50, 150}
                        crosscoder c       {12, 24, 31, 41}      {64k, 256k, 512k, 1m}   {50, 150}
                        SAE a              All                   {16k, 256k}             {10, 100}
                        SAE a,c            {16, 31, 40, 53}      {16k, 64k, 256k, 1m}    {10, 50, 150}
                        transcoder b       All                   {16k, 256k}             {10, 100}
                        transcoder b,c     {16, 31, 40, 53}      {16k, 64k, 256k}        {10, 50, 150}
                        crosscoder c       {16, 31, 40, 53}      {64k, 256k, 512k, 1m}   {50, 150}

Table 1 | Overview of the SAEs & variants that were trained for different Gemma 3 models. The layers
column indicates either multiple different releases for the single-layer models, or multiple layers
trained on simultaneously for the multi-layer models. a Each SAE corresponds to an SAE trained on 3
different sites: attention output, MLP output and post-MLP residual. Only the residual stream SAEs
have a 1m-width model released. b Each transcoder and CLT corresponds to a sweep over 2 different
configs: with and without affine skip connections. c These variants also include random seeds for
exactly one of the combinations of SAE width & L0. Every model listed in this table comes with a
finetuned variant for the instruction-tuned version of the corresponding Gemma 3 model.




                                                                                                         6

## Page 7

Gemma Scope 2 - Technical Paper



and 85% of the way through the model), and for           tialize our multi-layer models by simply concate-
the two smaller models (270M, 1B) we also train          nating single-layer models. Motivated by the fact
cross-layer transcoders.                                 that we were using Matryoshka training for our
                                                         SAEs, we would choose prefixes of latents from
                                                         each single-layer SAE to include in the multi-layer
3.2. Hyperparameters
                                                         model. The problem we ran into was redundant
Optimization We use the same bandwidth 𝜀 =               latents: this method would pick latents on dif-
0.001 and learning rate 𝜂 = 7 × 10−5 across              ferent layers which represented more or less the
all training runs. We use a cosine learning rate         same concept. To fix this, we developed a novel
warmup from 0.1𝜂 to 𝜂 over the first 1,000 train-        initialization strategy which works as follows: we
ing steps. We train with the Adam optimizer              iterate through SAEs (starting from the earliest
(Kingma and Ba, 2017) with ( 𝛽1 , 𝛽2 ) = (0, 0.999),     layers), choosing prefixes of latents from each
𝜖 = 10 −8 and a batch size of 4,096. We use a            SAE. For each latent we choose, we mark off each
quadratic L0 penalty, and combine this with a            of the latents in later-layer SAEs which have the
linear warmup for the sparsity coefficient from 0        maximum similarity to this latent (as measured
to 𝜆 over the first 50,000 training steps.               by the dot product between the early-layer de-
                                                         coder and later-layer encoder). In this way, we
   During training, we parameterize the SAE us-          get much better global coverage, because at each
ing a pre-encoder bias (Bricken et al., 2023), sub-      layer we will avoid choosing latents which were
tracting bdec from activations before the encoder.       too similar to one that we already chose in a pre-
However, after training is complete, we fold in          vious layer.
this bias into the encoder parameters, so that
no pre-encoder bias needs to be applied during              Generally for our multi-layer models we tar-
inference. Throughout training, we restrict the          get smaller L0 values than we would get from
columns of Wdec to have unit norm by renormal-           this initialization strategy, but we also want the
izing after every update. We also project out the        finetuning process to be stable. To fix this, we
part of the gradients parallel to these columns          initially set the target L0 value high (based on
before computing the Adam update, as described           the sum of the single-layer L0 values of all the
in (Bricken et al., 2023).                               latents we’ve chosen in our initialization strategy)
                                                         and then decay it over 50,000 steps to our target
   Initialization We initialize the JumpReLU             value for the multi-layer model. We do this for
threshold as the vector 𝜽 = {0.001} 𝑀 . We ini-          both the weakly causal crosscoders and the CLTs.
tialize Wdec using He-uniform (He et al., 2015)
initialization and rescale each latent vector to be
unit norm. Wenc is initialized as the transpose of
Wdec , but they are not tied afterwards ((Conerly
et al., 2024); (Gao et al., 2024)). The biases bdec      4. Evaluation
and benc are initialized to zero vectors. For multi-
layer models we initialize using the parameters          In this section we evaluate the trained SAEs from
of the corresponding single-layer models, as we          various different angles. We note however that
discuss in Section 3.3.                                  as of now there is no consensus on what consti-
                                                         tutes a reliable metric for the quality of a sparse
3.3 Multi-layer model initialization                     autoencoder or its learned latents and that this
                                                         is an ongoing area of research and debate ((Gao
Despite these improvements, multi-layer models           et al., 2024); (Karvonen et al., 2024); (Makelov
are still much more costly than single-layer mod-        et al., 2024)).
els to train. To overcome these issues, we initial-
                                                            Unless otherwise noted, all evaluations are on
ize our multi-layer models using our single-layer
                                                         sequences from the same distribution as the SAE
models as a starting point.
                                                         training data, i.e. the pretraining distribution of
  One possible method we explored was to ini-            Gemma 3.

                                                                                                           7

## Page 8

Gemma Scope 2 - Technical Paper



4.1. Evaluating the sparsity-fidelity trade-off

Methodology For a fixed dictionary size, we
trained SAEs of varying levels of sparsity by
sweeping the L0 target value 𝐿★0 . We then plot
curves showing the level of reconstruction fidelity
attainable at a given level of sparsity.
   Metrics We use the mean L0-norm of latent ac-
tivations, 𝔼X ∥f (x) ∥ 0 , as a measure of sparsity. To
measure reconstruction fidelity, our primary met-
rics are delta LM loss which is the increase in the
cross-entropy loss experienced by the LM when
we splice the SAE into the LM’s forward pass, and
fraction of variance unexplained (FVU), also
called the normalized loss (Gao et al., 2024) -
as a measure of reconstruction fidelity. FVU is
mean reconstruction loss Lreconstruct of a SAE nor-
malized by the reconstruction loss obtained by
always predicting the dataset mean. Note that
FVU is purely a measure of the SAE’s ability to
reconstruct the input activations, not taking into
account the causal effect of any error on the down-
stream loss.
   All metrics were computed on 2,048 sequences
of length 1,024, after masking out special tokens
(pad, start and end of sequence) when aggregat-
ing the results.
   Results The sparsity-fidelity trade-off for SAEs
in the middle of each Gemma model is illustrated
in Figure 7. As in the previous release, we found
delta loss to be consistently higher for residual
stream SAEs compared to MLP and attention
SAEs, whereas FVU is roughly comparable across
sites.




4.2. Latent firing frequency

Fig. 2 shows the distribution of latent activation         Figure 2 | Feature activation frequency distribu-
frequencies for the latents in the residual stream         tions for residual post-MLP SAEs across model
SAEs across model sizes and depths. This was               sizes and depths; most latents remain low fre-
computed across a set of 50,000 sequences of               quency with long-tailed densities.
length 1,024 after masking out special tokens.
With an aggressive version of the dense latent
penalization we discussed in Section 2.3, we find
that we can entirely eliminate latents with fre-
quency greater than 10%.

                                                                                                          8

## Page 9

Gemma Scope 2 - Technical Paper



4.3 Interpretability of latents                         skip connections can improve our performance
                                                        in both the single and multi-layer setting. This is
We evaluate interpretability using an automated         shown in Figure 4, where we compare the effect
interpretability system rather than human raters.       of adding affine skip connections to transcoders
The method involves binary classification: we           and CLTs respectively on the model FVU.
present sequences where a particular latent fires
and sequences where it doesn’t, and ask a model
to generate an explanation for this feature. Next,
we present this explanation along with a ran-
domly ordered list of sequences (some of which
cause the feature to fire, some of which don’t)
and ask the model to classify which ones fire.
Our findings are broadly consistent with a snippet
we published earlier this year: lower-frequency
latents tend to be more interpretable. Figure 3         Figure 4 | Effect of affine skip connections
shows the distribution of interpretability scores       on reconstruction quality: FVU versus L0 for
for the latents in residual stream SAEs trained on      transcoders and CLTs, showing improved trade-
Gemma V3 1B PT, at four different layers.               offs with skip connections.

                                                           We can also measure the usefulness of affine
                                                        skip connections another way. In (Lindsey et al.,
                                                        2025), the authors show that the circuit-tracing al-
                                                        gorithm can be applied to cross-layer transcoders
                                                        (CLTs) to generate graphs of latents which fire on
                                                        a particular prompt, and then prune that graph to
                                                        leave only latents which are important for a partic-
                                                        ular token prediction. The authors also compare
                                                        this to the graphs generated from a suite of single-
                                                        layer transcoders. We compare our trained CLTs
                                                        and transcoders by generating attribution graphs
                                                        for each of them, and generally find the same
                                                        results as the authors: CLTs generate graphs with
                                                        higher sparsity, as measured both by the number
                                                        of nodes and edges in the graph. Figure 5 visual-
                                                        izes this by showing the number of latent nodes
                                                        required to reach a given fraction of total circuit
                                                        influence (measured using Anthropic’s influence
                                                        metric). Not only do we see CLTs outperforming
Figure 3 | Automated interpretability scores as         transcoders (since any given prefix of nodes leads
a function of feature activation frequency across       to a greater total influence), but we also see affine
model sizes and depths, for Gemma V3 1B PT              skip connections outperform for both transcoders
SAEs trained on the residual stream. Higher-            and CLTs.
frequency features are slightly less interpretable.
                                                        4.5. Initializing multi-layer models from
                                                        trained single-layer models
4.4. Affine skip connections in transcoders
                                                        We initialize multi-layer models using weights
By giving us more learnable parameters and the          from trained single-layer models and gradually
ability to model the linear parts of MLP layers         decay the target L0. This reduces wall-clock
without dedicating transcoder latents to it, affine     training time because single-layer models train

                                                                                                           9

## Page 10

Gemma Scope 2 - Technical Paper




Figure 5 | Cumulative influence graph for CLTs vs
transcoders for Gemma V3 1B IT, on the prompt
"The National Data Authority (N".


and parallelize more efficiently than randomly-
initialized multi-layer models. Figure 6 shows
the average cosine similarity between decoder
weights and their initialized values during the
course of training, for a crosscoder which was ini-
tialized from several single-layer SAEs. Although
the cosine similarity does come down by the end
of training, it still remains fairly high, suggesting
that the initialized features from single-layer mod-
els are good approximations to what the multi-
layer model eventually needs to learn.




Figure 6 | Training dynamics for weakly causal
crosscoders initialized from single-layer SAEs.



                                                                          10

## Page 11

Gemma Scope 2 - Technical Paper




Figure 7 | Sparsity–fidelity trade-off for Gemma 3 1B resid-post SAEs, and autointerpretability scores.
Higher L0s (and wider SAEs) lead to better performance, without having a significant impact on
latent interpretability.




                                                                                                    11

## Page 12

Gemma Scope 2 - Technical Paper



5. Open problems that Gemma Scope                       Using SAEs for real-world applications
2 may help tackle                                       and understanding model behavior
As for the original Gemma Scope release, we’re ex-        1. Detecting or fixing jailbreaks, and under-
cited to help the broader safety and interpretabil-          standing the mechanisms by which jailbreaks
ity communities advance our understanding of                 succeed or fail.
interpretability, and how it can be used to make          2. Helping find new jailbreaks/red-teaming
models safer. In this section we provide a list              models (Ziegler et al., 2022).
of open problems we’re particularly excited to            3. Understanding real-world failures in model
see on. The list reflects how our own views on               reasoning and alignment, such as hallucina-
sparse autoencoder research (and interpretability            tions, unfaithful chain of thought, and emer-
more broadly) have changed over the past year                gent misalignment in finetuned or in-context
as well as the kinds of research this release is             learning scenarios.
especially well suited for. For example, we’re in-        4. Comparing steering vectors (Turner et al.,
terested in large-scale circuit analysis as well as          2024) to SAE feature steering (Conmy and
using sparse autoencoders for real-world tasks               Nanda, 2024) or clamping (Templeton et al.,
such as debugging strange model behaviors, but               2024) for controlling model behavior.
we’re less excited about fundamental research             5. Can SAEs be used to improve interpretabil-
into new SAE architectures.                                  ity techniques, like steering vectors, such as
                                                             by removing irrelevant features (Conmy and
                                                             Nanda, 2024)?
                                                          6. Using SAEs to identify and remove spurious
                                                             correlations or discover causal structures in
Deepening our understanding of SAEs                          model reasoning (Marks et al., 2024).
                                                          7. Auditing games: can we use SAEs to ver-
 1. Comparisons of residual stream SAE features
                                                             ify whether models are reasoning faithfully,
    across layers, e.g. are there persistent fea-
                                                             planning deceptively, or pursuing hidden
    tures that one can "match up" across adjacent
                                                             goals?
    layers? How can multi-layer models help us
    understand this?
 2. Better understanding the phenomenon of
    "feature splitting" (Bricken et al., 2023)
    where high-level features in a small SAE            Red-teaming SAEs
    break apart into several finer-grained fea-
    tures in a wider SAE. Do Matryoshka SAEs              1. Can we find downstream tasks where SAEs
    help resolve this?                                       can be measured against simple baselines
 3. We know that SAEs introduce error, and com-              (either black-box or simpler white-box meth-
    pletely miss out on some features that are               ods)? How do they perform?
    captured by wider SAEs ((Bussmann et al.,             2. How robust are claims about the inter-
    2024); (Templeton et al., 2024)). Can we                 pretability of SAE features (Huang et al.,
    quantify and easily measure "how much"                   2023)?
    they miss and how much this matters in prac-          3. Can we find the "dark matter" of truly non-
    tice?                                                    linear features?
 4. How are circuits connecting up superposed             4. Do SAEs learn spurious compositions of inde-
    features represented in the weights? How do              pendent features to improve sparsity as has
    models deal with the interference between                been shown to happen in toy models (Anders
    features (Nanda et al., 2023b)?                          et al., 2024), and can we fix this?




                                                                                                        12

## Page 13

Gemma Scope 2 - Technical Paper



Scalable circuit analysis: What interest- Author contributions
ing circuits can we find in these mod-
els?                                      Callum McDougall (CM) led the writing of the
                                                        report and the bulk of this project, but it wouldn’t
 1. What’s the learned algorithm for addition           have been possible without much supporting work
    (Stolfo et al., 2023) in Gemma 3 4B? Does it        such as the implementation and running of eval-
    resemble that found by (Lindsey et al., 2025)       uations. Tom Lieberum and Vikrant Varma pri-
    ?                                                   marily designed the origin sparse autoencoder
 2. How can we practically extend the SAE fea-          training codebase which was adapted for this
    ture circuit finding algorithm in (Marks et al.,    work, with significant contributions from Arthur
    2024) to larger models?                             Conmy (AC). Lewis Smith (LS) wrote the origi-
 3. Can we use single-layer transcoders (Dunef-         nal Gemma Scope tutorial, which was adapted by
    sky et al., 2024) to find input independent,        CM. Senthooran Rajamanoharan (SR) developed
    weights-based circuits?                             the JumpReLU architecture which was primarily
                                                        used in this work. CM led the early access and
                                                        open sourcing of code and weights. Neel Nanda
                                                        (NN) provided advice and mentorship through-
Using SAEs as a tool to answer existing                 out the project. Sparse autoencoder visualization
questions in interpretability                           and autointerpretability evaluations were written
                                                        and implemented by CM.
 1. What does finetuning do to a model’s inter-
    nals (Jain et al., 2024)? Can SAEs detect
    the traces left by finetuning (Minder et al.,       References
    2025)?
 2. What is actually going on when a model uses         E. Anders, C. Neo, J. Hoelscher-Obermaier, and
    chain of thought? What changes when the               J. N. Howard. Sparse autoencoders find com-
    chain of thought is unfaithful?                       posed features in small toy models. LessWrong,
 3. Is in-context learning true learning, or just         2024.
    promoting existing circuits ((Hendel et al.,
    2023); (Todd et al., 2024))?                        Y. Belinkov. Probing classifiers: Promises,
 4. Can we find any "macroscopic structure" in            shortcomings, and advances. Computa-
    language models, e.g. families of features            tional Linguistics, 48(1):207–219, 2022.
    that work together to perform specialised             doi: 10.1162/coli_a_00422. URL https:
    roles, like organs in biological organisms?           //aclanthology.org/2022.cl-1.7.
                                                        S. Bills, N. Cammarata, D. Mossing, H. Tillman,
                                                           L. Gao, G. Goh, I. Sutskever, J. Leike, J. Wu,
Acknowledgements                                           and W. Saunders. Language models can
                                                           explain neurons in language models. OpenAI,
We are incredibly grateful to Joseph Bloom,                2023. URL https://openaipublic.blob.
Johnny Lin and Curt Tigges for their help sup-             core.windows.net/neuron-explainer/
porting more interactive demos of Gemma Scope              paper/index.html.
on Neuronpedia (Lin and Bloom, 2023), creating
tooling for researchers like feature dashboards,        T. Bricken, A. Templeton, J. Batson, B. Chen,
and help making educational materials. Their              A. Jermyn, T. Conerly, N. Turner, C. Anil,
work extended beyond the original feature dash-           C. Denison, A. Askell, R. Lasenby, Y. Wu,
boards used in Gemma Scope, and included vi-              S. Kravec, N. Schiefer, T. Maxwell, N.
sualizations of the circuit tracing methodology           Joseph, Z. Hatfield-Dodds, A. Tamkin, K.
applied to our transcoder models.                         Nguyen, B. McLean, J. E. Burke, T. Hume, S.
                                                          Carter, T. Henighan, and C. Olah. Towards
                                                          monosemanticity: Decomposing language

                                                                                                         13

## Page 14

Gemma Scope 2 - Technical Paper



  models with dictionary learning. Trans-                  2024. URL https://arxiv.org/abs/2406.
  former Circuits Thread, 2023. URL https:                 04093.
  //transformer-circuits.pub/2023/
  monosemantic-features/index.html.                     Gemma Team. Gemma 3: Open language models.
                                                          2025. URL https://arxiv.org/abs/2503.
B. Bussmann, P. Leask, J. Bloom, C. Tigges,               19786.
   and N. Nanda. Stitching SAEs of dif-
   ferent sizes. Alignment Forum, 2024. W. Gurnee, N. Nanda, M. Pauly, K. Harvey, D.
   URL       https://www.alignmentforum.           Troitskii, and D. Bertsimas. Finding neurons
   org/posts/baJyjpktzmcmRfosq/                    in a haystack: Case studies with sparse prob-
   stitching-saes-of-different-sizes.              ing. Transactions on Machine Learning Re-
                                                   search, 2023. URL https://openreview.
T. Conerly, A. Templeton, T. Bricken, J. Marcus,   net/forum?id=JYs1R9IMJr.
   and T. Henighan. Update on how we train
                                                 K. He, X. Zhang, S. Ren, and J. Sun. Delving deep
   SAEs. Transformer Circuits Thread, 2024.
                                                   into rectifiers: Surpassing human-level perfor-
   URL    https://transformer-circuits.
                                                   mance on ImageNet classification. 2015. URL
   pub/2024/april-update/index.html#
   training-saes.                                  https://arxiv.org/abs/1502.01852.
                                                        J. Minder, C. Dumas, S. Slocum, H. Casademunt,
A. Conmy and N. Nanda. Activation steer-
                                                           C. Holmes, R. West, and N. Nanda. Narrow fine-
  ing with SAEs. Alignment Forum, 2024.
                                                           tuning leaves clearly readable traces in activa-
  URL      https://www.alignmentforum.
                                                           tion differences. URL https://arxiv.org/
  org/posts/C5KAZQib3bzzpeyrg/
                                                           abs/2510.13900.
  progress-update-1.
                                                        R. Hendel, M. Geva, and A. Globerson. In-
H. Cunningham, A. Ewart, L. Riggs, R. Huben,
                                                          context learning creates task vectors. In
  and L. Sharkey. Sparse autoencoders find highly
                                                          EMNLP 2023. URL https://openreview.
  interpretable features in language models.
                                                          net/forum?id=QYvFUlF19n.
  2023.
                                                        J. Huang, A. Geiger, K. D’Oosterlinck, Z. Wu, and
J. Dunefsky, P. Chlenski, and N. Nanda.
                                                           C. Potts. Rigorously assessing natural language
  Transcoders find interpretable LM feature cir-
                                                           explanations of neurons. 2023. URL https:
  cuits. 2024. URL https://arxiv.org/abs/
                                                           //arxiv.org/abs/2309.10312.
  2406.11944.
                                                        E. Hubinger. A transparency and interpretability
N. Elhage, T. Hume, C. Olsson, N. Schiefer, T.
                                                           tech tree. Alignment Forum, 2022.
  Henighan, S. Kravec, Z. Hatfield-Dodds, R.
  Lasenby, D. Drain, C. Chen, R. Grosse, S. Mc-         S. Jain, E. S. Lubana, K. Oksuz, T. Joy, P. H. S. Torr,
  Candlish, J. Kaplan, D. Amodei, M. Wattenberg,           A. Sanyal, and P. K. Dokania. What makes and
  and C. Olah. Toy models of superposition.                breaks safety fine-tuning? A mechanistic study.
  Transformer Circuits Thread, 2022. URL                   2024. URL https://arxiv.org/abs/2407.
  https://transformer-circuits.pub/                        10264.
  2022/toy_model/index.html.
                                                        A. Jermyn, C. Olah, and T. Henighan.
J. Engels, I. Liao, E. J. Michaud, W. Gurnee, and         Attention head   superposition. Trans-
   M. Tegmark. Not all language model features            former Circuits Thread,    2023. URL
   are linear. 2024. URL https://arxiv.org/                https://transformer-circuits.
   abs/2405.14860.                                         pub/2023/may-update/index.html#
                                                           attention-superposition.
L. Gao, T. D. la Tour, H. Tillman, G. Goh, R. Troll,
   A. Radford, I. Sutskever, J. Leike, and J. Wu.       A. Karvonen, B. Wright, C. Rager, R. Angell, J.
   Scaling and evaluating sparse autoencoders.            Brinkmann, L. R. Smith, C. M. Verdun, D.

                                                                                                           14

## Page 15

Gemma Scope 2 - Technical Paper



  Bau, and S. Marks. Measuring progress in               NeurIPS 2023. URL https://openreview.
  dictionary learning for language model inter-          net/forum?id=aLLuYpn83y.
  pretability with board game models. In ICML
  2024 Workshop on Mechanistic Interpretabil-         T. Lieberum, V. Varma, A. Conmy, S. Rajamanoha-
  ity, 2024. URL https://openreview.net/                 ran, and N. Nanda. Gemma Scope: Open
  forum?id=qzsDKwGJyB.                                   Sparse Autoencoders Everywhere All At Once
                                                         on Gemma 2. 2024. URL https://arxiv.
D. P. Kingma and J. Ba. Adam: A method for               org/abs/2408.05147.
  stochastic optimization. 2017. URL https://
  arxiv.org/abs/1412.6980.                            J. Lin and J. Bloom. Analyzing neural networks
                                                         with dictionary learning. 2023. URL https:
C. Kissane, R. Krzyzanowski, J. I. Bloom, A.             //www.neuronpedia.org.
  Conmy, and N. Nanda. Interpreting atten-
  tion layer outputs with sparse autoencoders. J. Lindsey, A. Templeton, J. Marcus, T. Conerly,
  2024. URL https://arxiv.org/abs/2406.               J. Batson, and C. Olah. Sparse crosscoders
  17759.                                              for cross-layer features and model diffing.
                                                      Transformer Circuits Thread, 2024. URL
D. Braun, J. Taylor, N. Goldowsky-Dill, and L.        https://transformer-circuits.pub/
  Sharkey. Identifying functionally important fea-    2024/crosscoders/index.html.
  tures with end-to-end sparse dictionary learn-
  ing. arXiv preprint arXiv:2405.12241, 2024. J. Lindsey, W. Gurnee, E. Ameisen, B. Chen, A.
  :contentReference[oaicite:0]index=0                 Pearce, N. L. Turner, C. Citro, D. Abrahams,
                                                      S. Carter, B. Hosmer, J. Marcus, M. Sklar, A.
A. Karvonen. Revisiting end-to-end sparse autoen-     Templeton, T. Bricken, C. McDougall, H. Cun-
  coder training: A short finetune is all you need.   ningham, T. Henighan, A. Jermyn, A. Jones, A.
  arXiv preprint arXiv:2503.17272, 2025. :con-        Persic, Z. Qi, T. B. Thompson, S. Zimmerman, K.
  tentReference[oaicite:1]index=1                     Rivoire, T. Conerly, C. Olah, and J. Batson. On
                                                      the biology of a large language model. Trans-
C. Kissane, R. Krzyzanowski, A. Conmy, and N.
                                                      former Circuits Thread, 2025. URL https:
  Nanda. SAEs (usually) transfer between base
                                                      //transformer-circuits.pub/2025/
  and chat models. Alignment Forum, 2024.
                                                      attribution-graphs/biology.html.
  URL         https://www.alignmentforum.
  org/posts/fmwk6qxrpW8d4jvbd/                      A. Makelov, G. Lange, and N. Nanda. Towards
  saes-usually-transfer.                              principled evaluations of sparse autoencoders
                                                      for interpretability and control. In ICLR
A. Köpf, E. Kilincer, I. Kutlu, Y. Sawada, J. Long,
                                                      2024 Workshop on Secure and Trustwor-
  O. Basturk, R. Rychkova, A. Hartmann, V.
                                                      thy Large Language Models, 2024. URL
  Nguyen, N. Matti, J. Wei, K. Wong, M. Wolff,
                                                      https://openreview.net/forum?id=
  J. Wang, E. Abbott, K. Nguyen, A. Presland, F.
                                                      MHIX9H8aYF.
  Münch, C. Liu, C. Panait, D. Hay, R. Paynter,
  A. Pelakh, B. Chen, D. Reddy, J. Jain, T. Mann, S. Marks, C. Rager, E. J. Michaud, Y. Belinkov, D.
  M. Schmidt, T. Georgiou, Z. Hu, V. Silkin, N.       Bau, and A. Mueller. Sparse feature circuits:
  Vogt, J. Cantara, H. Prince, M. Balint, and A.      Discovering and editing interpretable causal
  Meemken. OpenAssistant conversations – de-          graphs in language models. 2024.
  mocratizing large language model alignment.
  NeurIPS 2023 Datasets and Benchmarks Track, T. Mikolov, K. Chen, G. Corrado, and J. Dean.
  2023. URL https://arxiv.org/abs/2304.               Efficient estimation of word representations
  07327.                                              in vector space. 2013. URL https://arxiv.
                                                      org/abs/1301.3781.
K. Li, O. Patel, F. Viégas, H. Pfister, and M. Wat-
  tenberg. Inference-time intervention: Elicit- N. Nanda. A longlist of theories of impact for in-
  ing truthful answers from a language model.         terpretability. Alignment Forum, 2022.

                                                                                                  15

## Page 16

Gemma Scope 2 - Technical Paper



N. Nanda and J. Bloom. TransformerLens.                     Jermyn, S. Carter, C. Olah, and T. Henighan.
  2022.   URL     https://github.com/                       Scaling monosemanticity: Extracting inter-
  TransformerLensOrg/TransformerLens.                       pretable features from Claude 3 Sonnet.
                                                            Transformer Circuits Thread, 2024. URL
N. Nanda, A. Lee, and M. Wattenberg. Emer-          https://transformer-circuits.pub/
  gent linear representations in world models       2024/scaling-monosemanticity/index.
  of self-supervised sequence models. In            html.
  BlackboxNLP 2023, pages 16–30, 2023.
  URL https://aclanthology.org/2023. E. Todd, M. Li, A. S. Sharma, A. Mueller,
  blackboxnlp-1.2.                                  B. C. Wallace, and D. Bau. Function vec-
                                                    tors in large language models. In ICLR
N. Nanda, S. Rajamanoharan, J. Kramar, and          2024, 2024. URL https://openreview.
  R. Shah. Fact finding: Attempting to reverse-     net/forum?id=AwyxtyMwaG.
  engineer factual recall on the neuron level.
  2023.                                           A. M. Turner, L. Thiergart, G. Leech, D. Udell,
                                                    J. J. Vazquez, U. Mini, and M. MacDiarmid.
C. Olah. Interpretability. Alignment Forum, 2021.
                                                    Activation addition: Steering language models
C. Olah, N. Cammarata, L. Schubert, G. Goh,         without optimization. 2024. URL https://
  M. Petrov, and S. Carter. Zoom in: An             arxiv.org/abs/2308.10248.
  introduction to circuits. Distill, 2020. doi:
                                                         M. Wattenberg and F. Viégas. Relational com-
  10.23915/distill.00024.001. URL https://
                                                          position in neural networks: A gentle survey
  distill.pub/2020/circuits/zoom-in.                      and call to action. In ICML 2024 Workshop
K. Park, Y. J. Choe, and V. Veitch. The linear repre-     on Mechanistic Interpretability, 2024. URL
   sentation hypothesis and the geometry of large           https://openreview.net/forum?id=
   language models. 2023.                                   zzCEiUIPk9.

S. Rajamanoharan, A. Conmy, L. Smith, T.                 L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z.
  Lieberum, V. Varma, J. Kramár, R. Shah,                  Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. Xing,
  and N. Nanda. Improving dictionary learning               H. Zhang, H. Gonzalez, and I. Stoica. Judging
  with gated sparse autoencoders. arXiv preprint            LLM-as-a-judge with MT-Bench and Chatbot
  arXiv:2404.16014, 2024.                                   Arena. NeurIPS 2023. URL https://arxiv.
                                                            org/abs/2306.05685.
S. Rajamanoharan, T. Lieberum, N. Sonnerat, A.
   Conmy, V. Varma, J. Kramár, and N. Nanda. D. Ziegler, S. Nix, L. Chan, T. Bauman, P. Schmidt-
   Jumping ahead: Improving reconstruction fi-     Nielsen, T. Lin, A. Scherlis, N. Nabeshima, B.
   delity with JumpReLU sparse autoencoders.       Weinstein-Raun, D. de Haas, B. Shlegeris, and
   2024. URL https://arxiv.org/abs/2407.           N. Thomas. Adversarial training for high-stakes
   14435.                                          reliability. In NeurIPS 2022, volume 35, pages
                                                   9274–9286. Curran Associates, Inc., 2022.
A. Stolfo, Y. Belinkov, and M. Sachan. A
   mechanistic interpretation of arithmetic
   reasoning in language models using causal
   mediation analysis. In EMNLP 2023, 2023. A. Matryoshka Frequencies
   URL https://openreview.net/forum?
   id=aB3Hwh4UzP.                                We can analyze the effect of the Matryoshka loss
                                                 function on our features. Based on this penalty,
A. Templeton, T. Conerly, J. Marcus, J. Lindsey, we would expect that the features with the small-
   T. Bricken, B. Chen, A. Pearce, C. Citro, E. est indices are generally the more important ones
   Ameisen, A. Jones, H. Cunningham, N. L. for reconstructing the model’s activations. Since a
   Turner, C. McDougall, M. MacDiarmid, C. D. latent’s contribution to loss can be decomposed as
   Freeman, T. R. Sumers, E. Rees, J. Batson, A. the product of its firing frequency and average loss

                                                                                                      16

## Page 17

Gemma Scope 2 - Technical Paper



                                                        B.1. TopK and BatchTopK SAEs

                                                        TopK SAEs enforce sparsity by selecting exactly
                                                        the 𝐾 most active latents per token, zeroing all
                                                        others. Using the same notation as Section 2.1,
                                                        let


                                                                 fTopK (x) := TopK 𝐾 (Wenc x + benc ) .      (8)

                                                          BatchTopK extends this across a batch while
                                                        keeping a fixed total number of active latents.
                                                        For inputs {x𝑏 } 𝑏𝐵=1 , define pre-activations z𝑏 :=
                                                        Wenc x𝑏 + benc . BatchTopK selects the 𝐾 𝐵 largest
                                                        entries across {z𝑏 } 𝑏𝐵=1 and zeros out the rest:

                                                                                                      
                                                                  {f𝑏 } 𝑏𝐵=1 := BatchTopK 𝐾 {z𝑏 } 𝑏𝐵=1 ,
Figure 8 | Matryoshka feature frequencies for                            z𝑏 := Wenc x𝑏 + benc .              (9)
SAEs trained on Gemma V3 1B PT, residual
stream. Solid line lies above diagonal (indicating        Both approaches use the same linear decoder
earlier features have higher frequency), but be-        and reconstruction as Eq. (2), typically optimiz-
low dotted line (indicating that the Matryoshka         ing only the reconstruction loss
loss isn’t so strong that it makes the SAEs strictly
order their latents by frequency).                                  Lreconstruct := ∥x − x̂(f (x)) ∥ 22 ,   (10)

                                                           since sparsity is enforced by the hard TopK con-
                                                        straints rather than an ℓ0 /ℓ1 penalty. These meth-
contribution when it fires, we would also expect        ods provide TPU benefits similar to JumpReLU’s
early latents to have higher frequencies. This is       sparse regimes: knowing the exact number of
borne out in Figure 8, which shows the early fea-       active latents (per token for TopK, per batch for
tures having significantly higher frequency than        BatchTopK) allows JIT compilation of sparse ker-
the later features.                                     nels with predictable shapes and memory traffic.
                                                           Crucially, BatchTopK can be converted to a
                                                        JumpReLU parameterization at inference by se-
                                                        lecting per-latent thresholds 𝜽 that match the
                                                        empirical activation quantiles observed during
B. Sparse Kernels                                       training, yielding

We experimented with training BatchTopK SAEs,
and used sparse kernels to implement this train-             fJR (x) := JumpReLU𝜽 (Wenc x + benc ) ,        (11)
ing. Although we ended up including only
JumpReLU SAEs in our final release, and didn’t             with thresholds chosen so that active sets
find it beneficial to extend the sparse kernel          closely match those induced by BatchTopK. In
methodology to JumpReLU SAEs at the scale we            practice, we generally use JumpReLU for single-
were training at, we include the theory and im-         layer SAEs. For multi-layer SAEs and transcoders,
plementation details here in case they are of use       we typically train with BatchTopK (to realize TPU
to anyone who might train their own, particularly       efficiency from sparse kernels) and convert to
if using JAX and not working inside an existing         JumpReLU for inference, which is a favorable
training framwork.                                      trade-off for large-scale circuit analyses.

                                                                                                              17

## Page 18

Gemma Scope 2 - Technical Paper



B.2. Sparse Kernel Implementation                          the reference formula for the internal candidate
                                                           size, which slightly overestimates it, leading to
We implement sparse decoding in a JAX-friendly             higher-than-requested recall and modestly higher
way, adapting the sparse kernel ideas of Gao et            runtime; this does not affect results materially.
al. to our multi-layer models. During training we
use only model parallelism, sharding along the
latent dimension.
   Sharding and activation selection Let acti-
vations have shape ( 𝐵, 𝐿in , 𝐹 ) for batch size 𝐵,
input layers 𝐿in , and latents per layer 𝐹 . With
𝑆 shards over the latent axis, each shard holds
( 𝐵, 𝐿in , 𝐹 /𝑆). For TopK (target total 𝐾 active la-
tents across all layers), each shard independently
selects 𝐾 /( 𝐿in 𝑆) per example from its last dimen-
sion. For BatchTopK, each shard selects ( 𝐾 𝐵)/𝑆
across the shard. We return sparse tensors (values
and indices), which remain sharded over latents
(uniform by construction) but not over batch.
   Sparse decoder The decoder has shape
( 𝐿in , 𝐹, 𝐿out , 𝑑model ) and is sharded on its latent
axis. For each shard we gather decoder vec-
tors at the sparse indices and sum within each
(batch, layer) group, producing per-shard out-
puts of shape ( 𝐵, 𝐿out , 𝑑model ). Summing across
shards yields the final output.
   Why stack by layer? Enforcing uniformity
over the flattened ( 𝐵, 𝐿in · 𝐹 ) axis would implicitly
impose a uniform activation budget across layers,
which is undesirable. Multi-layer model training
should allocate activations non-uniformly across
depth (empirically we see allocations rise through
the network and drop near the end). Enforcing
uniformity only across the latent axis within a
layer is a much weaker constraint. One residual
limitation is that latents in different shards never
compete in the TopK, so cross-shard suppression
is reduced. If this proves costly, an alternative is
to broadcast the global sparse set to all shards
and apply a per-shard mask before decoding. This
restores cross-shard competition at the price of
𝑆× more indexed gathers (costly in JAX), but en-
coder/other costs may still dominate end-to-end
time.
   Approximate TopK We use JAX’s approximate
TopK with a recall parameter 𝑟 ∈ [0, 1], which
returns a set whose expected overlap with the
true TopK is ≥ 𝑟 . Values 𝑟 ∈ [0.75, 0.975] worked
well. We note a minor implementation issue in

                                                                                                          18
