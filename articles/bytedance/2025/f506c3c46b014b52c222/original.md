# Elucidating the Design Space of Multimodal Protein Language Models

Source: https://arxiv.org/pdf/2504.11454

## Page 1

Elucidating the Design Space of Multimodal Protein Language Models


                                                 Cheng-Yen Hsieh * ‡ ♡ Xinyou Wang * ♢ ♡ Daiheng Zhang † 2 ♡ Dongyu Xue ♡ Fei Ye ♡ Shujian Huang ♢
                                                                                 Zaixiang Zheng ‡ ♡ Quanquan Gu ♡


                                                                     Abstract                                    Jumper et al., 2021)) that fail to capture the interplay be-
                                                  Multimodal protein language models (PLMs) in-                  tween them. This limitation hinders the ability to jointly
                                                  tegrate sequence and token-based structural in-                model, understand, and generate proteins in a unified frame-




arXiv:2504.11454v3 [cs.LG] 12 Jun 2025
                                                  formation, serving as a powerful foundation for                work, which is essential for tasks like protein design, folding,
                                                  protein modeling, generation, and design. How-                 and functional annotation (Lee et al., 2022b; Senior et al.,
                                                  ever, the reliance on tokenizing 3D structures into            2020; Lees et al., 2011).
                                                  discrete tokens causes substantial loss of fidelity            Recent efforts in multimodal protein language models such
                                                  about fine-grained structural details and corre-               as ESM3 (Hayes et al., 2024) and DPLM-2 (Wang et al.,
                                                  lations. In this paper, we systematically eluci-               2024a) have demonstrated the potential of integrating se-
                                                  date the design space of multimodal PLMs to                    quence and structure within a single language model as
                                                  overcome their limitations. We identify tokeniza-              a unified generative framework. In particular, DPLM-2
                                                  tion loss and inaccurate structure token predic-               is a mulitmodal extension of diffusion protein language
                                                  tions by the PLMs as major bottlenecks. To ad-                 model (DPLM, Wang et al., 2024b) with discrete diffusion
                                                  dress these, our proposed design space covers                  framework (Austin et al., 2021), which naturally aligns with
                                                  improved generative modeling, structure-aware                  the discrete nature of protein sequences, enabling it to bene-
                                                  architectures and representation learning, and data            fit from large-scale pre-training on sequence databases—a
                                                  exploration. Our advancements approach finer-                  crucial factor for accurate structure prediction (Lin et al.,
                                                  grained supervision, demonstrating that token-                 2022). Beyond sequence modeling, DPLM-2 extends its
                                                  based multimodal PLMs can achieve robust struc-                capabilities by tokenizing 3D coordinates into discrete to-
                                                  tural modeling. The effective design methods                   kens, thereby enabling direct language modeling of both
                                                  dramatically improve the structure generation di-              modalities, hence comprehension and generation of them.
                                                  versity, and notably, folding abilities of our 650M            Despite the success, the structure tokenization process intro-
                                                  model by reducing the RMSD from 5.52 to 2.36                   duces structural information loss—obscuring fine-grained
                                                  on PDB testset, even outperforming 3B baselines                geometric relationships critical for accurate protein model-
                                                  and on par with the specialized folding models.                ing. Consequently, even such state-of-the-art multimodal
                                                  Project page and code: bytedance.github.                       PLMs struggle to generate biologically plausible structures
                                                  io/dplm/dplm-2.1.                                              for complex tasks like structure folding (Lin et al., 2022)
                                                                                                                 or motif scaffolding (Watson et al., 2023; Yim et al., 2024),
                                                                                                                 where precise structural correlations are crucial. The loss
                                         1       Introduction
                                                                                                                 of nuanced variations due to tokenization also degrades the
                                         Proteins are the molecular machinery of life, encoded                   structure diversity in unconditional generation.
                                         by amino acid sequences that fold into intricate three-
                                                                                                                 In this paper, we systematically explore the key pitfalls
                                         dimensional structures to perform their biological functions.
                                                                                                                 and the design space of token-based multimodal protein
                                         Existing approaches often treat sequence and structure as
                                                                                                                 language models to bridge their limitations on structural
                                         separate modalities, relying on disjoint models (e.g., ESM
                                                                                                                 modeling. In addition to the structural information loss
                                         for sequences and AlphaFold for structures (Lin et al., 2023;
                                                                                                                 from tokenization, we identify the primary challenges as
                                             Equal contribution † Core Contributor ‡ Project Lead ♢ School
                                             *                                                                   the inaccuracies in language model’s capability in structure
                                         of Computer Science, Nanjing University 2 Dept. of ECE, Rutgers         (tokens) prediction, which could not be simply resolved
                                         University ♡ ByteDance Seed (this work was done during Xinyou           by improving the reconstruction accuracy. We find that
                                         Wang and Daiheng Zhang’s internship at ByteDance Seed). Corre-          index-based structure tokens as supervised labels ignore
                                         spondence to: Quanquan Gu <quanquan.gu@bytedance.com>.
                                                                                                                 correlations between semantically similar structure tokens,
                                         Proceedings of the 42 nd International Conference on Machine            making the learning process particularly challenging.
                                         Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025             In response, we build upon DPLM-2 to advance the design
                                         by the author(s).

                                                                                                             1

## Page 2

Elucidating the Design Space of Multimodal Protein Language Models

space spanning improved generative modeling, structure-               guage models. The latter is our main focus in this paper,
aware architectures, representation learning, and data ex-            and we will elaborate on this as follows.
ploration (ref. Table 12). We achieve a finer-grained su-             2.1 Multimodal generative learning for proteins with
pervision through bitwise discrete modeling and a hybrid                     language models and structure tokenization
approach for data-space modeling. While these methods
                                                                      Language models (LMs), parameterized by large-scale
effectively guide the design of supervision targets, language
                                                                      Transformers (Vaswani et al., 2017) have become the de
model-based architectures still lack geometric inductive
                                                                      facto choice dominating different domains with scalable
biases and structural learning objective. To mitigate this,
                                                                      and performing expressiveness (OpenAI, 2023). Among
we introduce geometry-aware modules and representation
                                                                      them, protein LMs have been serving as one of the AI foun-
alignment techniques to refine the modeling of higher-order
                                                                      dation for protein sequence learning (Rives et al., 2019; Lin
relationship between residues, which is essential as evi-
                                                                      et al., 2022) and generation (Nijkamp et al., 2022; Hayes
denced in protein folding (Jumper et al., 2021). As existing
                                                                      et al., 2024).
multimodal PLMs are often trained solely on single-chain
proteins, we explore the effects of multi-chain proteins (mul-        DPLM. Diffusion protein language model (DPLM, Wang
timer), which introduces richer structural interactions cru-          et al., 2024b), in particular, shows excelling performance
cial for robust modeling.                                             in both generation and representation learning of protein
                                                                      sequences, and even structures thanks to its recent multi-
We summarize our main contributions as follows:
                                                                      modal extension DPLM-2 (Wang et al., 2024a). The family
   • We conduct a comprehensive study revealing key pit-              of DPLMs grounded in absorbing discrete diffusion frame-
      falls in structure token-based multimodal protein lan-          work (Austin et al., 2021; Zheng et al., 2023a), which is char-
      guage models, and systematically elucidate their design         acterized by a forward and backward Markov process. Let
      space for robust structural modeling.                           Cat(x; p) be a categorical distribution on protein sequence
   • Utilizing improved approaches such as bit-wise dis-              y parameterized by a vector p on (|V| − 1)-dimensional
      crete modeling offers finer-grained supervision, signifi-       probability simplex. The forward process of discrete diffu-
      cantly improving structure generative capability.               sion defines a Markov process governed by the transition ker-
   • Introducing representation-level learning and architec-          nel q(x(t) |x(t−1) ) = Cat x(t) ; βt x(t−1) + (1 − βt )qnoise
                                                                                                                                    
      tural innovations infuses geometric inductive biases            that gradually perturb the data x ∼ q(x) into a station-
      and effectively refines generation diversity.                   ary distribution x(T ) ∼ qnoise . The learned backward pro-
   • We find that multimer and monomer modeling are                   cess pθ (x(t−1) |x(t) ) reversely denoises the x(T ) towards
      deeply interconnected and leveraging multimer data              the data distribution x, which is typically optimized by the
      advances the structural modeling for both single and            variational bound of the log-likelihood (Ho et al., 2020).
      multi-chain proteins.                                           The learning objective of absorbing diffusion can be sim-
   • Our design methods allow multimodal PLMs to                      plified into weighted cross-entropiess, resembling masked
      achieve robust structural understanding, improving the          language modeling at arbitrary noise levels:
      folding RMSD from 5.52 to 2.36 on the PDB date
                                                                         Jt = Eq(x) − KL q(x(t−1) |x(t) , x)∥pθ (x(t−1) |x(t) )
                                                                                                                                
      dataset, outperforming 3B folding baselines with only
      650M parameters.                                                               h                                      i
                                                                              = Eq(x) λ(t) 1≤i≤L bi (t) · log pθ (xi |x(t) ) ,
                                                                                           P
2   Revisiting Multimodal Protein Language
    Models: Capabilities & Constraints                                where λ(t) is a weighting coefficient induced from the spe-
The aim of generative protein modeling is to estimate the             cific noising schedule. For inference, DPLM is able to gener-
underlying distribution prot ∼ q(prot) of all associated              ate amino acid sequences by the reverse iterative denoising
moralities of the protein data by learning a probabilistic            process in a mask-predict manner, which starts from an all-
model pθ (prot). Here prot = (r1 , r2 , . . . , rL ) denotes a        mask sequence and iterates towards a synthesized sequence.
protein with L residues, where each residue ri = (si , xi )           At time t, it first generates x̃(0) from pθ (·|x(t) ), then a less
is represented by two major modalities, i.e., si ∈ {0, 1}|S|          noisy x(t−1) is sampled by q(·|x(t) , x(0) = x̃(0) ).
is a categorical variable for its amino acid type in S =              DPLM-2: A multimodal extension of DPLM. To facilitate
{1, ..., 20}, and xi ∈ RNatoms ×3 is the real-value Cartesian         structure learning in language models, DPLM-2 (Wang
coordinates of its residue atoms (we only consider backbone           et al., 2024a) extends DPLM by introducing a token-based
atoms herein, i.e., [N, Cα , C, O] with Natoms = 4). Namely,          latent representation for protein structure. This is achieved
pθ (s, x) = pθ (s1 , s2 , . . . , sL , x1 , x2 , . . . , xL ).        via a two-stage approach: (1) a structure tokenizer firstly
Mutlimodal generative approaches that jointly models struc-           learns to convert x ∈ RL×Nbackb ×3 , the 3D coordinates of the
ture and sequence can be mainly categorized into two                  protein backbone into a discrete structure token sequence,
paradigms, i.e., structure-centered diffusion/flow-based              denoted as z = (z1 , z2 , . . . , zL ) ∈ {0...|Z|}L , where each
models (Campbell et al., 2024b) or sequence-centered lan-             token zi represents a local structural element of the i-th

                                                                  2

## Page 3

Elucidating the Design Space of Multimodal Protein Language Models

 A Multimodal PLMs w/ structure tokenization                                                                         B Improved structure prediction for DPLM-2
 (A1) structure tokenizer                                                                                            (B1) learning to recover quantization residuals                                                  (B2) bit-wise modeling of structure tokens
 tokenization converts structure into (latent) struct tokens
                                                                                                                                                     struct. decoder                                                                             struct. decoder
                    continuous                                        discrete                                       r = zcont − zquant
                   struct tokens                                   struct tokens
                                                                                                                                                                                                                        z̄quant ∈ ℝL×d                                     bit-wise binary
                                                             bits-based            index-based
                                                                                                                                                                                     z̄cont = z̄quant + r̄                                                                 cross-entropy
                  zcont ∈ ℝL×d                    zquant ∈{−1, + 1}L×d ⇔ zindex ∈ ℤL                                    residual                 ⨁      ⨁       ⨁       ⨁     ⨁
                                                                                                                        diffusion                                                   z̄index                                                                      DPLM-2
                                                              +1   -1   -1   +1
                                                                                     0052
                         +2.1 -1.5 -3.2 +0.7


                                                bit-wise
    struct    encode                            quantize                              1256
                                                                                                 decode                                                                       DPLM-2
                              ⋯                                    ⋯                 0007
                                                                                                            struct                                                                                                                        mask        mask

   encoder                                                                                                 decoder
                                                                                     4789

                                                                                     8012
                                                                                                                                                 mask          mask    mask                                                                         bits-based              MKTVRQERLK
                                                                                                                                                                                                                                              discrete struct tokens
                               lookup-free quantizer (LFQ)                                                                                              bits-based                              MKTVRQERLK
                                                                                                                                                  discrete struct tokens                                               (B3) composing struct tokenizer & language
                                                                                                                                                                                                                            model enables data-space structure modeling
 (A2) sequence-based language modeling w/ tokenized structure                                                                                                                                                           x̄denoised ∈ ℝL×Nbackb×3
                                                                                                                     C Improved structure-aware architecture
                                                                                                                       and representation learning
                            struct. decoder                                                                                                                                                                                                        struct. decoder
                                                                                                                                                pair repr.
                                       zindex ∈ ℤL                                       MKTVRQERLK                                                                                  Folding Model
                                                                                                                                               single repr.                                                                  z̄quant ∈ ℝL×d
   index-based                                                                                                                      representation                                                                                                                              bit-wise binary
                       0052                    0007   4789
  cross-entropy                                                                                                                       alignment                                                                                                                                 cross-entropy
                                                                                                                                                                                         MKTVRQERLK                   sampling w/
                                                                                                                                                                                                                      flow-based
                   DPLM-2 w/ sequence-based architecture                                                                                                                                                                                                               DPLM-2
                                                                                                                                                                                                                        sampler

                       mask      1256          mask   mask    8012                mask    mask            mask                                                                                                                zcont ∈ ℝL×d
                                                                                                                                    GeoDPLM w/ structure-aware modules
                            index-based                                              amino-acid tokens                                                                                                                                                                          MKTVRQERLK
                       discrete struct tokens                                                                                                                                                                                                     struct. encoder
                       0052     1256           0007   4789    8012                  struct.                                               mask          mask    mask              mask   mask         mask
                                                                                  tokenizer
                                     zindex ∈ ℤL
                                                                                                                          pair repr.              struct tokens                     amino-acid tokens                          xt ∈ ℝL×Nbackb×3

Figure 1. Illustration of multimodal protein language models with structure tokenization, and our proposed improved approaches.
(A): Structure tokenizer and multimodal protein language modeling within sequence-based architecture. We use DPLM-2 (Wang et al.,
2024a) as a case study herein; (B) Improved structure prediction approaches for DPLM-2, including quantization residual learning,
bit-wise discrete modeling and combining structure encoder, decoder and language model as a structure denoising model for data-space
structure modeling. (C) Improved structure-aware model architecture and representation learning aligning to folding models.


residue and |Z| is the codebook size; (2) given tokenized                                                                                                           2.2           The pitfalls of modeling over tokenized structures
structure, DPLM-2 processes mulitmodal input, and then
performs joint language modeling of the structure token                                                                                                             Albeit being the key enabler to multimodal protein language
sequence z with the corresponding amino acid sequence s                                                                                                             models, using discrete structure tokens to represent struc-
for the same protein. The training objective of DPLM-2                                                                                                              tural information also limits the model’s ability to capture
hence becomes:                                                                                                                                                      structural details accurately. This trade-off represents an im-
             h                                            i                                                                                                       portant challenge in the current field of multimodal protein
Jt = Eq(x,z) λ(t) i bi (t) log pθ (si |·) + log pθ (zi, |·)                                                                                                         language models. To understand this, we conduct in-depth
                  P
                                                                                                                                                                    study regarding structure tokenization and structure predic-
                                                                                                                                                                    tion by language models. We highlight our (O)bservations
Structure tokenization. Any vector-quantization based
                                                                                                                                                                    along with their implications as follows:
approach can be studied for tokenizing protein atomic struc-
ture into structure tokens (Van Den Oord et al., 2017a).                                                                                                            (O1): Structure tokenization results in information loss.
Specifically, DPLM-2 employs an LFQ-based structure to-                                                                                                             Vector quantization converts latent features of continuous
kenizer (Yu et al., 2023), which is the state-of-the-art ap-                                                                                                        structure tokens (zcont ) from the structure encoder into dis-
proach for visual tokenization. This LFQ tokenizer can be                                                                                                           crete structure tokens (zquant ), discarding residual informa-
summarized as follows:                                                                                                                                              tion (zcont − zquant ). As shown in Table 1, however, apply-
                                                                                                                                                                    ing quantization significantly amplifies reconstruction er-
       encoder
  x −−−−→ zcont −−−−−−−−→ zquant ⇐
                                 ⇒ zindex −−−−→ x̃,
                                                      dimension-wise                                                    decoder                                     rors (RMSD 1.31 ↗ 1.98 & TMscore 0.97 ↘ 0.93). This
                                                             quantize                                                                                               indicates that quantizing continuous tokens into discrete
                                                                                                                                                                    tokens inevitably results in loss of fidelity hence detailed
where (1) a structure encoder encodes backbone 3D coordi-                                                                                                           structural accuracy. This suggests that learning to recover
nates x ∈ RL×Nbackb ×3 into invariant features as continuous                                                                                                        the lost residuals—particularly as a refinement step—could
structure tokens zcont ∈ RL×D , (2) an LFQ module quan-                                                                                                             enhance structure prediction accuracy.
tizes zcont independently dimension-wise into bits-based                                                                                                            Table 1. Effects of feature quantization on structure tokenizer
(binary) discrete structure tokens zquant ∈ {−1, +1}L×D ,                                                                                                           reconstruction.
which can be converted to P  decimal index-based discrete                                                                                                                Latent feature                                          Struct token type
                                                                                                                                                                                                                                                                        Reconstruction
                               D      [k]            k−1
structure tokens zindex =      k 1(zquant > 0) · 2        ∈                                                                                                                                                                                                        RMSD↓         TMscore↑
          L
{0...|Z|} ; and (3) a structure decoder reconstructs 3D                                                                                                                       zcont                          (pre-quantized) continuous token                      1.3127            0.9733
                                                                                                                                                                        zindex ⇔ zquant                             (quantized) discrete token                     1.9806            0.9385
coordinates from the discrete tokens.

                                                                                                                                                         3

## Page 4

Elucidating the Design Space of Multimodal Protein Language Models

(O2): High reconstruction accuracy does not guaran-
                                                                     Table 3. Language model structure token prediction accuracy.
tee better structure generative performance in language
                                                                     Index-based vs. bits-based evaluation on structure folding.
models, while a significant gap remains in between. We                                                     Struct Token Acc↑    Struct Eval Metric
                                                                     Model                   Testset
compare the impact of different protein structure tokenizers                                               index     bit       RMSD↓ TMscore↑
on reconstruction and generation tasks. Specifically, we se-                              CAMEO 2022       0.0864   0.7720     7.7025     0.7936
                                                                     DPLM-2 index-based
lect tokenizers from DPLM-2 and ESM3, training separate                                   PDB date split   0.1188   0.7932     5.3071     0.8306
DPLM-2 variants with the same architecture but using their                                CAMEO 2022       0.1258   0.7958     6.4028     0.8380
                                                                     DPLM-2 B IT-based
                                                                                          PDB date split   0.2641   0.8648     3.2213     0.9043
respective structure token codebook. These models are eval-
uated on the CAMEO 2022 test set for both reconstruction
and protein folding performance. As shown in Table 2, the            architectural designs with better geometric awareness and
ESM3 tokenizer achieves superior reconstruction accuracy             representation learning (§4).
(RMSD: 0.72, TMscore: 0.99), outperforming the DPLM-2                3   Improved Structure Prediction
tokenizer. However, the model trained with the DPLM-2
                                                                     In this section, we present several improvements aimed at
tokenizer’s codebook exhibits stronger protein folding per-
                                                                     enhancing the accuracy and detail of protein structure mod-
formance. This suggests that while reconstruction accuracy
                                                                     eling. These approaches build upon the initial structure
sets an upper bound on generation quality, the substantial
                                                                     tokenization and aim to improve predictions by addressing
gap between the two highlights the critical role of the lan-
                                                                     challenges by introducing methods for recovering tokeniza-
guage model’s generative capability in structure prediction.
                                                                     tion losses, bridging discrete and continuous tokens, and
This suggests that, given that mild improvement in recon-
                                                                     enabling direct data-space modeling.
struction do not necessarily translate into better generation,
greater emphasis should be placed on improving structure-            3.1 Recovering Tokenization Loss by Learning
aware generative modeling and architectural design.                         Quantization Residuals with R ES D IFF
Table 2. Tokenizer reconstruction vs. language model genera-         In the structure tokenizer, the vector quantizer module con-
tion. Evaluation of folding on CAMEO 2022.                           verts encoded structure features into discrete structure token
                      Reconstruction       Generation                features, fundamentally clustering similar local environ-
       Tokenizer
                   rRMSD↓ rTMscore↑ RMSD↓ TMscore↑                   ments into identical token. However, according to O1, this
       DPLM-2      1.9806     0.9385   7.7025    0.7936              process inherently introduces lossy compression, the residu-
       ESM3        0.7248     0.9912   8.4424    0.7924              als—the differences between the original and quantized fea-
(O3): Index-based structure tokens? Multimodal PLM                   tures—are lost during this process, eliminating fine-grained
gets them miserably wrong in structure prediction. Ta-               structural details. The primary principle of the solution is
ble 3 shows that direct index prediction is highly inaccu-           that we need to recover and preserve the high-frequency
rate (0.0864 accuracy on CAMEO). However, the structural             variation that gets lost during tokenization.
evaluation metrics (RMSD, TMscore) indicate that the gen-            To address this issue, we can utilize continuous generative
erated structures do not completely collapse, suggesting             modeling, such as diffusion or flow-based models, to learn
that despite the coarse-grained supervision, the model still         to recover these residuals. Specifically, inspired by Tang
captures some underlying relationships between indices.              et al. (2024), we introduce a light-weight diffusion module,
This learning process, however, remains highly challenging:          i.e., R ES D IFF, to predict the residual information. Formally,
since each index is derived from multiple quantized bits,            let r = zcont − zquant represent the quantization residuals,
even small changes at the bit level can result in drastically        we aim to learn a light-weight generative model (Ho et al.,
different indices. This issue becomes even more problem-             2020; Nichol & Dhariwal, 2021) to predict the residual r
atic as the codebook size increases, further exacerbating            conditioned on the hidden states of language model h and
the difficulty of direct index prediction. In contrast, when         discrete structure tokens z. The training loss is to minimize
evaluated at the bit-based level, prediction accuracy reaches                                       h                              i
0.7720 on CAMEO, which aligns more closely with struc-                     Lϕ = Eq(r),ϵ∼N (0,I),t ||ϵ − ϵϕ (rt , t, h, zquant )||22 .
tural evaluation metrics. This suggests that while the model
struggles to recover exact indices, it effectively captures          As illustrated in Fig. 1(B1), the protein structure generation
structural patterns at the bit level.                                process now begins by generating discrete structure tokens
Concluding Remarks. Given these observations, we iden-               zindex that capture the overall topology, and then these tokens
tify the primary bottlenecks of token-based multimodal pro-          and the hidden states of language model h are fed into
tein language models as tokenization loss (O1) and inef-             to R ES D IFF to generate the missing residuals r. These
fective structure modeling in sequence-based architectures           residuals would be added up to the structure token to recover
(O2&O3). To address these, we introduce improved genera-             continuous structure tokens, i.e., zcont = zquant + r, closer
tive approaches for structure prediction (§3) and enhanced           to the features produced by the structure encoder. Finally
                                                                     this zcont is decoded to atomic structure.

                                                                 4

## Page 5

Elucidating the Design Space of Multimodal Protein Language Models

Table 4. Evaluation of improved approaches for structure pre-                   flected in improved RMSD and TM-score), particularly on
diction based upon DPLM-2. Folding SFT: supervised fine-                        the PDB date test set. This suggests that the fine-grained
tuning with folding objective.                                                  bit-level supervision signals are more suitable for model to
                                        CAMEO 2022         PDB date split
 Models                                                                         learn, enabling the model to capture structural patterns more
                                      RMSD↓ TMscore↑ RMSD↓ TMscore↑
ESMFold (3B) (Lin et al., 2022)        3.9900   0.8500   2.8400    0.9300
                                                                                effectively, which enhances the latent structural modeling.
MultiFlow (Campbell et al., 2024a)    17.8400   0.5000   15.6400   0.5300
ESM3 (1.4B) (Hayes et al., 2024)       6.3300   0.8400   4.9003    0.8653       3.3   A Hybrid Generative Approach Enables Direct
DPLM-2 (650M)                         7.7025    0.7936   5.3071    0.8306             Data-space Modeling
DPLM-2 + R ES D IFF                   7.2881    0.8087   5.1072    0.8430
DPLM-2 (B IT-based)                   6.4028    0.8380   3.2213    0.9043
                                                                                Table 1 highlights a key limitation of discrete structure tok-
DPLM-2 (B IT-based) + R ES D IFF      6.1781    0.8428   3.0168    0.9076       enization: while it efficiently captures high-level topology
DPLM-2 (B IT-based) + FM              6.1825    0.8414   2.8697    0.9099       and enables co-generation, the transition to a latent-space
DPLM-2 (B IT-based) + FM + R ES D IFF 6.0765    0.8456   2.7884    0.9146
 w/ folding SFT                       5.8472    0.8442   2.3698    0.9270       language model inevitably sacrifices atomic-level details.
DPLM-2 (3B) w/ folding SFT            5.9832    0.8443   3.1502    0.9012       However, this transition inherently disentangles geometric
                                                                                modeling from sequence-based generative modeling—with
Results. We evaluate the structure prediction performance                       the structure tokenizer serving as an encoder-decoder in
on the folding task. As shown in Table 4, the residual diffu-                   data space and the language model operating in the la-
sion module is capable of improving the structural predic-                      tent space of structure tokens. While this separation in-
tion accuracy by refining fine-grained structural variations                    troduces information loss, it also presents an opportunity:
based on language model predictions. Moreover, we ob-                           the combination of the structure encoder, language model,
serve that the residual diffusion module is model-agnostic,                     and decoder as a whole effectively functions as a denois-
showing consistent performance improvements across dif-                         ing model, capable of refining structure in atomic coordi-
ferent DPLM-2 variants. The Fig. 7 demonstrates that the                        nates. In such a way, we define a structure denoising model
residual diffusion module performs fine-grained refinements                     xθ (xt , t) : xt 7→ x̄denoised ≜ decoder ◦ PLM ◦ encoder(xt ).
on the local structure, optimizing interatomic distances to                     This insight allows us to seamlessly integrate this structure
facilitate the formation of plausible secondary structures.                     denoising model into a generative framework. Inspired by
3.2 Bridging Discrete and Continuous Structure                                  AlphaFlow repurposing folding models as flow-based gen-
       Tokens with B IT-based Language Modeling                                 erative models (Jing et al., 2024), we incorporate this newly
                                                                                composed structure denoiser xθ into a flow-based sampler
Discretizing protein structures into index-based tokens en-
                                                                                with Euler integrator, where each Euler step interpolates
ables multimodal PLMs to perform structural modeling but                                s−t
                                                                                xs ← 1−t      · xθ (xt , t) + 1−s
                                                                                                              1−t · xt up to a Kabsch alignment
introduces significant challenges, as discussed in O3. Since
                                                                                of x̄denoised against xt , treating it as a denoising process on
DPLM-2 employs LFQ tokenizer, its bit-level represen-
                                                                                data-space structure generation. We finetune such a model
tation provides more informative supervision signals, as
                                                                                with flow matching (FM). This hybrid approach enables di-
reflected by O3 and Table 3, where bit-level accuracy is
                                                                                rect sampling in data space while preserving the scalability
more indicative of generation quality. To bridge this gap,
                                                                                of discrete tokenization, ultimately improving atomic-level
we aim to perform language modeling of the bit-based fea-
                                                                                accuracy in protein modeling.
ture of structure tokens instead of their indices, as illustrated
in Fig. 1(B2), To this end, inspired by Han et al. (2024), we                   Results. Table 4 demonstrates that direct data-space sam-
make the most of DPLM-2’s LFQ tokenizer, which already                          pling with flow matching is capable of enhancing the struc-
operates at the bit level, which quantizes each dimension                       ture generation on the folding task, while supervision with
independently, preserving more structural details while re-                     the folding objective can bring further improvement. We
maining compatible with PLMs’ discrete supervision. It                          observe that the folding performance is on par with or even
hence becomes K binary classifications to predict each bit                      outperforms the strong baseline ESMFold, particularly on
of K-bit structure token, instead of the original 2K−1 -way                     the PDB date split. This demonstrates that the hybrid struc-
classifications. This greatly reduces the learning challenges                   ture modeling method can take the both worlds of the scala-
and thus improves generative accuracy. As such, the training                    bility of discrete tokenization enhanced by language model
objective with bits-based structure modeling is accordingly                     and the accurate atomic-level geometric modeling, resulting
modified as:                                                                    in a superior protein structure generation performance.
               h             
                                                          [k]
Jtbit = Eq(x,z) λ(t) i bi (t) log pθ (si |·) + k log pθ (zi,quant |·)
                    P                         P                      i
                                                                                4     Improved Structure-aware Architecture
                                                                                      and Representation Learning
Results. As shown in Table 3 and Table 4, the bit-level                         As evidenced in protein folding (Jumper et al., 2021; Lin
supervised DPLM-2 achieves significant accuracy improve-                        et al., 2023), the intricate nature of protein structures
ments across both index-level and bit-level, while substan-                     demands methods that capture higher-order relationship
tially reduced structural deviation from ground truth (re-                      between residues beyond simple sequence-based models.

                                                                            5

## Page 6

Elucidating the Design Space of Multimodal Protein Language Models
  Pair representation                  N blocks                Pair representation           Pair representation                                                                                                 Pair representation
         (L, L, D)                                                    (L, L, D)                     (L, L, D)                                                                                                           (L, L, D)

                                                                                                                   Triangle    Triangle            Triangle    Triangle
                                                                                                                    update     update                 self-       self-
                                                                                                                     using      using              attention   attention
                                                                                                                                                    around                 Transition
                                      Structure                                                                    outgoing   incoming
                                                                                                                                                   starting
                                                                                                                                                                around
                                                                                                                                                               starting
                                                                                                                    edges       edges
                                      Attention                                                                                                      node        node



                                                                                               Struct. repr.                                                                                                         Struct. repr.
 Struct. representation                                       Struct. representation              (L, D)                                                                                                                (L, D)
          (L, D)                                                       (L, D)                                                                                                           Attention
                                                                                                                                                                                        with pair   Transition
                                                                                                                                                                                          bias



  Seq. representation
                            Self-                 SeqStruct    Seq. representation
         (L, D)           Attention               Attention           (L, D)

                                                                                           Figure 3. Structure attention module. We introduce geometric-
                                                                                           aware operations such as triangle operations and logit bias (Jumper
Figure 2. Integrate geometry-aware modules into multimodal                                 et al., 2021). L denotes the number of residues and D is the feature
protein language models (PLMs). We integrate geometric mod-                                dimension, where we select 128 for pair representation and 1280
ules into encoder blocks of PLMs, including structure attention                            for structure representation.
                                                                                                                                                   Pair representation
(top) and a SeqStruct attention (bottom right). We provide archi-                                                                                         (L, L, D)
tecture details in Figures 3 and 4 and the appendix.

While bit-based modeling offers effective guide the design
of supervision targets, sequence-based models still (1) lack                                         Struct. repr.
                                                                                                        (L, D)
the geometric inductive biases and (2) structural learning
                                                                                                                              LayerNorm
                                                                                                                                                                           Attention

objective that might be needed to capture the complex-                                                                                    Linear                           with pair                Linear
                                                                                                                                                                             bias

ity of residual interactions. To address these limitations,                                           Seq. repr.
                                                                                                        (L, D)
we introduce geometric modules and representation align-
ment (REPA) (Yu et al., 2024) to enhance the understanding                                 Figure 4. Seqstruct attention module. We concatenate structure
of residue-residue interactions and structural diversity.                                  and sequence representations along the feature dimension. Resid-
                                                                                           ual connections between inputs and outputs are omitted here.
4.1 GeoDPLM: Geometry-aware Model Architecture
Inspired by PairFormer in AlphaFold3 (Abramson et al.,                                     on CAMEO2022 for each ablation variation in Table 5. We
2024), we introduce GeoDPLM with a newly added geomet-                                     report the average training speed every 10k training steps,
ric modules that operates on compact 2D pair representa-                                   and use marker colors to reflect diversity. Among all op-
tions to capture pairwise spatial dependencies of residues.                                erations, triangle operations are the most computationally
As shown in Figure 2, we use a structure attention to in-                                  intensive, with triangle update (TU) and attention (TA) dra-
dependently refine structure (single) representations and                                  matically reducing the training efficiency by 3.9x and 6.8x,
pair representations through transition and triangle oper-                                 respectively. The attention mechanism involving pair rep-
ations, followed by the Seqstruct attention to blend pair                                  resentations as logits bias in GeoDPLM (Base) causes a
representations with both sequence and structural (single)                                 slight decrease on training speed compared to DPLM-2.
representation.                                                                            Using transition layers for structure representations, which
                                                                                           significantly boosts both structure modeling and generation
Component-wise analysis of GeoDPLM on structure
                                                                                           diversity, has minimal impacts on training speed.
folding. Table 5 provides a component-wise study on each
geometry-based module, which could be referred in Fig-                                     4.2 Representation Alignments to Folding Model
ures 3 and 4. Introducing 2D pair representation maps into                                 REPA benefits structure generation potentially by (1) over-
DPLM-2 effectively improves structure prediction, reduc-                                   coming the limitations of discrete tokens and (2) addressing
ing the folding RMSD from 7.703 to 7.244 RMSD and                                          the key challenge in training diffusion models. Unlike dis-
increases the TMscore to 0.8339. When models are trained                                   crete supervision that enforces sharp targets, REPA enables
without the folding SFT objective maxθ log pθ (x|s), the                                   smooth, informative and high-dimensional learning, preserv-
inclusion of transition layers for structure representations                               ing finer structural nuances. Meanwhile, Yu et al. (2024)
proves critical for achieving better structure predictions. Se-                            has identified the primary challenge of training diffusion
qStruct attention, which combines pair representations with                                models as learning high-quality representations. To address
sequence information, achieves minimal improvement in                                      this, we adopt REPA by aligning the representations of the
metrics, indicating that solely incorporating pair informa-                                protein language model to transfer meaningful structural
tion into structure representations is sufficient. In contrast                             semantics from specialized folding model, where we use
to the common practice in structure folding, we find that                                  ESMFold (Lin et al., 2023) in this paper for efficiency of
triangle update and attention operations do not yeild notable                              massvie inference while other models such as AlphaFolds
benefits. For simplicity, in subsequent experiments, we re-                                are also compatible. Originally successful in vision tasks,
fer to the model with logits bias and pair representation                                  we find that REPA effectively improves the structural diver-
transition layers as GeoDPLM (Base).                                                       sity of generated proteins (Figure 6).
Training efficiency. Figure 5 presents the correlation be-                                 REPA setup. We select ESMFold (Lin et al., 2023) as
tween training speed and structure prediction performance                                  the target representation encoder due to its computational

                                                                                       6

## Page 7

Elucidating the Design Space of Multimodal Protein Language Models

Table 5. Ablation: geometry-aware modules. We ablate each component in Figures 3 and 4 by studying their effects on folding. P.Bias
& Tran: pair bias and transition layer for pair representation. S. Tran: transition layer for structure representation. Tri. Up. & Attn.:
triangle update and attention layers. We name each ablation variation in the parenthesis such as (base). SFT: supervised fine-tuning using
folding objective.
                                          Structure Attention                      Seqstruct             PDB date split     CAMEO 2022
     Methods                                                                                   SFT
                        P. Bias & Tran.     S. Tran.   Tri. Up.   Tri. Attn.        Attn.             RMSD↓    TMscore↑   RMSD↓   TMscore↑
     DPLM-2                   ×                ×          ×          ×                 ×       ×       5.521     0.8287   7.703     0.7936
                              √
     GeoDPLM (Base)           √                √                                                       4.823     0.8521   7.244     0.8128
       (ST)                   √                √          √                                            3.883     0.8857   6.550     0.8339
       (TU)                   √                √                     √                                 4.837     0.8598   7.197     0.8255
       (TA)                   √                                                        √               4.415     0.8690   6.973     0.8210
       (SSA)                                                                                           4.040     0.8841   7.158     0.829
                                                                                               √
     DPLM-2                   ×                ×          ×          ×                 ×               3.347     0.9008   6.612     0.8233
                              √                                                                √
     GeoDPLM (Base)           √                √                                               √       3.165     0.9046   6.227     0.8414
       (ST)                   √                √          √                                    √       3.021     0.9062   6.288     0.8393
       (TU)                   √                √                     √                         √       3.639     0.8903   6.877     0.8322
       (TA)                   √                                                        √       √       3.863     0.8790   6.393     0.8340
       (SSA)                                                                                           3.134     0.9054   6.329     0.8379


                                                                                   Table 6. Representation alignment improves structure predic-
                                                                                   tion. REPA is compatible with both language model-based archi-
                                                                                   tectures (DPLM-2) and geometric designs (GeoDPLM).

                                                                                                       PDB date split        CAMEO 2022
                                                                                    Methods
                                                                                                     RMSD↓     TMscore↑   RMSD↓    TMscore↑
                                                                                    DPLM-2           5.521      0.8287    7.703       0.7936
                                                                                      w REPA         4.919      0.8508    7.344       0.8046
                                                                                    GeoDPLM          4.823      0.8521    7.244       0.8128
                                                                                      w REPA         4.340      0.8671    7.058       0.8217

                                                                                   REPA is versatile, being compatible with both language
                                                                                   model-based architectures (DPLM-2) and those incorpo-
Figure 5. Training efficiency of geometric designs. We analyze                     rating geometric designs (GeoDPLM). Applying REPA on
the correlation between training speed and folding RMSD for each
                                                                                   DPLM-2 effectively increases both folding RMSD and TM-
ablation variation in Table 5. Color represents generation diversity,
while marker size indicates model parameters. Adding transition
                                                                                   score, suggesting that additional learning signals can play a
layers for structure representations (ST) improve diversity and                    critical role in improving architectures that lack geometric
folding without reducing much training speed.                                      inductive biases.
                                                                                   Better structure-aware model architecture and repre-
efficiency and open-source availability compared to other
                                                                                   sentation learning boosts structure generation diversity.
folding models (Jumper et al., 2021; Abramson et al., 2024).
                                                                                   Protein language models often suffer low diversity in gener-
Using the protein sequences in our training data, we precom-
                                                                                   ated structures (Wang et al., 2024a), potentially due to the
pute the structure and pair representations from the folding
                                                                                   lack of inductive biases to capture structural interactions.
trunk of ESMFold. We run three recycling iterations within
                                                                                   Figure 6 shows structure generation diversity, where for
the folding trunk to ensure the quality of representations.
                                                                                   each protein length, we generate 40 samples and quantify
Instead of aligning embeddings from a certain layer as done
                                                                                   the diversity by the normalized number of sample clusters
in Yu et al. (2024), we apply a learnable nn.Parameter
                                                                                   identified by FoldSeek (Van Kempen et al., 2024). These
followed by a softmax function as the weight to ensemble
                                                                                   results show that appropriate geometric architecture designs
representations across all layers. We follow Yu et al. (2024)
                                                                                   (GeoDPLM) could effectively improve the generation di-
to apply a 3-layer MLP to project the representations be-
                                                                                   versity. Aligning representations to structure folding model
fore aligning them with the target representations through
                                                                                   further significantly diversifies generated structures, show-
negative cosine similarity.
                                                                                   ing its effectiveness in refining generation process.
Compatibility with different architectures. Table 6
presents the effects of REPA on structure prediction. REPA                         5   On the Orthogonality of Design Methods
improves structure folding on both PDB date split and
Cameo datasets, highlighting its ability to go beyond re-                          Building on the individual analysis of each design method
fining the generation process. Importantly, we observe that                        in the preceding sections, we now examine the interactions
                                                                                   of these designs by combining them in a unified setting, as

                                                                               7

## Page 8

Elucidating the Design Space of Multimodal Protein Language Models

                                                                          Table 8. Statistics of PDB-Multimer. We curate a dataset of multi-
                                                                          chain proteins from PDB to analyze their effects on structural
                                                                          modeling.
                                                                                       # proteins                      Protein            Chain
                                                                           Dataset                      # chains
                                                                                       Train / Val                     Length             Length
                                                                            PDB-
                                                                                       11614/291     2.88 ± 1.66   661.57 ± 416.37    229.39 ± 167.00
                                                                           Multimer


                                                                          Table 9. Effects of monomer data on tokenizer reconstruction
                                                                          for multimer. Scaling monomer data significantly improves the
                                                                          structure tokenizer reconstruction on PDB-Multimer, suggesting
                                                                          the relevance between multimer and monomer modeling. We also
                                                                          provide results of monomer on CAMEO dataset.
                                                                                                              PDB-Multimer           CAMEO 2022
                                                                           Training Data         Size
Figure 6. Effects on generation diversity. Geometric designs and                                          RMSD↓    TMscore↑      RMSD↓    TMscore↑
structure representation alignment with the folding model (Lin             PDB & SwissProt     200K        9.973     0.694       2.589       0.930
et al., 2023) significantly improve the low generation diversity of        AFDB Rep            +1.2M       6.873     0.784       2.245       0.938
the multimodal PLM. Diversity is normalized by the number of
generated samples.                                                        discrete tokens, hence their non-orthogonal effects.
Table 7. Analysis of orthogonality. We analyze the compatibility          Hybrid modeling and geometric modules. FM effectively
of design methods when combined, with the recommended setting
                                                                          improves folding, but the benefits diminish with geometric
highlighted. All* denotes the combination of all methods: Geo,
                                                                          modules, and can reduce generation diversity due to its
Bit, FM, REPA, ResiDiff, and SFT.
                     PDB date split    CAMEO 2022      Uncond. Gen.
                                                                          ODE nature. However, benefitting from the same nature,
 Models
                   RMSD↓ TMscore↑ RMSD↓ TMscore↑ Diversity↑
                                                                          FM accelerates the sampling process by requiring 10x fewer
DPLM-2 (650M)      5.307     .8306    7.703   .7936       0.700
                                                                          sampling steps.
Bit                3.221      .9043   6.403    .8380      0.825           ResDiff. Similar to the results in the paper, ResDiff does
Bit + FM           2.870      .9099   6.183    .8418      0.525
Bit + FM + ResDiff 2.788      .9146   6.077    .8456      0.525           not bring a significant boost to folding metrics. The major
  w/ SFT           2.370      .9270   5.847    .8442        -             benefit of ResDiff is to provide a finer local structure as
Geo + Bit          2.551      .9254   5.955    .8520      0.900           discussed in the Figure 7.
Geo + Bit + FM     2.443      .9261   6.172    .8404      0.575
Geo + Bit + REPA   2.507      .9264   6.192    .8412      0.875           We include a summary table linking to the motivation and
  w/ SFT           2.404      .9322   5.754    .8424        -
All*               2.379     .9297    6.200   .8398         -
                                                                          findings of all design methods in Table 12 of the Appendix.
                                                                          6    Structure Data: Multimer Exploration
shown in Table 7. For models fine-tuned with the folding                  Despite the advancements in modeling, the scarcity of pro-
SFT objective, we skipped the evaluation of unconditional                 tein structure data remains a challenge for developing ro-
co-generation. We discuss the final recommended setting                   bust multimodal protein language models. In this sec-
and the orthogonality of designs below.                                   tion, we extend our data coverage to include multimer,
SFT. Folding SFT improves the structure folding but sacri-                proteins that consist of multiple chains, since multimer
fices the model’s ability for multimodal co-generation, as it             data presents diverse structural arrangements and interac-
is fine-tuned specifically for the folding task.                          tion scenarios, which are essential for developing a more
The recommended setting: Geo + Bit-based modeling.                        general multimodal model. Notably, most existing protein
Geometric architectures are compatible with bitwise model-                language models have been trained solely on single-chain
ing and their combinations achieve comparable results with                proteins (monomer). In Table 8, we introduce our PDB-
models finetuned with folding SFT on structure folding, and               Multimer dataset. We examine the relevance and gap be-
further obtains an effective improvement on unconditional                 tween monomer and multimer data in the following analysis.
generation quality & diversity. This setting is also effec-               Scaling monomer data improves reconstruction for mul-
tive in terms of training efficiency as it avoids additional              timer. Table 9 presents the reconstruction performance
computational overhead from other methods like FM and                     of the structure tokenizer. We observe that increasing the
REPA.                                                                     monomer data from 200K to 2M leads to a substantial im-
REPA and Bit-based modeling. Both REPA and bit-based                      provement in both reconstruction RMSD and TM-score
modeling enhance structure folding and generation diver-                  on the PDB-Multimer validation set. This indicates that
sity. Meanwhile, their combinations do not lead to further                monomer modeling is closely related to multimer modeling
improvements. We suggest that this is because REPA and                    and could provide direct benefits to it.
bit-based modeling both help through enabling smooth and                  Chain linker and position offset. We attempt to identify
high-dimensional learning signals compared to index-based                 and bridge the gap between multimer and monomer data
                                                                          in Table 10. Noting that chains are typically spaced farther

                                                                      8

## Page 9

Elucidating the Design Space of Multimodal Protein Language Models

Table 10. Applying chain linker and position offset in multimer             monomer Swissprot data (200K) helps learn the high-level
modeling. We present the folding results on PDB-Multimer and                3D structural patterns due to its larger dataset size compared
report the reconstruction performance of structure tokenizer. ESM-          to PDB-Multimer (3.5K), as reflected by consistently higher
Fold used G-linker of length 25 by default in multimer folding.
                                                                            TMscores that measure global structural similarity.
                                             PDB-Multimer
        Method
                                          RMSD↓    TMscore↑
                                                                            7   Conclusions
                      Tokenizer Reconstruction                              In this work, we identify the limitations in structural mod-
        DPLM-2 (monomer) tokenizer      6.873        0.784                  eling for multimodal protein language models and propose
         w/ Pos. Offset                 5.886        0.812                  an effective design space to bridge the gap. We demonstrate
                                Folding                                     that tokenization quantization loss can be effectively miti-
        ESMFold                           17.297     0.850
                                                                            gated with bit-label supervision and flow-matching, which
        DPLM-2                            19.110     0.768
         w/ Chain Linker                  17.966     0.771                  significantly improve the structure prediction accuracy. We
         w/ Pos. Offset                   18.338     0.767                  introduce geometric inductive biases through architectural
                                                                            design and leverage representation learning to refine genera-
Table 11. Fine-tuning with multimer and monomer data. We                    tion diversity. Building on the strengths of each component,
evaluate the effects of fine-tuning with PDB-Multimer and Swis-             we further investigate their orthogonality, which informs the
sprot on structure prediction. Incorporating multimer data im-              final recommended setting. Lastly, to tackle the scarcity
proves both monomer and multimer folding. SFT: supervised
                                                                            of structure data, we explore the data coverage to include
fine-tuning with folding objective.
                                                                            multimers, ensuring broader 3D structural understanding.
     Training Data               PDB-Multimer         CAMEO 2022            Our results show that these effective designs allow multi-
                         SFT
   PDB
             Swissprot         RMSD↓    TMscore↑   RMSD↓     TMscore↑       modal models to achieve on-par or even superior folding
 -Multimer
                √                                                           accuracy compared to larger, specialized folding models.
                √        √     17.966     0.771     7.703      0.793
    √                    √     19.615     0.799     6.612      0.823        Despite these, we also notice that there remain several limi-
    √           √        √     16.146     0.775    10.989      0.686        tations and future work directions deserving to be explored.
                               16.674     0.798     6.410      0.831
                                                                            We provide discussions on the limitations and potentials
apart than individual connecting residues, we apply a posi-                 in §B. We believe this work will contribute to advancing the
tion index offset to each residue, which is calculated as the               development of more effective multimodal protein language
product of chain index and a predefined offset value. The                   models.
offset is incorporated into the relative position embedding                 Acknowledgements
of the structure detokenizer (Wang et al., 2024a). We further
                                                                            We thank anonymous reviewers for their valuable feedback.
examine the effects of connecting chains using glycine (G)
                                                                            We would like to especially thank Dr. Hang Li for insightful
linkers of varying lengths under the folding scenario. These
                                                                            discussions on the project and feedback on the manuscript
linkers not only introduce a position offset but also serve
                                                                            that help shape this study, as well as Yi Zhou, Jing Yuan and
as pseudo-connectors between protein chains. Our findings
                                                                            Yilai Li for their valuable comments.
suggest that chain linkers and position offsets both improve
the metrics. These results highlight the difference between                 Impact Statement
multimer and monomer and suggest that properly differenti-                  This paper presents work whose goal is to advance the field
ating chains in sequence and positional space are essential                 of machine learning and its applications on protein modeling.
for effective multimer modeling.                                            There are many potential societal consequences of our work.
Finetuning on PDB-Multimer. We study the effects of                         Our work on protein generation and representation learning
multimer and monomer data by fine-tuning DPLM-2 in                          can be used in developing potent therapeutic macromole-
Table 11. We excluded multi-chain proteins with lengths                     cues such as antibodies and accelerate the research process
outside the range of [60, 512], resulting in 3462 training                  of drug discovery. Our method may be adapted to other
samples in PDB-Multimer. We observe that incorporating                      scenarios of computer-aided design, such as small molecule
PDB-Multimer into the training data effectively improves                    design, material design, and chip design. It is also needed to
the structure folding for both multimer and monomer. This                   ensure the responsible use of our method and refrain from
highlights that multimer data might be essential for robust                 using it for harmful purposes.
structural modeling. Additionally, fine-tuning with multi-
mer data is essential for reducing RMSD on PDB-Multimer.                    References
Since multimer chains are typically more spatially separated                Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T.,
than neighboring residues in monomers, models trained                         Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A. J.,
solely on monomer data tend to yield a higher RMSD,                           Bambrick, J., et al. Accurate structure prediction of
which captures local atomic deviations. Meanwhile, the                        biomolecular interactions with alphafold 3. Nature, pp.
                                                                             1–3, 2024.

                                                                        9

## Page 10

Elucidating the Design Space of Multimodal Protein Language Models

Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and van den          Heinzinger, M., Weissenow, K., Sanchez, J. G., Henkel,
  Berg, R. Structured denoising diffusion models in dis-               A., Steinegger, M., and Rost, B. Prostt5: Bilingual lan-
  crete state-spaces. In Advances in Neural Information                guage model for protein sequence and structure. biorxiv.
 Processing Systems, volume 34, pp. 17981–17993, 2021.                 bioRxiv, 2023.

Baek, M., DiMaio, F., Anishchenko, I., Dauparas, J.,                 Ho, J., Jain, A., and Abbeel, P.    Denoising diffu-
  Ovchinnikov, S., Lee, G. R., Wang, J., Cong, Q., Kinch,              sion probabilistic models.     Advances in Neu-
  L. N., Schaeffer, R. D., et al. Accurate prediction of pro-          ral Information Processing Systems, 33:6840–
  tein structures and interactions using a three-track neural          6851, 2020.       URL https://proceedings.
  network. Science, 373(6557):871–876, 2021.                           neurips.cc/paper/2020/file/
                                                                      4c5bcfec8584af0d967f1ab10179ca4b-Paper.
Behjati, A., Zare-Mirakabad, F., Arab, S. S., and Nowzari-             pdf.
  Dalini, A. Protein sequence profile prediction using pro-
  talbert transformer. Computational Biology and Chem-               Ingraham, J. B., Baranov, M., Costello, Z., Barber, K. W.,
  istry, 99:107717, 2022.                                              Wang, W., Ismail, A., Frappier, V., Lord, D. M., Ng-
                                                                       Thow-Hing, C., Van Vlack, E. R., et al. Illuminating
Brandes, N., Ofer, D., Peleg, Y., Rappoport, N., and Linial,           protein space with a programmable generative model.
  M. Proteinbert: a universal deep-learning model of pro-              Nature, pp. 1–9, 2023.
  tein sequence and function. Bioinformatics, 38(8):2102–
  2110, 2022.                                                        Jing, B., Berger, B., and Jaakkola, T. Alphafold meets flow
                                                                        matching for generating protein ensembles. In Forty-first
Campbell, A., Yim, J., Barzilay, R., Rainforth, T., and                 International Conference on Machine Learning, 2024.
  Jaakkola, T. Generative flows on discrete state-spaces:
  Enabling multimodal flows with applications to protein             Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M.,
  co-design. arXiv preprint arXiv:2402.04997, 2024a.                   Ronneberger, O., Tunyasuvunakool, K., Bates, R., Žı́dek,
                                                                       A., Potapenko, A., et al. Highly accurate protein structure
Campbell, A., Yim, J., Barzilay, R., Rainforth, T., and                prediction with alphafold. nature, 596(7873):583–589,
  Jaakkola, T. Generative flows on discrete state-spaces:              2021.
  Enabling multimodal flows with applications to protein
  co-design. arXiv preprint arXiv:2402.04997, 2024b.                 Lee, D., Kim, C., Kim, S., Cho, M., and Han, W.-S. Au-
                                                                       toregressive image generation using residual quantiza-
Chen, R., Xue, D., Zhou, X., Zheng, Z., Zeng, X., and Gu,              tion. In 2022 IEEE/CVF Conference on Computer Vi-
  Q. An all-atom generative model for designing protein                sion and Pattern Recognition (CVPR), pp. 11513–11522.
  complexes. arXiv preprint arXiv:2504.13075, 2025.                    IEEE, June 2022a. doi: 10.1109/cvpr52688.2022.
                                                                       01123.     URL http://dx.doi.org/10.1109/
Elnaggar, A., Heinzinger, M., Dallago, C., Rehawi, G.,                 CVPR52688.2022.01123.
  Wang, Y., Jones, L., Gibbs, T., Feher, T., Angerer, C.,
  Steinegger, M., et al. Prottrans: Toward understanding the         Lee, J. S., Kim, J., and Kim, P. M. Proteinsgm: Score-based
  language of life through self-supervised learning. IEEE              generative modeling for de novo protein design. bioRxiv,
  transactions on pattern analysis and machine intelligence,           pp. 2022–07, 2022b.
  44(10):7112–7127, 2021.
                                                                     Lees, J., Yeats, C., Perkins, J., Sillitoe, I., Rentzsch, R., Des-
Geffner, T., Didi, K., Zhang, Z., Reidenbach, D., Cao, Z.,             sailly, B. H., and Orengo, C. Gene3D: a domain-based
 Yim, J., Geiger, M., Dallago, C., Kucukbenli, E., Vahdat,             resource for comparative genomics, functional annotation
  A., et al. Proteina: Scaling flow-based protein structure            and protein network analysis. Nucleic Acids Research,
  generative models. arXiv preprint arXiv:2503.00710,                  40(D1):D465–D471, 12 2011. ISSN 0305-1048. doi:
  2025.                                                                10.1093/nar/gkr1181. URL https://doi.org/10.
                                                                       1093/nar/gkr1181.
Han, J., Liu, J., Jiang, Y., Yan, B., Zhang, Y., Yuan, Z.,
  Peng, B., and Liu, X. Infinity: Scaling bitwise autoregres-        Li, M., Tan, Y., Ma, X., Zhong, B., Yu, H., Zhou, Z.,
  sive modeling for high-resolution image synthesis. arXiv             Ouyang, W., Zhou, B., Hong, L., and Tan, P. Prosst:
  preprint arXiv:2412.04431, 2024.                                     Protein language modeling with quantized structure and
                                                                       disentangled attention. bioRxiv, pp. 2024–04, 2024.
Hayes, T., Rao, R., Akin, H., Sofroniew, N. J., Oktay, D.,
  Lin, Z., Verkuil, R., Tran, V. Q., Deaton, J., Wiggert, M.,        Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W., dos
  et al. Simulating 500 million years of evolution with a              Santos Costa, A., Fazel-Zarandi, M., Sercu, T., Candido,
  language model. bioRxiv, pp. 2024–07, 2024.                          S., et al. Language models of protein sequences at the

                                                                10

## Page 11

Elucidating the Design Space of Multimodal Protein Language Models

  scale of evolution enable accurate structure prediction.               diffusion models. In Proceedings of the IEEE/CVF con-
  BioRxiv, 2022.                                                         ference on computer vision and pattern recognition, pp.
                                                                         10684–10695, 2022.
Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W.,
  Smetanin, N., Verkuil, R., Kabeli, O., Shmueli, Y., et al.           Senior, A. W., Evans, R., Jumper, J. M., Kirkpatrick,
  Evolutionary-scale prediction of atomic-level protein                  J., Sifre, L., Green, T., Qin, C., Žı́dek, A., Nel-
  structure with a language model. Science, 379(6637):                   son, A. W. R., Bridgland, A., Penedones, H., Pe-
  1123–1130, 2023.                                                       tersen, S., Simonyan, K., Crossan, S., Kohli, P., Jones,
                                                                         D. T., Silver, D., Kavukcuoglu, K., and Hassabis,
Meier, J., Rao, R., Verkuil, R., Liu, J., Sercu, T., and Rives,          D. Improved protein structure prediction using po-
 A. Language models enable zero-shot prediction of the                   tentials from deep learning. Nature, 577:706 – 710,
 effects of mutations on protein function. In Advances                   2020. URL https://api.semanticscholar.
 in Neural Information Processing Systems, pp. 29287–                    org/CorpusID:210221987.
 29303, 2021.
                                                                       Su, J., Han, C., Zhou, Y., Shan, J., Zhou, X., and Yuan, F.
Nambiar, A., Heflin, M., Liu, S., Maslov, S., Hopkins, M.,               Saprot: Protein language modeling with structure-aware
  and Ritz, A. Transforming the language of life: trans-                 vocabulary. bioRxiv, pp. 2023–10, 2023.
  former neural networks for protein prediction tasks. In
  Proceedings of the 11th ACM international conference                 Tang, H., Wu, Y., Yang, S., Xie, E., Chen, J., Chen, J.,
  on bioinformatics, computational biology and health in-                Zhang, Z., Cai, H., Lu, Y., and Han, S. Hart: Efficient
  formatics, pp. 1–8, 2020.                                              visual generation with hybrid autoregressive transformer.
                                                                         arXiv preprint arXiv:2410.10812, 2024.
Nichol, A. Q. and Dhariwal, P. Improved denoising diffusion
                                                                       Tian, K., Jiang, Y., Yuan, Z., Peng, B., and Wang, L. Visual
  probabilistic models. In International Conference on
                                                                         autoregressive modeling: Scalable image generation via
  Machine Learning, pp. 8162–8171. PMLR, 2021.
                                                                         next-scale prediction. Advances in neural information
Nijkamp, E., Ruffolo, J., Weinstein, E. N., Naik, N., and                processing systems, 37:84839–84865, 2024.
  Madani, A. Progen2: exploring the boundaries of pro-                 Van Den Oord, A., Vinyals, O., et al. Neural discrete rep-
  tein language models. arXiv preprint arXiv:2206.13517,                 resentation learning. Advances in neural information
  2022.                                                                  processing systems, 30, 2017a.
OpenAI. Gpt-4 technical report, 2023.                                  Van Den Oord, A., Vinyals, O., et al. Neural discrete rep-
                                                                         resentation learning. Advances in neural information
Oquab, M., Darcet, T., Moutakanni, T., Vo, H., Szafraniec,
                                                                         processing systems, 30, 2017b.
  M., Khalidov, V., Fernandez, P., Haziza, D., Massa, F., El-
  Nouby, A., et al. Dinov2: Learning robust visual features            Van Kempen, M., Kim, S. S., Tumescheit, C., Mirdita, M.,
 without supervision. arXiv preprint arXiv:2304.07193,                   Lee, J., Gilchrist, C. L., Söding, J., and Steinegger, M.
  2023.                                                                  Fast and accurate protein structure search with foldseek.
                                                                         Nature biotechnology, 42(2):243–246, 2024.
Peebles, W. and Xie, S. Scalable diffusion models with
  transformers. In Proceedings of the IEEE/CVF Interna-                Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,
  tional Conference on Computer Vision, pp. 4195–4205,                   L., Gomez, A. N., Kaiser, L., and Polosukhin, I. Attention
  2023.                                                                  is all you need. In Guyon, I., von Luxburg, U., Bengio,
                                                                         S., Wallach, H. M., Fergus, R., Vishwanathan, S. V. N.,
Rao, R., Bhattacharya, N., Thomas, N., Duan, Y., Chen, P.,               and Garnett, R. (eds.), Advances in Neural Information
  Canny, J., Abbeel, P., and Song, Y. Evaluating protein                 Processing Systems 30: Annual Conference on Neural
  transfer learning with tape. Advances in neural informa-               Information Processing Systems 2017, December 4-9,
  tion processing systems, 32, 2019.                                     2017, Long Beach, CA, USA, volume 30, pp. 5998–6008,
Rives, A., Meier, J., Sercu, T., Goyal, S., Lin, Z., Liu, J.,            2017.
  Guo, D., Ott, M., Zitnick, C. L., Ma, J., and Fergus, R. Bi-         Verkuil, R., Kabeli, O., Du, Y., Wicky, B. I., Milles, L. F.,
  ological structure and function emerge from scaling unsu-              Dauparas, J., Baker, D., Ovchinnikov, S., Sercu, T., and
  pervised learning to 250 million protein sequences. PNAS,              Rives, A. Language models generalize beyond natural
  2019. doi: 10.1101/622803. URL https://www.                            proteins. bioRxiv, pp. 2022–12, 2022.
  biorxiv.org/content/10.1101/622803v4.
                                                                       Wang, X., Zheng, Z., Ye, F., Xue, D., Huang, S., and Gu, Q.
Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and                  Dplm-2: A multimodal diffusion protein language model.
  Ommer, B. High-resolution image synthesis with latent                 arXiv preprint arXiv:2410.13782, 2024a.

                                                                  11

## Page 12

Elucidating the Design Space of Multimodal Protein Language Models

Wang, X., Zheng, Z., Ye, F., Xue, D., Huang, S., and Gu, Q.           Zheng, Z., Deng, Y., Xue, D., Zhou, Y., YE, F., and Gu, Q.
 Diffusion language models are versatile protein learners.              Structure-informed language models are protein design-
 arXiv preprint arXiv:2402.18567, 2024b.                                ers. In International Conference on Machine Learning,
                                                                        2023b.
Watson, J. L., Juergens, D., Bennett, N. R., Trippe, B. L.,
 Yim, J., Eisenach, H. E., Ahern, W., Borst, A. J., Ragotte,
 R. J., Milles, L. F., et al. De novo design of protein struc-
 ture and function with rfdiffusion. Nature, 620(7976):
 1089–1100, 2023.

Wu, R., Ding, F., Wang, R., Shen, R., Zhang, X., Luo,
 S., Su, C., Wu, Z., Xie, Q., Berger, B., et al. High-
 resolution de novo structure prediction from primary se-
 quence. BioRxiv, pp. 2022–07, 2022.

Xiao, Y., Qiu, J., Li, Z., Hsieh, C.-Y., and Tang, J. Modeling
  protein using large-scale pretrain language model. arXiv
  preprint arXiv:2108.07435, 2021.

Yang, K. K., Lu, A. X., and Fusi, N. Convolutions are
  competitive with transformers for protein sequence pre-
  training. bioRxiv, pp. 2022–05, 2022.

Ye, F., Zheng, Z., Xue, D., Shen, Y., Wang, L., Ma, Y.,
  Wang, Y., Wang, X., Zhou, X., and Gu, Q. Proteinbench:
  A holistic evaluation of protein foundation models. In
  ICLR, 2025.

Ye, J., Zheng, Z., Bao, Y., Qian, L., and Gu, Q. Diffusion
  language models can perform many tasks with scaling and
  instruction-finetuning. arXiv preprint arXiv:2308.12219,
  2023a.

Ye, J., Zheng, Z., Bao, Y., Qian, L., and Wang, M. Dinoiser:
  Diffused conditional sequence learning by manipulating
  noises. arXiv preprint arXiv:2302.10025, 2023b.

Yim, J., Campbell, A., Mathieu, E., Foong, A. Y., Gastegger,
  M., Jiménez-Luna, J., Lewis, S., Satorras, V. G., Veeling,
  B. S., Noé, F., et al. Improved motif-scaffolding with
  se (3) flow matching. arXiv preprint arXiv:2401.04082,
  2024.

Yu, L., Lezama, J., Gundavarapu, N. B., Versari, L., Sohn,
  K., Minnen, D., Cheng, Y., Gupta, A., Gu, X., Haupt-
  mann, A. G., et al. Language model beats diffusion-
  tokenizer is key to visual generation. In The Twelfth
  International Conference on Learning Representations,
  2023.

Yu, S., Kwak, S., Jang, H., Jeong, J., Huang, J., Shin, J.,
  and Xie, S. Representation alignment for generation:
  Training diffusion transformers is easier than you think.
  arXiv preprint arXiv:2410.06940, 2024.

Zheng, L., Yuan, J., Yu, L., and Kong, L. A reparameter-
  ized discrete diffusion model for text generation. arXiv
  preprint arXiv:2302.05737, 2023a.

                                                                 12

## Page 13

Elucidating the Design Space of Multimodal Protein Language Models

A    Taxonomy of the Design Space
We present the taxonomy of our design methods in Table 12, summarizing the corresponding space of each design choice
with discussion on the underlying motivation. The findings from each design method are presented in the rightmost column.
               Table 12. The taxonomy of design choices, their orthogonality, and a systematic synthesis of findings.
 Design           Design            Traditional
                                                                   Motivation                                  Findings
 Space            Choice              Choice
                                                     Intuition: Small changes at the bit
                                                     level can result in drastically different   Bit-level supervision improves
                                                     indices, making the learning process        prediction accuracy across index and
              Bit-based           Index-based        of index-based labels challenging.          bit-level, while substantially reducing
              modeling            modeling
                                                     Empirical Analysis: Direct index            structural deviation from ground truth
                                                     prediction is highly inaccurate (8.64%      (RMSD and TMscore).
                                                     on Cameo).
 Improved                                            Quantizing continuous tokens into           ResDiff module performs fine-grained
 generative                       Decode tokens      discrete ones amplifies reconstruction      refinements on the local structure (Fig.
 modeling     ResDiff             without            errors, suggesting that recovering the      7), showing consistent performance
                                  residuals          lost residuals might enhance structure      improvements across different
                                                     prediction accuracy.                        DPLM-2 variants.
              Hybrid                                                                             A hybrid approach with flow matching
              approach—data-                         Discrete structure tokenization             improves structure generation for the
                                  Predict discrete
              space sampling                         inevitably sacrifices atomic-level          folding task and speeds up the
                                  tokens
              and predicting                         details.                                    sampling process by requiring 10x
              discrete tokens                                                                    fewer sampling steps.
                                                                                                 Geometric modules enhance structure
                                                                                                 folding performance and generation
              Geometry-           Sequence-based     Protein structures require capturing
                                                                                                 diversity. Unlike typical folding
              aware               transformer        higher-order relationships between
                                                                                                 models, our analysis shows that
              architecture        architecture       residues, as evidenced in folding.
                                                                                                 triangle layers provide little benefit
                                                                                                 while greatly slowing down training.
                                                                                                 Representation alignment (Yu et al.,
                                                                                                 2024) considerably boosts generation
                                                                                                 diversity and is compatible with both
 Structure-                                          Discrete token supervision might be         language model-based and geometric
 aware                                               less effective for capturing finer          architectures.
 approaches                                          atom-level details. Unlike discrete         Alternative approaches:
              Representation                         supervision that enforces strict and        1. Contact map supervision (esm2):
                                  Discrete token
              alignments to                          sharp targets, representation alignment         The quadratic complexity O(L2 )
                                  supervision only
              folding model                          enables smooth, informative and                 results in extreme inefficiency in
                                                     high-dimensional learning, preserving           our prelim. study.
                                                     finer structural nuances and improving      2. Direct coordinate supervision:
                                                     generation diversity.                           Need to carefully take into
                                                                                                     account se3 symmetry. Recent
                                                                                                     progress on this: Proteina (Geffner
                                                                                                     et al., 2025).
                                                                                                 Multimer and monomer modeling are
                                                     Multimer data presents diverse
                                                                                                 deeply interconnected and leveraging
              Multimer data       Monomer data       structural arrangements, while most
 Data                                                                                            multimer data advances structural
              exploration         only               existing PLMs are trained solely on
                                                                                                 modeling for both single and
                                                     monomer.
                                                                                                 multi-chain proteins.




                                                                 13

## Page 14

Elucidating the Design Space of Multimodal Protein Language Models

B     Discussions and Limitations
While our approach significantly improves structural modeling in multimodal protein language models, several limitations
remain.
   • First, despite advancements in structural tokenization and generative modeling, our method still relies on discrete
      representations of 3D structures, which inherently introduce information loss. While bitwise discrete modeling
      mitigates some quantization errors, it does not fully capture continuous geometric variations, limiting the fidelity of
      fine-grained structural features. Future research could explore hybrid approaches that combine discrete and continuous
      representations to enhance structural expressiveness. Additionally, atomic-level precision remains a fundamental
      challenge, as current tokenized representations primarily operate at residue or backbone levels, missing finer atomic
      interactions crucial for protein folding and function. Bridging the gap between token-based modeling and direct
      atomic-coordinate generation is essential for achieving true atomic-resolution structure modeling.
   • Second, our framework, like other multimodal PLMs, lacks explicit physical constraints and energy-based priors,
      which are crucial for generating physically plausible protein structures. While representation-level learning helps refine
      structural understanding, incorporating differentiable physics-based priors or energy functions could further improve
      structural realism and biological validity.
   • Third, our analysis is conducted on relatively small protein language models (up to 3B), and the scalability of these
      design choices remains uncertain. We chose this setup to prioritize the analysis of our design space. Further study into
      how these designs scale with larger models could further enhance multimodal protein language modeling, especially
      given the proven benefits of scaling in DPLM-2.
   • Finally, our training dataset, while diverse, remains constrained by available high-quality structural data, particularly
      for multimers. While we demonstrate that leveraging multimeric structures enhances modeling, the sparsity of curated
      multimer datasets poses challenges for generalization. Future efforts should prioritize data augmentation techniques
      and larger-scale multimodal datasets to improve robustness across different protein families.
Ultimately, the future of multimodal protein foundation models should enable direct atom-level data-space structure
modeling; however, this remains an unsolved challenge. Token-based multimodal protein LMs provide a scalable, practical,
and effective approach to generative protein modeling. Advancing this approach while addressing its limitations—such as
structural information loss, lack of physical constraints, and limited multimodal generalization—will be key to unlocking
their full potential and provide crucial insights that help us move closer to achieving atomic-resolution protein modeling in a
unified multimodal framework.


B.1   Discussion on Alternative Approaches

We recap our methods to address O1-O3 (see Section 2.2) and discuss potential alternative approaches below.
O1: Structure tokenization results in information loss.
   • Our approach: We train an additional continuous diffusion module ResDiff to recover the lost residuals of discrete
     tokens.
   • Alternatives: Training DPLM-2 on continuous tokens. However, it’s unclear whether this approach would work for
     joint modeling of structures and sequence, which is inherently discrete.
O2: High reconstruction accuracy of structure tokenizer does not ensure better structural generative results.
   • Our approach: We primarily improve the designs of language modeling, including structure-aware generative modeling,
     architectural designs, and representation alignments.
   • Alternatives: Adopt direct modeling in the data space following a similar manner as Proteina (Geffner et al., 2025).
     Similarly, it’s unclear if direct modeling is robust for joint modeling of discrete sequences and continuous 3D structures.
O3: Multimodal PLM gets index-based structure tokens miserably wrong. Small bit-wise changes could result in a
dramatically different index label. This challenge intensifies as codebook size grows, making direct index prediction even
more difficult.
   • Our approach: Finer-grained token prediction might resolve such challenge. We achieve a finer-grain prediction on the
     ”dimension-level” using bit-based labels in contrast to index-based labels.
   • Alternatives: Another potential direction is to hierarchically tokenize the structures to achieve fine-grained tokens at
     the ”resolution” level following methods like RQ-VQVAE (Lee et al., 2022a) and VAR (Tian et al., 2024). However, it
     remains elusive how to well define ”resolution” of proteins as a natural choice.

                                                              14

## Page 15

Elucidating the Design Space of Multimodal Protein Language Models

C    Implementation Details
C.1 Residual Diffusion Module
We use another light-weight diffusion module on the top of DPLM-2 to predict the residuals information zcont − zquant ,
conditioned on the language model output discrete tokens zquant and hidden states h. We employ linear projection on the
discrete structure tokens and hidden states of each layer to obtain the condition information c:
                                                                       N
                                                                       X
                                                 c = zquant Wquant +       ai hi ,
                                                                       i

where N represents the number of layers and ai represents the weight of hidden state of layer i, which is obtained by a
                                                           wi
learnable vector w = (w1 , w2 , ..., wN ) ∈ RN and ai = PeN ewj . The condition information is subsequently processed by
                                                             j
an adaptive layer norm block, similar to Peebles & Xie (2023). During generation, the language model first predicts the
discrete structure tokens zquant while providing the hidden states of each layer h, then the residual diffusion module takes the
zquant and h as conditions and generates the residuals information r. Finally, we add the residuals and the discrete structure
tokens to obtain the continuous structure feature zcont , which is decoded to 3D protein structure.
The light-weight diffusion module consists of 6 layers of MLP with a hidden size of 1024. During training, the learning rate
is warmed up over the first 2,000 steps to a peak value of 1 × 10−4 and then linearly decayed to 1 × 10−5 . We train the
residual diffusion module for 100,000 steps with a batch size of 240.
C.2 Bit-level Supervision
As shown in Figure 1, we explore the bit-level supervision instead of index-level supervision. The language model takes
the K-dimension quantized feature as input, and leverage K binary classifiers to predict each bit of the structure feature in
parallel, considering that the each bit of the quantized feature is either −1 or +1. For the input quantized structure feature
zquant ∈ {−1, +1}L×K , we employ a linear projection Winput ∈ RK×H , where H represents the hidden size of language
model, to obtain the input embedding for the transformer block. We utilize another linear projection Woutput ∈ RH×2K to
obtain the logits of the output quantized feature. During sampling, the logits with dimension (L, 2K) are reshaped to (L, K,
2), and we take the softmax operation at the last dimension to get the probability of each bit. The bit-level training loss
is calculated on each bit by binary cross-entropy. Considering that the number of index-level vocabulary is 2K and if we
use index-level supervision we would need to train the input and output projection with 2K ∗ H parameters, the bit-level
supervision only needs to train the input and output projection with K ∗ H parameters, significantly reducing the training
cost.
In the training stage, we follow Wang et al. (2024a) and utilize the pre-trained DPLM (Wang et al., 2024b) as the parameter
initialization to inherit the evolutionary representations learned from the massive protein sequence data, which implicitly
captures the structural information that benefits structure modeling (Lin et al., 2022). In addition to the parameters inherited
from DPLM, we randomly initialize the structure input-output linear layers. The bit-level DPLM-2 is grounded in the
absorbing discrete diffusion framework (Austin et al., 2021; Zheng et al., 2023a). To adapt to the absorbing discrete
diffusion framework, we also introduce a learnable absorbing embedding for the absorbing state of structure. We employ
2,000 warmup steps until reaching the maximum learning rate 1 × 10−4 , and utilize a linear decay scheduler to decay LR to
1 × 10−5 . The overall training process consists of 300,000 steps.
C.3 Hybrid Approach for Direct Data-space Sampling
We fine-tune the bit-based DPLM-2 to denoise continuous latent structural features, encoder(xt ), following a strategy
similar to flow matching (FM). The structure encoder, DPLM-2, and structure decoder together form our structure denoising
pipeline. During training, DPLM-2 predicts denoised quantized features zdenoised , which are decoded into structures x̄denoised
at inference time. Instead of using the FM loss, we employ a bit-wise cross-entropy loss between zdenoised and the ground
truth bit labels zquant , avoiding the computational overhead of running the structure decoder during training.
C.4 Geometric Designs
As shown in Figure 2, we integrate geometry-aware modules into the encoder blocks of PLMs. To initialize the pair
representations, we follow Multiflow (Campbell et al., 2024b) to cross concatenate the input hidden representation with
dimension (L, D) into a 2D representation map with dimension (L, L, D), followed by a 3-layer MLP. We use L and D
to denote the length and feature dimension. The feature dimension D is selected as 1280 for structure representations
and 128 for pair representations. We adopt the encoder block of PairFormer (Abramson et al., 2024) as the structure
attention module in Figure 3. The hidden dimension in triangle update operations is selected as 128, while the dimension
of hidden pair representation in triangle attention operations is 32. We use 4 and 16 heads in the triangle attention and

                                                                 15

## Page 16

Elucidating the Design Space of Multimodal Protein Language Models

attention-with-pair-bias modules respectively. Transition layers consist of gated mechanisms and a 2-layer MLP which
expands the dimension of hidden representations by a ratio of 4. We select the hidden dimension as 320 and use 16 heads in
the attention-with-pair-bias module of the SeqStruct attention module in Figure 4.
C.5 Representation Alignment
The process of REPA has been discussed in Section 4.2, we provide additional details below.
Overview. Representation alignment (Yu et al., 2024) is originally proposed in vision tasks which aligns the hidden
embeddings with meaningful representations from the self-supervised pretrained encoders like DINOv2 (Oquab et al.,
2023), dramatically improving the visual generation quality the the training efficiency of diffusion models (Rombach et al.,
2022). Here we extend this technique to protein modeling by aligning representations from protein language models with
representations from the folding model. Formally, we define the folding model as F = f2 ◦ f1 , where F (s) = x, with s
denoting the sequence and x denoting the structures. The model first computes the semantic embeddings f1 (s) = y ∈ RL×D ,
which encode rich 3D structural information that allows for precise structure predictions. Additionally, we extract the hidden
representations fθ (s∗ , x∗ ) = h from our protein language model, where s∗ and x∗ represent sequence and structure tokens
with masked entries. REPA aligns hϕ (h) ∈ RL×D with the target representation y, where hϕ (h) is a trainable 3-layer MLP
that ensures the alignment of feature dimension. This alignment is achieved by maximizing the similarity between two
representations:
                                                                 L
                                                             1X
                                           LREP A (θ, ϕ) = −        sim(y [i] , h[i] ),
                                                             L i=1

where i is the residux index, and sim(·,·) is the cosine similarity function.
Precompute pair and structure representations. Using the protein sequences in our training data, we precompute the
structure and pair representations of the folding model. We select ESMFold (Lin et al., 2023) as the target encoder due
to its computational efficiency and open-source availability in comparison to other folding models (Jumper et al., 2021;
Abramson et al., 2024). In particular, we extract the output representations of the folding trunk in ESMFold. We run three
iterations of recycling mechanisms within the folding trunk.
Multi-layer ensemble. Instead of aligning embeddings from a specific layer as in (Yu et al., 2024), we apply a learnable
nn.Parameter, followed by a softmax function, to weight and aggregate representations across all layers. We refer to
this approach as multi-layer ensemble. We use multi-layer ensemble as it achieves slightly better performance in folding
RMSD and more importantly, eliminates the need to select the alignment layer as a hyperparameter.
C.6 Folding Supervised Finetuning
The folding SFT is to supervise the DPLM-2 to generate structure tokens given sequence. During training, we keep the
sequence tokens unmasked and only mask the structure tokens. In Tables 4 and 7, we perform folding SFT based on the
pretrained model to further enhance folding performance.
D    More Empirical Analysis
D.1 Structure-aware Generation and Predictive Tasks
Inverse folding (structure-conditioned sequence generation). We report the amino acid recovery (AAR) self-consistency
TMscore on the Cameo dataset in Table 13. Our results show that the 650M-parameter DPLM-2 variant, with bit-based
modeling, outperforms the 3B-parameter baseline. Incorporating geometric architectural designs and representation
alignments leads to further improvements. These findings indicate that these design methods contribute positively beyond
structure generation.
                                    Table 13. Structure-conditioned sequence generation.
                                                                     C AMEO 2022
                                                                  AAR↑     TM SCORE↑
                                      DPLM2 650M                  0.4962     0.8816
                                      DPLM2 3B                    0.5236     0.8900
                                      DPLM2 B ITWISE              0.5586     0.8907
                                      G EO + B ITWISE             0.5665     0.8886
                                      G EO + B ITWISE + REPA      0.5681     0.8909

Structure-aware protein representation learning. In Table 14, we evaluate the performance of the models in learning
structure-aware protein representations, following the evaluation protocol of SaProt (Su et al., 2023). Bit-based supervision

                                                             16

## Page 17

Elucidating the Design Space of Multimodal Protein Language Models

further improves the representation learning performance of DPLM-2. We attribute this to the finer granularity of bitwise
labels compared to conventional index-based ones, allowing the multimodal protein language model to capture the structural
semantics in latent space more effectively.
                                        Table 14. Structure-aware representation learning.
                                                        H UMAN PPI D EEP L OC S UBCELLULAR
                                  M ODEL
                                                        ACC (%)         ACC (%)
                                  S A P ROT             86.41           85.57
                                  DPLM-2                84.44           82.98
                                  DPLM-2 BITWISE        88.89           83.39

D.2 Case Study of Residual Diffusion
We present a visualization of the protein structures generated by the protein language model (PLM) and their refined
counterparts through residual diffusion, with structural alignment shown in Figure 7. In this visualization, gray structures
represent the initial PLM predictions, while blue structures denote the residual diffusion refinements. The dark blue regions
highlight specific areas where residual diffusion has effectively adjusted the local structural details, as reflected in the
secondary structure transition from flexible loops to beta strands. These visualizations demonstrate residual diffusion’s
capability to supplement fine-grained structural variations, rectify the potential local prediction errors from the PLM, and
facilitate the formation of plausible secondary structures.




Figure 7. Case study of residual diffusion. We visualize the difference between the PLM generated structure and residual diffusion
refined structure. The gray and blue structure correspond to the PLM prediction and the residual diffusion-refined one, respectively.


D.3   Representaion Alignment

Table 15. REPA alignment target. We analyze the impact of aligning different representations on folding performance and generation
diversity using GeoDPLM with 150M parameters. All models are trained for 40k steps. Aligning structural representations improve both
tasks.
                                      TARGET             CAMEO 2022              D IVERSITY
                                     S TRUCT    PAIR     RMSD↓     TM S C O R E ↑   CL U S T E R S↑
                                        ×         ×      9.410        0.757             0.563
                                        √
                                                  √      9.069        0.766             0.756
                                        √         √      9.467        0.764             0.769
                                                         9.448        0.761             0.700

Alignment target ablation. We use GeoDPLM with 150M parameters to study the effects of aligning different types of
representations in Table 15. TMscores improves across all settings, suggesting that representation alignment guides the
model to capture high-level 3D structural semantics. Aligning pair representations notably refines the generation diversity
but slightly degrades the folding RMSD, which emphasizes precise local atom positions. Additionally, incorporating pair
representations intensifies the I/O bottleneck, slowing training by approximately five times compared to using only structure
representations. Aligning structural representations improve both the generation diversity and folding tasks, while ensuring
a similar training efficiency as the baseline.
Ensemble weight distribution of multi-layer ensemble. We present the learned ensemble weight distribution across

                                                                 17

## Page 18

Elucidating the Design Space of Multimodal Protein Language Models




Figure 8. Ensemble weight distribution across layers. We visualize the learned ensemble weight after applying the softmax function.
By leveraging multi-layer ensemble, we avoid the need for manually selecting the alignment depth as a hyperparameter in REPA.


layers in Figure 8. The weights are mostly concentrated in the last four layers, with the highest value occurring at the
second-to-last layer. However, the value (0.1069) is not significantly dominant over other values.
D.4 Multimer Exploration
Chain linker and position index offset. We present a more comprehensive study by varying the lengths of chain linkers
and position offset values in Tables 16 and 17. As shown in Table 16, the reconstruction accuracy steadily improves as the
offset increases from 0 to 5, and eventually reaching saturation at 25. In Table 17, chain linkers provide a similar benefit to
position offsets, with folding RMSD improving as the linker length increases, reaching optimal performance at a length of
25.
Table 16. Position offset improves multimer reconstruction. We apply an offset to the position indices in the relative position embedding
of the structure detokenizer to differentiate between chains, where the offset is determined by the product of chain index and a predefined
value.
                                                                      PDB-M ULTIMER
                                               O FFSET VALUE
                                                                   RMSD↓      TM S C O R E ↑
                                                       0            6.873        0.784
                                                       1            6.498        0.790
                                                       3            6.112        0.799
                                                       5            5.967        0.805
                                                      10            5.937        0.811
                                                      25            5.886        0.812
                                                      50            5.891        0.812




                                                                    18

## Page 19

Elucidating the Design Space of Multimodal Protein Language Models

Table 17. Apply chain linker and position offset in multimer structure prediction. We use glycine (G) of various lengths as the linker
to connect different chains, and employ position offset in the position indices within both DPLM-2 and the detokenizer during structure
folding. ESMFold used G-linker of length 25 by default in multimer folding.

                                                                                 PDB-Multimer
                                                         Length/Value      RMSD↓      TMscore↑
                                         ESMFold              25           17.297        0.850
                                         DPLM-2                0           19.110        0.768
                                                              1            19.044        0.770
                                                              3            18.757        0.770
                                                              5            18.579        0.773
                                      w Chain Linker
                                                              10           18.808        0.768
                                                              25           17.966        0.771
                                                              50           18.208        0.770
                                                              1            18.848        0.769
                                                              5            18.700        0.770
                                       w Pos. Offset
                                                              10           18.338        0.767
                                                              25           18.608        0.770

D.5 Analysis on Pretraining
Bit-based pretraining for hybrid modeling. As shown in Table 18, the ”bitwise & FM” variant initialized from the
bit-based DPLM-2 outperforms the model trained from scratch across both datasets. This demonstrates the potential of using
bit-based DPLM-2 initialization to support hybrid generative modeling. This benefit might be attributed to: (1) DPLM-2
benefits from sequence pretraining that improves structural modeling (Lin et al., 2022); (2) Sequence data vastly outnumbers
experimental structures, making pretraining more effective.
                                        Table 18. Effects of pretraining on hybrid modeling.
                                                              Cameo2022             PDB date
                                                          RMSD          TMScore     RMSD     TMScore
                                 Bitwise & FM
                                                          6.1825        0.8414      2.8697       0.9099
                                 init. from DPLM-2
                                 Bitwise & FM
                                                         10.9815        0.7090      6.4453       0.8070
                                 training from scratch

D.6 Training and Sampling Efficiency
Bit-based vs. hybrid approach. We report the training time of DPLM-2 variants with either bit-based modeling or hybrid
approach on 16 H100s for 300k training steps in Table 19. The increased training time of flow matching (FM) primarily
results from the on-the-fly computation of noisy structure xt using structure encoder, as we can precompute the discrete
structure tokens when FM is not applied. FM remains highly effective when inference efficiency is a priority, as it accelerates
the sampling process by 10x by requiring fewer sampling steps.
Table 19. Efficiency comparison. We compare the training and sampling efficiency of the DPLM2 variants using either bit-based or
hybrid modeling.
                                                                             T RAINING TIME
                                                     # S AMPLING STEPS
                                                                              (300 K STEPS )
                                         w/o FM             100                    46 HRS
                                         w/ FM               10                    81 HRS

E    Related Work
Protein language models. Impacted by the success of large language models (LLMs), similar practice has been extended
to the development of PLMs. For instance, sequence-based protein language models operate by taking each amino acid
sequence as a sentence. ESM-1b (Rives et al., 2019) utilizes self-supervised masked language modeling on 250 million
protein sequences spanning evolutionary diversity, later leading to the development of ESM-2 (Lin et al., 2023) that further
extends the scaling laws. DPLM (Wang et al., 2024b) adopts the bi-directional receptive field and scalable discrete diffusion

                                                                   19

## Page 20

Elucidating the Design Space of Multimodal Protein Language Models

pre-training process (Ye et al., 2023b;a) which allows DPLM to exhibit a strong generative capability. ProtTrans (Elnaggar
et al., 2021), ProteinBERT (Brandes et al., 2022), PRoBERTa (Nambiar et al., 2020), ProtAlbert (Behjati et al., 2022),
TAPE (Rao et al., 2019), ProteinLM (Xiao et al., 2021), and CARP (Yang et al., 2022) involve several other representative
masked language modeling (MLM) paradigm. These sequence-based PLMs perform competitively with classic methods
that rely on multiple sequence alignments, indicating that PLMs have captured some of the evolutionary information from
sequences alone. In particular, these protein language models achieve powerful generalization on various downstream tasks
involving the secondary and tertiary structures. Recent findings further showcase their capabilities in predicting protein
functions (Meier et al., 2021), structure folding (Lin et al., 2023), and de novo designs (Verkuil et al., 2022).
Multimodal protein language models. Proteins are defined by amino acid sequences and three-dimensional structures,
where the sequence dictates the structure, and the structure, in turn, determines the protein’s function. Due to this intrinsic
relationship, there has been increasing interest in developing multimodal PLMs that integrate both sequence and structural
information. Many recent research has explored structure-enhanced PLMs, building upon the success of sequence-based
PLMs (Zheng et al., 2023b). The key foundation of this direction is the adoption of VQ-VAE (Van Den Oord et al., 2017b),
which encodes the 3D structures into discrete tokens that represent the geometric conformation of each protein residue. For
instance, SaProt (Su et al., 2023) constructs a structure-aware vocabulary that integrates both 3D and amino acid tokens.
ProSST (Li et al., 2024) models the correlations between amino acids and structure tokens through a disentangled attention
mechanism. ProstT5 (Heinzinger et al., 2023) extends the sequence-based ProT5 (Elnaggar et al., 2021) by training it to
predict structure and sequence tokens conditionally. ESM-3 (Hayes et al., 2024) treats sequence and structures as separate
tracks and applies an all-to-all masked language modeling approach. DPLM-2 (Wang et al., 2024a) further advances the
joint distribution of sequence and structures through a discrete diffusion mechanism, enabling it to effectively denoise
the masked sequence or structure tokens. This method allows DPLM-2 to learn meaningful representations that enhance
predictive tasks, while achieving strong generative capabilities, such as conditional sequence generation and co-generation
of sequence and structures.
Protein structure prediction. Leveraging deep learning approaches, research in structure folding and structure generation
has advanced significantly. One key direction is end-to-end structure prediction, where models map amino acid sequences to
three-dimensional structures. Notable breakthroughs include the AlphaFold series (Senior et al., 2020; Jumper et al., 2021),
ESMFold (Lin et al., 2023) and RoseTTAFold (Baek et al., 2021). As structure folding does not require sequence generation,
these methods typically operate directly in the original data space, as seen in AlphaFold3 (Abramson et al., 2024). In
addition, many of these methods innovate architectures by incorporating geometric properties of proteins. For example,
OmegaFold (Wu et al., 2022) introduces Geoformer, which iteratively refines the sequence and pairwise representations
to minimize the geometric inconsistencies. AlphaFold2 (Jumper et al., 2021) employs Evoformer to model 2D pairwise
representations and update them through a series of triangle operations. These designs highlight the importance of capturing
higher-order relations for accurate structure prediction.
Protein structure generation. Another growing line of work involves structure generation, which aim to generate novel
protein structures and functional design (Ye et al., 2025). In this direction, diffusion-based approaches have demonstrated
remarkable success. For example, RFDiffusion (Watson et al., 2023) excels at guiding protein structure designs to meet
specific functional constraints like enzymes. Chroma (Ingraham et al., 2023) enables the generation of proteins and
protein complexes and allows flexible property-based prompting. This approach efficiently generates large structures by
transforming collapsed polymers into protein backbones and sequences. ProteinSGM (Lee et al., 2022b) facilitates novel
3D protein design using 2D maps of distances and angles as conditions. Multiflow (Campbell et al., 2024b) achieves
structure-sequence co-generation by developing multimodal flow matching that allows the hybrid modeling of continuous
structural data and discrete sequences. Despite the promising success in structure generation, these approaches often struggle
in sequence-conditioned structure prediction, primarily due to the lack of large-scale training on sequence databases. Recent
work further includes sidechains and extend to modeling all-atom structures for generating protein complexes and function
design (Chen et al., 2025).




                                                              20
