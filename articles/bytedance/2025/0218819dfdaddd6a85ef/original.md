# Parallelized Autoregressive Visual Generation

Source: https://arxiv.org/pdf/2412.15119

## Page 1

Parallelized Autoregressive Visual Generation

                                                              Yuqing Wang1 Shuhuai Ren3 Zhijie Lin2† Yujin Han1
                                                        Haoyuan Guo2 Zhenheng Yang2 Difan Zou1 Jiashi Feng2 Xihui Liu1 *
                                                              1
                                                                University of Hong Kong 2 ByteDance 3 Peking University


                                                                                                                   (a) Non-local parallel generation of weakly dependent tokens   （Ours)




arXiv:2412.15119v3 [cs.CV] 3 Apr 2025
                                                                    Abstract
                                                                                                          1   5a 6a 7a      2    5b 6b 7b
                                                                                                         8a                 8b
                                            Autoregressive models have emerged as a powerful ap-
                                        proach for visual generation but suffer from slow infer-
                                                                                                          3   5c   6c 7b    4    5d 6d 7b
                                        ence speed due to their sequential token-by-token predic-
                                                                                                         8c                 8d
                                        tion process. In this paper, we propose a simple yet ef-
                                        fective approach for parallelized autoregressive visual gen-
                                        eration that improves generation efficiency while preserv-                         (b) Local parallel generation of strongly dependent tokens
                                                                                                          1   2    3   4    5a 5b 5c 5d
                                        ing the advantages of autoregressive modeling. Our key
                                                                                                         6a 6b 6c 6d 7a 7b 7c 7d
                                        insight is that parallel generation depends on visual to-        8a 8b 8c 8d
                                        ken dependencies—tokens with weak dependencies can be
                                        generated in parallel, while strongly dependent adjacent
                                        tokens are difficult to generate together, as their indepen-
                                        dent sampling may lead to inconsistencies. Based on this
                                        observation, we develop a parallel generation strategy that
                                        generates distant tokens with weak dependencies in paral-        Figure 1. Comparison of different parallel generation strate-
                                        lel while maintaining sequential generation for strongly de-     gies. Both strategies generate initial tokens [1,2,3,4] sequentially
                                        pendent local tokens. Our approach can be seamlessly in-         then generate multiple tokens in parallel per step, following the
                                                                                                         order [5a-5d] to [6a-6d] to [7a-7d], etc. (a) Our approach gener-
                                        tegrated into standard autoregressive models without mod-
                                                                                                         ates weakly dependent tokens across non-local regions in paral-
                                        ifying the architecture or tokenizer. Experiments on Ima-
                                                                                                         lel, preserving coherent patterns and local details. (b) The naive
                                        geNet and UCF-101 demonstrate that our method achieves           method generates strongly dependent tokens within local regions
                                        a 3.6× speedup with comparable quality and up to 9.5×            simultaneously, while independent sampling for strongly corre-
                                        speedup with minimal quality degradation across both im-         lated tokens can cause inconsistent generation and disrupted pat-
                                        age and video generation tasks. We hope this work will           terns, such as distorted tiger faces and fragmented zebra stripes.
                                        inspire future research in efficient visual generation and
                                        unified autoregressive modeling. Project page: https:            then an autoregressive transformer [61] is trained to pre-
                                        //yuqingwang1029.github.io/PAR-project.                          dict these tokens following a raster scan order [8]. How-
                                                                                                         ever, this strictly sequential generation process leads to a
                                                                                                         slow generation speed, severely limiting its practical appli-
                                                                                                         cations [29, 65]. In this work, we aim to develop an ef-
                                        1. Introduction                                                  ficient autoregressive visual generation approach that im-
                                        Autoregressive modeling has achieved remarkable success          proves generation speed while maintaining the generation
                                        in language modeling [4, 38, 39, 55, 56], inspiring its appli-   quality.
                                        cation to visual generation [7, 8, 12, 25, 35, 36, 40, 41, 43,       An intuitive way to improve generation efficiency is to
                                        51, 53, 58, 59, 69]. These models show great potential for       predict multiple tokens in parallel at each step. In lan-
                                        visual tasks due to their strong scalability and unified mod-    guage modeling, methods like speculative decoding [6, 26,
                                        eling capabilities [14, 52, 65]. Current autoregressive visual   28] and Jacobi decoding [22, 47] achieve parallel genera-
                                        generation approaches typically rely on a sequential token-      tion through auxiliary draft models or iterative refinement.
                                        by-token generation paradigm: visual data is first encoded       In the visual domain, approaches like MaskGIT [5] em-
                                        into token sequences using an autoencoder [12, 60, 71],          ploy non-autoregressive paradigms with masked modeling
                                                                                                         strategies, while VAR [53] achieves faster speed through
                                           †Project lead.   ∗Corresponding author.                       next-scale prediction that requires specially designed multi-

## Page 2

LlamaGen: 576 steps, 12.41s per image




                                                 PAR-4x: 147 steps, 3.46s per image




                                                 PAR-16x: 51 steps, 1.31s per image
Figure 2. Visualization comparison of our parallel generation and traditional autoregressive generation (LlamaGen [51]). Our
approach (PAR) achieves 3.6-9.5× speedup over LlamaGen with comparable quality, reducing the generation time from 12.41s to 3.46s
(PAR-4×) and 1.31s (PAR-16×) per image. Time measurements are conducted with a batch size of 1 on a single A100 GPU.

scale tokenizers and longer token sequences. However, the             ent spatial regions. Moreover, we observe that initial tokens
introduction of additional models and specialized architec-           in each local region play a crucial role in establishing the
tures increases model complexity, and may limit the flexi-            global structure - generating them in parallel could lead to
bility of autoregressive models as a unified solution across          conflicting structures across regions, such as repeated parts
different modalities.                                                 in different regions without global coordination(see middle
    In this work, we ask: can we achieve parallel visual              row of Fig. 5). Therefore, the initial tokens in each local re-
generation while maintaining the simplicity and flexibility           gion should be generated sequentially to establish the global
of standard autoregressive models? We find that parallel              visual structure.
generation is closely tied to token dependencies—tokens                  Based on these insights, we propose a simple yet effec-
with strong dependencies need sequential generation, while            tive approach for parallel generation in autoregressive vi-
weakly dependent tokens can be generated in parallel. In              sual models. Our key idea is to identify and group weakly
autoregressive models, each token is generated through                dependent visual tokens for simultaneous prediction while
sampling (e.g., top-k) to maintain diversity. Parallel gen-           maintaining sequential generation for strongly dependent
eration requires independent sampling of multiple tokens              ones. To achieve this, we first divide the image into local
simultaneously, but the joint distribution of highly depen-           regions and generate their initial tokens sequentially to es-
dent tokens cannot be factorized for independent sampling,            tablish global context, then perform parallel generation by
leading to inconsistent predictions, as demonstrated by the           identifying and grouping tokens at corresponding positions
distorted local patterns in Fig. 1 (b). For visual data,              across spatially distant regions. The process is illustrated
such dependencies are naturally correlated with spatial dis-          in Fig. 1 (a). Our approach can be seamlessly implemented
tances—while locally adjacent tokens exhibit strong depen-            within standard autoregressive transformers through a re-
dencies, spatially distant tokens often have weak correla-            ordering mechanism, with a few learnable token embed-
tions. This motivates us to reconsider how to organize to-            dings to facilitate the transition between sequential and par-
kens for generation: by identifying spatially distant tokens          allel generation modes. By ensuring each prediction step
with weak correlations, we can group them for simulta-                has access to all previously generated tokens across regions,
neous prediction. Such non-local grouping allows us to                we maintain the autoregressive property and preserve global
maintain sequential generation for strongly dependent lo-             context modeling capabilities. With non-local parallel gen-
cal tokens while enabling parallel generation across differ-          eration, our approach significantly reduces the number of

## Page 3

inference steps and thereby accelerates generation, while       traditional autoregressive generation. VAR [53] proposes
maintaining comparable visual quality through careful to-       next-scale prediction that progressively generates tokens at
ken dependency handling.                                        increasing resolutions, though requiring specialized multi-
    We verify the effectiveness of our approach on both im-     level tokenizers and longer token sequences. In contrast,
age and video generation tasks using ImageNet [10] and          our approach enables efficient parallel generation while pre-
UCF-101 [48] datasets. For image generation, our method         serving the autoregressive property and model simplicity,
achieves around 3.9× fewer generation steps and 3.6× ac-        readily applicable to various visual tasks without special-
tual inference-time speedup with comparable generation          ized architectures or additional models.
quality. With more aggressive parallelization, we achieve
around 11.3× reduction in steps and 9.5× actual speedup         3. Method
with minimal quality drop (within 0.7 FID for image and
10 FVD for video). The qualitative comparison of genera-        In this section, we present our approach for parallelized vi-
tion results between our method and the baseline is shown       sual autoregressive generation. We first discuss the relation-
in Fig. 2. The experiments demonstrate the effectiveness of     ship between token dependencies and parallel generation in
our approach across different visual domains and its com-       Sec. 3.1. Based on these insights, we propose our paral-
patibility with various tokenizers like VQGAN [12] and          lel generation approach in Sec. 3.2. Finally, we present the
MAGVIT-v2 [71].                                                 model architecture and implementation details that realize
    In summary, we propose a simple yet effective paral-        this process within autoregressive transformers in Sec. 3.3.
lelized autoregressive visual generation approach that care-
fully handles token dependencies. Our key idea is to iden-      3.1. Token Dependencies and Parallel Generation
tify and group weakly dependent tokens for simultane-           Standard autoregressive models adopt token-by-token se-
ous prediction while maintaining sequential generation for      quential generation, which significantly limits generation
strongly dependent ones. Our approach can be seamlessly         efficiency. To improve efficiency, we explore the possibil-
integrated into standard autoregressive models without ar-      ity of generating multiple tokens in parallel. However, a
chitectural modifications. Through extensive experiments        critical question arises: which tokens can be generated in
with different visual domains and tokenization methods, we      parallel without compromising generation quality? In this
demonstrate considerable speedup while preserving gener-        section, we analyze the relationship between token depen-
ation quality, making autoregressive visual generation more     dencies and parallel generation through pilot studies, pro-
practically usable for real-world applications.                 viding guidance for designing parallelized autoregressive
                                                                visual generation models.
2. Related Work
                                                                Pilot Study. In language modeling, researchers have at-
Autoregressive Visual Generation. Autoregressive mod-           tempted to group adjacent tokens for multi-token predic-
eling has been explored in visual generation for years, from    tion [6, 22, 26, 28, 47, 49, 63]. However, our pilot study re-
early pixel-based approaches [43, 58, 59] to current token-     veals that directly predicting adjacent tokens leads to signif-
based methods. Modern approaches typically follow a two-        icant quality degradation in visual generation (see Fig. 1(b)
stage paradigm: first compressing visual data into compact      and Tab. 4 (d)). In autoregressive generation, each token is
token sequences through discrete tokenizers [12, 60, 71],       generated through sampling strategies (e.g., top-k) to main-
then training a transformer [61] to predict these tokens        tain diversity. When generating multiple tokens in parallel,
autoregressively in raster scan order [25, 40, 69]. This        these tokens need to be sampled independently. However,
paradigm has been successfully extended to video gener-         for adjacent visual tokens with strong dependencies, their
ation [21, 66, 67], where tokens from different frames are      joint distribution cannot be factorized into independent dis-
predicted sequentially. However, the strictly sequential gen-   tributions, as each token is heavily influenced by its neigh-
eration process leads to slow inference speed that scales       bors. The impact of such independent sampling is clearly
with sequence length.                                           demonstrated in the figure, where generating adjacent to-
Parallel Prediction in Sequential Generation. Vari-             kens in parallel leads to inconsistent local structures like
ous approaches have been proposed to accelerate sequen-         distorted tiger faces and fragmented zebra stripes, as tokens
tial generation. In language modeling, speculative decod-       are sampled without considering their neighbors’ decisions.
ing [6, 26, 28] employs a draft model to generate candi-        Design Principles. These observations suggest that paral-
date tokens for main model verification, while Jacobi de-       lel generation should focus on weakly correlated tokens to
coding [22, 47] enables parallel generation through itera-      minimize the impact of independent sampling. For visual
tive refinement. In visual generation, MaskGIT [5] adopts a     tokens, dependencies naturally decrease with spatial dis-
non-autoregressive approach with BERT-like masked mod-          tance - tokens from distant regions typically have weaker
eling strategies, taking a different modeling paradigm from     correlations than adjacent ones. This motivates us to per-

## Page 4

1                                          1                   2                      1                   2                      1               2          1 5a           2 5b                      1 5a 6a 2 5b 6b                                   1 5a 6a 2 5b 6b
                                                                                                                                                                                                                                                        7a 8a 9a 7b 8b 9b
                                                                                                                                                                                                                                                       10a 11a12a10b11b12b

                                                                                        3                                          3               4          3 5c           4 5d                      3 5c 6c 4 5d 6d                                   3 5c 6c 4 5d 6d
                                                                                                                                                                                                                                                        7c 8c 9c 7d 8d 9d
                                                                                                                                                                                                                                                       10c11c12c10d11d12d
                      (1) Next token prediction for the initial tokens of different regions                                                                     (2) Multi token prediction at aligned positions across regions

Figure 3. Illustration of our non-local parallel generation process. Stage 1: sequential generation of initial tokens (1-4) for each region
(separated by dotted lines) to establish global structure. Stage 2: parallel generation at aligned positions across different regions (e.g.,
5a-5d), then moving to next aligned positions (6a-6d, 7a-7d, etc.) for parallel generation. Same numbers indicate tokens generated in the
same step, and letter suffix (a,b,c,d) denotes different regions .

form parallel generation across distant regions rather than                                                                                            by sampling from the conditional probability distribution:
within local neighborhoods. However, we find that not all
distant tokens can be generated in parallel. The initial to-                                                                                                       v^{(i)}_1 \sim \mathbb {P}(v^{(i)}_1 | v^{(<i)}_1), \quad i \in \{1,...,M^2\},                      (2)
kens of each regions are particularly crucial as they jointly
                                                                                                                                                               (i)
determine the global image structure. Parallel generation                                                                                              where v1 denotes the initial token of the i-th region. Since
of these initial tokens, despite their spatial distances, could                                                                                        the number of regions (M 2 ) is small and fixed, this sequen-
lead to conflicting global decisions, resulting in issues like                                                                                         tial generation introduces minimal overhead while provid-
repeated patterns or incoherent patches across regions (see                                                                                            ing crucial global context for subsequent parallel genera-
the middle row in Fig. 5).                                                                                                                             tion.
   Based on these insights, we propose three key design                                                                                                Stage 2: Parallel Generation of Cross-region Tokens.
principles for parallelized autoregressive generation: 1)                                                                                              After initializing tokens for all regions, we proceed with
generate initial tokens for each region sequentially to es-                                                                                            parallel generation of the remaining tokens. As illustrated
tablish proper global structure; 2) maintain sequential gen-                                                                                           in Fig.3 (2), at each step, we identify the next position j
eration within local regions where dependencies are strong;                                                                                            within each region following a raster scan order and simul-
and 3) enable parallel generation across regions where de-                                                                                             taneously predict tokens at this position across all regions
pendencies are weak through proper token organization.                                                                                                 (e.g., tokens 5a-5d are generated in parallel). The parallel
                                                                                                                                                       generation at each step can be formulated as:
3.2. Non-Local Parallel Generation
Based on the above principles, we propose our approach                                                                                                                     \{v^{(r)}_{j}\}_{r=1}^{M^2} \sim \mathbb {P}(\{v^{(r)}_{j}\}_{r=1}^{M^2} | v_{<j}),         (3)
that enables parallel token prediction while maintaining au-                                                                                                                  2
                                                                                                                                                                (r)
toregressive properties. The process is illustrated in Fig. 3.                                                                                         where {vj }M   r=1 represents the set of tokens at position j
Cross-region Token Grouping. Let {vi }H×W            denote a                                                                                          across all regions to be generated in parallel, and v<j in-
                                               i=1
sequence of visual tokens arranged in a H × W grid. We                                                                                                 cludes both initial tokens and tokens from previous paral-
first partition the token grid intoM × M regions. Each                                                                                               lel steps. For example, with M = 2 on a 24 × 24 token
                           H                                                                                                                           grid, after generating 4 initial tokens sequentially, we pre-
region contains k := M        × W      tokens. We then group
                                  M                                                                                                                    dict M 2 = 4 tokens in parallel at each subsequent step,
tokens at corresponding positions across different regions.                                                                                            reducing the total number of generation steps from 576 to
       (r)
Let vj denote the token at position j in region r, where                                                                                               147 (i.e., 4+ 576−4
                                                                                                                                                                         4 ). While enabling parallel prediction, our
r ∈ {1, ..., M 2 } and j ∈ {1, ..., k}. We then organize these                                                                                         approach maintains the autoregressive property as each pre-
tokens into groups based on their corresponding positions                                                                                              diction is still conditioned on all previous tokens. The key
across regions:                                                                                                                                        difference is that tokens at corresponding positions across
  \small \Big \{[v^{(1)}_{1},\cdots ,v^{(M^2)}_{1}], [v^{(1)}_{2},\cdots ,v^{(M^2)}_{2}], \cdots , [v^{(1)}_{k},\cdots .,v^{(M^2)}_{k}]\Big \}.        regions, which exhibit weak dependencies, are now gener-
                                                                                                                                                       ated simultaneously instead of sequentially.
                                                                                                                                         (1)
This organization groups together tokens at the same rela-                                                                                             3.3. Model Architecture Details
tive position across different regions, facilitating our paral-                                                                                        We illustrate our parallel generation framework using a
lel generation process.                                                                                                                                standard autoregressive transformer for class-conditioned
Stage 1: Sequential Generation of Initial Tokens of Each                                                                                               image generation.
Region. We first generate one initial token for each re-                                                                                               Framework Implementation. As shown in Fig. 4 (a),
gion sequentially (marked as “1-4” in Fig. 3) to establish                                                                                             our model architecture consists of an autoregressive trans-
the global context. As shown in Fig. 3 (1), we start with the                                                                                          former that processes the input sequence and generates vi-
top-left region and generate the initial token for each region                                                                                         sual tokens. The input sequence begins with a class token

## Page 5

(a) Model Implementation                                                                              (b) Visible Tokens during Generation
                                                     Parallel Predicted Tokens                                                               Input                                                  Input
                                                                                                                            C   1   2    3   4 M1 M2 M3 5a 5b 5c 5d                 C   1   2   3   4   5a 5b 5c 5d 6a 6b 6c

   Target Seq 1    2   3   4    5a   5b   5c    5d      6a   6b   6c   6d        7a   7b   7c   7d   ...
                                                                                                                       1                                                       1
                                                                                                                       2                                                       2
                                                                                                                       3                                                       3
                                                                                                                       4                                                       4


                                                                                                              Output                                                  Output
                                       Autoregressive Transformer                                                      5a                                                      5a
                                                                                                                       5b                                                      5b
                                                                                                                       5c                                                      5c
                                                                                                                       5d                                                      5d

   Input Seq   C   1   2   3     4   M1 M2 M3           5a   5b   5c   5d        6a   6b   6c   6d   ...               6a                                                      6a
                                                                                                                       6b                                                      6b
                                                                                                                       6c                                                      6c
                                                                                                                       6d
           CLS Token       Learnable Tokens for parallel decoding
                                                                                                                                                                               6d

                                                                                                                                             Ours                              Traditional Single token prediction
Figure 4. Overview of our parallel autoregressive generation framework. (a) Model implementation. The model first generates initial
tokens sequentially [1,2,3,4], then uses learnable tokens [M1,M2,M3] to help transition into parallel prediction mode. (b) Comparison
of visible context between our parallel prediction approach (left) and traditional single-token prediction (right). The colored cells
indicate available context during generation. In traditional AR, when predicting token 6d, the model can access all previous tokens
including 6a − 6c. Without full attention, our parallel approach would limit each token (e.g., 6b) to only see tokens up to the same position
in the previous group (e.g., up to 5b). We enable group-wise full attention to allow access to the entire previous group.

(C) followed by visual tokens to be generated. To achieve                                            Model                      Params                     Layers                       Hidden                    Heads
n-token parallel prediction, we design a special sequence
structure with three distinct parts: 1) initial sequential to-                                       PAR-L                          343M                        24                          1024                      16
kens [1,2,...,n] that are generated one at a time, 2) a tran-                                        PAR-XL                         775M                        36                          1280                      20
sition part with n − 1 learnable tokens [M1,M2,M3] that                                              PAR-XXL                        1.4B                        48                          1536                      24
helps the model enter parallel prediction mode, and 3) sub-                                          PAR-3B                         3.1B                        24                          3200                      32
sequent token groups that are predicted n tokens at a time                                           Table 1. Model sizes and architecture configurations of PAR.
(e.g., [5a, 5b, 5c, 5d], [6a, 6b, 6c, 6d]). For predicting each                                      The configurations are following previous works [34, 39, 51, 55].
group, the model takes all previous tokens as input while                                            Extension to Video Generation. Our parallel generation
maintaining a fixed offset of n tokens between input and tar-                                        framework can be naturally extended to video generation.
get sequences. The learnable tokens share the same dimen-                                            The tokenization process reduces both spatial and temporal
sion as regular tokens for seamless integration. To maintain                                         dimensions, resulting in tokens arranged in a T × H × W
spatial relationships under our reordered sequence, we em-                                           grid, where each latent frame aggregates information from
ploy 2D Rotary Position Embedding (RoPE) [50], which                                                 multiple input frames. We treat these temporally com-
preserves each token’s original spatial position information                                         pressed tokens similarly to image tokens and apply our par-
regardless of its sequence position. The above designs en-                                           allel generation strategy along the spatial dimensions, with
able parallel prediction while preserving the standard au-                                           the only modification being the use of 3D position embed-
toregressive transformer architecture.                                                               dings. While we also explored parallel generation along the
Group-wise Bi-directional Attention with Global Au-                                                  temporal dimension, we found it less effective than spatial
toregression. Our framework combines sequential genera-                                              parallelization. This is because temporal dependencies ex-
tion of initial tokens with parallel generation of subsequent                                        hibit stronger sequential characteristics that are fundamen-
token groups. As illustrated in Fig.4 (b), in traditional au-                                        tal to video coherence, making them less suitable for par-
toregressive models, when predicting token 6d, the model                                             allel prediction compared to spatial relationships. The ex-
can access all previous tokens including 6a − 6c. How-                                               ploration of effective temporal parallel strategies remains as
ever, naive parallel generation with causal masking would                                            future work.
restrict each token (e.g., 6b) to only see tokens up to the
same position in the previous group (e.g., up to 5b), limit-                                         4. Experiments
ing the available context. To address this limitation while
                                                                                                     4.1. Experimental Setup
maintaining parallelism, we enable bi-directional attention
within each prediction group while preserving causal atten-                                          Image Generation. For fair comparison with existing
tion between groups. This allows each token in the current                                           token-by-token autoregressive visual generation methods,
group to access the entire previous group as context (e.g.,                                          we adopt similar settings as [51], using a VQGAN tok-
all tokens [5a − 5d] are visible when predicting any to-                                             enizer [12] with a 16,384 codebook size and 16× downsam-
ken in [6a − 6d]). This design enriches the local context                                            pling ratio. Models are trained on ImageNet-1K [10] for
for parallel prediction while maintaining the global autore-                                         300 epochs, with 384×384 images tokenized into 24×24
gressive property, ensuring compatibility with standard op-                                          sequences. We evaluate on the ImageNet validation set at
timizations like KV-cache.                                                                           256×256 resolution using FID [15] as the primary met-

## Page 6

Ours: sequential initial tokens + parallel distant tokens




                                         Naive parallel: all distant tokens in parallel without sequential initialization




                                                 Local parallel: parallel prediction of adjacent tokens




Figure 5. Qualitative comparison of parallel generation strategies. Top: Our method with sequential initial tokens followed by parallel
distant token prediction produces high-quality and coherent images. Middle: Direct parallel prediction without sequential initial tokens
leads to inconsistent global structures. Bottom: Parallel prediction of adjacent tokens results in distorted local patterns and broken details.
                      Type      Model                     #Para.    FID↓       IS↑     Precision↑      Recall↑     Steps    Time(s)↓
                                BigGAN [3]                112M       6.95     224.5        0.89           0.38       1         −
                      GAN       GigaGAN [20]              569M       3.45     225.5        0.84           0.61       1         −
                                StyleGan-XL [44]          166M       2.30     265.1        0.78           0.53       1        0.08
                                ADM [11]                  554M      10.94     101.0        0.69           0.63     250       44.68
                                CDM [17]                    −        4.88     158.7         −              −       8100       −
                    Diffusion
                                LDM-4 [42]                400M       3.60     247.7         −              −        250       −
                                DiT-XL/2 [37]             675M       2.27     278.2        0.83           0.57     250       11.97
                      Mask      MaskGIT [5]               227M       6.18     182.1        0.80           0.51       8        0.13
                      VAR       VAR-d30 [53]                2B       1.97     334.7        0.81           0.61      10        0.27
                      MAR       MAR [27]                  943M       1.55     303.7        0.81           0.62      64       28.24
                                VQGAN [12]                227M      18.65     80.4         0.78           0.26     256       5.05
                                VQGAN [12]                1.4B      15.78     74.3          −              −        256      5.05
                                VQGAN-re [12]             1.4B       5.20     280.3         −              −        256      6.38
                       AR       ViT-VQGAN [68]            1.7B       4.17     175.1         −              −       1024      >6.38
                                ViT-VQGAN-re [68]         1.7B       3.04     227.4         −              −       1024      >6.38
                                RQTran. [25]              3.8B       7.55     134.0         −              −        256      5.58
                                RQTran.-re [25]           3.8B       3.80     323.7         −              −        256      5.58
                                LlamaGen-L [51]           343M       3.07     256.1        0.83           0.52     576       12.58
                                LlamaGen-XL [51]          775M       2.62     244.1        0.80           0.57     576       18.66
                       AR
                                LlamaGen-XXL [51]         1.4B       2.34     253.9        0.80           0.59     576       24.91
                                LlamaGen-3B [51]          3.1B       2.18     263.3        0.81           0.58     576       12.41
                                PAR-L-4×                  343M       3.76     218.9        0.84           0.50     147        3.38
                                PAR-XL-4×                 775M       2.61     259.2        0.82           0.56     147        4.94
                                PAR-XXL-4×                1.4B       2.35     263.2        0.82           0.57     147        6.84
                       AR
                                PAR-3B-4×                 3.1B       2.29     255.5        0.82           0.58     147        3.46
                                PAR-XXL-16×                1.4B      3.02     270.6        0.81           0.56      51        2.28
                                PAR-3B-16×                 3.1B      2.88     262.5        0.82           0.56      51        1.31

Table 2. Class-conditional image generation on ImageNet 256×256 benchmark. “↓” or “↑” indicate lower or higher values are better.
“-re” means using rejection sampling. PAR-4× and PAR-16× means generating 4 and 16 tokens per step in parallel, respectively.

## Page 7

ric, complemented by IS and Precision/Recall [24]. We ex-       Type        Method               #Param   FVD↓    Steps   Time(s)
periment with model sizes from 343M to 3.1B parameters                      VideoFusion [31]      N/A     173       -        -
(Tab.1), reporting both generation steps and latency time.      Diffusion   Make-A-Video [45]     N/A     81.3      -        -
                                                                            HPDM-L [46]          725M     66.3      -        -
Video Generation. We evaluate on the UCF-101 [48]
                                                                            MAGVIT [70]          306M      76       -        -
dataset using MAGVIT-v2 tokenizer [71] reproduced by            Mask.
                                                                            MAGVIT-v2 [71]       840M      58       -        -
[41]. Each 17-frame video (128×128 resolution) is com-                      CogVideo [18]        9.4B     626       -       -
pressed by 8× spatially and 4× temporally into a 5×16×16                    TATS [13]            321M     332       -       -
                                                                AR
token sequence (1280 tokens per video). For fair compari-                   OmniTokenizer [64]   650M     191     5120    336.70
son, we implement both next-token prediction and our par-                   MAGVIT-v2-AR [71]    840M     109     1280      -
allel generation approach using the same architecture. The                  PAR-1×               792M      94.1   1280    43.30
                                                                AR          PAR-4×               792M      99.5   323     11.27
position of video codes is encoded via 3D positional embed-                 PAR-16×              792M     103.4    95     3.44
dings. Our reproduced MAGVIT-v2 tokenizer uses a 64K
visual vocabulary instead of the original 262K to facilitate   Table 3. Comparison of class-conditional video generation
                                                               methods on UCF-101 benchmark. FVD measures generation
model training. We use Fréchet Video Distance (FVD) [57]
                                                               quality, where lower values (↓) indicate better performance. PAR-
to evaluate generation quality.                                1× represents our token-by-token baseline, while PAR-4× and
    Detailed training configurations for both video and im-    PAR-16× indicate our parallel generation variants with different
age generation are provided in the supplementary material.     speedup ratios, achieving competitive FVD scores with signifi-
                                                               cantly reduced generation steps and wall-clock time.
4.2. Main Results
                                                               achieves strong performance with an FVD of 58 using
4.2.1. Image Generation                                        masked token prediction, while its autoregressive variant
Tab. 2 presents comprehensive comparisons of class-            MAGVIT-v2-AR obtains an FVD of 109 with 1280 gener-
conditional image generation with various state-of-the-art     ation steps. Our next-token-prediction baseline (PAR-1×)
methods, including GAN [3, 20, 44](one-shot generation),       achieves a competitive FVD of 94.1, demonstrating the ef-
Diffusion [11, 17, 37, 42] (iterative denoising), Mask [5]     fectiveness of our implementation. More importantly, our
(mask token prediction), VAR [53] (next-scale predic-          parallel generation variants significantly reduce both gener-
tion), MAR [27] (continuous mask token prediction), and        ation steps and wall-clock time while maintaining compa-
AR [12, 51, 68] (autoregressive generation). Our PAR           rable quality. Specifically, PAR-4× reduces the generation
achieves competitive performance while maintaining faster      steps from 1280 to 323 with minimal FVD increase (99.5
inference speed than most state-of-the-art models. Specifi-    vs. 94.1), achieving 3.8× speedup (11.27s vs. 43.30s). Fur-
cally, when comparing with representative models from dif-     ther parallelization with PAR-16× achieves 12.6× speedup
ferent categories, our method shows advantages. Compared       (3.44s vs. 43.30s) with 103.4 FVD, while reducing genera-
with the mask-based method MaskGIT [5], our method             tion steps to 95. Due to space limit, we provide visualiza-
achieves substantially better generation quality (FID 2.29     tion results of video generation in supplementary materials.
vs. 6.18) despite requiring more steps. For VAR [53], while
it achieves slightly better FID (1.97 vs. 2.29), our method    4.3. Ablation Study
maintains a simpler framework with fewer tokens per im-
age and preserves the pure autoregressive nature, making it    In this section, we conduct comprehensive ablation studies
more flexible for multi-modal integration.                     to investigate the effectiveness of our key design choices
    Compared to our baseline model LlamaGen [51], PAR          on the ImageNet 256×256 validation set (Tab. 4). Unless
achieves 3.9× reduction in generation steps (147 vs. 576)      specified, we use the PAR-XL model with parallel group
and 3.58× speedup in wall-clock time (3.46s vs. 12.41s)        size n=4 as default setting.
while maintaining comparable quality (FID 2.29 vs. 2.18).      Initial sequential token generation. We first evaluate the
With more aggressive parallelization, PAR-3B-16× further       importance of initial sequential token generation by com-
accelerates generation to 1.31s (9.5× speedup) with only       paring models with and without this phase in Tab. 4 (a).
0.7 FID degradation compared to the baseline, demonstrat-      Results show that initial sequential generation reduces FID
ing the effectiveness of our parallel generation strategy in   from 3.67 to 2.61, with only 3 additional steps (147 vs.
balancing efficiency and quality.                              144). We also visualize the comparison in Fig. 5. With-
                                                               out initial sequential generation (middle row), the generated
4.2.2. Video Generation                                        images exhibit inconsistent global structures, such as mis-
We evaluate our approach on the UCF-101 [48] dataset for       aligned dogs with duplicated body parts, as initial tokens
class-conditional video generation. Table 3 shows com-         are generated without awareness of each other. In contrast,
parisons with various state-of-the-art methods across dif-     our approach with initial sequential generation (top row)
ferent categories. Among recent works, MAGVIT-v2 [71]          produces more coherent and natural-looking images. The

## Page 8

FID↓          IS↑       steps↓                      1.31s vs. 12.41s).
                 w/o        3.67       221.36       144                        Impact of attention pattern. To enable effective paral-
                  w         2.61       259.17       147                        lel prediction while preserving rich context modeling, we
                                                                               study different attention patterns between parallel predicted
(a) Importance of initial sequential token generation. Sequential gener-       tokens. With n = 4 parallel tokens, enabling full attention
ation of initial tokens improves FID by 1.06 with negligible step increase.
                                                                               within groups reduces FID from 3.64 to 2.61 compared to
                   n       FID↓         IS↑       steps↓                       causal attention, as it allows each token to access complete
                    1      2.34        253.90      576                         context from previous groups. This supports our design of
                    4      2.35        263.24      147                         combining bi-directional attention within groups with au-
                   16      3.02        270.57       51                         toregressive attention between groups.
(b) Number of parallel predicted tokens (PAR-XXL). n=1 is the token-
                                                                               Impact of token ordering and prediction pattern. We
by-token baseline. n=4 reduces steps by 4× with similar FID (2.35 vs.          compare raster scan and our distant ordering under differ-
2.34), while n=16 reduces steps by 11.3× at the cost of 0.67 FID.              ent prediction settings. As shown in Tab. 4(d), while both
                 attn       FID↓          IS↑       steps↓                     achieve comparable quality in single-token prediction (FID
                                                                               2.62 vs. 2.64), their performance differs significantly with
                causal       3.64       228.08         147                     multi-token prediction - raster scan degrades severely (FID
                 full        2.61       259.17         147                     5.64) while our distant ordering maintains quality (FID
(c) Attention pattern between parallel tokens. Full attention allows           2.61). This indicates that the choice of parallel predicted
complete context access from previous parallel groups (vs. causal atten-       tokens is critical. When using raster scan, adjacent tokens
tion’s limited access), bringing 1.03 FID improvement.
                                                                               with strong dependencies are forced to generate simultane-
         order          pattern     FID↓         IS↑         steps↓            ously, leading to distorted local patterns as shown in Fig. 5
         raster         one         2.62        244.08         576             (bottom row). In contrast, our region-based distant ordering
         distant        one         2.64        262.72         576             groups weakly correlated tokens for parallel prediction, pre-
         raster         multi       5.64        265.46         147             serving both local details and global coherence (top row).
         distant        multi       2.61        259.17         147             Model scaling analysis. In Tab. 4(e), we study how our
                                                                               parallel prediction approach scales with model size. With
(d) Comparison of different scan orders under single-token and multi-
token prediction. Our region-based distant ordering shows similar per-         n = 4 parallel tokens, increasing model size from 343M to
formance with raster scan in single-token setting, but significantly outper-   3.1B parameters steadily improves generation quality (FID
forms in multi-token prediction (2.61 vs. 5.64 FID).                           decreases from 3.76 to 2.29). Comparing with sequential
                Params        FID↓         IS↑         steps                   generation baseline (LlamaGen) in Tab. 2, while smaller
                                                                               models show a noticeable quality gap (343M: FID 3.76
                 343M           3.76     218.92        147
                                                                               vs. 3.07), larger models achieve comparable performance
                 775M           2.61     259.17        147
                                                                               (775M: 2.61 vs. 2.62; 1.4B: 2.35 vs. 2.34) while reducing
                 1.4B           2.35     263.24        147
                                                                               generation steps from 576 to 147. This demonstrates that
                 3.1B           2.29     255.46        147
                                                                               increased model capacity helps mitigate the quality trade-
(e) Scaling of model size (4× parallel). Generation quality steadily im-       off from parallel prediction, suggesting stronger capability
proves with more parameters, from 343M (FID 3.76) to 3.1B (FID 2.29).
                                                                               in modeling joint distribution of parallel tokens.
Table 4. Ablation studies on image generation model designs.

results illustrate the importance of initial sequential token                  5. Conclusion
generation for establishing proper global structure.                           We propose PAR, a noval autoregressive visual generation
Number of parallel predicted tokens. The number of to-                         approach that enables efficient parallel generation while
kens predicted in parallel (n) controls the trade-off between                  preserving the advantages of autoregressive modeling. Our
efficiency and quality. As shown in Tab. 4(b), with n = 4                      key finding is that the feasibility of parallel generation de-
(M = 2), our approach reduces generation steps from 576                        pends on token dependencies - tokens with weak dependen-
to 147 while maintaining comparable quality (FID 2.35 vs.                      cies can be generated in parallel while strongly dependent
2.34). Further increasing to n = 16 (M = 4) achieves more                      tokens lead to inconsistent results. Based on this insight, our
aggressive parallelization with only 51 steps, at the cost of                  PAR organizes tokens based on their dependency strengths
slight quality degradation (FID increase of 0.67). This is                     rather than spatial proximity. The effectiveness of our ap-
consistent with our analysis that tokens from distant regions                  proach across different visual domains validates this strat-
have weaker dependencies and can be generated in parallel.                     egy for efficient autoregressive visual generation. We hope
As shown in Fig. 2, both PAR-4× and PAR-16× preserve vi-                       our work can inspire future research on visual generation
sual fidelity while achieving significant speedup (3.46s and                   and other sequence prediction tasks.

## Page 9

Acknowledgements                                                     [15] Martin Heusel, Hubert Ramsauer, Thomas Unterthiner,
                                                                          Bernhard Nessler, and Sepp Hochreiter. Gans trained by a
This work is partially supported by the National Nature Sci-              two time-scale update rule converge to a local nash equilib-
ence Foundation of China (No. 62402406). The authors                      rium. NeurIPS, 30, 2017. 5
would like to thank Peize Sun, Yi Jiang, Xian Liu and Yao            [16] Jonathan Ho and Tim Salimans. Classifier-free diffusion
Teng for helpful discussions on autoregressive models.                    guidance. In NIPS 2021 Workshop on Deep Generative Mod-
                                                                          els and Downstream Applications, 2021. 1
References                                                           [17] Jonathan Ho, Chitwan Saharia, William Chan, David J Fleet,
                                                                          Mohammad Norouzi, and Tim Salimans. Cascaded diffusion
 [1] Alexander A Alemi, Ian Fischer, Joshua V Dillon, and Kevin
                                                                          models for high fidelity image generation. The Journal of
     Murphy. Deep variational information bottleneck. arXiv
                                                                          Machine Learning Research, 23(1):2249–2281, 2022. 6, 7
     preprint arXiv:1612.00410, 2016. 5
                                                                     [18] Wenyi Hong, Ming Ding, Wendi Zheng, Xinghan Liu, and
 [2] Mohamed Ishmael Belghazi, Aristide Baratin, Sai Rajeswar,
                                                                          Jie Tang. Cogvideo: Large-scale pretraining for text-to-video
     Sherjil Ozair, Yoshua Bengio, Aaron Courville, and R Devon
                                                                          generation via transformers. In ICLR, 2022. 7
     Hjelm. Mine: mutual information neural estimation. arXiv
                                                                     [19] Edwin T Jaynes. Probability theory: The logic of science.
     preprint arXiv:1801.04062, 2018. 5
                                                                          Cambridge university press, 2003. 5
 [3] Andrew Brock, Jeff Donahue, and Karen Simonyan. Large
     scale gan training for high fidelity natural image synthesis.   [20] Minguk Kang, Jun-Yan Zhu, Richard Zhang, Jaesik Park,
     arXiv preprint arXiv:1809.11096, 2018. 6, 7                          Eli Shechtman, Sylvain Paris, and Taesung Park. Scaling up
                                                                          gans for text-to-image synthesis. In CVPR, pages 10124–
 [4] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Sub-
                                                                          10134, 2023. 6, 7
     biah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakan-
     tan, Pranav Shyam, Sastry, et al. Language models are few-      [21] Dan Kondratyuk, Lijun Yu, Xiuye Gu, José Lezama,
     shot learners. In NeurIPS, 2020. 1                                   Jonathan Huang, Rachel Hornung, Hartwig Adam, Hassan
 [5] Huiwen Chang, Han Zhang, Lu Jiang, Ce Liu, and                       Akbari, Yair Alon, Vighnesh Birodkar, et al. Videopoet: A
     William T. Freeman. Maskgit: Masked generative image                 large language model for zero-shot video generation. arXiv
     transformer. In CVPR, 2022. 1, 3, 6, 7                               preprint arXiv:2312.14125, 2023. 3
 [6] Charlie Chen, Sebastian Borgeaud, Geoffrey Irving, Jean-        [22] Siqi Kou, Lanxiang Hu, Zhezhi He, Zhijie Deng, and Hao
     Baptiste Lespiau, Laurent Sifre, and John Jumper. Acceler-           Zhang. Cllms: Consistency large language models. arXiv
     ating large language model decoding with speculative sam-            preprint arXiv:2403.00835, 2024. 1, 3
     pling. arXiv preprint arXiv:2302.01318, 2023. 1, 3              [23] Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng,
 [7] Liang Chen, Zekun Wang, Shuhuai Ren, Lei Li, Haozhe                  Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao
     Zhao, Yunshui Li, Zefan Cai, Hongcheng Guo, Lei Zhang,               Zhang, and Ion Stoica. Efficient memory management for
     Yizhe Xiong, et al. Next token prediction towards multi-             large language model serving with pagedattention. In Pro-
     modal intelligence: A comprehensive survey. arXiv preprint           ceedings of the ACM SIGOPS 29th Symposium on Operating
     arXiv:2412.18619, 2024. 1                                            Systems Principles, 2023. 1
 [8] Mark Chen, Alec Radford, Rewon Child, Jeffrey Wu, Hee-          [24] Tuomas Kynkäänniemi, Tero Karras, Samuli Laine, Jaakko
     woo Jun, David Luan, and Ilya Sutskever. Generative pre-             Lehtinen, and Timo Aila. Improved precision and recall met-
     training from pixels. In ICML, pages 1691–1703, 2020. 1              ric for assessing generative models. NeurIPS, 32, 2019. 7
 [9] Thomas M Cover. Elements of information theory. John            [25] Doyup Lee, Chiheon Kim, Saehoon Kim, Minsu Cho, and
     Wiley & Sons, 1999. 5                                                Wook-Shin Han. Autoregressive image generation using
[10] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li,               residual quantization. In CVPR, 2022. 1, 3, 6
     and Li Fei-Fei. Imagenet: A large-scale hierarchical image      [26] Yaniv Leviathan, Matan Kalman, and Yossi Matias. Fast
     database. In CVPR, 2009. 3, 5, 1, 2                                  inference from transformers via speculative decoding. In
[11] Prafulla Dhariwal and Alexander Nichol. Diffusion models             ICML, 2023. 1, 3
     beat gans on image synthesis. In NeurIPS, pages 8780–8794,      [27] Tianhong Li, Yonglong Tian, He Li, Mingyang Deng, and
     2021. 6, 7                                                           Kaiming He. Autoregressive image generation without vec-
[12] Patrick Esser, Robin Rombach, and Bjorn Ommer. Taming                tor quantization. arXiv preprint arXiv:2406.11838, 2024. 6,
     transformers for high-resolution image synthesis. In CVPR,           7
     pages 12873–12883, 2021. 1, 3, 5, 6, 7                          [28] Yuhui Li, Fangyun Wei, Chao Zhang, and Hongyang Zhang.
[13] Songwei Ge, Thomas Hayes, Harry Yang, Xi Yin, Guan                   Eagle: Speculative sampling requires rethinking feature un-
     Pang, David Jacobs, Jia-Bin Huang, and Devi Parikh.                  certainty. arXiv preprint arXiv:2401.15077, 2024. 1, 3
     Long video generation with time-agnostic vqgan and time-        [29] Dongyang Liu, Shitian Zhao, Le Zhuo, Weifeng Lin,
     sensitive transformer. In ECCV, pages 102–118, 2022. 7               Yu Qiao, Hongsheng Li, and Peng Gao. Lumina-mgpt:
[14] Tom Henighan, Jared Kaplan, Mor Katz, Mark Chen,                     Illuminate flexible photorealistic text-to-image generation
     Christopher Hesse, Jacob Jackson, Heewoo Jun, Tom B                  with multimodal generative pretraining. arXiv preprint
     Brown, Prafulla Dhariwal, Scott Gray, et al. Scaling laws            arXiv:2408.02657, 2024. 1
     for autoregressive generative modeling. arXiv preprint          [30] Ilya Loshchilov and Frank Hutter. Decoupled weight decay
     arXiv:2010.14701, 2020. 1                                            regularization. In ICLR, 2018. 1

## Page 10

[31] Zhengxiong Luo, Dayou Chen, Yingya Zhang, Yan Huang,            [47] Yang Song, Chenlin Meng, Renjie Liao, and Stefano Ermon.
     Liang Wang, Yujun Shen, Deli Zhao, Jingren Zhou, and                 Accelerating feedforward computation via parallel nonlinear
     Tieniu Tan. Videofusion: Decomposed diffusion mod-                   equation solving. In ICML, 2021. 1, 3
     els for high-quality video generation.        arXiv preprint    [48] Khurram Soomro, Amir Roshan Zamir, and Mubarak Shah.
     arXiv:2303.08320, 2023. 7                                            Ucf101: A dataset of 101 human actions classes from videos
[32] XuanLong Nguyen, Martin J Wainwright, and Michael I Jor-             in the wild. arXiv preprint arXiv:1212.0402, 2012. 3, 7, 1,
     dan. Estimating divergence functionals and the likelihood            2, 4
     ratio by convex risk minimization. IEEE Transactions on         [49] Mitchell Stern, Noam Shazeer, and Jakob Uszkoreit. Block-
     Information Theory, 56(11):5847–5861, 2010. 5                        wise parallel decoding for deep autoregressive models. Ad-
[33] Aaron van den Oord, Yazhe Li, and Oriol Vinyals. Repre-              vances in Neural Information Processing Systems, 31, 2018.
     sentation learning with contrastive predictive coding. arXiv         3
     preprint arXiv:1807.03748, 2018. 5                              [50] Jianlin Su, Murtadha Ahmed, Yu Lu, Shengfeng Pan, Wen
[34] OpenLM-Research.            Openllama 3b.           https :          Bo, and Yunfeng Liu. Roformer: Enhanced transformer with
     / / huggingface . co / openlm - research / open _                    rotary position embedding. Neurocomputing, 568:127063,
     llama_3b, 2023. 5                                                    2024. 5, 2
[35] Ziqi Pang, Tianyuan Zhang, Fujun Luan, Yunze Man, Hao           [51] Peize Sun, Yi Jiang, Shoufa Chen, Shilong Zhang, Bingyue
     Tan, Kai Zhang, William T. Freeman, and Yu-Xiong Wang.               Peng, Ping Luo, and Zehuan Yuan. Autoregressive model
     Randar: Decoder-only autoregressive visual generation in             beats diffusion: Llama for scalable image generation. arXiv
     random orders. arXiv preprint arXiv:2412.01827, 2024. 1              preprint arXiv:2406.06525, 2024. 1, 2, 5, 6, 7
[36] Niki Parmar, Ashish Vaswani, Jakob Uszkoreit, Lukasz            [52] Chameleon Team. Chameleon: Mixed-modal early-fusion
     Kaiser, Noam Shazeer, Alexander Ku, and Dustin Tran. Im-             foundation models. arXiv preprint arXiv:2405.09818, 2024.
     age transformer. In ICML, pages 4055–4064, 2018. 1                   1
[37] William Peebles and Saining Xie. Scalable diffusion models
                                                                     [53] Keyu Tian, Yi Jiang, Zehuan Yuan, Bingyue Peng, and Li-
     with transformers. In ICCV, pages 4195–4205, 2023. 6, 7
                                                                          wei Wang. Visual autoregressive modeling: Scalable im-
[38] Alec Radford, Karthik Narasimhan, Tim Salimans, Ilya                 age generation via next-scale prediction. arXiv preprint
     Sutskever, et al. Improving language understanding by gen-           arXiv:2404.02905, 2024. 1, 3, 6, 7
     erative pre-training. 2018. 1
                                                                     [54] Naftali Tishby and Noga Zaslavsky. Deep learning and the
[39] Alec Radford, Jeff Wu, Rewon Child, David Luan, Dario
                                                                          information bottleneck principle. In 2015 ieee information
     Amodei, and Ilya Sutskever. Language models are unsuper-
                                                                          theory workshop (itw), pages 1–5. IEEE, 2015. 5
     vised multitask learners. 2019. 1, 5
                                                                     [55] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier
[40] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray,
                                                                          Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste
     Chelsea Voss, Alec Radford, Mark Chen, and Ilya Sutskever.
                                                                          Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al.
     Zero-shot text-to-image generation. In ICML, pages 8821–
                                                                          Llama: Open and efficient foundation language models.
     8831, 2021. 1, 3
                                                                          arXiv preprint arXiv:2302.13971, 2023. 1, 5
[41] Shuhuai Ren, Shuming Ma, Xu Sun, and Furu Wei. Next
     block prediction: Video generation via semi-autoregressive      [56] Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert,
     modeling. arXiv preprint arXiv:2502.07737, 2025. 1, 7                Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov,
                                                                          Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al.
[42] Robin Rombach, Andreas Blattmann, Dominik Lorenz,
                                                                          Llama 2: Open foundation and fine-tuned chat models. arXiv
     Patrick Esser, and Björn Ommer. High-resolution image
                                                                          preprint arXiv:2307.09288, 2023. 1
     synthesis with latent diffusion models. In Proceedings of
     the IEEE/CVF conference on computer vision and pattern          [57] Thomas Unterthiner, Sjoerd Van Steenkiste, Karol Kurach,
     recognition, pages 10684–10695, 2022. 6, 7                           Raphael Marinier, Marcin Michalski, and Sylvain Gelly. To-
[43] Tim Salimans, Andrej Karpathy, Xi Chen, and Diederik P               wards accurate generative models of video: A new metric &
     Kingma. Pixelcnn++: Improving the pixelcnn with dis-                 challenges. arXiv preprint arXiv:1812.01717, 2018. 7
     cretized logistic mixture likelihood and other modifications.   [58] Aaron Van den Oord, Nal Kalchbrenner, Lasse Espeholt,
     arXiv preprint arXiv:1701.05517, 2017. 1, 3                          Oriol Vinyals, Alex Graves, et al. Conditional image gen-
[44] Axel Sauer, Katja Schwarz, and Andreas Geiger. Stylegan-             eration with pixelcnn decoders. In NeurIPS, 2016. 1, 3
     xl: Scaling stylegan to large diverse datasets. In ACM SIG-     [59] Aäron Van Den Oord, Nal Kalchbrenner, and Koray
     GRAPH 2022 conference proceedings, pages 1–10, 2022. 6,              Kavukcuoglu. Pixel recurrent neural networks. In ICML,
     7                                                                    2016. 1, 3
[45] Uriel Singer, Adam Polyak, Thomas Hayes, Xi Yin, Jie An,        [60] Aaron van den Oord, Oriol Vinyals, and koray kavukcuoglu.
     Songyang Zhang, Qiyuan Hu, Harry Yang, Oron Ashual,                  Neural discrete representation learning. In NeurIPS, 2017.
     Oran Gafni, et al. Make-a-video: Text-to-video generation            1, 3
     without text-video data. In ICLR, 2022. 7                       [61] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko-
[46] Ivan Skorokhodov, Willi Menapace, Aliaksandr Siarohin,               reit, Llion Jones, Aidan N Gomez, Ł ukasz Kaiser, and Illia
     and Sergey Tulyakov. Hierarchical patch diffusion models             Polosukhin. Attention is all you need. In NeurIPS, 2017. 1,
     for high-resolution video generation. In CVPR, 2024. 7               3

## Page 11

[62] Sergio Verdú. α-mutual information. In 2015 Information
     Theory and Applications Workshop (ITA), pages 1–6. IEEE,
     2015. 5
[63] Chunqi Wang, Ji Zhang, and Haiqing Chen.               Semi-
     autoregressive neural machine translation. arXiv preprint
     arXiv:1808.08583, 2018. 3
[64] Junke Wang, Yi Jiang, Zehuan Yuan, Binyue Peng, Zux-
     uan Wu, and Yu-Gang Jiang. Omnitokenizer: A joint
     image-video tokenizer for visual generation. arXiv preprint
     arXiv:2406.09399, 2024. 7
[65] Xinlong Wang, Xiaosong Zhang, Zhengxiong Luo, Quan
     Sun, Yufeng Cui, Jinsheng Wang, Fan Zhang, Yueze Wang,
     Zhen Li, Qiying Yu, et al. Emu3: Next-token prediction is
     all you need. arXiv preprint arXiv:2409.18869, 2024. 1
[66] Yuqing Wang, Tianwei Xiong, Daquan Zhou, Zhijie Lin,
     Yang Zhao, Bingyi Kang, Jiashi Feng, and Xihui Liu. Loong:
     Generating minute-level long videos with autoregressive lan-
     guage models. arXiv preprint arXiv:2410.02757, 2024. 3
[67] Wilson Yan, Yunzhi Zhang, Pieter Abbeel, and Aravind
     Srinivas. Videogpt: Video generation using vq-vae and trans-
     formers. arXiv preprint arXiv:2104.10157, 2021. 3
[68] Jiahui Yu, Xin Li, Jing Yu Koh, Han Zhang, Ruoming Pang,
     James Qin, Alexander Ku, Yuanzhong Xu, Jason Baldridge,
     and Yonghui Wu. Vector-quantized image modeling with
     improved vqgan. arXiv preprint arXiv:2110.04627, 2021. 6,
     7
[69] Jiahui Yu, Yuanzhong Xu, Jing Yu Koh, Thang Luong, Gun-
     jan Baid, Zirui Wang, Vijay Vasudevan, Alexander Ku, Yin-
     fei Yang, Burcu Karagol Ayan, et al. Scaling autoregres-
     sive models for content-rich text-to-image generation. arXiv
     preprint arXiv:2206.10789, 2022. 1, 3
[70] Lijun Yu, Yong Cheng, Kihyuk Sohn, José Lezama, Han
     Zhang, Huiwen Chang, Alexander G Hauptmann, Ming-
     Hsuan Yang, Yuan Hao, Irfan Essa, et al. Magvit: Masked
     generative video transformer. In CVPR, 2023. 7
[71] Lijun Yu, José Lezama, Nitesh B Gundavarapu, Luca Ver-
     sari, Kihyuk Sohn, David Minnen, Yong Cheng, Agrim
     Gupta, Xiuye Gu, Alexander G Hauptmann, et al. Language
     model beats diffusion–tokenizer is key to visual generation.
     In ICLR, 2024. 1, 3, 7

## Page 12

Parallelized Autoregressive Visual Generation
                                             Supplementary Material
Appendix                                                       els on the UCF-101 [48] training set, which contains 9.5K
                                                               training videos spanning 101 action categories. Videos are
The supplementary material includes the following addi-        processed as 8fps random clips and tokenized by our reim-
tional information:                                            plementation of MAGVIT-v2 [71] (as their code is not pub-
• Sec. A provides more implementation details for PAR.
                                                               licly available), achieving a reconstruction FVD score of
• Sec. B demonstrates the compatibility of our approach        32 on UCF-101. For inference, we use classifier-free guid-
   with typical LLM engineering optimizations.                 ance [16] with top-k sampling to improve generation qual-
• Sec. C provides more visualization results, including        ity. The detailed training and sampling hyper-parameters
   zero-shot high-resolution generation and long-range de-     are listed in Tab. 6.
   pendency examples.
• Sec. D provides the analysis of visual token dependen-        config                         value
   cies.                                                                          training hyper-params
                                                                optimizer                      AdamW [30]
A. Implementation details for PAR                               learning rate                  1e-4
Image Generation. For image generation, we train our            weight decay                   5e-2
models on the ImageNet-1K [10] training set, consisting         optimizer momentum             (0.9, 0.95)
of 1,281,167 images across 1,000 object classes. Follow-        batch size                     256
ing the setting in LlamaGen [51], we pre-tokenize the entire    learning rate schedule         cosine decay
training set using their VQGAN [12] tokenizer and enhance       ending learning rate           0
data diversity through ten-crop transformation. For infer-      total epochs                   3000
ence, we adopt classifier-free guidance [16] to improve gen-    warmup epochs                  150
eration quality. The detailed training and sampling hyper-      precision                      bfloat16
parameters are listed in Tab. 5.                                max grad norm                  1.0
                                                                dropout rate                   0.1
 config                         value                           attn dropout rate              0.1
                   training hyper-params                        class label dropout rate       0.1
 optimizer                      AdamW [30]                                       sampling hyper-params
 learning rate                  1e-4(L,XL)/2e-                  temperature                    1.0
                                4(XXL,3B)                       guidance scale                 1.15
 weight decay                   5e-2                            top-k                          8000
 optimizer momentum             (0.9, 0.95)
 batch size                     256(L,XL)/ 512(XXL,3B)          Table 6. Detailed Hyper-parameters for Video Generation.
 learning rate schedule         cosine decay
 ending learning rate           0
 total epochs                   300                            B. Compatibility with Typical LLM Engineer-
 warmup epochs                  15                                 ing Optimizations
 precision                      bfloat16
 max grad norm                  1.0                            We investigate whether our algorithmic parallel genera-
 dropout rate                   0.1                            tion approach can complement typical engineering opti-
 attn dropout rate              0.1                            mizations used in LLM inference. All experiments were
 class label dropout rate       0.1                            conducted on a single NVIDIA A100 GPU with batch
                  sampling hyper-params                        size 1, generating 384×384 resolution images. For sim-
 temperature                    1.0                            plicity, we only implemented PyTorch’s compile feature
 guidance scale                 1.60 (L) / 1.50 (XL) /         (leveraging CUDA graph optimization) in our PAR model.
                                1.435 (XXL) / 1.345 (3B)       As a comparison point, we tested LlamaGen [51] with
                                                               vLLM [23] optimizations, which includes both page atten-
 Table 5. Detailed Hyper-parameters for Image Generation.      tion and CUDA graph optimizations.
                                                                  As shown in Tab. 7, our algorithmic improvements and
Video Generation. For video generation, we train our mod-      engineering optimizations are orthogonal and provide com-

## Page 13

Model              Resolution     Optimization      Latency
 LlamaGen-3B            384             none         12.41s
 LlamaGen-3B            384            vLLM           4.12s
 PAR-3B-4x              384             none          3.46s
 PAR-3B-4x              384           compile         1.15s
 PAR-3B-16x             384           compile         0.43s
Table 7. Compatibility with LLM engineering optimizations.
Even with just PyTorch compile optimization, our PAR approach
achieves substantial speedups compared to LlamaGen with more
comprehensive vLLM optimizations.                                  Figure 7. Long-range dependency handling. Our method suc-
                                                                   cessfully maintains consistency between distant but strongly re-
                                                                   lated elements (deer antlers, vehicle wheels), even when generat-
                                                                   ing tokens from different spatial regions in parallel.


                                                                   ically have weaker dependencies, certain visual elements
                                                                   exhibit strong long-range dependencies. Fig. 7 showcases
                                                                   our model’s ability to maintain consistency between distant
                                                                   but strongly dependent visual elements, such as symmetric
                                                                   features (deer antlers, vehicle wheels) and coherent struc-
                                                                   tures across the image.
                                                                   Addtional Image Generation Visualization. In Fig.8
Figure 6. Zero-shot generation at 512×512 resolution. Our          and Fig.9, we provide additional visualization results of
model successfully generates coherent high-resolution images de-   PAR-4× and PAR-16× image generation on ImageNet [10]
spite being trained at 384×384 resolution.                         dataset, respectively.
                                                                   Addtional Video Generation Visualization. In Fig.10, we
plementary benefits. Even without any engineering opti-            provide the visualization results of video generation using
mization, PAR-3B-4x (3.46s) outperforms LlamaGen-3B                our model on the UCF-101[48] dataset. The results are sam-
with comprehensive vLLM optimizations (4.12s). When                pled from 128×128 resolution videos with 17 frames. As
implementing just the simple CUDA graph optimization               shown in the figure, even with 16× parallelization (PAR-
through PyTorch compile, PAR-3B-4x achieves 1.15s la-              16×), our method shows no obvious quality degradation
tency, a 3.6× improvement over optimized LlamaGen. With            compared to single-token prediction (PAR-1×), producing
more aggressive parallelization, PAR-3B-16x with com-              smooth motion and stable backgrounds across frames.
pile further reduces latency to 0.43s, demonstrating our
approach’s flexibility in speed-quality trade-offs. These          D. Analysis of Visual Token Dependencies
results confirm that algorithm-level optimizations (reduc-
ing sequential steps) and engineering-level optimizations          In Sec.3.1, we demonstrated through pilot studies that par-
(improving computational efficiency) are orthogonal ap-            allel generation of adjacent tokens leads to quality degrada-
proaches that, when combined, maximize generation effi-            tion due to strong dependencies, while tokens from distant
ciency beyond what either can achieve alone.                       regions can be generated simultaneously. In this section,
                                                                   we provide a theoretical perspective of conditional entropy
C. More Visualization Results                                      to explain this observation and our design. We use condi-
                                                                   tional entropy to measure the token dependencies quantita-
Zero-shot Generation on Higher Resolutions. Fig. 6                 tively - lower conditional entropy between tokens indicates
demonstrates our model’s capability for zero-shot genera-          stronger dependency, while higher conditional entropy sug-
tion at higher resolutions (512×512) using Rotary Position         gests weaker dependency and thus potential for parallel gen-
Embedding [50]. Despite being trained on 384×384 images,           eration. We further validate our PAR design from the per-
our approach effectively maintains coherent global struc-          spective of conditional entropy - In AR-based generation,
tures and detailed local patterns in higher resolution gener-      each step predicts a conditional distribution of the next to-
ation. This shows the flexibility of our parallel generation       kens given all previous tokens. Higher conditional entropy
framework and its compatibility with positional encoding           indicates higher difficulty for the model to predict the next
methods that support resolution extrapolation.                     tokens. In this section, we first introduce the estimation of
Long-range Dependency Handling While our approach                  conditional entropy in Sec.D.1, and then validate our pro-
leverages the observation that spatially distant tokens typ-       posed approach by analyzing the relationship between to-

## Page 14

Figure 8. Additional image generation results of PAR-4× across different ImageNet [10] categories.




Figure 9. Additional image generation results of PAR-16× across different ImageNet [10] categories.

## Page 15

PAR-1x




                                                           PAR-4x




                                                            PAR-16x

Figure 10. Video generation results on UCF-101 [48]. Each row shows sampled frames from a 17-frame sequence at 128×128 resolution,
generated by PAR-1×, PAR-4×, and PAR-16× respectively across different action categories.

## Page 16

ken dependencies and spatial distances in Sec. D.2.
D.1. Conditional Entropy Estimation
Given a visual token sequence {v1 , v2 , ..., vn }, our goal is to
estimate the conditional entropy H(vk |{vj }j<k ) where the
token feature vi ∈ Rd and {vj }j<k is the set of (all) visual                                                                                                              Figure 11. Visualization of token conditional entropy maps. Each
tokens that precede vk in the sequence. This conditional                                                                                                                   map shows the conditional entropy of all tokens when conditioned
entropy measures the uncertainty of the current token vk                                                                                                                   on a reference token (blue square). Darker red indicates lower con-
given the previously occurring visual tokens, thereby char-                                                                                                                ditional entropy and thus stronger dependency with the reference
acterizing the dependency between vk and the set {vj }j<k .                                                                                                                token. The visualization shows that tokens exhibit strong depen-
                                                                                                                                                                           dencies with their spatial neighbors and weak dependencies
It is important to emphasize that we do not require the ex-
                                                                                                                                                                           with distant regions.
act value of H(vk |{vj }j<k ). Instead, we aim to reflect the
trends in H(vk |{vj }j<k ) under different scenarios, such as
given different sets of {vj }j<k and considering different po-                                                                                                             Algorithm 1 Conditional Entropy Estimation
sitions of vk given the same set of {vj }j<k .                                                                                                                             Input:
    In particular, we characterize the relationship between                                                                                                                 1: m: number of data points
the token vk and the previous ones as the following model                                                                                                                   2: {vi,1 , vi,2 , ..., vi,n }m
                                                                                                                                                                                                         i=1 : visual token sequences, where

                                                                \label {eq:model} v_{k} = f(\{v_j\}_{j < k}) + \boldsymbol {\epsilon }_k                             (4)       each vi,j ∈ Rd
                                                                                                                                                                            3: k: index of the target token
where vk is the next token we focus on and {vj }j<k is the                                                                                                                  4: fθ : parameterized model
conditioning token(s), f (·) is a deterministic function, and                                                                                                              Output: Estimated conditional entropy Ĥ(vk |{vj }j<k )
ϵk is the random additive error term. Then the conditional                                                                                                                  5: Initialize empty lists X and Y
entropy H(vk |{vj }j<k ) satisfies                                                                                                                                          6: for i = 1 to m do

       H(v_{k}|\{v_j\}_{j < k}) &= H(f(\{v_j\}_{j < k}) + \boldsymbol {\epsilon }_k|\{v_j\}_{j < k}) \notag \\ &=H(\boldsymbol {\epsilon }_k|\{v_j\}_{j < k}),              7:      Xi ← {vi,j }j<k
                                                                                                                                                                            8:      Yi ← vi,k
                                                                                                                                                                     (5)    9:      Append (Xi , Yi ) to (X , Y)
where the second equation holds since f (·) is a determinis-                                                                                                               10: end for
tic function. However, exactly calculating H(ϵk |{vj }j<k )                                                                                                                11: Train a model fθ to estimate Y given X using (X , Y)
is intractable as we cannot access the entire data distribu-                                                                                                               12: Initialize empty list E for residuals
tion. To this end, inspired by prior research on bounding                                                                                                                  13: for (X, Y ) in (X , Y) do
techniques for entropy and mutual information estimation                                                                                                                   14:      Ypred ← fθ (X)
[1, 2, 32, 33, 54, 62], we seek their upper bound as a proxy                                                                                                               15:      ϵk ← Y − Ypred
for showing the trends of the conditional entropy for differ-                                                                                                              16:      Append ϵk to Ek
ent tokens. In particular, we have                                                                                                                                         17: end for
                                                                                                                                                                           18: Compute residual covariance matrix Σ̂ of Ek
     \label {eq:closed-form} H(\boldsymbol {\epsilon }_k|\{v_j\}_{j < k})\le H(\boldsymbol {\epsilon }_k)\le \frac {1}{2}\log ((2\pi e)^d|\boldsymbol {\Sigma }|),   (6)   19: Ĥ(vk |{vj }j<k ) ← 12 log((2πe)d |Σ̂|)
                                                                                                                                                                           20: return Ĥ(vk |{vj }j<k )
where Σ denotes the covariance matrix of ϵk . Notably, the
first inequality naturally holds and the second inequality fol-
lows from the maximum entropy theory [9, 19], which is
achievable when ϵk follows a Gaussian distribution.                                                                                                                        encoder, followed by vector quantization to obtain continu-
    Based on Eq. 6, we can estimate the trend of conditional                                                                                                               ous features from the codebook.
entropy changes by calculating the determinant of the resid-                                                                                                                  We first analyze the dependencies between tokens at dif-
ual covariance matrix, i.e., |Σ|. In order to obtain the addi-                                                                                                             ferent positions. For each position j in the feature map,
tive errors ϵ, we consider training a parameterized model                                                                                                                  we calculate the conditional entropy H(vi |vj ) where i ̸= j,
fθ (·) to get the function f and characterize ϵ as the residual                                                                                                            given the token vj at the j-th position and considering all to-
errors. The detailed algorithm is provided in Algorithm 1.                                                                                                                 kens vi at other positions. It should be noted that Algorithm
                                                                                                                                                                           1 is not limited to H(vk |{vj }j<k ) where the given visual
D.2. Entropy Analysis on ImageNet Data and PAR                                                                                                                             tokens {vj } must satisfy j < k. This is because any given
Based on the conditional entropy estimation method intro-                                                                                                                  tokens vj and vi can be considered to satisfy Eq. 4, mak-
duced above, we conduct experiments on ImageNet to an-                                                                                                                     ing the proposed method applicable in calculating H(vi |vj ).
alyze token dependencies and validate our parallel genera-                                                                                                                 Fig. 11 presents the experimental results. We observe that
tion strategy. We randomly sample 10,000 images from Im-                                                                                                                   given different token positions vi , the adjacent tokens typ-
ageNet [10] and extract their features using VQGAN [12]                                                                                                                    ically exhibit lower conditional entropy (shown in redder

## Page 17

multi-token order                 single-token order            difference of entropy                (r)
              1    5a 6a 7a     2    5b 6b 7b   1    5   9   13   2    6   10 14
                                                                                                           ticular, let vk be the token at position k in region r, we de-
                                                                                                                  seq        par                                        (r)
              8a                8b              17                18
                                                                                                           fine Vk,r  and Vk,r   by the sets of the previous tokens of vk
 our order                                                                                                 for sequential and parallel generations (see Fig. 12(a)(b)).
              3    5c   6c 7b   4    5d 6d 7b   3    7   11 15    4    8   12 16

              8c                8d              19                20
                                                                                                           Then the conditional entropy of the sequential generation
                                                                                                           (single-token) and parallel generation (multi-token) are de-
                                                                                                                          (r) seq              (r) par
                            （a)                              （b)                            （c)            fined as H(vk |Vk,r     ) and H(vk |Vk,r    ). We characterize
              1    2    3   4   5a 5b 5c 5d     1    2   3   4    5    6   7   8
                                                                                                           the entropy increase caused by the parallel generation, i.e.,
              6a 6b 6c 6d 7a 7b 7c 7d           9    10 11 12 13 14 15 16
              8a 8b 8c 8d                       17 18 19 20
raster scan

                                                                                                                            \label {eq:diff_entropy_ourorder} H(v_k^{(r)}|\mathcal V_{k,r}^{\mathrm {par}})-H(v_k^{(r)}|\mathcal V_{k,r}^{\mathrm {seq}}).   (7)

                                                                                                              As a comparison, we also consider the raster scan order,
                            （d)                              （e)                            （f)
                                                                                                           where the tokens are exactly arranged based on their posi-
Figure 12. Conditional entropy differences between parallel                                                tions, denoted as v1 , v2 , . . .. In this setting, given the current
and sequential generation in different orders. (a)(d) show par-                                            token vk , we define Vkseq and Vkpar by the sets of the previ-
allel (4 tokens) generation strategies and (b)(e) show sequential                                          ous tokens of vk for sequential and parallel generations (see
generation strategies for our proposed order and raster scan or-                                           Fig. 12(d)(e)). Then, we will also characterize the entropy
der respectively. Numbers indicate generation step in each order.                                          increase caused by the parallel generation in the raster scan
(c)(f) visualize the conditional entropy increase when switching                                           order, i.e.,
from sequential to parallel generation for each order, where darker
red indicates larger entropy increase and thus higher prediction                                                                  \label {eq:diff_entropy_raster} H(v_k|\mathcal V_{k}^{\mathrm {par}})-H(v_k|\mathcal V_{k}^{\mathrm {seq}}).               (8)
difficulty. Both orders generate the first four tokens sequentially
(shown as white regions in entropy maps). Our proposed order that                                          The numerical results of (7) and (8) are presented in
generates tokens from different spatial blocks in parallel shows                                           Fig. 12(c) and (f). It can be seen that both orderings main-
smaller entropy increases compared to raster scan order that gen-                                          tain identical conditional entropy for the first four tokens
erates consecutive tokens simultaneously, indicating parallel gen-
                                                                                                           due to the sequential generation. For subsequent tokens,
eration across spatial blocks introduces less prediction difficulty
                                                                                                           our proposed order leads to significantly smaller conditional
than generating adjacent tokens simultaneously.
                                                                                                           entropy increases compared to the raster scan order. This
                                                                                                           indicates that when switching from sequential to parallel
colors). This indicates that the dependencies between adja-                                                generation, generating tokens from different spatial blocks
cent tokens are stronger compared to the dependencies be-                                                  introduces less prediction difficulty than generating consec-
tween tokens that are farther apart in position. This obser-                                               utive tokens in raster scan order. The result quantitatively
vation aligns with the spatial locality in visual data, where                                              validates our design.
nearby regions have stronger correlations than distant ones.
    Next, we analyze how different token ordering strategies
affect the difficulty of parallel generation in Fig. 12. To sim-
ulate the prediction difficulty during generation, we com-
pute each token's conditional entropy given all its previous
tokens - higher conditional entropy indicates more uncer-
tainty and thus higher prediction difficulty at that position.
By comparing the conditional entropy difference between
sequential (one token at a time) and parallel generation (pre-
dicting multiple tokens simultaneously), we can quantify
the increased difficulty introduced by parallel generation at
each position. We conduct experiments with 4-token paral-
lel prediction under two ordering strategies: our proposed
generation order that first generates the initial four tokens
sequentially to establish global structure, then generates to-
kens from different spatial blocks in parallel, and the raster
scan ordering that directly predicts consecutive tokens si-
multaneously after the initial four tokens.
    For our proposed order, we aim to characterize the en-
tropy increase caused by the parallel generation, when com-
pared to the entirely sequential generation methods. In par-
