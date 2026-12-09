# textGrain: Entropy-Calibrated Watermarking for Language Model Text

Source: https://cdn.openai.com/pdf/5355b4b4-9738-4fb1-9027-5c1cbbc4200c/textgrain-entropy-calibrated-watermarking-for-language-model-text-dec-2026.pdf

## Page 1

textGrain: Entropy-Calibrated Watermarking
                               for Language Model Text
               Xiang Li                Garrett Wen           Xiaohong Chen                  Qi Long
    University of Pennsylvania         Yale University        Yale University      University of Pennsylvania
               Jiayu Bai                Arzav Jain            Florent Joly                 Mike Lam
                 OpenAI                     OpenAI               OpenAI                      OpenAI
         Victor Snyder-Graf          Qingquan Song            Minglei Zhu                  Weijie Su∗
                 OpenAI                     OpenAI               OpenAI                      OpenAI
                                                December 2026



                                                     Abstract
              Text watermarking enables the detection of model-generated text by embedding a statistical
          signal during generation. A central challenge is to achieve reliable detection while preserving
          generation quality and diversity. We introduce textGrain, an unbiased watermarking method
          that balances detection power and generation diversity through a continuously adjustable budget
          for entropy reduction. The method is entropy-calibrated by specifying the allowable entropy
          reduction at each token position as a fraction of the original next-token sampling entropy. We
          formulate watermarking as entropy-regularized optimal transport where the regularizer is the
          reduction in sampling entropy, which equals the mutual information between the sampled token
          and keyed pseudorandomness. This formulation directly connects the watermark signal used
          for detection to the reduction in sampling randomness. To reduce computational cost, we
          develop a construction based on vocabulary blocks and integrate it with speculative sampling.
          Our experiments demonstrate competitive trade-oﬀs between detection power and generation
          diversity across a range of settings.



1        Introduction
The widespread use of large language models (LLMs) in education, scientiﬁc writing, and journalism
has created a pressing need to identify the origin of generated text. This need is underscored by the
European Commission’s 2026 guidance on marking and detecting LLM-generated content under the
European Union Artiﬁcial Intelligence Act (European Commission, 2026). Watermarking oﬀers a
principled approach by embedding a statistical signal during generation (Kirchenbauer et al., 2023;
Aaronson, 2023; Dathathri et al., 2024). A language model generates text sequentially, sampling
each token from a next-token prediction (NTP) distribution determined by the preceding text.
A watermark modiﬁes this sampling step so that the sampled token depends on pseudorandom
numbers derived from a secret key and the preceding context. Given the text and the key, a
detector can reconstruct these pseudorandom numbers and test whether the observed tokens depend
on them, without access to the LLM (Li et al., 2025a).
    Modifying the sampling process can aﬀect both the quality and diversity of generated text.
A watermark is unbiased if, at any ﬁxed context, averaging its next-token distribution over the
    ∗
        Correspondence to suw@openai.com.


                                                         1

## Page 2

textGrain watermarking


keyed pseudorandomness recovers the original NTP distribution (Hu et al., 2024; Li et al., 2025a;
Dathathri et al., 2024). In practice, however, a key is often reused across responses, and unbi-
asedness alone does not ensure that sampling remains random under a ﬁxed key. For example,
Gumbel-max watermarking selects the token with the largest sum of its log-probability and a
keyed pseudorandom Gumbel variable (Aaronson, 2023). At a ﬁxed context and key, these Gum-
bel variables are ﬁxed, making token selection deterministic. Repeated generation from the same
prompt can therefore produce identical responses (Kuditipudi et al., 2024; He et al., 2025b). This
loss of diversity limits applications that require distinct answers or solutions to the same prompt,
including best-of-n generation, which selects the best among n sampled solutions (Cobbe et al.,
2021).
     Preserving diversity requires retaining randomness in token sampling after the key is ﬁxed. De-
tection, in turn, relies on dependence between the sampled tokens and the keyed pseudorandomness.
If they are independent, there is no watermark signal to detect; if the keyed pseudorandomness
determines every token, no sampling randomness remains. Recent methods balance these require-
ments in diﬀerent ways. SynthID-Text uses keyed scores to conduct tournaments among randomly
sampled candidate tokens, with additional tournament layers increasing the inﬂuence of these scores
on token selection (Dathathri et al., 2024). TextSeal applies Gumbel-max watermarking with two
keys and randomly selects between them according to a routing probability (Sander et al., 2026).
These parameters allow generation diversity to vary, but their eﬀects depend on the model’s NTP
distribution, and their values are not directly comparable across methods. Higher detection power
may therefore reﬂect a greater reduction in sampling randomness. Comparing methods at the same
level of retained sampling diversity requires a common and interpretable measure of this reduction.
     In this work, we quantify the loss of sampling diversity through the average reduction in next-
token entropy induced by watermarking. This reduction is the diﬀerence between the original NTP
entropy and the conditional sampling entropy averaged over keyed pseudorandomness. An unbiased
watermark naturally deﬁnes a coupling between the original NTP distribution and the distribution
of keyed pseudorandomness (Li et al., 2025a; Xie et al., 2025; Long et al., 2025; Tsur et al., 2025; He
et al., 2025a; Gloaguen et al., 2026). Under this representation, the average entropy reduction equals
the mutual information between the sampled token and the keyed pseudorandomness. Equivalently,
it is the Kullback–Leibler (KL) divergence between their joint distribution and the product of its
marginals. This identity relates the statistical dependence introduced for detection to the reduction
in sampling randomness.
     Building on this formulation, we introduce textGrain, an unbiased watermark constructed
by solving an entropy-regularized optimal transport (OT) problem in which the KL divergence
serves as the regularizer (Peyré and Cuturi, 2019; Nutz, 2022). The transport cost favors token–
pseudorandomness pairs that contribute to the detection signal, while the regularizer controls the
associated entropy reduction. At each token position, a user-speciﬁed parameter sets a budget
for entropy reduction as a fraction of the original NTP entropy, making the watermark entropy-
calibrated. This parameter has the same interpretation across token positions and allows model
providers to adjust the budget continuously when balancing detection power and generation diver-
sity. To reduce the cost of solving the OT problem, we construct the coupling over keyed vocabulary
blocks and sample within the selected block in proportion to the model’s original token probabil-
ities. This block construction reduces computational cost while preserving unbiasedness. It also
supports integration with speculative sampling, a widely used technique for accelerating language
model inference (Leviathan et al., 2023; Chen et al., 2023).
     Our experiments show that textGrain achieves competitive trade-oﬀs between detection power
and generation diversity across models and generation settings. At comparable detection power, it
often retains more sampling entropy and generally produces more diverse responses than several

                                                  2

## Page 3

textGrain watermarking


existing watermarks. As of December 2026, OpenAI applies textGrain to eligible text outputs from
ChatGPT and Codex in the European Union. API customers worldwide can opt in to textGrain
for supported models.


2    Framework: watermarking as OT
Sampling and coupling. Given a token sequence w1:n over a vocabulary V, let Pt denote the
NTP distribution determined by the preﬁx w1:t−1 . At position t, the watermark uses a pseudo-
random value Ξt derived from the secret key and a window of up to Lctx preceding tokens, where
Lctx is a positive integer. For a single position, we suppress t and write P , Ξ, and W for the NTP
distribution, keyed pseudorandomness, and sampled token. At a ﬁxed preﬁx, a randomly drawn
key induces a distribution µ over Ξ. Averaging over keys means averaging over Ξ ∼ µ, whereas
ﬁxing the keyed pseudorandomness means conditioning on Ξ.
    A watermark is unbiased if averaging its conditional token distribution over Ξ ∼ µ recovers
P . Thus the joint distribution of (W, Ξ) has marginals P and µ. We call this joint distribution a
coupling π and write Π(P , µ) for the set of all such couplings. Once Ξ = ξ is ﬁxed, the sampling
distribution is π(· | Ξ = ξ), abbreviated as π(· | ξ). Unwatermarked sampling corresponds to the
independent coupling P ⊗ µ, for which π(· | ξ) = P for every ξ (Li et al., 2025a). A watermark
makes π(· | ξ) depend on ξ while preserving its average over µ.

Regularized optimal transport. OT selects a coupling by minimizing its expected cost subject
to ﬁxed marginals (Peyré and Cuturi, 2019). We assign each token–pseudorandomness pair a cost
c(w, ξ), with smaller values for pairs favored by the watermark. To limit dependence, we penalize
departure from the independent coupling using the KL divergence (Kullback and Leibler, 1951;
Cover and Thomas, 2006),
                                                 Z                       
                                                                  dπ
                              DKL (π∥P ⊗ µ) =        log                      dπ.
                                                               d(P ⊗ µ)

All logarithms are natural and the ratio d(Pdπ⊗µ) compares the joint distribution with the distribution
obtained under independence. With a regularization parameter λ > 0, we choose

                           πλ ∈ arg min {Eπ c(W, Ξ) + λDKL (π∥P ⊗ µ)}.
                                 π∈Π(P ,µ)

The cost favors particular token–pseudorandomness pairs, while the KL penalty limits the resulting
dependence. The marginal constraints preserve the NTP distribution after averaging over keys.
    Appendix B extends this formulation to general f -divergences. Within this framework, several
existing watermarks arise from speciﬁc choices of the pseudorandom distribution, cost and regu-
larizer (Appendix B.3). Appendix B.4 further characterizes the limiting behavior of the optimal
coupling as λ → 0 and λ → ∞.

Information and entropy. The coupling determines how much sampling randomness remains
once the keyed pseudorandomness is ﬁxed. We measure uncertainty in the original NTP distribution
                                    P
by its Shannon entropy, H(P ) = − w∈V Pw log Pw , with the convention 0 log 0 = 0. Given Ξ = ξ,
the conditional sampling entropy is H{π(· | ξ)}. Averaging over Ξ gives the average retained entropy,
equal to the conditional entropy Hπ (W | Ξ) = EΞ H{π(· | Ξ)}. The reduction from the original
entropy is the mutual information, denoted by Iπ (W ; Ξ), which measures dependence between the


                                                     3

## Page 4

textGrain watermarking


token and the keyed pseudorandomness. For every coupling with marginals P and µ, this reduction
also equals the KL divergence from independence (Cover and Thomas, 2006):

                           DKL (π∥P ⊗ µ) = Iπ (W ; Ξ) = H(P ) − EΞ H{π(· | Ξ)}.

The KL divergence thus equals the average entropy loss caused by watermarking.


3        textGrain: watermarking with block OT
3.1      Watermark embedding
We apply OT to blocks of tokens to reduce computational cost while retaining relative token
probabilities within each block. An entropy budget limits the average loss of sampling entropy
to a fraction β ∈ [0, 1] of the NTP entropy. Figure 1 illustrates the construction: (a) partition
the vocabulary, (b) construct a coupling under the budget, then (c) sample a block and a token.
Algorithm 1 summarizes the embedding procedure at a single position.
a Vocabulary blocks                       b Entropy-constrained OT                               c Token sampling
      Prefix                          Context window +           Key
The morning was ___

 Token distribution   Keyed blocks
warm          0.30                           Cost table                       Selected column
                      warm                                                                      Block probabilities   Within a block
                               0.40
cold         0.25     calm
                                                               Sinkhorn +                                  0.04           cold         Next token
mild         0.15                                             budget update
                      cold                                                                                 0.69                           cold
                               0.35
calm         0.10     sunny                                                                                              sunny
             0.10                                                                                          0.27
sunny                 mild
                               0.25
bright       0.10     bright


Figure 1: Embedding a watermark with block OT. a, The key and context window determine
how tokens are grouped into blocks, shown in diﬀerent colors. Each block’s probability is the sum of
its tokens’ NTP probabilities. b, OT uses the cost table to construct a coupling under the entropy
budget. Darker cells indicate lower costs, and larger circles indicate higher joint probabilities. The
four columns each have probability 1/4. c, Normalizing a keyed column gives the probabilities for
sampling a block. A token is then sampled within the selected block in proportion to its original
NTP probability. The blue tokens show the two-token context window used by the watermark in
this example.


Vocabulary blocks. Let P be the NTP distribution after any temperature scaling, top-k trun-
cation or top-p (nucleus) truncation (Holtzman et al., 2020), and let A = {w : Pw > 0} be its
support. For a chosen number of blocks B, write [B] = {1, . . . , B}. A keyed partition g : V → [B]
assigns each token to a block. The partition depends only on the key and context window, so the
detector can reconstruct it without access to P . The block probabilities are
                                                          X
                                       Pbblk =                       Pw ,            b ∈ [B].                                                (1)
                                                 w∈A:g(w)=b


Coupling under an entropy budget. We couple the block distribution P blk to m equally likely
columns. The coupling π assigns joint probability π(b, j) to each pair (b, j) ∈ [B]×[m]. Its row sums
equal the block probabilities Pbblk , and each column sums to 1/m. These constraints ensure that


                                                                 4

## Page 5

textGrain watermarking


Algorithm 1 Embedding a watermark with block OT and an entropy budget
Require: NTP distribution P , secret key, context window, block count B, column count m, and
    target entropy-loss fraction β
 1: Construct the keyed partition g
 2: Aggregate the block probabilities using (1)
 3: Generate the cost table c(b, j) = −Gbj from standardized Gumbel variables
 4: Compute a coupling with the prescribed marginals, targeting loss βH(P ) using Algorithm C.1.
 5: Select the keyed column J, then sample a block and token using (4)


selecting a column uniformly and then sampling a block from its conditional distribution recovers
P blk on average.
    To guide the choice of coupling, we assign a pseudorandom cost to each block–column pair.
The key and context window generate standard Gumbel variables Zbj with      √ distribution function
FG (z) = exp{− exp(−z)}. We standardize them as Gbj = (Zbj − γ)/(π/ 6), giving zero mean
and unit variance, where γ is the Euler–Mascheroni constant and π ≈ 3.14159 is the mathematical
constant. Setting c(b, j) = −Gbj makes lower-cost pairs correspond to larger Gumbel values. Under
an idealized pseudorandomness assumption, the Zbj at each context are independent standard
Gumbel variables.1
    We limit the dependence introduced by this coupling through an entropy budget. Write um =
(1/m, . . . , 1/m) as the uniform
                                 distribution
                                            over [m]. Because relative probabilities within each
block are unchanged, DKL π P ⊗ um equals the average loss of NTP entropy across columns.
                                  blk

We therefore minimize the expected cost subject to an upper bound βH(P ) on this loss:

                              X
                              B X
                                m                                                       
                 min                    π(b, j)c(b, j)    subject to   DKL π P blk ⊗ um ≤ βH(P ).               (2)
            π∈Π(P blk ,um )
                              b=1 j=1

Introducing a nonnegative multiplier λ ≥ 0 for the constraint gives the regularized problem:
                                                                                              
                                            XB X
                                                m                                            
                   πλ ∈        arg min                   π(b, j)c(b, j) + λDKL π P blk ⊗ um        .            (3)
                          π∈Π(P blk ,um )                                                    
                                               b=1 j=1

The constrained and regularized formulations in (2) and (3) are equivalent for a suitable choice of
λ under mild regularity conditions (see Proposition B.7). The target fraction β speciﬁes how much
of the NTP entropy may be lost, while the regularization parameter λ controls the penalty on that
loss. Larger λ generally leads to less entropy loss and is therefore used to target smaller β (see
Proposition C.2). A zero budget forces independence, whereas a positive budget need not be fully
used, as the marginals constrain the attainable loss.

Numerical solution and conﬁguration. We solve the regularized OT problem in (3) by alter-
nating a single step of Sinkhorn iteration with an adjustment of λ toward the target entropy-loss
fraction. A Sinkhorn iteration rescales the rows of the current candidate coupling matrix to match
the block probabilities P blk , then rescales its columns to sum to 1/m (Cuturi, 2013). Since the
column update can change the row sums, a marginal correction is used to enforce both marginal
   1
    This assumption means that, when the key is drawn randomly from its prescribed distribution, distinct contexts
generate independent draws, while repeated contexts reuse the same values. The partition, cost table and column
selection use distinct input labels in the keyed pseudorandom construction, so their outputs are treated as mutually
independent under this idealization. See Assumption D.1.


                                                              5

## Page 6

textGrain watermarking


constraints before evaluating the entropy loss and sampling (Altschuler et al., 2017, Algorithm 2).
The solver stops when the achieved entropy-loss fraction is within tolerance of the target β, or after
Nit iterations. At termination, marginal correction ensures that the returned coupling preserves
unbiasedness regardless of Nit . With too few iterations, the achieved entropy-loss fraction may
diﬀer from β by more than the speciﬁed tolerance. Nevertheless, our experiments show that even a
small number of iterations can yield a detectable watermark signal. Algorithm C.1 in Appendix C
gives the full algorithm.
    The tuple (B, m, Nit , β) speciﬁes the watermark conﬁguration: the block count, column count,
maximum number of solver iterations, and target entropy-loss fraction, respectively. The cost table
has B rows and m columns. In the full-vocabulary conﬁguration, each token has its own block, so
B = |V|. Smaller B reduces the size of the OT problem by grouping tokens.

Token sampling. Let π ⋆ denote the coupling returned by Algorithm C.1 for target entropy-loss
fraction β. The key and context window select a column J. Under the idealized pseudorandomness
assumption, J is uniform over [m] given the partition and cost table. If J = j, we sample a block
b with probability r(b | j) = mπ ⋆ (b, j), then sample a token within that block in proportion to its
original NTP probability. This gives the conditional token distribution Q(· | j):

                                                         Pw
                            Q(w | j) = mπ ⋆ {g(w), j}    blk
                                                              ,   w ∈ A,                          (4)
                                                        Pg(w)

with Q(w | j) = 0 outside A. In this construction, taking expectation over J recovers the NTP
                 P
distribution: m−1 j Q(w | j) = Pw . Moreover, the average retained entropy is

                                 1 Xm                                         
              EJ H{Q(· | J)} =         H{Q(· | j)} = H(P ) − DKL π ⋆ P blk ⊗ um .
                                 m j=1

A coupling satisfying (2) thus retains at least a fraction 1 − β of NTP entropy on average across
columns.

Compatibility with speculative sampling. To accelerate watermarked generation, textGrain
can be combined with speculative sampling (Leviathan et al., 2023; Chen et al., 2023). In speculative
sampling, a smaller draft model proposes several tokens, which a larger target model evaluates in
parallel in a single forward pass to determine which to accept. Both models apply textGrain using
a shared secret key, and the block construction reduces the watermarking cost for each model. One
can further use block veriﬁcation to jointly evaluate the draft tokens and determine how many
consecutive tokens to retain. It retains at least as many draft tokens on average as standard token-
by-token veriﬁcation and can reduce the number of target-model calls needed for generation (Hu
and Huang, 2024a; Sun et al., 2025). Appendix E gives the full algorithm and its guarantees.

3.2   Watermark detection
Reconstructing the scores. The coupling favors block–column pairs with smaller costs, so
detection tests whether the observed tokens produce smaller costs than expected without water-
marking (Figure 2). Using the same tokenizer and watermark conﬁguration as generation, the
detector reconstructs the partition, cost table and selected column from the key and context win-
dow. The observed token identiﬁes its block, which together with the selected column determines
the cost. This requires neither the coupling nor access to the generating model or entropy budget.


                                                  6

## Page 7

textGrain watermarking


    a Identify token block                        b Recover token score                           c Test for watermark
                                            Context window +          Key


                             Keyed blocks              Cost table           Selected column
           Context window
                                                                                              Each position
        The morning was      warm                                                Transformed
                                                                                                                                      Null distribution
                             calm                                                   score
         cold and bright.                                                                                            Test statistic
                                                                       Transform
                             cold
                             sunny
                                                                                     Y4                                  Σ Yt

                             mild
                             bright                                                               Y1, Y2, …, Yn                              Observed value
                                                     Selected entry



Figure 2: Detecting the watermark from the observed text. a, The detector identiﬁes the
block containing the observed token. Blue text shows the two-token watermark context window
used in this example. b, The key and context window reconstruct the cost table and selected
column (black outline). The observed entry (jade outline) is transformed into the score Y4 for the
token cold. c, Scores from the retained positions are summed and compared with the distribution
expected for unwatermarked text.

Detection statistic and calibration. Let ct be the reconstructed cost √     at scored position t.
Reversing the standardization recovers the original Gumbel value Zt = γ −(π/ 6)ct . We transform
these values into detection scores and sum them (Aaronson, 2023):

                                                                                                       X
                                                                                                       n
                                            Yt = − log{1 − FG (Zt )},                     Sn =                Yt ,                                        (5)
                                                                                                       t=1

where n is the number of scored positions. Smaller costs give larger scores, so a large value of Sn
                                                                                             P
provides evidence of watermarking. We also evaluate the proxy-entropy-weighted statistic t ωt Yt
from Sander et al. (2026). Its weight ωt increases with the NTP entropy at position t, which is
estimated by an open-source proxy model.
    Our default calibration uses Monte Carlo simulation with M = 10,000 independent keys unless
otherwise stated, drawing keys from the same distribution as the tested key while keeping the
observed text ﬁxed (Kuditipudi et al., 2024; Piet et al., 2025). For both the tested key and each
simulated key, we reconstruct the scores and retain only the ﬁrst occurrence of each (context win-
dow, block) pair to avoid counting repeated table entries. The simulated statistics determine the
upper-tail threshold at the chosen false positive rate (FPR) α, and we declare a watermark when
the statistic under the tested key exceeds this threshold. Under the idealized pseudorandomness as-
sumption, the unweighted sum after deduplication follows a Gamma distribution for unwatermarked
text. Monte Carlo calibration does not require independent exponential scores. Appendix D.1 gives
the calibration rule and its false positive guarantee. Increasing β allows more entropy loss and can
improve detection power at the expense of diversity. Appendix D.2 characterizes this trade-oﬀ
under a Gaussian likelihood-ratio limit.


4       Main experiments
We evaluate the trade-oﬀ between watermark detection and generation diversity, then examine
whether textGrain changes performance across tasks and reasoning settings.




                                                                            7

## Page 8

textGrain watermarking


4.1   Models, datasets, and baselines
Models and generation. Unless otherwise stated, experiments use GPT-5.6 Sol (OpenAI,
2026a) without speculative sampling, with temperature 1.0, top-p = 1.0, and top-k = 100. We
evaluate 1,000 distinct questions randomly sampled from the KILT ELI5 validation split (Fan
et al., 2019). Every watermarking scheme is evaluated on the same set of questions, and each
method’s watermark key conﬁguration is held ﬁxed across all questions and generation attempts.
We use a watermark context length of Lctx = 3 native model tokens. We analyze the ﬁrst 300
native model tokens of each response. Responses shorter than 300 tokens are discarded and not
regenerated.

Baselines and parameters. We compare textGrain with SynthID-Text (Dathathri et al., 2024)
and TextSeal (Sander et al., 2026), varying the number of tournament layers Llayer for SynthID-Text
and the key-switching probability pmix for TextSeal. For textGrain, we vary the target entropy-loss
fraction β and report three conﬁgurations: (B, m, Nit ) = (32, 64, 5), (32, 64, 20), and (|V|, 64, 20).
The last is the full-vocabulary conﬁguration, in which each block contains a single token. Unwater-
marked generation serves as the diversity reference. Figure 3 reports detection power at a nominal
false positive rate of 1%. Appendix F.1 describes how the thresholds are calibrated.

4.2   Detectability–diversity trade-oﬀ
Diversity metrics. We now examine the detectability–diversity trade-oﬀ of textGrain and com-
pare it with the baselines. We quantify generation diversity with two metrics. The ﬁrst is Self-
BLEU-4, which measures the n-gram overlap, for n = 1, . . . , 4, among responses generated for the
same question (Zhu et al., 2018). For each question, we make 20 generation attempts with diﬀer-
ent random seeds and keep the responses that meet the length requirement above. Each retained
response is scored against the other retained responses to the same question, and the scores are
averaged. A lower Self-BLEU-4 indicates less overlap and therefore greater diversity. The second
is empirical entropy retention, denoted by R b n , evaluated at n = 300 tokens per response. This
metric is the ratio of total conditional sampling entropy to total original NTP entropy across the
evaluated responses. It measures how much sampling randomness the watermark preserves, and it
ties the empirical comparison directly to our entropy-based formulation of diversity. Appendix F.2
details the metric computations.

Detectability–diversity trade-oﬀ results. At comparable detection power, textGrain gener-
ally attains lower Self-BLEU-4 than the TextSeal settings tested and remains competitive with
SynthID-Text (Figure 3a). Across the high-power range shown, stronger detection comes with
higher Self-BLEU-4 for all methods. The comparison thus reveals both the diversity cost of a
stronger watermark and the more favorable balance that textGrain strikes relative to the baselines.
    Entropy retention gives a consistent picture (Figure 3b). At comparable detection power,
textGrain retains more sampling entropy than TextSeal and follows a trend similar to that of
SynthID-Text. In this experiment, TextSeal reaches a maximum entropy retention of 35.82% at
pmix = 0.5, where the two keys are selected with equal probability, whereas textGrain and SynthID-
Text also cover higher retention levels. textGrain and SynthID-Text diﬀer in how the trade-oﬀ is
parameterized. SynthID-Text adjusts watermark strength through the integer number of tourna-
ment layers Llayer , which yields a discrete set of operating points. textGrain instead sets the target
entropy-loss fraction β continuously, so intermediate levels of entropy reduction can be targeted
directly.


                                                  8

## Page 9

textGrain watermarking



                                                                      textGrain · B = 32, Nit = 20              textGrain · B = ||, Nit = 20      TextSeal
                                                                      textGrain · B = 32, Nit = 5               SynthID-Text

                  a                                                                                                  b
                  100%                                                                                               100%


                      98%
                                                                                                                       90%

                      96%




Detection power
                                                                                                                       80%                           Detail near β = 0.36

                      94%
                                                                                                                               94%
                                                                                                                       70%
                      92%




                                   Unwatermarked
                                                                                                                       60%
                      90%                                                                                                      92%

                                                                                                                                     0.63            0.66              0.69
                      88%                                                                                              50%

                            0.50                   0.52    0.54    0.56      0.58      0.60          0.62                    0.0            0.2      0.4         0.6          0.8   1.0
                                                   Self-BLEU-4 (lower is more diverse)                                                              Entropy retention
                                                                                                                                                  (higher retains more)


Figure 3: Trade-oﬀ between detection power and generation diversity. a, Detection power
versus Self-BLEU-4 for textGrain, SynthID-Text and TextSeal. The dashed line marks unwater-
marked generation. b, Detection power versus entropy retention. The gray box marks the region
enlarged in the inset. Circles mark the three textGrain conﬁgurations at β = 0.36. Each textGrain
curve varies β continuously, whereas each SynthID-Text point corresponds to an integer Llayer .

    At β = 0.36, the two B = 32 conﬁgurations retain 66.27% and 66.72% of the original NTP
entropy, with detection powers of 92.80% and 92.94% for Nit = 5 and 20, respectively. The full-
vocabulary conﬁguration retains 64.87% with a detection power of 94.25%, comparable to the
94.62% power of TextSeal at pmix = 0.5 at a higher entropy retention. Among the textGrain
conﬁgurations at the same β, the higher power of the full-vocabulary conﬁguration comes at the
cost of lower entropy retention. The inset highlights these diﬀerences, while the full curves allow
comparison at matched entropy retention. We observe similar trade-oﬀs with the open-weight
Qwen3-8B model, where settings with similar Self-BLEU-4 scores can diﬀer in entropy retention
(Appendix F.4).

Speculative sampling. We next ask whether the detection power and diversity of textGrain
carry over to speculative sampling. Under the idealized pseudorandomness assumption, shared-key
speculative sampling preserves both unbiasedness and the average retained entropy. We compare
autoregressive (AR) and speculative (SD) generation on 1,000 KILT ELI5 questions with GPT-5.6
Sol (OpenAI, 2026a) as the target model, generating two responses per question at each block
count B ∈ {16, 32, 64} to compute Self-BLEU-4. We set (m, Nit , β) = (64, 5, 0.36) for textGrain,
and include full-vocabulary AR as a reference. Appendix F.3 gives the generation settings.
    Figure 4 shows that AR and SD achieve similar detection power and Self-BLEU-4 at all three
block counts. Increasing B to 64 brings detection power closer to the full-vocabulary reference.
Self-BLEU-4 varies little across the tested block counts under both AR and SD. These results
indicate that the detectability–diversity trade-oﬀ of textGrain is largely preserved under speculative
sampling, supporting its integration into accelerated LLM inference.




                                                                                                            9

## Page 10

textGrain watermarking



                                                           AR · full vocabulary          Autoregressive (AR)                             Speculative (SD)
              a                                                                                                   b
                                                                                                                      0.24
                  95%

                                                                                                                      0.23




                                                                                                 Self-BLEU-4
                  90%
                                                                                                                      0.22




Detection power
                  85%                                                                                                 0.21




                                                                                            (lower is more diverse)
                                                                                                                      0.20
                  80%
                                                                                                                      0.19
                  75%
                                                                                                                      0.18

                  70%                                                                                                 0.17
                               16                 32                          64                                                   16                       32                    64
                                             Block count B                                                                                          Block count B


Figure 4: Detection power and diversity under speculative sampling. Detection power and
Self-BLEU-4 of textGrain as a function of the block count B, under direct AR and SD generation.
The dashed line and shaded band show the full-vocabulary AR reference. Error bars and shaded
bands are 90% conﬁdence intervals from 20,000 prompt-paired bootstrap resamples. Self-BLEU-4
here compares two complete responses per question and is not directly comparable with Figure 3a.

                                                                                  Unwatermarked                              textGrain

                                                                     HealthBench
                    a          GPQA Diamond            b             Professional                         c                     MMMU-Pro                d          BrowseComp OSS
                  100%



                  80%



                  60%




Benchmark score
                  40%
                         Low   Med   High   XH   Max        Low     Med    High     XH   Max                          Low            High         Max       Low     Med   High   XH    Max

                                                                                                                                 MRCR v2                              MRCR v2
                    e           DeepSWE v1.1           f           OSWorld v2 offline                     g                     256K–512K               h             512K–1M
                  100%



                  80%



                  60%



                  40%
                         Low         High        Max         Low           High          Max                          Low            High         Max        Low          High         Max
                                                                                     Reasoning effort


Figure 5: Task performance across reasoning levels. Benchmark scores for GPT-6 Astra
with and without textGrain in Standard reasoning mode across reasoning-eﬀort levels. Gray circles
denote unwatermarked generation and blue squares denote textGrain. Med and XH denote medium
and extra-high eﬀort, respectively. Error bars show the reported 90% conﬁdence intervals, truncated
at 100% where necessary.


                                                                                         10

## Page 11

textGrain watermarking


4.3   Performance across tasks and reasoning settings
To assess whether textGrain aﬀects task performance, we evaluate GPT-6 Astra (OpenAI, 2026b)
with and without textGrain on benchmarks spanning four categories. For domain-speciﬁc question
answering, we use GPQA Diamond for science (Rein et al., 2023) and HealthBench Professional
for clinical tasks (Hicks et al., 2026). For multimodal reasoning, we use MMMU-Pro (Yue et al.,
2025). For agentic tasks, we use BrowseComp OSS for browsing (Wei et al., 2025), DeepSWE v1.1
for software engineering (Datacurve, 2026), and OSWorld v2 oﬄine for computer use (Xie et al.,
2024). We run DeepSWE using our own evaluation software. For long-context retrieval, we use
MRCR v2 at two context-length ranges (OpenAI, 2025a). All benchmarks are run in Standard
reasoning mode at low, high, and max reasoning eﬀort, with medium and extra-high eﬀort added
for GPQA Diamond, HealthBench Professional, and BrowseComp OSS. Across these benchmarks,
textGrain uses the ﬁxed conﬁguration (B, m, Nit , β) = (32, 64, 5, 0.36). Response generation uses
temperature 1.0 and top-p = 1.0, and scoring and generation protocols follow each benchmark.
    Figure 5 shows that textGrain and unwatermarked scores remain close across all benchmarks
and reasoning-eﬀort levels. On GPQA Diamond, HealthBench Professional, and MMMU-Pro, the
two curves nearly coincide, with small observed score diﬀerences across reasoning-eﬀort levels. On
BrowseComp OSS, textGrain retains the gain from low to higher reasoning eﬀort, and on DeepSWE
and OSWorld it follows the same broad trends. On MRCR, both context-length ranges maintain
high scores, with wider uncertainty at the longer range. Together, these results suggest that the
tested watermark conﬁguration preserves task performance across a range of capabilities, not only
on the open-ended generation task used to measure diversity. Further details of the experimental
setup are provided in Appendix F.5.

4.4   Additional capabilities across model families
We evaluate six models from several model families on text naturalness (a rating of how natural
the generated text reads), multi-tool task completion on Toolathlon (Li et al., 2026a), and software
engineering across programming languages (Figure 6). Each comparison uses the same model,
task and reasoning-eﬀort setting, with and without textGrain. Naturalness scores remain close,
while tool-use and software-engineering scores show small diﬀerences with no consistent direction
of change. These results suggest that textGrain preserves generation quality and task performance
across the evaluated model families. Appendix F.8 extends the comparison to additional models
and tasks, including coding problems, retail and airline customer-service tasks from τ -bench (Yao
et al., 2024), multimodal reasoning, scientiﬁc and clinical tasks, browsing, computer use and long-
context retrieval. These evaluations show broadly similar performance with and without textGrain,
although the size and direction of the diﬀerences vary across tasks and reasoning settings.




                                                11

## Page 12

textGrain watermarking



                                                                  Unwatermarked               textGrain

                          a                               b                                               c

 GPT-5.4 mini · Reasoning off


          GPT-5.4 mini · High


 GPT-5.4 nano · Reasoning off


         GPT-5.4 nano · High


           GPT-5.6 Sol · Low


           GPT-5.6 Sol · High


             GPT-6 Sol · Low


             GPT-6 Sol · High


           GPT-6 Luna · Low


           GPT-6 Luna · High


           GPT-6.1 Sol · Low


           GPT-6.1 Sol · High


                                4.0        4.5      5.0       0        20      40      60         80          0.0   0.2   0.4   0.6      0.8
                                Naturalness score                      Toolathlon score (%)                           Mean task reward


Figure 6: Additional capabilities across model families. a, Text naturalness on its native
rating scale. b, Toolathlon mean task score (%). c, Multilingual software-engineering mean task
reward. Each row identiﬁes a model and reasoning-eﬀort setting. Gray circles and blue squares
denote unwatermarked and textGrain means, respectively. Horizontal bars show the reported
intervals.

5      Additional analyses
The following analyses examine parameter choices, detection rules, performance across languages,
false positive calibration and robustness to editing.

5.1      Sensitivity to block count and column count
We assess the sensitivity of textGrain to the block count B and the column count m, ﬁxing Nit = 5
and a block-normalized information target of 0.36 (Appendix F.6). This separate evaluation uses
GPT-5.4 on 1,000 ELI5 questions, with ten generation attempts per question, and analyzes the
ﬁrst 300 native model tokens of each eligible response. We test all nine combinations of B, m ∈
{16, 32, 64}.
    Detection power varies moderately across block and column counts, ranging from 79.61% to
87.60%, while Self-BLEU-4 remains nearly unchanged (0.5229–0.5276), despite a 3.13-percentage-
point range in entropy retention (Figure 7). Under this budget convention, larger B is associated
with higher power and lower entropy retention at each ﬁxed m. Because larger B generally raises
block entropy, the ﬁxed block-normalized information target permits more token-level entropy loss,
which can contribute to this pattern. Increasing m from 16 to 32 also improves power, although
a further increase to 64 does not consistently do so. Increasing the iteration limit from 5 to 20
has little eﬀect on any of the three metrics: power and entropy retention change by at most 0.56


                                                                  12

## Page 13

textGrain watermarking


      a                                                                 b                                                                     c

                 16      79.6%       83.0%         85.0%                           16      0.5247         0.5263       0.5259                            16      68.5%        68.1%        68.0%




 Block count B                                                     Block count B                                                         Block count B
                 32      80.7%       86.5%         85.6%                           32      0.5234         0.5239       0.5229                            32      66.8%        66.4%        66.3%



                 64      84.4%       87.3%         87.6%                           64      0.5238         0.5276       0.5272                            64      66.0%        65.6%        65.4%

                          16           32           64                                       16             32              64                                    16            32             64
                                 Column count m                                                      Column count m                                                      Column count m

                 75.0%               82.5%                 90.0%                   0.500                   0.525                 0.550                   65.0%                67.0%                 69.0%
                                 Detection power                                                       Self-BLEU-4                                                       Entropy retention
                                                                                                  (lower is more diverse)                                              (higher retains more)


Figure 7: Sensitivity to block count and column count. GPT-5.4 results at a block-normalized
information target of 0.36 and Nit = 5, using 1,000 ELI5 questions and ten attempts per question.
a, Detection power at nominal 1% FPR. b, Self-BLEU-4, using each setting’s eligible responses as
within-question references. Lower values indicate less overlap. c, Entropy retention. Higher values
indicate more retained sampling entropy.

and 0.47 percentage points, respectively, and Self-BLEU-4 by less than 0.0014 for every (B, m) pair
(Figure F.2). Appendix F.4 further examines conﬁguration selection on Qwen3-8B.

5.2                   Detection-rule comparison
We assess whether alternative detection rules improve detection power without changing the wa-
termark or the generated text. All detectors score the ﬁrst 300 native model tokens of the same
textGrain responses. Besides the unweighted statistic Sn in (5), we evaluate the proxy-entropy-
weighted statistic of Sander et al. (2026), which gives more weight to positions with higher NTP
entropy, estimated by gpt-oss-20b or gpt-oss-120b (OpenAI, 2025b). As a supplementary compar-
ison, we also include a Kolmogorov–Smirnov (KS) test (Smirnov, 1948). Appendix F.2 gives the
weighting formula and implementation details.
    We ﬁnd that entropy weighting improves detection power across all three conﬁgurations,
(B, m, Nit ) = (32, 64, 5), (32, 64, 20) and (|V|, 64, 20) (Figure 8). The gains are largest at smaller β,
where the watermark signal is weaker. At larger β, both statistics approach saturation and their
diﬀerence narrows. Because all detectors score the same responses, the improvement requires no
change to generation and leaves diversity unaﬀected. The two proxy models give similar power,
suggesting limited beneﬁt from the larger proxy. The supplementary KS test has lower power
throughout the displayed range. The trends are similar for the block-based and full-vocabulary
conﬁgurations, indicating that the beneﬁt of weighting does not depend on a particular block
conﬁguration. In our main evaluations, we nevertheless use the unweighted statistic. It avoids the
cost of proxy-model inference and achieves detection power similar to entropy weighting in the
high-power regime.

5.3                   Performance across the 24 oﬃcial European Union languages
We evaluate all 24 oﬃcial languages of the European Union (EU), examining variation in detection
power and the eﬀect of adjusting watermark strength. We start from 500 synthetic open-ended
English prompts, with 100 prompts in each of ﬁve categories: science, history and culture, prac-
tical tasks, products, and notices. Translations into the other 23 oﬃcial EU languages give 500
prompts per language. GPT-5.6 Sol with speculative sampling generates one complete response

                                                                                                         13

## Page 14

textGrain watermarking



                                                                       Unweighted statistic                 Proxy-entropy-weighted statistic · gpt-oss-20b
                                                                       KS test                              Proxy-entropy-weighted statistic · gpt-oss-120b

                   a                              B = 32, Nit = 5               b                       B = 32, Nit = 20                                     c                   Full vocabulary, Nit = 20
                  100%



                   80%




Detection power
                   60%



                   40%



                   20%
                          0.1          0.2         0.3     0.4   0.5     0.6         0.1        0.2         0.3          0.4           0.5          0.6              0.1        0.2         0.3          0.4         0.5    0.6
                                             Entropy-loss target β                                    Entropy-loss target β                                                            Entropy-loss target β


Figure 8: Detection power with diﬀerent scoring rules. Detection power versus the entropy-
loss target β for diﬀerent detectors. Panels show three watermark conﬁgurations, each evaluated at
300 native model tokens. Shading indicates 90% pointwise conﬁdence intervals from 2,000 question-
cluster bootstrap resamples.

per prompt, using temperature 1.0, top-p = 1.0 and top-k = 100. Responses are not truncated to
a ﬁxed analysis length. Our watermark uses the conﬁguration (B, m, Nit , β) = (32, 64, 5, 0.36). We
manually increase β for 11 languages with initial detection power below 60%, retaining β = 0.36
for the other 13 languages.

                                                                               Detection at β = 0.36                     Gain after increasing β
                  100%


                  80%




Detection power
                                                                                                                                                                                                                           60%
                  60%                                                                                                                                                                                                      reference
                                                                                                                  0.45
                                                                                                        0.49               0.49              0.49             0.44                      0.45
                                                                                                                                  0.49                0.54
                  40%          0.60                                                             0.60                                                                            0.55



                  20%


                   0%
                           ian    a ti       ch     ish      Du   tch           ch    an      k        n       h     lia       tvi       ian     lte se              se    ian         ak      ian    h        ish
                                      an                   En                              ee         ria   Iris         n        an                                                                 nis
                         ar                Cz     Da
                                                               gli sh          en    rm    Gr     ga                Ita                an       Po                 ue      an    Slov       en             Sw
                       Bu       Cr            e      n
                                                          Es to n ian          Fr   Ge                                       La               Ma
                                                                                                                                                   lis h         tu g                             Sp         ed
                          lg       o                       Fin  nis                             Hu                                 hu                                   Ro              Slov         a
                                                                    h                              n                              Lit                        Po            m
                                                                                                                                                                r


Figure 9: Watermark detection across the 24 oﬃcial EU languages. Dark blue bars show
detection at β = 0.36. Light blue extensions show the increase after raising β for languages with
initial detection power below 60%. White numbers inside the dark blue bars, immediately below
the light blue extensions, indicate the adjusted β values for those 11 languages. The other 13
languages retain β = 0.36. The dashed line marks 60% detection power. Error bars are 95%
Wilson conﬁdence intervals (Wilson, 1927) for the ﬁnal detection power.

   We observe detectable watermark signals across all 24 languages, with substantial variation in
power at β = 0.36 (Figure 9). Raising β improves power in the adjusted languages and narrows the
gap to languages with higher initial detection power. This illustrates how the entropy-loss budget
can adapt watermark strength across languages without changing the underlying construction.

                                                                                                            14

## Page 15

textGrain watermarking


Some languages remain below the 60% target, so the adjustment does not eliminate all variation.
These ﬁndings describe the prompt set used to select β and require evaluation on independent
prompts to establish performance beyond that set.

5.4                                 Calibration at low false positive rates
The detection experiments above use a nominal FPR of 1%. We now assess calibration across a
wider range of nominal levels, using one million deduplicated, unwatermarked English Wikipedia
articles, with one 256-token preﬁx per article. Following prior natural-text checks of empirical Type
I error (Fernandez et al., 2023; Sander et al., 2026), we compare empirical FPRs with nominal levels
from 10−1 to 10−5 . We evaluate the unweighted statistic and its proxy-entropy-weighted version.
Motivated by prior work on goodness-of-ﬁt testing for watermark detection (He et al., 2025b),
we also include a KS test (Smirnov, 1948). We ﬁx m = 64 and β = 0.36 and compare three
conﬁgurations: (B, Nit ) = (32, 5), (32, 20) and (|V|, 20).

                                                                B = 32, Nit = 5, 20             Full vocabulary, Nit = 20       Empirical = nominal FPR

                              a             Unweighted statistic               b             Proxy-entropy-weighted statistic       c                     KS test
                              2.5




Empirical FPR / nominal FPR
                              2.0


                              1.5


                              1.0


                              0.5


                              0.0
                                    10−5   10−4      10−3   10−2        10−1          10−5       10−4        10−3     10−2   10−1       10−5     10−4      10−3     10−2   10−1
                                                  Nominal FPR                                           Nominal FPR                                     Nominal FPR


Figure 10: Calibration at low false positive rates. Ratio of empirical to nominal FPR on one
million unwatermarked English Wikipedia articles, using one 256-token preﬁx per article. a, Un-
weighted statistic. b, Proxy-entropy-weighted statistic. c, KS test. The B = 32 curve covers
both Nit = 5 and 20, which give identical detection statistics. The dotted line at 1 marks equality
between empirical and nominal FPR. Error bars show pointwise exact 95% binomial conﬁdence
intervals divided by the corresponding nominal FPR.

    Empirical FPRs broadly track the nominal levels across four orders of magnitude (Figure 10).
For the unweighted and proxy-entropy-weighted statistics, the full-vocabulary conﬁguration (B =
|V|) has empirical-to-nominal FPR ratios close to 1, while the B = 32 conﬁguration shows modest
upward deviations at several levels. The KS test also shows close agreement with the nominal
levels for both the block-based and full-vocabulary conﬁgurations. At a nominal FPR of 10−5 , false
positive counts are small, and the conﬁdence intervals remain wide relative to the nominal level.
These results provide an empirical check of the implemented thresholds. Further experimental
details are provided in Appendix F.6.

5.5                                 Robustness to text editing
We evaluate whether the watermark signal survives word deletion and synonym substitution, fol-
lowing prior text-editing evaluations (Piet et al., 2025; Liang et al., 2025). The experiment uses


                                                                                                        15

## Page 16

textGrain watermarking


GPT-5.4 on 1,000 ELI5 questions, with 20 generation attempts per question and conﬁguration. We
edit the ﬁrst 300 native model tokens of each eligible response. Deletion removes 10% or 20% of
the words, and synonym substitution attempts to replace each word with probability 0.1 or 0.2.
Each edit is applied to the original response, and detection is run on the complete edited text at a
nominal FPR of 1%. To make the comparison fair, we choose conﬁgurations with similar empirical
entropy retention: textGrain with (B, m, Nit , β) = (32, 64, 20, 0.68), SynthID-Text with Llayer = 14,
and TextSeal with pmix = 0.5. On the original responses, they retain 37.39%, 36.60% and 36.79%
of the NTP entropy, respectively.

                                                  ̂                                                         ̂                                    ̂
                              textGrain (β = 0.68, Rn = 37.39%)    SynthID-Text (Llayer = 14, Rn = 36.60%)                 TextSeal (pmix = 0.5, Rn = 36.79%)

 a                                          Word deletion                                 b                                      Synonym substitution

                   90%                                                                                          90%


                   80%
                                                                                                                85%




 Detection power                                                                          Detection power
                   70%
                                                                                                                80%
                   60%

                                                                                                                75%
                   50%


                   40%                                                                                          70%

                         0%                      10%                     20%                                          0%                  10%                   20%
                                       Fraction of words deleted                                                             Substitution attempt probability


Figure 11: Robustness to text editing at similar entropy retention. Detection power of
GPT-5.4 responses under a, word deletion and b, synonym substitution. Zero denotes unedited
                                                         b n of each conﬁguration. Error bars are
text. Legend values give the empirical entropy retention R
pointwise 95% intervals from 2,000 question-cluster bootstrap resamples.

    Under all four editing conditions, textGrain attains higher detection power than both baselines
(Figure 11). After 20% of the words are deleted, its power is 47.26%, compared with 43.45% for
SynthID-Text and 38.78% for TextSeal. At a substitution probability of 0.2, the corresponding
powers are 80.37%, 78.14% and 71.62%. Deletion reduces power more than substitution, partly
because it changes more of the text. Substitution at probabilities 0.1 and 0.2 actually changes only
about 3% and 6% of the words, since many words have no eligible synonym. The advantage of
textGrain is even larger for Qwen3.5-27B (Qwen Team, 2026), including at higher entropy retention
(Appendix F.7).


6                    Discussion
Watermarking language model outputs requires balancing two competing goals: a detectable signal
and diverse, high-quality text. Existing unbiased watermarks preserve the next-token distribution
on average over keys, but they do not directly control how much sampling randomness remains
once the key is ﬁxed. textGrain makes this loss of sampling entropy an explicit design parameter.
Through the OT formulation, the parameter has a direct information-theoretic meaning, namely
the fraction of NTP entropy that the watermark may remove, and it can be set continuously rather
than chosen from a few discrete settings.
    Our experiments show that this control is practical. With vocabulary blocking, the coupling
is inexpensive to compute and closely reproduces the full-vocabulary trade-oﬀ. textGrain achieves
competitive detectability–diversity trade-oﬀs, retains its detection advantage after common text

                                                                                  16

## Page 17

textGrain watermarking


edits at matched entropy retention, and integrates with speculative sampling without changing its
output distribution. Across models, reasoning settings and benchmarks, task performance remains
close to that of unwatermarked generation. These properties make textGrain suitable for large-scale
deployment, where eﬃciency, output quality and diversity all matter.
    Our results are speciﬁc to the evaluated models, conﬁgurations and editing procedures. Exten-
sive edits can remove watermark evidence or disrupt the contexts used to reconstruct detection
scores (Dathathri et al., 2024), and short or low-entropy responses provide less evidence to begin
with. Failure to detect a watermark therefore does not establish its absence. In addition, with a
ﬁnite number of solver iterations, the achieved entropy loss can diﬀer from the requested budget.
    More broadly, we view textGrain as a principled tool for trading detection power against gener-
ation diversity in a controlled and interpretable way. The OT perspective also provides a common
framework for understanding existing watermarks as particular choices of pseudorandom distribu-
tion, cost and regularizer, and for constructing new ones with explicitly controlled diversity costs.
Natural extensions include semantic watermarks, which couple pseudorandomness with meaning-
level rather than token-level choices, and watermarks for other generative modalities such as images
and audio, where the same tension between detectability and diversity arises.




                                                 17

## Page 18

textGrain watermarking


Appendix contents
A Related work                                                                                         19
  A.1 Watermarking methods for language models . . . . . . . . . . . . . . . . . . . . . . .           19
  A.2 Unbiasedness and ﬁxed-key diversity . . . . . . . . . . . . . . . . . . . . . . . . . . .        19
  A.3 Coupling optimization and OT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         20
  A.4 Statistical inference for language-model watermarks . . . . . . . . . . . . . . . . . .          21

B Unbiased watermarking as regularized OT                                                              21
  B.1 Regularized OT for unbiased watermarking . . . . . . . . . . . . . . . . . . . . . . .           21
  B.2 Divergence, regularization and diversity . . . . . . . . . . . . . . . . . . . . . . . . .       22
  B.3 Existing watermarks in the OT framework . . . . . . . . . . . . . . . . . . . . . . . .          23
  B.4 Limiting behaviors of the regularized OT coupling . . . . . . . . . . . . . . . . . . .          26

C Block OT with entropy calibration: solver and guarantees                                             28
  C.1 Solving the OT problem under an entropy constraint . . . . . . . . . . . . . . . . . .           28
  C.2 Convergence and accuracy of entropy calibration . . . . . . . . . . . . . . . . . . . .          30
  C.3 Marginal preservation and entropy loss . . . . . . . . . . . . . . . . . . . . . . . . . .       32

D Watermark detection: calibration and power                                                           32
  D.1 Computing detection thresholds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       32
  D.2 The power–diversity trade-oﬀ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       33
  D.3 Weighted detection for textGrain . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       35

E Speculative sampling with a shared key                                                      36
  E.1 Generation and detection with speculative sampling . . . . . . . . . . . . . . . . . . 37
  E.2 Preservation of unbiasedness and sampling entropy . . . . . . . . . . . . . . . . . . . 38

F Additional experimental details                                                                      40
  F.1 Sampling and calibration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       40
  F.2 Diversity and detector implementation . . . . . . . . . . . . . . . . . . . . . . . . . .        40
  F.3 Speculative sampling evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      42
  F.4 Additional trade-oﬀs on Qwen3-8B . . . . . . . . . . . . . . . . . . . . . . . . . . . .         42
  F.5 Task and multilingual evaluations . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      42
  F.6 Parameter ablation and low-FPR validation . . . . . . . . . . . . . . . . . . . . . . .          44
  F.7 Robustness to text editing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     45
  F.8 Generation quality and task performance across models . . . . . . . . . . . . . . . .            46

G Proofs                                                                                               50
  G.1 Regularized OT representation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        50
  G.2 Tournament form . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      51
  G.3 Local universality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   52
  G.4 Hard limit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   53
  G.5 Block OT solver and entropy guarantees . . . . . . . . . . . . . . . . . . . . . . . . .         54
  G.6 Detection results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    56
  G.7 Speculative sampling guarantees . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        57




                                                   18

## Page 19

textGrain watermarking


A     Related work
A.1    Watermarking methods for language models
We brieﬂy review several overlapping directions in text watermarking to place our work in context,
without attempting an exhaustive survey. For broader overviews, see Zhao et al. (2025a); Liu et al.
(2024) and, for a statistical perspective, Ji et al. (2026, Section 4.2).
    Many watermarking methods bias the next-token prediction (NTP) distribution to improve
detectability. Green-list methods, for example, favor a keyed subset of tokens (Kirchenbauer et al.,
2023, 2024). Adaptive variants adjust the strength of this bias across tokens and contexts to balance
detectability and text quality (Liu and Bu, 2024; Huo et al., 2024; Cai et al., 2026). In contrast,
we focus on unbiased watermarking methods, which preserve the original NTP distribution after
averaging over the secret key. This helps preserve the model’s generative capabilities acquired
through large-scale pretraining and post-training.
    Other work seeks to equip watermarking methods with additional properties, such as attribu-
tion, security and robustness, which can be pursued alongside unbiasedness and diversity control.
Multi-bit watermarking methods encode identiﬁers or other metadata associated with a user, model
version, or generation session, to support source attribution (Fernandez et al., 2023; Yoo et al., 2023;
Xu et al., 2026; Chen et al., 2026). Cryptographic approaches also study preservation of the model’s
output distribution, often through computational indistinguishability: observers without the secret
key should be unable to eﬃciently distinguish watermarked outputs from ordinary model outputs,
even under repeated adaptive queries (Christ et al., 2024; Christ and Gunn, 2024). We take a
statistical perspective, studying the trade-oﬀ between detection power and ﬁxed-key generation
diversity under the constraint that averaging over keyed pseudorandomness exactly preserves the
original NTP distribution. Finally, robustness to text modiﬁcation has been studied through both
practical design and theoretical impossibility results. Some token-level methods improve detec-
tion robustness by searching for text segments that remain consistent with the watermark signal
(Kirchenbauer et al., 2024; Kuditipudi et al., 2024). Semantic watermarking methods embed signals
using sentence-level representations to improve robustness to paraphrasing (Hou et al., 2024; Huo
et al., 2026). Zhang et al. (2024) establish limits on robustness by showing that, under speciﬁed
assumptions, watermarks can be removed without substantially degrading text quality.

A.2    Unbiasedness and ﬁxed-key diversity
Unbiased watermarks preserve the model’s NTP distribution after averaging over keyed pseudoran-
domness. Such watermarks are variously called unbiased, distribution-preserving, or distortion-free.
We use the term unbiased, following the statistical literature (Hu et al., 2024; Li et al., 2025a). From
this perspective, an unbiased watermark deﬁnes a coupling between the keyed pseudorandomness
Ξ and the generated token W whose token marginal equals the original NTP distribution. This
coupling perspective encompasses a growing number of token-sampling rules driven by keyed pseudo-
randomness, including Gumbel-max sampling (Aaronson, 2023; Sander et al., 2026), distribution-
preserving reweighting (Hu et al., 2024; Wu et al., 2024; Chen et al., 2025), inverse-transform
sampling (Kuditipudi et al., 2024), coupling-optimized methods (Xie et al., 2025; Tsur et al., 2025),
and tournament sampling (Dathathri et al., 2024).
    Although these methods are described as unbiased, their guarantees may hold at diﬀerent
levels. Token-level unbiasedness requires that, at a ﬁxed preﬁx, averaging over Ξ recovers the NTP
distribution P . Sequence-level unbiasedness further requires the joint distribution of the entire
generated sequence to match that of the original model. This is a stronger guarantee: because keyed
pseudorandomness is computed from the key and context window, repeated contexts reuse the same

                                                  19

## Page 20

textGrain watermarking


values and create dependence across positions. Such reuse can make detection scores dependent
even in unwatermarked text (Fernandez et al., 2023; Cai et al., 2025). SynthID-Text handles these
issues by masking repeated context windows during generation and excluding repeated scores during
detection (Dathathri et al., 2024, Supplementary Appendices G.2 and G.3). Our formulation is at
the token level for simplicity, but it can be extended to the sequence level with appropriate handling
of repeated contexts, such as repeated-context masking.
    Unbiasedness alone does not determine how much sampling randomness remains under a ﬁxed
key. Several methods explicitly address this aspect of generation diversity. GumbelSoft replaces the
deterministic choice in the Gumbel-max watermark with softmax sampling, restoring randomness
without generally preserving the original NTP distribution (Fu et al., 2024). Among unbiased meth-
ods, SynthID-Text retains more sampling randomness by using fewer tournament layers (Dathathri
et al., 2024), while TextSeal does so by selecting between two keys more evenly (Sander et al.,
2026). Our approach quantiﬁes diversity through the entropy remaining after ﬁxing the keyed
pseudorandomness and controls its loss within an unbiased OT formulation.

A.3    Coupling optimization and OT
The coupling perspective provides one way to formulate watermark design as an optimization prob-
lem. Related optimization approaches diﬀer in their objectives and in how much they allow the
original token distribution to change. He et al. (2025a) allow a bounded deviation from that distri-
bution and jointly optimize the watermarking scheme and detector to maximize detection power,
subject to a bound on the worst-case false positive rate. Unbiasedness here corresponds to allow-
ing no deviation. Gloaguen et al. (2026) likewise consider both unbiased and biased watermarks
within a broader constrained optimization framework. Their proposed PPL-based methods control
expected log-likelihood, which does not generally ensure unbiasedness.
    Among unbiased methods, diﬀerent objectives and constraints lead to diﬀerent forms of coupling.
Long et al. (2025) maximize worst-case detection power over a class of NTP distributions, while
Huang et al. (2026) jointly optimize the coupling and a detection statistic to maintain anytime-
valid detection when the text length is chosen adaptively. SimplexWater and HeavyWater use
OT objectives based on coding theory and heavy-tailed distributions, respectively (Tsur et al.,
2025). They use entropy regularization to facilitate numerical solution, with a ﬁxed regularization
parameter of 0.05 in their experiments. Our method adjusts the regularization parameter to meet
an entropy-loss budget, controlling the average retained entropy. OT-based watermarking also
extends beyond presence detection. For example, ArcMark uses OT to embed and recover multi-
byte messages while preserving average next-token predictions (Gilani et al., 2026), which is beyond
our scope.
    Our watermark construction builds on entropy-regularized OT and Sinkhorn iterations (Cuturi,
2013; Peyré and Cuturi, 2019; Nutz, 2022). Outside watermarking, Gumbel randomness and en-
tropy regularization have also been combined for other purposes. Gumbel–Sinkhorn networks use
this combination to obtain a diﬀerentiable relaxation for learning latent permutations (Mena et al.,
2018). Taşkesen et al. (2023) derive entropic OT by smoothing the semi-discrete dual with inde-
pendent Gumbel perturbations. In their formulation, the perturbations induce the regularization.
In ours, keyed Gumbel values specify the cost table, while a separate KL penalty controls the loss
of sampling entropy.




                                                 20

## Page 21

textGrain watermarking


A.4         Statistical inference for language-model watermarks
Given a watermarking method, statistical inference uses its embedded signal to draw conclusions
from observed text while controlling errors or quantifying uncertainty. Three main tasks ask
whether a watermark is present, how much of its signal remains, and where it occurs. From an
information-theoretic perspective, Li et al. (2026c) propose an alternative taxonomy of watermark
forensics comprising detection, attribution, payload extraction, and localization.
    The ﬁrst task, global detection, asks whether the text as a whole contains a watermark. It
combines evidence across token positions while controlling the false positive rate (Huang et al.,
2023; Li et al., 2025a). Robust detection addresses the same question when editing has weakened
or removed part of the signal (Li et al., 2026b; Zhao et al., 2024; Kuditipudi et al., 2024; He et al.,
2025b). The same detection task can also be performed sequentially, accumulating evidence as
tokens arrive and permitting stopping at any time without inﬂating the false positive rate (Su
et al., 2026; Huang et al., 2026). The second task, proportion estimation, quantiﬁes the fraction of
token positions that still carry the watermark signal (Li et al., 2025b). The third task, localization,
identiﬁes the positions or text segments that carry watermark evidence, for example, by scanning
candidate segments or locating boundaries between watermarked and unwatermarked regions (Li
et al., 2024; Zhao et al., 2025b; Bonnerjee et al., 2025; Sander et al., 2026; Blanchet et al., 2026).
We focus here on global detection, but existing proportion estimation and localization methods for
Gumbel-max watermarks can be adapted to textGrain through its Gumbel-based detection scores.


B         Unbiased watermarking as regularized OT
B.1         Regularized OT for unbiased watermarking
In this section, we generalize our OT formulation by replacing the KL penalty with a general f -
divergence. Let X denote the space of keyed pseudorandom values Ξ, with distribution µ. At a
ﬁxed preﬁx, an unbiased watermark deﬁnes a coupling π ∈ Π(P , µ) with conditional token law
π(· | ξ) satisfying             Z
                                            π(w | ξ) µ( dξ) = Pw ,             w ∈ V.
                                                                                         R
For probability measures π, ν, the KL divergence is DKL (π∥ν) = log( dπ/ dν) dπ when π is
absolutely continuous with respect to ν (written π ≪ ν), and +∞ otherwise.2 Deﬁne the mutual
information between W and Ξ and the conditional entropy of W given Ξ by

                        Iπ (W ; Ξ) = DKL (π∥P ⊗ µ) ,                Hπ (W | Ξ) = EΞ∼µ H{π(· | Ξ)}.

For ﬁnite V, they satisfy Iπ (W ; Ξ) = H(P ) − Hπ (W | Ξ) (Cover and Thomas, 2006).

Deﬁnition B.1 (Normalized generator and f -divergence). A function f : [0, ∞) → R ∪ {+∞} is a
normalized f -divergence generator if it is convex, lower semicontinuous,3 twice diﬀerentiable at 1,
and satisﬁes f (1) = f ′ (1) = 0 and f ′′ (1) = 1. The corresponding f -divergence is
                                                        Z                     
                                                                       dπ
                                    Df (π∥P ⊗ µ) =          f                      d(P ⊗ µ)
                                                                    d(P ⊗ µ)

when π ≪ P ⊗ µ; otherwise, we set it to +∞.
    2
        All logarithms are natural, and we use the convention 0 log 0 = 0.
    3
        Lower semicontinuity means f (r) ≤ lim inf k→∞ f (rk ) for every sequence rk → r in [0, ∞).



                                                                21

## Page 22

textGrain watermarking


Remark B.2 (Absolute continuity). For a ﬁnite vocabulary, every coupling π ∈ Π(P , µ) satisﬁes
π ≪ P ⊗ µ. Indeed, its prescribed marginals imply π({w} × A) ≤ min{Pw , µ(A)} for every token
w and measurable set A. Thus, π({w} × A) = 0 whenever Pw = 0 or µ(A) = 0.
Remark B.3 (KL and χ2 divergences). Choosing f (r) = r log r − r + 1 recovers KL divergence.
Choosing f (r) = 21 (r − 1)2 gives one-half of the Pearson χ2 divergence.
   The classical Kantorovich problem minimizes expected cost over couplings with prescribed
marginals (Villani, 2009; Santambrogio, 2015; Peyré and Cuturi, 2019). We add an f -divergence
penalty to limit dependence between the token and keyed pseudorandomness. With regularization
parameter λ > 0, the resulting problem is (Dessein et al., 2018)

                                 πλ ∈ arg min {Eπ [c(W, Ξ)] + λDf (π∥P ⊗ µ)} .                                     (B.1)
                                        π∈Π(P ,µ)

The cost favors particular token–pseudorandomness pairs, while the penalty discourages departure
from independence. Removing the penalty gives the unregularized OT problem. Sampling from
πλ (· | ξ) preserves the token distribution P after averaging over Ξ ∼ µ.

B.2       Divergence, regularization and diversity
The following proposition gives the conditional sampling law in our ﬁnite-vocabulary setting, fol-
lowing the convex-duality characterization of regularized OT (Di Marino and Gerolin, 2020; Terjék
and González-Sánchez, 2022).
Proposition
R
               B.4 (Conditional sampling law). Suppose Pw > 0 for every w ∈ V and
  maxw |c(w, ξ)| µ( dξ) < ∞, with c measurable. Let f be a normalized generator that is ﬁ-
nite and continuous on [0, ∞) and continuously diﬀerentiable on (0, ∞). For λ > 0, let πλ be
a solution of (B.1). There exist token-speciﬁc adjustments uw ∈ R, a normalization function
v : X → R, and nonnegative corrections ηw : X → [0, ∞) such that, for every w and µ-almost
every ξ,4                    
                   πλ (w | ξ)     uw + v(ξ) + ηw (ξ) − c(w, ξ)
              f′                =                              ,  ηw (ξ)πλ (w | ξ) = 0. (B.2)
                       Pw                     λ
Conversely, any coupling in Π(P , µ) satisfying (B.2) solves (B.1).
Proof of Proposition B.4. See Appendix G.1.

Choice of divergence. KL is the standard entropic OT regularizer (Cuturi, 2013; Peyré and
Cuturi, 2019), while Pearson chi-square is covered by generalized OT formulations (Dessein et al.,
2018). As Corollary B.5 shows, KL reweights the NTP probabilities exponentially. Pearson instead
uses an aﬃne adjustment, setting negative values to zero.
Corollary B.5 (KL and Pearson sampling laws). Under the assumptions of Proposition B.4, KL
regularization gives
                                      Pw exp{(uw − c(w, ξ))/λ}
                       πλ (w | ξ) = P                             .                   (B.3)
                                     a∈V Pa exp{(ua − c(a, ξ))/λ}
The vector u = (uw )w∈V is obtained by maximizing
                                                            "                                    #
                                  X                             X
                      Hλ (u) =         Pw uw − λEΞ∼µ log             Pw exp{(uw − c(w, Ξ))/λ} .                    (B.4)
                                   w                             w
  4
      At zero-probability entries, f ′ denotes the right derivative. Such entries cannot occur if f ′ (0+) = −∞.


                                                            22

## Page 23

textGrain watermarking


   Pearson chi-square regularization gives
                                                                          
                                                     uw + v(ξ) − c(w, ξ)
                              πλ (w | ξ) = Pw 1 +                          ,
                                                             λ           +
                                                                                     P
Here, [x]+ = max{x, 0}. For each ξ and a given u, v(ξ) is the unique solution of w Pw [1 + {uw +
v(ξ) − c(w, ξ)}/λ]+ = 1. The values uw are chosen to satisfy EΞ∼µ πλ (w | Ξ) = Pw for every w.

Proof of Corollary B.5. See Appendix G.1.

Regularization parameter and divergence budget. Instead of choosing λ directly, we can
specify a divergence budget D̄ ≥ 0 and minimize cost subject to that budget:

                           min       Eπ [c(W, Ξ)] subject to    Df (π∥P ⊗ µ) ≤ D̄.          (B.5)
                         π∈Π(P ,µ)

Deﬁnition B.6 (Slater’s condition). Problem (B.5) satisﬁes Slater’s condition if there exists a
         e ∈ Π(P , µ) that strictly satisﬁes the divergence budget:
coupling π

                                 Eπe[c(W, Ξ)] < ∞,             e ∥P ⊗ µ) < D̄.
                                                          D f (π

Proposition B.7 (Budget calibration). Let Pmin = minw∈supp(P ) Pw . Suppose that f is ﬁnite
         −1                                R
on [0, Pmin ] and that c is measurable with maxw∈supp(P ) |c(w, ξ)| µ( dξ) < ∞. If (B.5) satisﬁes
Slater’s condition (Deﬁnition B.6), then every minimizer of (B.5) also minimizes (B.1) for some
λ ≥ 0. The divergence attained by a regularized minimizer is nonincreasing in λ.

Proof of Proposition B.7. See Appendix G.1.

    Thus, under the stated conditions, setting D̄ = βH(P ) yields a constrained optimum πλ that
also solves the regularized OT problem (B.1) for a suitable λ ≥ 0. Conversely, a regularized
optimum πλ solves the constrained problem with β = Df (πλ ∥P ⊗ µ)/H(P ), provided that H(P ) >
0.

Fixed-key diversity. We quantify ﬁxed-key diversity by the fraction of the original NTP entropy
retained after conditioning on Ξ, averaged over its values.

Deﬁnition B.8 (Entropy retention). For a coupling π ∈ Π(P , µ) with H(P ) > 0, its entropy
retention is
                                           EΞ H{π(· | Ξ)}
                              EntRet(π) :=                .
                                                H(P )
   Since EntRet(π) = 1 − Iπ (W ; Ξ)/H(P ), the entropy-loss constraint Iπ (W ; Ξ) ≤ βH(P ) guar-
antees retention of at least a fraction 1 − β on average.

B.3    Existing watermarks in the OT framework
We describe representative watermarks through the OT formulation in (B.1). Their constructions
diﬀer in the law of the keyed pseudorandomness Ξ, the cost function c, the divergence generator f
and the regularization parameter λ, as summarized in Table B.1.




                                                     23

## Page 24

textGrain watermarking



Watermark          Law of Ξ                  Cost          Regularizer      λ       Explicit?   Comments


Gumbel-max         Gumbel(0, 1)⊗|V|         −Zw               None          0         Yes       Zero conditional sampling
                                                                                                entropy

TextSeal           Gumbel(0, 1)⊗2|V|   − log qTS (w | Ξ)        KL          1         Yes       Conditional sampling
                                                                                                entropy at most log 2

HeavyWater         Unif([m])               −Xw,j                KL         0.05        No       Fixed regularization; no
                                                                                                prescribed entropy budget

1-layer            Bern(1/2)⊗|V|            −Gw            Pearson χ2       1         Yes       More layers reduce
SynthID-Text                                                                                    diversity on average


textGrain (ours)   Unif([m])                −Gbj                KL       Adaptive      No       Controls the fraction of
                                                                                                entropy lost


Table B.1: Representative watermark constructions in the OT formulation (B.1). “Explicit” indi-
cates a closed-form sampling rule. Otherwise, the coupling has to be computed numerically.

Gumbel-max. The Gumbel-max watermark selects a token by adding keyed Gumbel noise to its
log NTP probability and taking the largest value (Aaronson, 2023). Let the keyed pseudorandom-
ness Ξ = Z = (Zw )w∈V consist of |V| independent standard Gumbel variables, whose distribution
function is FG (z) = exp{− exp(−z)}. The token selection rule is

                               Wnext = SGum (P , Z) = arg max{log Pw + Zw }.                                           (B.6)
                                                                w∈V

Taking expectation over Z recovers the NTP distribution P (Maddison et al., 2014). At a ﬁxed
preﬁx, ﬁxing Z determines the next token Wnext , leaving zero conditional sampling entropy. Its
average is therefore also zero: Hπ (Wnext | Z) = 0. Detection reconstructs the observed token’s
Gumbel value ZWnext and sums − log{1−FG (ZWnext )} across diﬀerent positions. Large sums provide
evidence of watermarking (Aaronson, 2023; Fernandez et al., 2023).
    In (B.1), this construction corresponds to µ = Gumbel(0, 1)⊗|V| , cGum (w, Z) = −Zw and λ = 0.
The selection rule (B.6) is the λ ↓ 0 limit of the softmax sampling rule in Corollary B.5, with
uw = log Pw . These potentials (uw )w∈V maximize H0 (·), the zero-regularization limit of the dual
objective (B.4), and yield the required token marginal P . They are thus available in closed form
without numerical optimization.

TextSeal. TextSeal randomly selects between two Gumbel-max outputs to retain sampling ran-
domness under ﬁxed keys (Sander et al., 2026). Let Ξ = (Z (1) , Z (2) ) contain two independent
vectors of standard Gumbel variables, with joint law µ = Gumbel(0, 1)⊗2|V| . Denote the two
Gumbel-max outputs by W (a) = SGum (P , Z (a) ), a ∈ {1, 2}, one for each key. TextSeal selects the
second with probability pmix , independently of Ξ, giving

               qTS (w | Ξ) = (1 − pmix )1{w = W (1) } + pmix 1{w = W (2) },                 0 ≤ pmix ≤ 21 .

Each output has marginal distribution P , so this mixture deﬁnes an unbiased coupling π TS ∈
Π(P , µ). An equivalent KL-regularized OT representation uses the cost cTS (w, Ξ) = − log qTS (w |
Ξ) with λ = 1, where cTS = +∞ wherever qTS = 0.5 When pmix = 0, the decoder qTS reduces to
   5                               TS
            minimizer is exactly π with the speciﬁed mixing probability pmix , since the objective in (B.1) equals
   The unique
        TS
DKL π π     + H(P ) in the TextSeal construction.


                                                           24

## Page 25

textGrain watermarking


Gumbel-max, although the cost diﬀers from the Gumbel case above. Detection reconstructs the
                                    (a)
exponential score − log{1 − FG (Zw )} under each key and combines the two scores with weights
1 − pmix and pmix . The two scores can also be weighted by the next-token entropy estimated by a
proxy model, which gives more weight to higher-entropy positions (Sander et al., 2026, Section 3.2).
    The average retained entropy here is bounded by log 2. To see this, random key selection
contributes entropy only when the two keys select diﬀerent tokens,
                                                               
                                                                   which happens with probability
    P                                                P
1 − w Pw . Therefore, EΞ H{qTS (· | Ξ)} = 1 − w∈V Pw h2 (pmix ), where h2 (p) = −p log p −
           2                                                 2

(1 − p) log(1 − p) ≤ log 2. In contrast, our entropy budget guarantees average retention of at least
(1 − β)H(P ), which can exceed this ceiling.

HeavyWater. HeavyWater constructs a cost table from heavy-tailed random variables and uses
OT to favor high-valued token–column pairs (Tsur et al., 2025).6 Given a table X = (Xw,j )w,j ∈
R|V|×m with one row per token and m columns, it solves
                                                                                       
                                              X                                        
                     πHW = arg min         −         π(w, j)Xw,j + λDKL (π∥P ⊗ um ) .
                             π∈Π(P ,um )                                               
                                               w,j

This construction favors pairs with large Xw,j , while the marginal constraints preserve the token
probabilities P and assign equal probability to each column. Their experiments construct X from
                                                 iid
log-normal entries Aw,j = exp(Zw,j ), where Zw,j ∼ N (0, 1), and standardize each token row across
its m columns (Tsur et al., 2025, Appendix C.4):

                       Aw,j − Āw                    1 Xm
                                                                            1 Xm
              Xw,j =              ,       Āw =            Aw,j ,   s2w =        (Aw,j − Āw )2 .
                           sw                        m j=1                  m j=1

This standardization makes the entries within each row dependent. After computing the coupling,
HeavyWater selects a column J uniformly and samples a token w with probability mπHW (w, J).
Averaging over J recovers Pw . As a summary, in the OT formulation (B.1), the construction corre-
sponds to Ξ = J, µ = Unif([m]), c(w, j) = −Xw,j , and KL regularization. Detection reconstructs
the selected column and reads the observed token’s entry Xw,J . An unusually large average across
scored positions provides evidence of watermarking.

Remark B.9 (Role of entropy regularization). Entropy regularization serves diﬀerent purposes in
HeavyWater and our textGrain. HeavyWater uses it to facilitate numerical solution with standard
Sinkhorn iterations. Its experiments rescale the cost to [0, 1] and ﬁx λ = 0.05 (Tsur et al., 2025,
Appendix D.1). In contrast, textGrain adapts λ to meet an entropy-loss budget and control ﬁxed-
key diversity, using the algorithm described in Appendix C.1.

SynthID-Text. SynthID-Text embeds a watermark through multiple tournament layers. Each
layer draws two candidates independently from the current token distribution and retains the one
with the higher keyed binary score, breaking ties uniformly (Dathathri et al., 2024). For one layer,
let the keyed pseudorandomness Ξ = G = (Gw )w∈V consist of independent Bern(1/2) variables. If
the candidates have distribution P , then, conditional on G, the winner has distribution
                                                                              X
                     π Syn (w | G) = Pw {1 + Gw − q(G)},            q(G) =          Pw Gw .              (B.7)
                                                                              w∈V
   6
     The paper also evaluates a tilted version that further favors low-cost tokens and generally biases the NTP
distribution. Here we consider only the unbiased, untilted version.


                                                         25

## Page 26

textGrain watermarking


Here q(G) is the probability that a candidate receives score one. The tournament favors score-one
tokens, while averaging over G recovers P . Gloaguen et al. (2026) relate this sampling rule to
Pearson χ2 regularization. As the following proposition shows, this tournament corresponds to
c(w, G) = −Gw , fχ2 (r) = (r − 1)2 /2 and λ = 1 in the OT formulation (B.1).
Proposition B.10 (A SynthID-Text layer solves Pearson χ2 -regularized OT). Let µBer =
Bern(1/2)⊗|V| be the law of G. The coupling with G-marginal µBer and conditional law (B.7)
uniquely solves                   n                             o
                            min    Eπ [−GW ] + Dχ2 (π∥P ⊗ µBer ) ,
                                π∈Π(P ,µBer )

where Dχ2 uses the generator fχ2 (r) = (r − 1)2 /2.
Proof of Proposition B.10. See Appendix G.2.

    Each subsequent layer uses the preceding layer’s winner distribution as its candidate distribution
and an independent binary score vector. Thus multiple layers compose unbiased Pearson-regularized
OT updates and still preserve P on average. This correspondence applies to the two-candidate, fair-
binary construction described here. Detection reconstructs the observed token’s binary scores at
each layer and combines them across layers and positions. Unusually large values provide evidence
of watermarking (Dathathri et al., 2024).

B.4     Limiting behaviors of the regularized OT coupling
In this subsection, we analyze the limiting behavior of the coupling and objective value as λ → ∞
and λ → 0. The results below are stated for token-pseudorandom couplings, and apply equally to
our block construction, with w and P replaced by b and P blk , respectively.

Large-λ regime. Let Ξ ∈ [m] with probabilities µj = P(Ξ = j). The costs then form a ﬁnite
|V| × m table, with entries cwj = c(w, j). Adding a term that depends only on the row or column
does not change the optimizer in (B.1).7 We therefore remove these terms by centering the cost in
both directions:                     m         X               mX                XX
                           c◦wj := cwj −             µs cws −         Pv cvj +              Pv µs cvs .                          (B.8)
                                               s=1              v∈V              v∈V s=1
For any array, the superscript ◦ denotes the same centering operation, using weights P and µ.
By construction, c◦ has zero µ-weighted row means and zero P -weighted column means, that is,
Pm        ◦                       P          ◦
  j=1 µj cwj = 0 for every w and    w∈V Pw cwj = 0 for every j. The weighted second and third
moments of the centered cost are, respectively,
                                      X                                        X
                             σc2 :=         Pw µj (c◦wj )2 ,         M3,c :=         Pw µj (c◦wj )3 .                            (B.9)
                                      w,j                                      w,j

Theorem B.11 (Large-λ regime). Assume Pw > 0 and µj > 0 for every w, j, and that c is ﬁnite.
Let f satisfy Deﬁnition B.1 and be three times continuously diﬀerentiable near one. Then, for all
suﬃciently large λ, the regularized OT problem in (B.1) has a unique interior optimizer πλf .

• Coupling. Uniformly in (w, j),

                               πλf (w | j)     c◦wj   f ′′′ (1) n ◦ 2 o◦
                                           =1−      −            (c )     + o(λ−2 ).                                          (B.10a)
                                    Pw          λ      2λ2             wj
   7
                                                               P                            P                P
    This is because replacing cwj by cwj + aw + bj adds         w,j
                                                                      π(w, j)(aw + bj ) =      w
                                                                                                   Pw aw +   j
                                                                                                                 µj bj to the objective,
which does not depend on the coupling π.


                                                                26

## Page 27

textGrain watermarking


• Cost and divergence. Moreover,

                                                σ 2 f ′′′ (1)M3,c
                             Eπf c − EP ⊗µ c = − c −               + o(λ−2 ),                            (B.10b)
                                λ                λ           2λ2
                                               σ2    f ′′′ (1)M3,c
                             Df (πλf ∥P ⊗ µ) = c2 +                + o(λ−3 ).                            (B.10c)
                                               2λ           3λ3

Proof of Theorem B.11. See Appendix G.3.

    The expansion shows that the leading change in πλf (w | j)/Pw is −c◦wj /λ, the same for every
smooth normalized divergence generator f . The choice of f makes a diﬀerence through f ′′′ (1) in
the second-order term, which also depends on the centered cost. For KL, f ′′′ (1) = −1, whereas for
Pearson chi-square, f ′′′ (1) = 0. Their couplings therefore agree to ﬁrst order in λ−1 but generally
diﬀer at second order. This agreement is local to the large-λ regime. The same expansion also
quantiﬁes the diﬀerence between the conditional sampling laws. For two such generators f and g,
their total-variation distance TV satisﬁes
                                                      |f ′′′ (1) − g ′′′ (1)| X        n       o◦
             lim λ2 EΞ TV πλf (· | Ξ), πλg (· | Ξ) =                               Pw µj (c◦ )2     .
            λ→∞                                                   4            w,j
                                                                                                 wj


Remark B.12 (Third moment of centered costs). To interpret M3,c , consider a cost table whose
negated entries −c(w, j) are iid with distribution F and ﬁnite third absolute moment. Let κ3,F :=
E[(Y − EY )3 ] for Y ∼ F . Although M3,c depends on the realized table, its expectation over the
table construction is
                                                               !                                  
                                         X               X                X               X
               E[M3,c ] = −κ3,F    1−3         Pw2 + 2       Pw3 1 − 3         µ2j + 2        µ3j  .
                                          w              w                  j              j


When µ =√Unif([m]), the second factor is (m − 1)(m − 2)/m2 . For standardized Gumbel variables,
κ3,F = 12 6 ζ(3)/π 3 > 0, where ζ is the Riemann zeta function, so E[M3,c ] ≤ 0.

Small-λ regime. As λ → 0, the objective approaches the unregularized OT cost. The following
theorem shows that every limit point is an unregularized OT solution. If this solution is unique, the
coupling converges to it regardless of f . In this case, KL converges exponentially, whereas Pearson
χ2 reaches the solution exactly for all suﬃciently small λ.

Theorem B.13 (Small-λ regime). Suppose that Ξ ∈ [m] and all entries cwj of the cost table are
ﬁnite. Let f satisfy Deﬁnition B.1. For each λ > 0, let πλf be a solution of (B.1), and let A0
denote the set of minimizers of its unregularized counterpart (λ = 0). Assume that some π0 ∈ A0
has ﬁnite expected cost and ﬁnite divergence Df (π0 ∥P ⊗ µ).

• Value. For every λ > 0,
                                   0 ≤ Eπf c − Eπ0 c ≤ λDf (π0 ∥P ⊗ µ).                                  (B.11a)
                                          λ


• Endpoint. Any entrywise limit of πλf along a sequence λ ↓ 0 belongs to A0 . If A0 = {π0 }, every
  entry converges to that of π0 :

                     πλf (w, j) −→ π0 (w, j)     for every w ∈ V, j ∈ [m],                λ ↓ 0.         (B.11b)



                                                       27

## Page 28

textGrain watermarking


• Rates for KL and Pearson χ2 . If A0 = {π0 }, there exist constants a, b, λ∗ > 0, depending on the
  cost table and marginals, such that
                                                                     2
                    ∥πλKL − π0 ∥1 ≤ ae−b/λ            (λ > 0),   πλχ = π0   (0 < λ < λ∗ ).    (B.11c)
                        P
    Here ∥π − π0 ∥1 =    w,j |π(w, j) − π0 (w, j)|.

Proof of Theorem B.13. See Appendix G.4.

Remark B.14 (Related OT results). For a general class of convex regularizers, Di Marino and
Gerolin (2020, Proposition 3.8) establish qualitative convergence to independence as λ → ∞ and
to unregularized OT as λ → 0. In our case, for large λ, we give an explicit second-order asymptotic
expansion in the ﬁnite-table setting, showing how the departure from independence depends on the
cost, marginals and divergence. For small λ, exponential convergence in ﬁnite-dimensional entropic
problems was established by Cominetti and San Martín (1994), with explicit nonasymptotic bounds
given by Weed (2018). The cost bound in (B.11a) follows directly from the comparison argument
in Eckstein and Nutz (2024, Proposition A.1). The convergence in (B.11b) follows from Tikhonov
regularization (Mentagui, 2018, Theorem 3.2).


C     Block OT with entropy calibration: solver and guarantees
C.1     Solving the OT problem under an entropy constraint
We solve the KL-regularized OT problem in (3) by alternating a coupling update with an adjustment
of λ towards the target entropy-loss fraction. Recall that P blk is the block distribution, um is the
uniform column distribution, and c(b, j) = −Gbj is the cost assigned to block b and column j. For
λ > 0, the equivalent maximization problem is
                                                  n                           o
                         πλ ∈     arg max         ⟨π, G⟩ − λDKL π P blk ⊗ um        .           (C.1)
                                π∈Π(P blk ,um )

Algorithm C.1 gives the full procedure for one token position.

Initialization. We ﬁrst remove zero-mass blocks and adjust the target to respect the entropy-loss
bound. Line 1 removes these blocks before the iterations. If the target or block entropy is zero, the
algorithm returns the independent coupling, avoiding division by zero when H(P ) = 0. Otherwise,
line 5 caps the entropy-loss budget βH(P ) at min{(1 − 10−8 )H(P blk ), log m} to avoid unnecessary
iterations towards an unattainable loss. This cap follows the upper bound in Theorem C.7, with a
small margin (from the factor 1 − 10−8 ) below the block entropy.

Sinkhorn iterations. For each λ > 0, Sinkhorn iterations adjust the coupling towards the
prescribed marginals. Deﬁne Kλ (b, j) = exp{−c(b, j)/λ}. The optimal coupling has the form
πλ = diag(u)Kλ diag(v), where u and v scale its rows and columns (Cuturi, 2013). To avoid
numerical overﬂow and underﬂow, we store the kernel and scaling vectors in logarithmic form and
evaluate the required sums using log-sum-exp (Schmitzer, 2019). Line 10 performs one Sinkhorn
iteration by updating u and then v. We then form the current coupling from the updated scaling
vectors. Line 11 centers log v by subtracting its mean to prevent the overall scale from drifting. The
row update in line 12 compensates for this rescaling through u, leaving the coupling unchanged.
Line 13 then normalizes each column of diag(u)Kλ to sum to 1/m, giving the current coupling πs .


                                                          28

## Page 29

textGrain watermarking


Algorithm C.1 Alternating updates of the block coupling and regularization
Require: Block probabilities P blk , cost table c, NTP entropy H(P ) and target fraction β ≥ 0
Initialization: λ = 1, v = um , a = 1/2, λmin = 10−2 , λmax = 102
Stopping criteria: Tolerance εI ≥ 0 and maximum iterations Nit ≥ 1
 1: Remove zero-mass blocks and the corresponding rows of c
 2: if β = 0 or H(P blk ) = 0 then
 3:     return P blk ⊗ um , zero entropy loss and status “independent coupling”
 4: end if n                                                 o
 5: β ← min β, (1 − 10−8 )H(P blk )/H(P ), log m/H(P )
 6: If β = 0, return the independent coupling with zero entropy loss
 7: Set δnum = 10−12 H(P blk )/H(P )
 8: for s = 0, . . . , Nit − 1 do
 9:     Form Kλ = exp{−c(b, j)/λ}bj                            ▷ Evaluate updates in the log domain
10:     u ← P /(Kλ v); v ← um /(Kλ u)
                 blk                         ⊤                             ▷ One Sinkhorn iteration
11:     log v ← log v − m−1 (1⊤ log v)1                                 ▷ Center the column factors
12:     u ← P blk /(Kλ v)                                               ▷ Form the current coupling
13:     Rescale each column of diag(u)Kλ independently to sum to 1/m, giving πs
14:     e s ← R(πs ) using (C.2)
        π                                                                  ▷ Restore both marginals
15:                                               b
        Compute the entropy-loss fraction βs using (C.3)                     ▷ Measure loss fraction
16:     if |βbs − β| ≤ εI or s = Nit − 1 then
17:          return π  e s , βbs and whether |βbs − β| ≤ εI
18:     end if                     h n                  oa i
19:     λnew ← clip[λmin ,λmax ] λ max(βbs , δnum )/β                          ▷ Adjust loss fraction
20:     Rescale v ← exp{(λ/λnew ) log v}; then set λ ← λnew
21: end for


Marginal correction. After one or a few Sinkhorn iterations, the current matrix πs may not
satisfy both marginal constraints: each row update can alter the column sums, and vice versa.
Line 13 ﬁxes the column sums at 1/m, but the row sums may still diﬀer from P blk . We therefore
apply a correction R to restore both marginals before sampling from it.
    The correction ﬁrst removes excess mass, then ﬁlls the remaining deﬁcits (Altschuler et al., 2017,
Algorithm 2). Write X = πs , a = P blk and b = um for simplicity. We scale down each row whose
sum exceeds its target ai , leaving the other rows unchanged:
                                                            (           )
                                                                  ai
                             Xij′ = xi Xij ,     xi = min       P      ,1 .
                                                                 j Xij

We then do the same for columns whose sums exceed bj :
                                                            (           )
                                                                  bj
                             Xij′′ = yj Xij′ ,   yj = min       P    ′ ,1 .
                                                                 i Xij

If a denominator is zero, set the corresponding scaling factor xi or yj to one. Multiplying row i by
xi makes its sum at most ai . Then multiplying column j by yj makes its sum at most bj without
increasing any row sum.
    To ﬁll the missing mass, deﬁne the row and column deﬁcits ea = a − X ′′ 1 and eb = b − (X ′′ )⊤ 1.
These vectors are nonnegative and have the same total mass δ = 1⊤ ea = 1⊤ eb . If δ = 0, both



                                                  29

## Page 30

textGrain watermarking


marginals are already correct. If δ > 0, adding ea e⊤
                                                    b /δ ﬁlls both deﬁcits exactly, giving
                                              (
                                              X ′′ + ea e⊤
                                                         b /δ, δ > 0,
                                 R(X) =                                                         (C.2)
                                              X ′′ ,           δ = 0.
Thus R(X) is nonnegative and satisﬁes R(X)1 = a and R(X)⊤ 1 = b. The correction is small
whenever the original marginal errors are small, due to the bound ∥R(X) − X∥1 ≤ 2 ∥X1 − a∥1 +
∥X ⊤ 1 − b∥1 from Altschuler et al. (2017, Lemma 7). Although this bound controls the correction
through the marginal residuals, it does not by itself imply convergence to the OT optimum. We
                           e s = R(πs ) both to evaluate entropy loss and to sample tokens through
use the corrected coupling π
(4).

Stopping criterion and regularization update. We use the achieved entropy-loss fraction
to decide whether to stop or update λ. Line 15 computes the corrected coupling’s entropy-loss
fraction,                                                 
                                       DKL πe s P blk ⊗ um
                                 βbs =                       .                          (C.3)
                                              H(P )
If |βbs − β| ≤ εI or the maximum number of iterations is reached, the algorithm returns the cor-
rected coupling. The achieved entropy-loss fraction and whether the tolerance was met can also be
reported.
     Otherwise, line 19 updates λ on the logarithmic scale. Before clipping to the permitted interval,
the update is log λnew = log λ + a log{max(βbs , δnum )/β}, where δnum > 0 prevents taking the
logarithm of zero. Thus λ increases when the achieved fraction exceeds the target and decreases
when it falls below the target. The step size a = 1/2 moderates this adjustment. Line 20 then
rescales log v so that λnew log vnew = λold log vold , which preserves the column adjustment λ log v
when λ changes and provides a warm start for the next Sinkhorn iteration.
Remark C.1 (Marginal correction does not enforce the entropy budget). The returned coupling
retains a fraction 1 − βbs of NTP entropy on average. Stopping within tolerance allows βbs to exceed
β by at most εI . Stopping at the iteration limit provides no such guarantee. Marginal correction
alone does not enforce the entropy budget.

Batching and computational cost. In practice, we can process several available NTP distri-
butions in parallel by stacking their cost tables and scaling vectors. Each problem uses its own λ,
target and stopping criterion. This accelerates the OT computations, while autoregressive gener-
ation still requires sequential model evaluations. Note that each Sinkhorn iteration and marginal
correction costs O(Bm). Including the aggregation of token probabilities into blocks, the total cost
per position is O(|A| + Nit Bm), where A is the active vocabulary and Nit is the maximum number
of iterations.

C.2    Convergence and accuracy of entropy calibration
Meeting the target entropy-loss fraction β requires choosing a suitable regularization parameter λ.
Here β > 0 denotes the target after the cap in line 5. To understand how the algorithm ﬁnds this
value, we ﬁrst describe the entropy-loss fraction of the exact OT solution as a function of λ. For
H(P ) > 0, we write θ = log λ and deﬁne
                                                                  
                                              DKL πeθ P blk ⊗ um
                                  βeﬀ (θ) =                            .
                                                       H(P )

                                                  30

## Page 31

textGrain watermarking


The calibration problem is therefore to ﬁnd θ⋆ such that βeﬀ (θ⋆ ) = β. The achieved entropy-loss
fraction βbs in (C.3) approximates βeﬀ (θs ). We analyze convergence in terms of the OT approx-
imation error and the numerical lower bound used in the update. With θs = log λs , line 19 of
Algorithm C.1 becomes
                         (                                  !)
                                        max{βbs , δnum }
          θs+1 = projΘ θs + a log                                  with Θ = [log λmin , log λmax ].   (C.4)
                                              β

Entropy loss decreases with increased regularization. Increasing λ cannot increase the
entropy loss of the exact OT solution. This explains why the algorithm increases λ when the
achieved fraction exceeds the target (that is, when βbs > β).

Proposition
          C.2 (Monotonicity
                             of the KL divergence). For the OT problem in (C.1), the diver-
gence DKL πλ P blk ⊗ um is nonincreasing in λ > 0. Moreover, if 0 < λ1 < λ2 and πλ1 ̸= πλ2 ,
                                                         
then DKL πλ1 P blk ⊗ um > DKL πλ2 P blk ⊗ um .

Proof of Proposition C.2. See Appendix G.5.

Convergence rate. To reach the target β, each adjustment of λ must bring βeﬀ (θ) closer to
β. We quantify this change by ν(θ) := − d log βeﬀ (θ)/ dθ, where θ = log λ. Thus ν(θ) measures
the relative decrease in the entropy-loss fraction per relative increase in λ. For example, ν ≈ 2
means that a small 1% increase in λ reduces the entropy-loss fraction by about 2%. The following
assumption bounds this sensitivity and relates the step size a to these bounds to ensure convergence.

Assumption C.3 (Regularity of the entropy-loss response). The exact entropy-loss fraction βeﬀ (θ)
is positive and continuously diﬀerentiable on a closed interval Θ containing the initial iterate θ0
and a solution θ⋆ of βeﬀ (θ⋆ ) = β. Its relative sensitivity ν(θ) and the step size a > 0 satisfy

              0 < ν ≤ ν(θ) ≤ ν < ∞       (θ ∈ Θ),           q := max{|1 − aν|, |1 − aν|} < 1.

Remark C.4 (Sensitivity at large θ). The sensitivity conditions in Assumption C.3 hold for suﬃ-
ciently large θ. Indeed, the divergence expansion in (B.10c) of Theorem B.11 gives

                                               σc2
                                 βeﬀ (θ) =          e−2θ {1 + O(e−θ )},
                                             2H(P )

where σc2 > 0 is the weighted second moment of the centered cost deﬁned in (B.9). The correspond-
ing derivative expansion gives ν(θ) = 2 + O(e−θ ), so ν(θ) stays close to 2 on a suﬃciently large-θ
interval. We can therefore choose a proper step size a for which q < 1.

Remark C.5 (Rationale for choosing a = 1/2). The expansion in Remark C.4 gives βeﬀ (log λ) ≈
C/λ2 , where C = σc2 /{2H(P )}. With an exact OT solution, βbs = βeﬀ (log λs ) ≈ C/λ2s for large λs .
Ignoring the numerical lower bound and clipping, choosing a = 1/2 gives
                                             s              s             s
                                                 βbs            C/λ2s         C
                                 λs+1 = λs           ≈ λs             =         .
                                                  β              β            β

Thus βeﬀ (log λs+1 ) ≈ C/λ2s+1 = β. It implies that one update approximately reaches the target β
when both parameters λs , λs+1 lie in the large-λ regime.


                                                     31

## Page 32

textGrain watermarking


Theorem C.6 (Convergence of the regularization update). Let es = log max{βbs , δnum }−log βeﬀ (θs )
denote the error in the logarithmic entropy-loss fraction. Under Assumption C.3, the iterates in
(C.4) satisfy
                                                                X
                                                                s−1
                              |θs − θ⋆ | ≤ q s |θ0 − θ⋆ | + a         q s−1−j |ej |.
                                                                j=0

     Theorem C.6 shows how the errors es aﬀect the convergence of θs to θ⋆ . When es ≡ 0, the
iterates θs converge geometrically to θ⋆ with contraction factor q. This occurs when each OT
problem is solved exactly and its entropy-loss fraction βbs is at least δnum . If |es | ≤ ε for all s,
the bound instead gives lim sups→∞ |θs − θ⋆ | ≤ aε/(1 − q). If the errors decay geometrically as
|es | = O(rs ), where 0 < r < 1, then |θs − θ⋆ | = O(max{q, r}s ) for r ̸= q and O(sq s−1 ) for r = q.
Proof of Theorem C.6. See Appendix G.5.

C.3    Marginal preservation and entropy loss
Theorem C.7 (Marginal preservation and entropy-loss identity). Fix an NTP distribution P , a
partition g with block distribution P blk , and a coupling π ⋆ ∈ Π(P blk , um ). Let J ∼ Unif([m]), set
r(b | j) = mπ ⋆ (b, j), and deﬁne Q(· | j) by (4). The result applies to both optimal and corrected
numerical couplings. Let Wnext | J = j ∼ Q(· | j) and let Bnext = g(Wnext ) denote its block. Write
π tok (w, j) = Q(w | j)/m for the induced token–column joint law. Then
                         1 Xm
                               Q(w | j) = Pw ,
                         m j=1
                                                                         
        Iπtok (Wnext ; J) = Iπ⋆ (Bnext ; J) = DKL π ⋆ P blk ⊗ um
                                          = H(P ) − EJ H{Q(· | J)} ≤ min{H(P blk ), log m}.
Proof of Theorem C.7. See Appendix G.5.
Remark C.8 (Preservation of the sequence distribution). Theorem C.7 establishes unbiasedness
at a single position. To extend this guarantee to the entire response, we use repeated-context
masking: watermark only the ﬁrst occurrence of each context window and sample directly from
the original NTP distribution when the window repeats. Under Assumption D.1, sequence-level
unbiasedness then follows by the context-history argument of Hu et al. (2024, Corollary 15), applied
to our single-position guarantee.


D     Watermark detection: calibration and power
D.1    Computing detection thresholds
                                    P n
For the unweighted score Sn =         t=1 Yt deﬁned in Section 3.2, larger values provide stronger
evidence of watermarking. Unless otherwise stated, the experiments use the random-key Monte
Carlo calibration described below at nominal false positive rate α. We ﬁrst give the Gamma
threshold as a theoretical reference under Assumption D.1.
Assumption D.1 (Idealized pseudorandomness). Over the random key, distinct context windows
generate independent random draws, while repeated context windows reuse the same values. At
each context, the variables Zbj used to construct the cost table are independent standard Gumbel
variables. The partition, cost table and selected column use mutually independent randomness,
and the column is uniform over [m].

                                                      32

## Page 33

textGrain watermarking


Deduplication and Gamma critical values. We retain only the ﬁrst occurrence of each (con-
text window, block) pair within a response. The context window determines the cost table and
selected column, while the block identiﬁes the row. This rule prevents reuse of the same table entry
while allowing diﬀerent blocks at the same context to contribute.
    For unwatermarked text independent of the key, this yields independent scores under Assump-
tion D.1. Conditional on the text, partitions and selected columns, deduplication selects distinct
entries without inspecting their values. The retained Gumbel values are therefore i.i.d. standard
Gumbel, and the transformed scores are i.i.d. Exp(1).
    Conditional on the retained count n ≥ 1, their sum Sn follows Gamma(n, 1), with shape n
                                                                                   −1
and scale one. We declare a watermark when Sn exceeds its (1 − α) quantile, FGamma(n,1)     (1 − α),
giving a false positive rate of α under these conditions. Responses with no retained positions
receive no detection. The independence argument applies to unwatermarked text. It does not
assert independence of scores in watermarked text.

Monte Carlo calibration with random keys. We calibrate the statistic by resampling keys
while keeping the observed text ﬁxed, following the randomization approach of Kuditipudi et al.
(2024); Piet et al. (2025). Let x denote the text and Key0 the tested key. Draw M independent keys
Key1 , . . . , KeyM from the same key distribution. For each key, reconstruct the partition, cost table
and selected columns, apply the same detection rule, and compute Sb = S(x, Keyb ). In particular,
(context window, block) deduplication is recomputed for each key, so the retained count may vary.
The Monte Carlo upper-tail p-value is
                                                  PM
                                             1+    b=1 1{Sb ≥ S0 }
                                      pb =                           .
                                                    M +1
We reject when pb ≤ α. Equivalently, let S(1) ≤ · · · ≤ S(M ) be the ordered simulated statistics and
q = ⌊α(M + 1)⌋. If q ≥ 1, the critical value is S(M −q+1) , and rejection requires S0 > S(M −q+1) . If
q = 0, the simulation count is too small to reject at level α. This order-statistic rule accounts for
ﬁnite simulation size rather than using an interpolated empirical quantile. If the unwatermarked
text is independent of Key0 , and Key0 , . . . , KeyM are i.i.d., then conditional on x the statistics are
exchangeable. The rank of S0 among them gives P(pb ≤ α | x) ≤ α, with ties treated conservatively.
Thus the probability of no false detection is at least 1 − α for ﬁnite M . This guarantee averages
over the tested and simulated keys. It does not assert the same error rate for every ﬁxed key.
    Unlike Gamma calibration, this argument does not require independent scores across positions
or ideal independent PRF outputs. It requires only the stated key sampling and the same ﬁxed
statistic for every key. It also applies without deduplication, provided that repeated entries are
retained in both the observed and simulated statistics. The simulation must reproduce the full
detection procedure rather than replace its scores by independent exponential draws. We choose
the detection rule and M before examining the test result.

D.2    The power–diversity trade-oﬀ
Hypothesis testing formulation. Let H0 denote unwatermarked generation and H1 denote
watermarked generation. Consider n token–pseudorandom pairs (Wt , Ξt ), with the prompt held
ﬁxed. Let Ft−1 = σ(W1:t−1 , Ξ1:t−1 ) be the σ-ﬁeld representing the history before position t. A
random variable is Ft−1 -measurable if its value is determined by this history. Let Pt be the
corresponding Ft−1 -measurable NTP distribution and µ the pseudorandomness law.




                                                    33

## Page 34

textGrain watermarking


Working hypotheses D.2 (Conditional token–pseudorandom laws). For every t = 1, . . . , n, the
conditional laws satisfy

                         H0 :    L0 (Wt , Ξt | Ft−1 ) = Pt ⊗ µ,
                         H1 :    L1 (Wt , Ξt | Ft−1 ) = πt ,           πt ∈ Π(Pt , µ),

where Lj ( · | Ft−1 ) denotes the conditional probability distribution under Hj , and πt is an Ft−1 -
                                                                                              (n)
measurable coupling. Both hypotheses use the same NTP rule at any given history. Write Pj for
the resulting joint law of the n pairs under Hj .

    Under H0 , each token is conditionally independent of its associated pseudorandomness. Under
H1 , watermarking couples them while preserving both conditional marginals. The coupling πt can
be obtained from our block construction through (4). This model allows the NTP distribution to
depend on earlier tokens, but requires fresh pseudorandomness at each position. Removing repeated
scores alone does not guarantee this condition for watermarked text.

Deﬁnition D.3 (Detection power). A possibly randomized test φ taking values in [0, 1] has level
α if EP (n) φ ≤ α. Its power is EP (n) φ. The optimal level-α power, attainable by a detector that
       0                          1
knows both joint laws, is
                                         (n)   (n)
                             Powerα (P0 , P1 ) :=                sup         EP (n) φ.
                                                          φ: E     (n) φ≤α
                                                                                1
                                                                 P
                                                                  0

                                                                 P
   Deﬁne the total expected NTP entropy by Hn = nt=1 E1 H(Pt ) > 0 and the total expected
                      P
entropy loss by In = nt=1 E1 [DKL (πt ∥Pt ⊗ µ)] < ∞, where E1 averages over histories under H1 .
The total average retained entropy is therefore Hn − In .

Proposition D.4 (Entropy loss is necessary for detection). Under Working hypotheses D.2,
                                                                         q         
                                     (n)  (n)
                            Powerα (P0 , P1 ) ≤ min              1, α +       In /2 .                 (D.1)

In particular, zero entropy loss limits power to α, while power at least α + ε requires In ≥ 2ε2 .

Proof of Proposition D.4. See Appendix G.6.

    This bound applies to every detector in the model. It need not be tight. The Gaussian setting
below gives an explicit expression for the optimal power.

An explicit relation in a local Gaussian model. When many positions each contribute a
weak watermark signal, the log-likelihood ratio may have a Gaussian limit. We state the required
limit as an additional assumption following the local asymptotic normality framework (Van der
Vaart, 1998, Chapter 7).

Assumption D.5 (Local Gaussian likelihood-ratio limit). Consider a sequence of experi-
ments satisfying Working hypotheses D.2, allowing πt , Pt and µ to depend on n. Assume
                                                                       (n)   (n)
maxt≤n E1 [DKL (πt ∥Pt ⊗ µ)] → 0 and In → I∞ ∈ (0, ∞). For Ln = log{ dP1 / dP0 }, assume

               Ln ⇒ N (−I∞ , 2I∞ )     under H0 ,          Ln ⇒ N (I∞ , 2I∞ )            under H1 .



                                                     34

## Page 35

textGrain watermarking


Theorem D.6 (Local oracle Pareto frontier). Under Assumption D.5, the optimal level-α power
satisﬁes                                     p          
                               (n)   (n)
                     Powerα (P0 , P1 ) = Φ 2In − z1−α + o(1).

If DKL (πt ∥Pt ⊗ µ) = βH(Pt ) at every position almost surely under H1 , then In = βHn , giving
                                                             p                        
                                      (n)      (n)
                            Powerα (P0 , P1 ) = Φ                 2βHn − z1−α + o(1).

Here Φ is the standard normal distribution function, z1−α = Φ−1 (1 − α), and β may depend on n.

Proof of Theorem D.6. See Appendix G.6.

D.3    Weighted detection for textGrain
Scores and null calibration. We apply the same (context window, block) deduplication as
in Appendix D.1, and index
                         √     the retained positions by t = 1, . . . , n. Following Section 3, write
Gt,b,j = (Zt,b,j − γ)/(π/ 6) for the standardized Gumbel entries, so ct (b, j) = −Gt,b,j . At the
observed block Bt = gt (Wt ) and selected column Jt , the detector uses Yt = − log{1 − FG (Zt,Bt ,Jt )}.
                                                                                                               iid
    Under H0 in Working hypotheses D.2 and Assumption D.1, the retained scores satisfy Yt ∼
                                                      P
Exp(1). We consider the weighted detection statistic t ωt Yt , where the weights are nonnegative,
not all zero, and chosen without using the Gumbel scores. One can calibrate this statistic either
by a Gamma approximation or by Monte Carlo simulation. For ﬁxed weights, matching its ex-
                                                                          P        P
pectation and variance gives a Gamma approximation with shape kω = ( t ωt )2 / t ωt2 and scale
       P 2 P
θω = t ωt / t ωt (Sander et al., 2026, Section 3.2), which is exact for equal weights. Alterna-
tively, random-key Monte Carlo calibration directly estimates the null distribution, as described in
Appendix D.1. Our experiments use the latter.

Mean shifts and detection power. Let Ft−1 contain the information available before observing
score Yt , and require ωt to be determined by this information. Write µ0 and σ02 > 0 for the common
null conditional mean and variance, and deﬁne
                                           P
                                                                                             X
                                              t ωt (Yt − µ0 )
                            Zn (Y ; ω) =                          ,            s20,n = σ02       ωt2 .
                                                     s0,n                                    t

For the exponential scores above, µ0 = σ02 = 1. Under H1 , let dt = E1 (Yt | Ft−1 ) − µ0 be the mean
shift at position t. The standardized mean shift and accumulated conditional variance are
                                      P
                                                                      X
                                       t ωt dt
                           ∆n (ω) =              ,          V1,n =            ωt2 Var1 (Yt | Ft−1 ).
                                       s0,n                               t

Assumption D.7 (Conditional moments for weighted scores). The weights ωt are Ft−1 -measurable,
and under H0 , E0 (Yt | Ft−1 ) = µ0 and Var0 (Yt | Ft−1 ) = σ02 ∈ (0, ∞). Under each Hh , h ∈ {0, 1},
there is a deterministic sequence ah,n > 0 such that s20,n /a2h,n → 1 in probability. Deﬁne Xh,t =
ωt {Yt − Eh (Yt | Ft−1 )}. For every ϵ > 0, assume
               1 X          h                                         i
                         Eh Xh,t
                             2
                                 1{|Xh,t | > ϵah,n } | Ft−1 → 0                    in probability under Hh .
             a2h,n   t




                                                             35

## Page 36

textGrain watermarking


Theorem D.8 (Power of weighted-score detectors). Under Assumption D.7, suppose ∆n (ω) →
δ ∈ R and V1,n /s20,n → τ 2 > 0 in probability under H1 . Then

              Zn (Y ; ω) ⇒ N (0, 1)   under H0 ,        Zn (Y ; ω) ⇒ N (δ, τ 2 )   under H1 .

The upper-tail test with threshold z1−α has asymptotic level α and power Φ{(δ − z1−α )/τ }. For ﬁxed
nonnegative shifts (dt ), not all zero, ∆n is maximized by ωt ∝ dt .

Proof of Theorem D.8. See Appendix G.6.

Why weight by entropy? With fresh independent Gumbel vectors at each position, the follow-
ing result bounds the mean shift from below by a quantity proportional to the NTP entropy. We
use standardized Gumbel scores, with Ft−1 containing the preceding generation history and current
partition.

Proposition D.9 (Entropy weighting in the population Gumbel model). At position
                                                                              √     t, let Ξt =
Zt ∼ µ = Gumbel(0, 1)⊗B be independent of Ft−1 , and set Gt,b = (Zt,b − γ)/(π/ 6). Conditional
on that history and the partition, suppose

               πt ∈ arg max {Eπ [Gt,Bt ] : Iπ (Bt ; Ξt ) ≤ βH(Pt )} ,         Bt = gt (Wt ),
                      π∈Π(Ptblk ,µ)

for 0 ≤ β ≤ 1, with the budget attained. For nonnegative weights determined before observing the
                   P
current score, with t ωt2 > 0, the standardized mean shift for the Gumbel scores satisﬁes
                                 P                           √    P
                                   t ωt E1 (Gt,Bt | Ft−1 )     6   t ωt H(Pt )
                      ∆n (ω) :=          qP                ≥     β q P 2 .
                                                 2           π
                                              t ωt                      t ωt

       P           2 > 0, weights ω ∝ H(P ) maximize this lower bound.
When    t H(Pt )                   t     t

Proof of Proposition D.9. See Appendix G.6.

    This bound concerns population Gumbel scores. Extending it to ﬁnite tables, the exponential
transform Yt , proxy entropy weights or selection by deduplication requires further analysis. Em-
pirically, the 300-token comparison in Section 5.2 shows that proxy-entropy weighting improves
detection power over the unweighted sum most clearly at smaller β (Figure 8).

Remark D.10 (Worst-case guarantees and ﬁnite-sample power). Li et al. (2025a) design detec-
tion rules that optimize worst-case asymptotic detection eﬃciency over a speciﬁed class of NTP
distributions, with the worst case attained at a least-favorable distribution. Li et al. (2026b) estab-
lish optimal detection boundaries under human edits and study least-favorable detection eﬃciency.
Practical generation settings need not resemble these worst-case regimes. We therefore use the
unweighted statistic for its simple computation and strong empirical performance.


E      Speculative sampling with a shared key
textGrain can be combined with speculative sampling to accelerate LLM inference by applying Al-
gorithm C.1 to both the draft and target distributions using a shared secret key. By the distribution-
preserving property of speculative sampling, this construction preserves the average retained en-
tropy and unbiasedness of direct watermarked target generation, as shown in Appendix E.2.

                                                   36

## Page 37

textGrain watermarking


Algorithm E.1 One round of shared-key speculative sampling with textGrain
Require: Previously generated tokens, draft and target models, shared key, and draft length K.
 1: for i = 1, . . . , K do                                                                ▷ Sequential drafting
 2:     Compute Pid given the previously generated tokens and x1:i−1 .
 3:     Apply Algorithm C.1 to Pid to obtain Qdi , then sample xi ∼ Qdi .
 4: end for
 5: Compute P1t , . . . , PK+1
                            t     in parallel with one target-model evaluation.
 6: Apply Algorithm C.1 in parallel to P1t , . . . , PK+1t   , obtaining Qt1 , . . . , QtK+1 .     ▷ Batched OT
                  t        d
 7: Compute Qi (xi )/Qi (xi ) for all i = 1, . . . , K in parallel.
 8: Set r0 = 1 and compute r1 , . . . , rK sequentially using (E.1).
 9: Compute h1 , . . . , hK in parallel using (E.2).
10: Draw independent U1 , . . . , UK ∼ Unif(0, 1) and evaluate all comparisons Ui ≤ hi in parallel.
                                               
11: Set Lkeep = max {0} ∪ {i : Ui ≤ hi } .                                             ▷ Longest retained preﬁx
12: if Lkeep < K then
13:     Sample Wextra ∼ RLkeep using (E.3).                                                    ▷ Correction token
14: else
15:     Sample Wextra ∼ QtK+1 .                                                                    ▷ Bonus token
16: end if
17: Append (x1 , . . . , xLkeep , Wextra ) to the previously generated tokens.


E.1     Generation and detection with speculative sampling
Algorithm E.1 describes one round of generation, with i indexing positions within that round. Let
Pid and Pit denote the original draft and target NTP distributions at position i within the round,
and let Qdi and Qti denote their watermarked distributions obtained from Algorithm C.1. The
models share a secret key and use the same keyed inputs at a given context, but their diﬀerent NTP
distributions and watermark conﬁgurations can produce diﬀerent token probabilities. Veriﬁcation
uses these watermarked probabilities to preserve the target’s watermarked output distribution.

Drafting and target evaluation. At the start of each round, the draft model proposes K
tokens sequentially from its watermarked distributions (lines 1–4). Since the draft model is small,
this process is generally very fast. Then, once the draft tokens x1:K are given, the target model
computes the NTP distributions at these positions and the following position in a single model
evaluation (line 5), then solves their OT problems in a batch to obtain the watermarked target
distributions (line 6).

Block veriﬁcation. Block veriﬁcation evaluates the draft tokens jointly to determine how many
consecutive draft tokens to retain (Sun et al., 2025). It retains at least as many draft tokens on
average as standard token-by-token veriﬁcation. An equivalent algorithm, accelerated speculative
sampling, was independently developed by Hu and Huang (2024a). Here we adopt the block
veriﬁcation formulation for its simplicity.
    For each i, let ri denote the probability of retaining the ﬁrst i draft tokens x1:i . These retention
probabilities are computed sequentially from r0 = 1 (line 8), using the target-to-draft probability
ratios computed in parallel in line 7:
                                         (                  )
                                            Qt (xi )
                               ri = min ri−1 di      ,1 ,          i = 1, . . . , K.                       (E.1)
                                            Qi (xi )


                                                       37

## Page 38

textGrain watermarking


   To sample the number of draft tokens to retain, denoted by Lkeep , block veriﬁcation uses a
threshold hi at each position i. They are chosen so that selecting the largest passing index yields
the retention probabilities ri above, that is, P(Lkeep ≥ i | x1:i ) = ri . Line 9 computes them in
parallel:
             X                                                  zi
      zi =         [ri Qti+1 (w) − Qdi+1 (w)]+ ,     hi =               ,   1 ≤ i < K,          hK = rK ,   (E.2)
             w∈V
                                                            zi + 1 − ri

where [a]+ = max(a, 0), and hi = 1 when both its numerator and denominator are zero. Line 10
draws independent Ui ∼ Unif(0, 1) and checks Ui ≤ hi in parallel. Line 11 sets Lkeep to the largest
index that passes, or zero if none passes. All tokens x1:Lkeep are retained, even if a comparison
at some index i < Lkeep fails. After retaining these tokens, the algorithm samples one additional
token as follows.

Correction and bonus tokens. If Lkeep < K, line 13 samples a correction token at position
Lkeep + 1. Its distribution compensates for the probability mass not supplied by accepted draft
tokens. Speciﬁcally, the correction token equals w with probability

                                              [rLkeep QtLkeep +1 (w) − QdLkeep +1 (w)]+
                            RLkeep (w) = P                                                  .               (E.3)
                                              v∈V [rLkeep QLkeep +1 (v) − QLkeep +1 (v)]+
                                                           t               d


In this case, a token w can be sampled as a correction only when rLkeep QtLkeep +1 (w) > QdLkeep +1 (w).
The larger this diﬀerence, the more likely w is to be sampled as the correction token. The de-
nominator makes these probabilities sum to one. This correction, together with the accepted draft
tokens, recovers the watermarked target distribution.
    If all K draft tokens are retained, no correction is needed. Line 15 instead samples a bonus token
from the already computed QtK+1 . Line 17 appends the retained draft tokens and the additional
token to the previously generated tokens, and generation continues with the next round.

Detection. We require the draft and target models to use the same block count B and column
count m. With a shared key and the same keyed construction, the detector reconstructs the
partition, cost table and selected column without knowing whether a token was an accepted draft
token, a correction token or a bonus token. Detection therefore follows the same procedure as for
direct watermarked target generation, described in Section 3.2. Since (E.4) preserves the output
distribution for each pseudorandom realization, the same detector and threshold have the same
detection power. Figure 4 reports detection and diversity for speculative and direct autoregressive
generation.

E.2    Preservation of unbiasedness and sampling entropy
Assumption E.1 (Randomness in speculative sampling). Let Ξdt and Ξtt denote the keyed pseu-
dorandomness used by the draft and target models at position t, respectively. We assume that the
pairs are independent across positions: (Ξdt , Ξtt ) ⊥ (Ξd1:t−1 , Ξt1:t−1 ) for t ≥ 2.
    In each round, veriﬁcation uses fresh independent uniforms U1:K ∼ Unif(0, 1)⊗K , with U1:K ⊥
  d
(Ξ1:∞ , Ξt1:∞ , x1:K ). Token sampling in lines 3, 13 and 15 also uses fresh randomness independent of
the keyed pseudorandomness and the veriﬁcation uniforms above.

   This assumption excludes reusing keyed randomness at repeated contexts.


                                                          38

## Page 39

textGrain watermarking


Proposition E.2 (Preservation of the target distribution). Under Assumption E.1, for every n ≥ 1,
repeated application of Algorithm E.1 preserves the watermarked target sequence distribution:
                                                                            Y
                                                                            n
                      PSD (W1:n = w1:n | Ξd1:n = ξ1:n
                                                  d
                                                      , Ξt1:n = ξ1:n
                                                                 t
                                                                     )=           Qtt (wt | w<t , ξtt ).   (E.4)
                                                                            t=1

Here SD denotes speculative sampling, and w<t denotes the tokens generated before wt .

Proof of Proposition E.2. See Appendix G.7.

Corollary E.3 (Sequence-level unbiasedness). Under Assumption E.1, suppose the watermarked
target distribution is unbiased at each position: EΞtt Qtt (w | w<t , Ξtt ) = Ptt (w | w<t ) for every t,
w<t and w. Then repeated application of Algorithm E.1 preserves the original target sequence
distribution:                                       n        Y
                                     PSD (W1:n = w1:n ) =          Ptt (wt | w<t ).
                                                             t=1

Proof of Corollary E.3. See Appendix G.7.

   The OT problems for computing the watermarked distributions need not be solved exactly,
provided the resulting couplings have the prescribed marginals and sampling and veriﬁcation use
the same token probabilities. In fact, the draft model can use fewer solver iterations Nit to reduce
the cost of computing its watermarked distribution, while the target model retains its chosen
conﬁguration.

Corollary E.4 (Preservation of sampling entropy). Under Assumption E.1, for any ﬁxed pseudo-
                d , ξ t ) and any preceding text w
random values (ξ1:t  1:t                           <t that can occur,

                  HSD (Wt | W<t = w<t , Ξd1:t = ξ1:t
                                                 d
                                                     , Ξt1:t = ξ1:t
                                                                t
                                                                    ) = H{Qtt (· | w<t , ξtt )},
                      P
where H(q) = − w∈V qw log qw is the entropy of a token distribution q.
    Averaging over the pseudorandomness also preserves the average retained entropy of direct wa-
termarked target generation:

            E(Ξd ,Ξt )|W<t =w<t HSD (Wt | W<t = w<t , Ξd1:t , Ξt1:t ) = EΞtt H{Qtt (· | w<t , Ξtt )}.
                1:t    1:t


Proof of Corollary E.4. See Appendix G.7.

Remark E.5 (Trade-oﬀ with sampling eﬃciency). The results above preserve the watermarked
target distribution and its sampling entropy, but do not guarantee the same sampling eﬃciency
as unwatermarked speculative sampling. SynthID-Text discusses this trade-oﬀ between detectabil-
ity and sampling eﬃciency (Dathathri et al., 2024, Supplementary Appendix I). Hu and Huang
(2024b) show that preserving the watermarked target distribution cannot, in general, also preserve
the acceptance rate of unwatermarked speculative sampling. He et al. (2026) use pseudorandom
acceptance to preserve the original acceptance rate while achieving maximal watermark strength.
This guarantee requires deterministic token selection given the pseudorandomness, so it does not
directly extend to our setting with retained sampling randomness.




                                                        39

## Page 40

textGrain watermarking


F     Additional experimental details
F.1    Sampling and calibration
Generation and response selection. The non-speculative experiment uses GPT-5.6 Sol (Ope-
nAI, 2026a) with temperature 1.0, top-p = 1.0 and top-k = 100. The dataset comprises 1,000 dis-
tinct questions from the ELI5 validation split of facebook/kilt_tasks (Fan et al., 2019; Petroni
et al., 2021). For each conﬁguration, every question is generated 20 times, each with a diﬀerent
seed. Each attempt records up to 400 generated tokens. Analysis uses the ﬁrst 300 native model
tokens of each eligible response, and shorter responses are excluded without replacement. Each
watermark computes its pseudorandomness from a ﬁxed key and a context of the three preceding
native model tokens.
    We evaluate three textGrain conﬁgurations, (B, m, Nit ) = (32, 64, 5), (32, 64, 20) and
(|V|, 64, 20), where the last is the full-vocabulary conﬁguration with one token per block. SynthID-
Text and TextSeal serve as baselines, and unwatermarked generation serves as the diversity
reference. To trace the detectability–diversity trade-oﬀ curve, each textGrain conﬁguration is run
at 39 values of β: 0.10, 0.20, every value from 0.30 to 0.65 in steps of 0.01, and 0.625. TextSeal
uses pmix ∈ {0, 0.05, . . . , 0.50}, and SynthID-Text uses Llayer ∈ {2, 4, 6, 10, 15, 20, 25, 30}.

Detector calibration. Section 3.2 describes calibration with M = 10,000 random keys and one
score per (context, block) pair. In Figures 3, 4, 7–11 and F.2, we score only the ﬁrst eligible
occurrence of each three-token context in a text. Let n be the number of positions retained. The
nominal FPR is 1% except in Figure 10, where it varies. We set detector-speciﬁc thresholds using
unwatermarked responses to the evaluation questions in Figure 3a, to a disjoint set of questions in
Figure 3b and to a subset of the evaluation questions in Figure 8. For Figures 4 and 9, we calibrate
the mean score using 100,000 draws from the conditional null distribution given n. For Figures 7a
and F.2a, we use the 99th percentile of the simulated null distribution of the mean score for each
n. In Figure 10a–c, the upper-tail thresholds come from the Gamma(n, 1) distribution, a moment-
matched Gamma approximation and the ﬁnite-sample one-sided KS distribution, respectively. In
Figure 11, we use the upper tails of Gamma(n, 1) for textGrain, Gamma(2n, 1/2) (shape, scale) for
TextSeal and Binomial(nLlayer , 1/2) for SynthID-Text. Figure F.1e also uses a Gamma reference
distribution.

F.2    Diversity and detector implementation
Self-BLEU-4. Across experiments, Self-BLEU-4 is computed with SacreBLEU (Post, 2018) using
13a tokenization, case-sensitive scoring, exponential smoothing and eﬀective order, and is reported
on a 0–1 scale. Each response uses the other eligible responses to the same question as refer-
ences. Scores are averaged within questions, then equally across questions with at least two eligible
responses.

Empirical entropy retention. Empirical entropy retention is measured along the generated
preﬁxes. Let Pi,t and Qi,t denote the original NTP distribution and the watermarked conditional
token distribution at position t = 1, . . . , n of eligible response i, with n = 300. Both distributions
condition on the same generated preﬁx w1:(t−1) . The watermark key conﬁguration is held ﬁxed, so
H(Qi,t ) is the conditional sampling entropy at that preﬁx. We deﬁne
                                            P Pn
                                       b            H(Qi,t )
                                       Rn = Pi Pt=1  n       ,
                                                i    t=1 H(Pi,t )


                                                    40

## Page 41

textGrain watermarking


the ratio of total conditional sampling entropy to total original NTP entropy across the evaluated
responses. We obtain both distributions by replaying each recorded response through the model.
At each position, they are computed before the recorded token is forced.
    For textGrain, Qi,t is the conditional token distribution Q(· | j) of (4), evaluated at the partition,
cost table and selected column J = j of position t in response i. Its entropy decomposes into the
entropy of sampling a block and the entropy of sampling a token within that block. Let r(· | j)
denote the conditional block distribution, with r(b | j) = mπ ⋆ (b, j). Then
                                                                                   !           
                                                    X                      Pw                  
                 H{Q(· | j)} = H{r(· | j)} +                   r(b | j) H                           .
                                                                           P blk               
                                                 b: Pbblk >0                 b      w: g(w)=b


The ﬁrst term is the entropy of the conditional block distribution. The second is the entropy of the
renormalized NTP distribution within each block, averaged under r(b | j).

Remark F.1 (Large-sample interpretation). This remark relates empirical entropy retention to the
average retained entropy in our formulation. Fix a prompt and consider a single generated sequence,
before response-length ﬁltering, under the idealized model of Working hypotheses D.2. We drop
the response index i, so that Qt (· | Jt ) plays the role of Qi,t . At position t, let πt⋆ ∈ Π(Ptblk , um ) be
the coupling returned by the solver, and let Qt (· | j) be the induced token distribution in (4). Let
Gt = σ(W1:t−1 , Ξ1:t−1 , Pt , gt , Ct , πt⋆ ) be the σ-ﬁeld generated by the history and the current block
                                                                                              P
construction. We assume that Jt is uniform on [m] given Gt , and that lim inf n→∞ n−1 nt=1 H(Pt ) >
0 almost surely. Then
                       Pn                         
                                     ⋆  blk ⊗ u                                 Pn
                          t=1 DKL πt Pt         m
                                                                                    t=1 H{Qt (· | Jt )}
          b n − 1 −
          R                    Pn                       −−→ 0,
                                                           a.s.          bn =
                                                                         R            Pn                .
                                 t=1 H(Pt )                                             t=1 H(Pt )


In words, along a long sequence, the retention actually realized by the random columns matches
the retention implied by the KL divergences of the computed couplings. The proof can be found
in Appendix G.5.

Alternative detection rules. The detection-rule comparison in Section 5.2 reuses the non-
speculative ELI5 responses for (B, m, Nit ) = (32, 64, 5), (32, 64, 20) and (|V|, 64, 20). Within each
conﬁguration, all detectors score the same responses. We keep responses with at least 300 native
model tokens and evaluate their preﬁxes of 25, 50, 100, 200 and 300 tokens. Figure 8 shows the
                                               P
300-token results. The unweighted statistic is t Yt , where Yt = − log(1 − Ut ) with Ut = FG (Zt ),
                                                                          P
following Aaronson (2023). The proxy-entropy-weighted statistic is t ωt Yt , with weights from
Sander et al. (2026, Equation (4)):

                                               Ht − Hmin
                             ωt = 0.1 + 0.9               ,           Ht = H(Pbt ).
                                              Hmax − Hmin

Here, Pbt is the proxy next-token distribution given the preceding text, computed by gpt-oss-20b
or gpt-oss-120b (OpenAI, 2025b). The quantities Hmin and Hmax are the minimum and maximum
proxy entropies over the scored token positions of each evaluated sequence. For uncertainty quan-
tiﬁcation, we draw 2,000 bootstrap resamples at the question level. Each resample draws questions
with replacement and includes all retained responses to each selected question. We recompute
detection power on each resample with the same calibrated critical values, and use the resulting
estimates to construct 90% pointwise conﬁdence intervals.

                                                      41

## Page 42

textGrain watermarking


KS tests. The KS tests compare the empirical distribution of retained pivotal values Ut = FG (Zt )
with the Uniform(0, 1) reference, where Zt is the keyed Gumbel value associated with the observed
block at scored position t and FG is the standard Gumbel CDF. Repeated (context window, block)
pairs are excluded as in Appendix D.1. The tests in Figures 8 and 10 are two-sided and one-sided,
respectively.

F.3   Speculative sampling evaluation
For the AR and SD comparisons in Figure 4, we use temperature 1.0, top-p = 1.0, top-k = 4096
and a maximum generation length of 2,048 tokens, with natural stopping allowed. Our watermark
uses m = 64, Nit = 5 and β = 0.36 throughout, with a three-token context and the same key for all
conﬁgurations. In each SD conﬁguration, the draft and target models share the same watermark
conﬁguration and key. Responses are evaluated in full, without ﬁxed-length truncation. Within
each conﬁguration, diversity is measured by the Self-BLEU-4 between the two responses to each
question, computed in both directions and averaged. To quantify uncertainty, we construct 90%
conﬁdence intervals from 20,000 prompt-paired bootstrap resamples, in which the AR and SD
responses to the same question are resampled together. The calibrated critical values are held ﬁxed
across bootstrap resamples.

F.4   Additional trade-oﬀs on Qwen3-8B
To complement Figure 3, we evaluate Qwen3-8B (Qwen Team, 2025) with autoregressive sampling
and speculative sampling using a Qwen3-0.6B draft. Both use ELI5 training questions, up to 400
response tokens, temperature 0.8, top-p = 0.9 and a three-token context. Speculative sampling
uses four-token proposals with block veriﬁcation and a shared watermark conﬁguration and key.
In Figure F.1a–d, textGrain uses (B, m, Nit ) = (50, 128, 20). Both settings show trade-oﬀs similar
to GPT-5.6 Sol. The similar textGrain curves across sampling modes are consistent with trade-oﬀ
preservation under Proposition E.2 and Corollary E.4. Under autoregressive sampling, SynthID-
Text (Llayer = 6) and TextSeal (pmix = 0.4) have similar Self-BLEU-4 (0.486 versus 0.487) but
diﬀerent entropy retention (60.66% versus 39.16%, Figure F.1a,b). Figure F.1e further compares
three textGrain conﬁgurations under speculative sampling. We choose B, m and Nit for each model
and target β based on measured entropy retention and detection power.

F.5   Task and multilingual evaluations
Tasks and reasoning. For the benchmark comparison in Figure 5, Table F.1 lists the number
of tasks and runs per task. Each run corresponds to one response generation or task execution.
Scores follow each benchmark’s native metric, and we report the 90% conﬁdence intervals supplied
with the evaluation results where available.

Languages. In the multilingual evaluation in Figure 9, GPT-5.6 Sol generates one complete
response per prompt with speculative sampling, at temperature 1.0, top-p = 1.0 and top-k = 100,
without ﬁxed-length truncation. English responses average 239.4 native model tokens. The draft
and target models use the same watermark conﬁguration (B, m, Nit , β) = (32, 64, 5, 0.36). We
increase β for 11 languages with initial power below 60%. Figure 9 annotates their ﬁnal values.
The other 13 oﬃcial EU languages retain β = 0.36. For each language, we report the ﬁnal detection
power with a 95% Wilson conﬁdence interval (Wilson, 1927). Let k be the number of detected
responses among the n = 500 evaluated responses, so that the estimated detection power is p̂ = k/n.


                                                42

## Page 43

textGrain watermarking


                                                                                                         textGrain           SynthID-Text      TextSeal
                                                           a      Autoregressive                                              b
                                                           100%




                                         Detection power
                                                           80%



                                                           60%



                                                           40%


                                                                   0.45                0.55                 0.65                    0.0                   0.5                    1.0
                                                                                      Self-BLEU-4                                                Entropy retention
                                                                                 (lower is more diverse)                                       (higher retains more)


                  c      Speculative                                                          d                                                           e      Configuration ablation
                  100%                                                                                                                                    100%




Detection power
                  80%                                                                                                                                      80%



                  60%                                                                                                                                      60%

                                                                                                                                                                       B = 32, m = 64, Nit = 5
                                                                                                                                                                       B = 64, m = 64, Nit = 20
                  40%                                                                                                                                      40%
                                                                                                                                                                       B = 50, m = 128, Nit = 20

                          0.45           0.55                             0.65                     0.0                        0.5                  1.0               0.4               0.6          0.8
                                        Self-BLEU-4                                                                    Entropy retention                                      Entropy retention
                                   (lower is more diverse)                                                           (higher retains more)                                  (higher retains more)


Figure F.1: Detectability–diversity trade-oﬀs on Qwen3-8B. a,b, Standard autoregressive
sampling. c,d, Speculative sampling with Qwen3-0.6B as the draft model. Panels a–d use 100
questions with ﬁve responses each. e, Three textGrain conﬁgurations under speculative sampling,
using 500 questions with ﬁve responses each.

                                                                          Benchmark                                            Tasks         Runs per task
                                                                          GPQA Diamond                                              198                          4
                                                                          HealthBench Professional                                  525                          8
                                                                          BrowseComp OSS                                          1,266                          1
                                                                          MMMU-Pro                                                1,730                          1
                                                                          DeepSWE v1.1                                              113                          8
                                                                          OSWorld v2 oﬄine                                           82                          4
                                                                          MRCR v2: 256K–512K                                        100                          1
                                                                          MRCR v2: 512K–1M                                          100                          1

                                  Table F.1: Task counts and runs per task for the benchmark evaluations.

The two-sided Wilson interval is
                                                                                                                      q
                                                                                                           2           p̂(1−p̂)    z2
                                                                                                       z
                                                                                                  p̂ + 2n ±z               n    + 4n 2

                                                                                                                        z2
                                                                                                                                       ,
                                                                                                                     1+ n

where z = 1.96 is the 97.5th percentile of the standard normal distribution. These intervals quan-
tify ﬁnite-sample uncertainty in detection power for the selected β and calibrated detection rule.
Because β is selected on the same responses, these intervals do not account for parameter selection.




                                                                                                                        43

## Page 44

textGrain watermarking


F.6                     Parameter ablation and low-FPR validation
Parameter grid. The GPT-5.4 evaluation in Figures 7 and F.2 uses 1,000 ELI5 questions and
crosses B, m ∈ {16, 32, 64} with Nit ∈ {5, 20}. The reported block-normalized information target
(mutual information divided by block entropy) is 0.36, equivalent to β = 0.36 H(P blk )/H(P ) in
Eq. (2). The corresponding token-level budget varies with block entropy, so comparisons across B
should be interpreted jointly with the measured entropy retention. Each setting uses ten generation
attempts per question, temperature 1.0, top-p = 1.0, top-k = 100 and a three-token watermark
context. We evaluate the ﬁrst 300 native model tokens of responses containing at least 300 tokens.
Detection power uses nominal 1% FPR and the calibration in Appendix F.1. Self-BLEU-4 fol-
lows Appendix F.2. Entropy retention is measured by replaying the original responses and dividing
summed column-averaged conditional token entropy by summed original NTP entropy. Remark F.1
relates this column average to the sampled-column estimator in Appendix F.2. Entropy measure-
ments are complete for 169,135 of 169,140 eligible responses. The ﬁve missing measurements remain
in the detection and diversity analyses. The heatmaps report point estimates.

     a                                                                 b                                                                     c

                16      79.3%       82.8%         84.7%                           16      0.5248         0.5266       0.5254                            16      68.5%        68.4%        68.4%




Block count B                                                     Block count B                                                         Block count B
                32      80.7%       86.0%         85.5%                           32      0.5231         0.5252       0.5219                            32      66.8%        66.7%        66.7%



                64      83.8%       87.0%         87.5%                           64      0.5232         0.5268       0.5278                            64      65.9%        65.9%        65.8%

                         16           32           64                                       16             32              64                                    16            32             64
                                Column count m                                                      Column count m                                                      Column count m

                75.0%               82.5%                 90.0%                   0.500                   0.525                 0.550                   65.0%                67.0%                 69.0%
                                Detection power                                                       Self-BLEU-4                                                       Entropy retention
                                                                                                 (lower is more diverse)                                              (higher retains more)


Figure F.2: Parameter ablation with twenty solver iterations. GPT-5.4 results at a block-
normalized information target of 0.36 and Nit = 20, using 1,000 ELI5 questions and ten attempts
per question. a, Detection power at nominal 1% FPR. b, Self-BLEU-4. c, Entropy retention.
Scoring and color scales match Figure 7.


Low-FPR evaluation. The evaluation in Section 5.4 uses the November 2023 snapshot of En-
glish Wikipedia. After initial-context and repeated-context positions are excluded, each 256-token
preﬁx contributes between 44 and 253 scored positions. For the proxy-entropy-weighted statistic,
entropies are computed with a ﬁxed gpt-oss-20b model (OpenAI, 2025b) over its full output vocab-
ulary. Within each article, these entropies are min–max scaled to [0.1, 1] over the scored positions
to give the detection weights. Detection uses approximate thresholds that were determined with-
out access to the validation articles. Each article is treated as one binary observation, recording
whether the detector rejects the null hypothesis. For a given detector and nominal level, let k be
the number of rejections among the N = 106 articles, so that the empirical FPR is α   b = k/N . We
report the exact (Clopper–Pearson) 95% conﬁdence interval [L, U ], where

                                L = Beta−1 (0.025; k, N − k + 1) ,                                              U = Beta−1 (0.975; k + 1, N − k) ,

with L = 0 when k = 0. Here Beta−1 (q; a, b) denotes the q-quantile of the beta distribution with
parameters a and b. This interval inverts two one-sided binomial tests, so its coverage is at least


                                                                                                        44

## Page 45

textGrain watermarking


95% for every true FPR. At a nominal FPR of 10−5 , exact calibration would yield only ten false
positives on average among the one million articles, so the relative uncertainty remains substantial.

F.7   Robustness to text editing
Generation, response selection, detection calibration and entropy retention follow Appendices F.1
and F.2, except that generation stops naturally or at 401 tokens. Conﬁgurations follow Section 5.5,
with β = 0.68 for matched entropy retention. Each edit is applied to the same original 300-
token preﬁx. Deletion removes a fraction 0.1 or 0.2 of the words at random positions, with the
count rounded to the nearest integer and half-integers rounded up. The shortened text is not
padded. Synonym substitution selects each word independently with probability 0.1 or 0.2 and
replaces it with a WordNet candidate (Miller, 1995) matched by part of speech and inﬂection.
Words without an eligible candidate remain unchanged, so these probabilities change only about
3% and 6% of all words. Edited text is re-encoded with the same tokenizer and scored in full.
Intervals in Figure 11 are pointwise 95% percentile intervals from 2,000 question-cluster bootstrap
resamples, with resampling weights shared across conﬁgurations and editing conditions. They
describe individual power estimates and are not tests of diﬀerences between methods.

Qwen3.5-27B evaluation. We also evaluate the open-weight Qwen3.5-27B (Qwen Team, 2026)
on 1,000 ELI5 validation questions, with four attempts per question and conﬁguration. Generation
settings match the GPT-5.4 evaluation. textGrain uses (B, m, Nit ) = (32, 64, 20), with β selected
on separate development questions. Against TextSeal, it uses β = 0.69. Against SynthID-Text,
it uses β = 0.292 with Llayer = 5 and β = 0.336 with Llayer = 6, giving two comparisons at
higher entropy retention. Unlike the GPT-5.4 evaluation, substitution strength here is relative to
words eligible for replacement. For β = 0.69, 20% deletion removes 19.97% of all words, whereas
20% substitution changes 9.22% of all words, or 19.91% of eligible words. We therefore compare
methods only within each model and protocol. All paired intervals use 2,000 paired question-cluster
bootstrap resamples without multiplicity adjustment.
    Our textGrain has higher detection power than the matched baseline in all three comparisons
and under every condition (Table F.2), and all ﬁfteen paired 95% intervals for the power diﬀerence
lie above zero.




                                                 45

## Page 46

textGrain watermarking



Table F.2: Qwen3.5-27B robustness across entropy-retention levels. Power and entropy
retention are percentages. Diﬀerences (textGrain minus baseline) and pointwise 95% intervals (gray
brackets) are in percentage points, calculated before rounding.
Condition                           textGrain               Baseline                       Diﬀerence
TextSeal, retention near 34% (β = 0.69, pmix = 0.5)
Entropy retention (%)                 34.17                    33.47                                —
Original                              99.00                    96.72                  2.28 [1.60, 3.00]
Deletion 10%                          93.14                    84.56                  8.59 [7.22, 9.92]
Deletion 20%                          70.95                    58.36               12.59 [10.50, 14.58]
Substitution 10%                      97.40                    92.99                  4.41 [3.41, 5.36]
Substitution 20%                      93.57                    84.73                 8.84 [7.43, 10.17]
SynthID-Text, retention near 72% (β = 0.292, Llayer = 5)
Entropy retention (%)               71.49                      72.13                                —
Original                            94.77                      92.02                  2.76 [1.63, 3.81]
Deletion 10%                        77.03                      70.79                  6.24 [4.37, 8.06]
Deletion 20%                        48.24                      40.55                  7.69 [5.54, 9.87]
Substitution 10%                    87.82                      82.93                  4.89 [3.29, 6.43]
Substitution 20%                    77.48                      69.16                 8.32 [6.39, 10.23]
SynthID-Text, retention near 67% (β = 0.336, Llayer = 6)
Entropy retention (%)               67.41                      67.58                                —
Original                            95.94                      94.77                  1.18 [0.17, 2.18]
Deletion 10%                        80.60                      76.52                  4.08 [2.38, 5.75]
Deletion 20%                        52.94                      47.28                  5.66 [3.51, 7.89]
Substitution 10%                    89.79                      86.78                  3.00 [1.50, 4.31]
Substitution 20%                    80.20                      75.64                  4.56 [2.76, 6.36]

F.8   Generation quality and task performance across models
This section reports the additional evaluations summarized in Section 4.4, grouped by capability.
They supplement the GPT-6 Astra comparison in Figure 5. Each comparison uses the task’s native
metric and is made within a single model and reasoning setting. Model labels give the reasoning
eﬀort where speciﬁed, and “Reasoning oﬀ” indicates that reasoning was disabled. All ﬁgures in
this section use the same conventions. Gray circles and blue squares denote unwatermarked and
textGrain scores, respectively. Horizontal bars reproduce the intervals supplied with the evaluation
results. Scores are computed from the available scored responses, whose counts can diﬀer between
conditions.




                                                46

## Page 47

textGrain watermarking


Naturalness and tool use. textGrain has little eﬀect on naturalness and no consistent eﬀect on
tool use (Figure F.3). Naturalness scores rate how natural the generated text reads on the reported
scale and diﬀer by less than 0.021 in every setting. Toolathlon (Li et al., 2026a) diﬀerences vary in
direction across models and reasoning settings.
                                                                                 Unwatermarked       textGrain
                                       a                                                         b


            GPT-5.4 · Reasoning off

               GPT-5.4 · Extra-high

            GPT-5.2 · Reasoning off

               GPT-5.2 · Extra-high

       GPT-5.4 mini · Reasoning off

                GPT-5.4 mini · High

       GPT-5.4 nano · Reasoning off

               GPT-5.4 nano · High

                            GPT-4o

                           GPT-4.1

                       GPT-4o mini

                GPT-5.6 Terra · Low

          GPT-5.6 Terra · Extra-high

                   GPT-6 Sol · Low

                   GPT-6 Sol · High

                 GPT-6 Luna · Low

                 GPT-6 Luna · High

                 GPT-5.6 Sol · Low

                 GPT-5.6 Sol · High

                GPT-5.6 Luna · Low

               GPT-5.6 Luna · High

                 GPT-6.1 Sol · Low

                 GPT-6.1 Sol · High

                                       0   10   20    30     40    50       60   70    80               3.8      4.0      4.2    4.4       4.6   4.8   5.0
                                                     Toolathlon score (%)                                              Naturalness score


Figure F.3: Naturalness and tool use across models. a, Toolathlon mean task score (%).
b, Text naturalness on the reported rating scale. Both panels use the same model and reasoning-
eﬀort rows.




                                                                                  47

## Page 48

textGrain watermarking


Software engineering and coding. textGrain also leaves software-engineering and coding per-
formance largely unchanged (Figure F.4). On multilingual software engineering, diﬀerences have
mixed signs and stay below 0.03 on the 0–1 reward scale. For earlier models, we additionally report
coding problems and the retail and airline tasks of τ -bench (Yao et al., 2024). These are diﬀerent
tasks from the repository-level benchmark, so we report each separately rather than combining
them into a single score.

                                                                    Unwatermarked    textGrain
                                 a
                                                                                                  b

      GPT-5.4 · Reasoning off
                                                                                        GPT-4o
      GPT-5.2 · Reasoning off

         GPT-5.2 · Extra-high
                                                                                       GPT-4.1
 GPT-5.4 mini · Reasoning off

          GPT-5.4 mini · High
                                                                                    GPT-4o mini
 GPT-5.4 nano · Reasoning off

         GPT-5.4 nano · High                                                                      35    40      45    50        55         60
                                                                                                             Coding pass@1 (%)
                 GPT-4o mini

          GPT-5.6 Terra · Low
                                                                                                  c
    GPT-5.6 Terra · Extra-high

             GPT-6 Sol · Low                                                            GPT-4o

             GPT-6 Sol · High

           GPT-6 Luna · Low                                                            GPT-4.1

           GPT-6 Luna · High

           GPT-6 Luna · Max                                                         GPT-4o mini

           GPT-5.6 Sol · Low
                                                                                                        40       50        60         70
           GPT-5.6 Sol · High                                                                          τ-bench retail pass@1 (%)

          GPT-5.6 Luna · Low

         GPT-5.6 Luna · High                                                                      d
           GPT-6.1 Sol · Low

                                                                                        GPT-4o
           GPT-6.1 Sol · High

           GPT-6.1 Sol · Max
                                                                                       GPT-4.1
       GPT-6.1 Sol Pro · Low

       GPT-6.1 Sol Pro · High
                                                                                    GPT-4o mini
       GPT-6.1 Sol Pro · Max

                             0.0     0.2      0.4     0.6     0.8                                      20       30    40         50             60
                                           Mean task reward                                            τ-bench airline pass@1 (%)


Figure F.4: Software engineering, coding and customer-service tasks. a, Multilingual
software-engineering mean task reward, allowing partial credit. b, Coding-problem pass@1.
c,d, Pass@1 on the retail and airline tasks of τ -bench (Yao et al., 2024). Task sets and score
scales diﬀer between panels.




                                                                    48

## Page 49

textGrain watermarking


Multimodal reasoning. On both MMMU-Pro variants, textGrain and unwatermarked scores
diﬀer by less than 1.6 percentage points, in both directions (Figure F.5).

                                                                                          Unwatermarked             textGrain

                                  a                                                                            b

       GPT-5.4 · Reasoning off


       GPT-5.2 · Reasoning off


           GPT-5.2 · Extra-high


           GPT-5.6 Terra · Low


     GPT-5.6 Terra · Extra-high


               GPT-6 Sol · Low


              GPT-6 Sol · High


             GPT-5.6 Sol · Low


            GPT-5.6 Sol · High


                                       55        60        65        70         75   80       85                    50     55   60       65        70   75   80        85
                                                      MMMU-Pro score (%)                                                        MMMU-Pro score (%)


Figure F.5: Multimodal reasoning. MMMU-Pro scores for the a, Standard and b, Vision task
variants. Standard and Vision denote task variants, not reasoning-eﬀort levels.
Science, clinical tasks and browsing. These benchmarks also appear in Figure 5 for GPT-6
Astra. Here we extend them to further models and reasoning settings (Figure F.6). Diﬀerences
on GPQA Diamond stay below one percentage point, and diﬀerences on HealthBench Professional
stay below 0.01 on its native scale. On BrowseComp, textGrain-minus-unwatermarked diﬀerences
range from −2.45 to +2.10 percentage points.
                                                                                          Unwatermarked             textGrain
                              a                                                      b                                               c

          GPT-6 Luna · Low

         GPT-6 Luna · High

          GPT-6 Luna · Max

      GPT-6 Luna Pro · Low

      GPT-6 Luna Pro · High

      GPT-6 Luna Pro · Max

          GPT-6.1 Sol · Low

         GPT-6.1 Sol · High

          GPT-6.1 Sol · Max

      GPT-6.1 Sol Pro · Low

     GPT-6.1 Sol Pro · High

      GPT-6.1 Sol Pro · Max

                                  80        85        90        95        100                0.55    0.60    0.65                             40        60        80
                                  GPQA Diamond pass@1 (%)                                      HealthBench score                         BrowseComp pass@1 (%)


Figure F.6: Science, clinical and browsing evaluations. a, GPQA Diamond pass@1. b, Health-
Bench Professional native rubric score. c, BrowseComp pass@1. “Pro” denotes the enhanced model
mode.



                                                                                            49

## Page 50

textGrain watermarking


Computer use and long-context retrieval. On OSWorld and both MRCR context ranges,
textGrain and unwatermarked scores remain close, and diﬀerences vary across models and settings
(Figure F.7). The largest diﬀerence is a 12-percentage-point increase for GPT-6 Luna Pro at max
eﬀort in the 256K–512K range, where the reported intervals are wide. The diﬀerences show no
systematic direction.

                                                                         Unwatermarked           textGrain
                          a                                          b                                        c

     GPT-6 Luna · Low

     GPT-6 Luna · High

     GPT-6 Luna · Max

 GPT-6 Luna Pro · Low

 GPT-6 Luna Pro · High

 GPT-6 Luna Pro · Max

     GPT-6.1 Sol · Low

    GPT-6.1 Sol · High

     GPT-6.1 Sol · Max

 GPT-6.1 Sol Pro · Low

 GPT-6.1 Sol Pro · High

 GPT-6.1 Sol Pro · Max

                      0.0       0.2       0.4     0.6   0.8          0       25     50     75      100        0       25    50     75    100
                              OSWorld mean task reward                   MRCR 256K–512K accuracy (%)              MRCR 512K–1M accuracy (%)


Figure F.7: Computer use and long-context retrieval. a, OSWorld mean task reward, allowing
partial credit. b,c, MRCR v2 accuracy for the 256K–512K and 512K–1M context ranges. An
MRCR response counts as correct when its match ratio reaches 0.99.

G        Proofs
G.1        Regularized OT representation
Proof of Proposition B.4. The Lagrangian for (B.1) is

         L(π, u, v, η) = Eπ [c(W, Ξ)] + λDf (π∥P ⊗ µ)
                                                             Z                          Z          (                      )
                                          X                                                                  X
                                      +         uw Pw −           π(w | ξ) µ( dξ) +             v(ξ) 1 −           π(w | ξ) µ( dξ)
                                          w∈V                                                                w∈V
                                          Z X
                                      −           ηw (ξ)π(w | ξ) µ( dξ),              ηw (ξ) ≥ 0.
                                            w∈V

The argument below establishes the required multipliers under the stated assumptions, using convex
duality.
     Write J (q) for the objective in (B.1), expressed through the conditional probability vector
q(ξ). To obtain the token-marginal multiplier, hold the reference P ⊗ µ ﬁxed and deﬁne V (a) =
inf R q dµ=a J (q) over measurable probability vectors q(ξ). The constant choice q = a is feasible.
Moreover, 0 ≤ qw /Pw ≤ 1/Pw , on which f is bounded, and the cost has an integrable envelope.
Hence V is ﬁnite and convex on the probability simplex. Since P lies in the relative interior of the


                                                                            50

## Page 51

textGrain watermarking


simplex, V has a supporting vector u there:

                                           V (a) ≥ V (P ) + u⊤ (a − P ).
                                                                  R
Thus the given optimum also minimizes J (q) − u⊤ q dµ without the token-marginal constraint.
    This minimization separates over ξ. Its pointwise objective is continuous and convex on the
simplex and has measurable minimizers. The given optimum must minimize it almost everywhere,
since replacement on a set of positive measure would otherwise lower the integral. If f ′ (0+) = −∞,
transferring a small mass from a positive coordinate to a zero coordinate decreases the objective, so
every coordinate is positive. Otherwise, f ′ (0+) is ﬁnite and the simplex admits a strictly positive
feasible point. In either case, the pointwise optimality conditions give
                                              
                              ′       qw (ξ)
               c(w, ξ) + λf                        − uw − v(ξ) − ηw (ξ) = 0,   ηw (ξ)qw (ξ) = 0,
                                       Pw

which is (B.2). Measurability follows by choosing the ﬁrst positive coordinate to deﬁne v(ξ) and
then determining each ηw (ξ) from this equation.
    Conversely, these conditions make q(ξ) minimize the pointwise convex objective on the sim-
plex. Integrating the resulting inequality and using the common token marginal cancels the terms
involving u, proving global optimality.

Proof of Corollary B.5. For KL, f ′ (r) = log r and positivity gives ηw (ξ) = 0, so exponentiating
(B.2) and normalizing over w gives (B.3). Eliminating v(ξ) from the dual gives (B.4). Its deriva-
tive is ∂Hλ /∂uw = Pw − EΞ πλ (w | Ξ), so maximizing this concave function enforces the token
marginal. Opposite constant shifts of uw and v(ξ) leave the conditional law unchanged. Positivity
and uniqueness of the conditional law determine every sum uw + v(ξ), leaving only this shift.
    For Pearson, f ′ (r) = r−1. When qw (ξ) > 0, complementary slackness gives the aﬃne expression;
when qw (ξ) = 0, the same conditions make that expression nonpositive. This gives the positive-
part formula. The normalization sum is continuous in v, tends from zero to inﬁnity, and is strictly
increasing wherever positive. Its value therefore equals one at a unique v. The same opposite
shift leaves the Pearson formula unchanged, but Pearson solutions may have disconnected positive
support and additional multiplier nonuniqueness.

Proof of Proposition B.7. Let v(d) be the minimum cost, interpreted as an inﬁmum, under di-
vergence budget d. Convexity of the divergence makes v convex and nonincreasing. Slater’s
condition and the integrable cost envelope make it ﬁnite in a neighborhood of D̄, so it has a
supporting slope −λ ≤ 0 there. For any feasible coupling π with ﬁnite divergence D, this gives
Eπ c ≥ v(D) ≥ v(D̄) − λ(D − D̄). A constrained optimizer attains equality in the resulting La-
grangian bound and therefore solves (B.1). When λ = 0, the objective is interpreted as the unreg-
ularized cost. If 0 ≤ λ1 < λ2 and πj minimizes the regularized objective at λj , the two optimality
inequalities imply
                          (λ2 − λ1 ){Df (π2 ∥P ⊗ µ) − Df (π1 ∥P ⊗ µ)} ≤ 0.
This proves monotonicity.

G.2    Tournament form
Proof of Proposition B.10. First integrate out the two internal candidate draws. Conditional on
G, let q = q(G). If Gw = 1, an occurrence of token w wins against a second draw with probability



                                                             51

## Page 52

textGrain watermarking


1 − q/2. If Gw = 0, it wins with probability (1 − q)/2. Either candidate position can contain w, so
                                              (
                                                Pw (2 − q), Gw = 1,
               P(Wnext = w | G) =                                   = Pw {1 + Gw − q(G)}.
                                                Pw (1 − q), Gw = 0,

This proves (B.7).
   The pointwise Pearson optimization is established by Gloaguen et al. (2026, Theorems D.7–D.8).
We verify its ﬁxed-marginal formulation directly. Write r(w, G) = π(w | G)/Pw . The proposed
density ratio r∗ (w, G) = 1 + Gw − q(G) is nonnegative and satisﬁes both marginal constraints:
                                  X
                                       Pw r∗ (w, G) = 1,            EG [r∗ (w, G)] = 1,
                                  w

where the second equality follows from E[Gw ] = E[q(G)] = 1/2. For fχ2 (r) = (r − 1)2 /2, the KKT
equation (B.2) holds with uw = 0 and v(G) = −q(G):

                         fχ′ 2 {r∗ (w, G)} = Gw − q(G) = uw + v(G) − c(w, G).

Because the problem is convex, these KKT conditions, together with primal and dual feasibility, are
suﬃcient for optimality. Strict convexity of the Pearson objective gives uniqueness on the support
of P , proving the claimed OT characterization.

G.3    Local universality
Proof of Theorem B.11. Write qwj = Pw µj and use the weighted inner product
                                                           X
                                              ⟨A, B⟩q =           qwj Awj Bwj .
                                                            w,j

Every coupling can be represented by its density ratio rwj = πwj /qwj and by h = r − 1. The two
marginal constraints are equivalent to h ∈ H, where
                                                                                                   
                             X                                       X                             
               H=        h:       µj hwj = 0 for every w,                  Pw hwj = 0 for every j       .
                                                                      w
                                                                                                    
                              j

For any array A, let A◦ denote the result of applying the double-centering operation in (B.8) to A.
This is its orthogonal projection onto H under ⟨·, ·⟩q . Indeed, A◦ ∈ H and A − A◦ is the sum of a
row-only and a column-only array, both orthogonal to H.
   Put t = λ−1 . After dividing the objective by λ and subtracting the constant independent cost
term, the problem is equivalent to minimizing
                                                  X
                                       Φt (h) =         qwj f (1 + hwj ) + t⟨c, h⟩q                         (G.1)
                                                  w,j

over h ∈ H with h ≥ −1. This feasible set is compact: because the marginals have full support,
every feasible density ratio is bounded coordinatewise. At t = 0, the unique minimizer is h = 0:
convexity and f ′ (1) = 0 give f (r) ≥ f (1) = 0, and f ′′ (1) > 0 excludes any other zero.
   If ht is any minimizer of (G.1), comparison with h = 0 gives
                                       X
                                  0≤         qwj f (1 + ht,wj ) ≤ −t⟨c, ht ⟩q = O(t).
                                       w,j


                                                             52

## Page 53

textGrain watermarking


Compactness and uniqueness of the zero therefore imply ht → 0. Hence all minimizers are interior
for suﬃciently small t, and f ′′ is strictly positive on the common neighborhood that contains them.
The objective is then strictly convex there, so the optimizer is unique.
    Let PH denote weighted orthogonal projection onto H. The interior ﬁrst-order condition is

                                    F(h, t) := PH {f ′ (1 + h) + tc} = 0.                                (G.2)

At (h, t) = (0, 0), the derivative of F with respect to h, as a map from H to itself, is the identity
because f ′′ (1) = 1. The implicit-function theorem therefore gives a twice continuously diﬀerentiable
solution h(t) ∈ H near zero. Diﬀerentiating (G.2) once and twice at zero yields
                                                                       n          o◦
                             h′ (0) = −c◦ ,         h′′ (0) = −f ′′′ (1) (c◦ )2        .

Taylor expansion of h(t) proves (B.10a).
   Let ς = f ′′′ (1) and d = {(c◦ )2 }◦ . The expansion just obtained is

                                                         ςt2
                                         h = −tc◦ −          d + o(t2 ).
                                                          2
Because h, c◦ ∈ H, additive row and column components of the cost vanish in the weighted inner
product. The projection identity also gives ⟨c◦ , d⟩q = M3,c . Consequently,

                                                          ςt2
                                     ⟨c, h⟩q = −tσc2 −        M3,c + o(t2 ),
                                                           2
which is the stated cost expansion. Uniformly over the ﬁnite table, Taylor’s theorem gives

                                                    h2 ςh3
                                      f (1 + h) =     +    + o(|h|3 ).
                                                    2   6
Substituting the expansion of h and again using the projection identity gives
                             X                          t2 2 ςt3
                                   qwj f (1 + hwj ) =     σ +    M3,c + o(t3 ),
                             w,j
                                                        2 c   3

which proves the stated divergence expansion.
    Finally, for two normalized generators f and g, subtraction of their density-ratio expansions
gives
                                               f ′′′ (1) − g ′′′ (1) n ◦ 2 o◦
                            λ2 (rf − rg ) −→ −                        (c )
                                                         2
                                                                P            f     g
coordinatewise. Since EΞ TV(π f (· | Ξ), π g (· | Ξ)) = 21         w,j qwj |rwj − rwj |, ﬁniteness of the table
proves the stated total-variation limit.

G.4    Hard limit
Proof of Theorem B.13. Comparing the regularized optimizer with π0 gives both the cost bound
and the limiting result. Write C0 = Eπ0 c for the unregularized optimal cost. By optimality,

                          Eπf c + λDf (πλf ∥P ⊗ µ) ≤ C0 + λDf (π0 ∥P ⊗ µ).
                             λ


The divergence on the left is nonnegative, so 0 ≤ Eπf c − C0 ≤ λDf (π0 ∥P ⊗ µ), proving (B.11a) and
                                                    λ
Eπf c → C0 . The feasible couplings form a closed, bounded set of ﬁnite matrices. Every sequence
  λ



                                                        53

## Page 54

textGrain watermarking


λk ↓ 0 therefore has a subsequence along which πλf k converges entrywise to a feasible coupling π̄.
Since the expected cost is a ﬁnite sum, Eπ̄ c = limk Eπf c = C0 , so π̄ ∈ A0 . If A0 = {π0 }, all such
                                                          λk
limits equal π0 , proving (B.11b).
    Both rate claims use the fact that, for a unique optimum, the cost increases at least linearly
with distance from π0 . Discard zero-mass rows and columns. If only one feasible coupling remains,
both claims are immediate. Otherwise, the ﬁnite polytope of feasible couplings satisﬁes

                            Eπ c − C0 ≥ δ∥π − π0 ∥1       for every feasible π

for some δ > 0. To see this, take δ to be the minimum of (Ev c − C0 )/∥v − π0 ∥1 over its vertices
v ̸= π0 . This minimum is positive because there are ﬁnitely many vertices and π0 is the unique
minimizer. Expressing any feasible coupling as a convex combination of vertices and applying the
triangle inequality gives the bound.
    For KL, the possible gain in entropy determines how far the optimizer can move from π0 . Let
d be the number of remaining table entries and put t = ∥πλKL − π0 ∥1 /2. With ﬁxed marginals,
DKL (π∥P ⊗ µ) = H(P ) + H(µ) − H(π), where H(π) is the entropy of the joint table. The entropy
increase is at most h2 (t) + t log(d − 1), where h2 (t) = −t log t − (1 − t) log(1 − t). Indeed, couple two
variables with laws πλKL and π0 so that they diﬀer with probability t. Conditional on a mismatch
and one variable, the other has at most d − 1 possible values. Conditioning on this event bounds
their entropy diﬀerence as claimed. Combining this bound with optimality, the cost bound above
and h2 (t) ≤ t log(e/t) gives, for t > 0,
                                                                   e(d − 1)
                             2δt ≤ λ{H(πλKL ) − H(π0 )} ≤ λt log            .
                                                                       t
Rearranging yields ∥πλKL − π0 ∥1 ≤ 2e(d − 1)e−2δ/λ , which also holds for t = 0. Thus we may take
a = 2e(d − 1) and b = 2δ.
     For Pearson, the decrease in the penalty is bounded by a constant times the distance from
π0 , so a suﬃciently small λ cannot oﬀset the increase in cost. The divergence has gradient gwj =
π0 (w, j)/(Pw µj ) − 1 at π0 . Writing L = maxw,j |gwj |, convexity gives

                          Dχ2 (π∥P ⊗ µ) − Dχ2 (π0 ∥P ⊗ µ) ≥ −L∥π − π0 ∥1 .

The regularized objective diﬀerence is therefore at least (δ − λL)∥π − π0 ∥1 . For 0 < λ < λ∗ :=
δ/(1 + L), it is strictly positive unless π = π0 , proving exact recovery.

G.5    Block OT solver and entropy guarantees
Proof of PropositionC.2. Let 0 < λ1 < λ2 , and denote πi = πλi , Si = ⟨πi , G⟩ and Di =
DKL πi P blk ⊗ um for simplicity. Since π1 and π2 maximize (C.1) at λ1 and λ2 , respectively,
we have S1 − λ1 D1 ≥ S2 − λ1 D2 , and S2 − λ2 D2 ≥ S1 − λ2 D1 . Adding these inequalities yields
(λ2 − λ1 )(D1 − D2 ) ≥ 0, so D1 ≥ D2 . If D1 = D2 , the two optimality inequalities imply S1 = S2 ,
so π2 is also optimal at λ1 . For ﬁxed λ1 > 0, the objective in (C.1) is strictly concave in π, so its
optimizer is unique. Thus D1 = D2 implies π1 = π2 , so D1 > D2 whenever π1 ̸= π2 .

Proof of Theorem C.6. Put ϕ(θ) = log βeﬀ (θ) − log β. Then ϕ(θ⋆ ) = 0 and ϕ′ (θ) = −ν(θ). By the
deﬁnition of es , the update is θs+1 = projΘ {θs + aϕ(θs ) + aes }. Before projection, the mean-value
theorem gives θs +aϕ(θs )−θ⋆ = {1−aν(ξs )}(θs −θ⋆ ) for some ξs between θs and θ⋆ . Projection onto
an interval containing θ⋆ is nonexpansive, so assumption C.3 gives |θs+1 − θ⋆ | ≤ q|θs − θ⋆ | + a|es |.
Iterating this inequality proves the result.

                                                    54

## Page 55

textGrain watermarking


Proof of Theorem C.7. We ﬁrst verify that averaging over the selected column recovers the NTP
distribution. For w ∈ A and b = g(w), the sampling rule gives Q(w | j) = mπ ⋆ (b, j)Pw /Pbblk . Since
the row sums of π ⋆ are Pbblk ,

                                  1 Xm
                                                   Pw Xm
                                        Q(w | j) = blk   π ⋆ (b, j) = Pw .
                                  m j=1           Pb j=1

Both sides are zero for w ∈  / A.
    We next show that the token Wnext and its block Bnext = g(Wnext ) carry the same mutual
information about the selected column J. Within block b, the sampling rule gives Q(w | j)/Pw =
mπ ⋆ (b, j)/Pbblk , which does not depend on the individual token. By the deﬁnition of mutual infor-
mation,
                                               1 Xm X
                                                                      Q(w | j)
                       Iπtok (Wnext ; J) =               Q(w | j) log
                                               m j=1 w∈A                Pw
                                               X                      mπ ⋆ (b, j)
                                           =         π ⋆ (b, j) log
                                               b,j
                                                                       Pbblk
                                                                             
                                           = DKL π ⋆ P blk ⊗ um = Iπ⋆ (Bnext ; J).
                                                                      P
The second equality groups tokens by block and uses w:g(w)=b Q(w | j) = mπ ⋆ (b, j).
   To obtain the entropy identity, expand the logarithm in the deﬁnition of mutual information:
                                                                                                 
                                  1 X                                         X 1 X              
            Iπtok (Wnext ; J) =           Q(w | j) log Q(w | j) −                          Q(w | j) log Pw
                                  m j,w                                       w
                                                                                  m              
                                                                                       j
                                   1 X               X
                             =−        H{Q(· | j)} −   Pw log Pw
                                   m j               w

                             = H(P ) − EJ H{Q(· | J)}.
                                                                  P
The second equality uses the marginal identity m−1 j Q(w | j) = Pw established above.
    Finally, mutual information cannot exceed the entropy of either variable, because conditional
entropy is nonnegative, that is, Iπ⋆ (Bnext ; J) = H(Bnext ) − H(Bnext | J) ≤ H(Bnext ), and similarly
Iπ⋆ (Bnext ; J) = H(J) − H(J | Bnext ) ≤ H(J). Since Bnext ∼ P blk and J ∼ Unif([m]), these
inequalities give
                               Iπ⋆ (Bnext ; J) ≤ min{H(P blk ), log m}.


Proof of the almost-sure convergence in Remark F.1. For each t, deﬁne

                              Dt = H{Qt (· | Jt )} − E[H{Qt (· | Jt )} | Gt ].

By the uniformity of Jt and Theorem C.7,
                                        1 Xm                                            
           E[H{Qt (· | Jt )} | Gt ] =         H{Qt (· | j)} = H(Pt ) − DKL πt⋆ Ptblk ⊗ um .
                                        m j=1

                                        b n , the diﬀerence in the convergence statement equals
Substituting this into the deﬁnition of R
                                                         Pn
                                                     n−1       Dt
                                                     −1
                                                        Pn t=1            .
                                                 n         t=1 H(Pt )


                                                            55

## Page 56

textGrain watermarking


It remains to show that the numerator vanishes almost surely. Each Dt is Gt+1 -measurable and
satisﬁes E[Dt | Gt ] = 0. Since every entropy lies in [0, log |V|], we also have |Dt | ≤ log |V|. Thus
(Dt )t≥1 is a bounded martingale diﬀerence sequence, and the Azuma–Hoeﬀding inequality gives,
for every ε > 0,
                                 1X n                        nε2 
                              P         Dt > ε ≤ 2 exp −                .
                                  n t=1                      2 log2 |V|
                                                                                P
The right-hand side is summable in n. By the Borel–Cantelli lemma, n−1 nt=1 Dt → 0 almost
surely. Finally, the liminf condition keeps the denominator bounded away from zero for all large n,
almost surely. The ratio therefore converges to zero almost surely.

G.6    Detection results
Proof of Proposition D.4. Under Working hypotheses D.2, the KL chain rule gives

                                (n) (n)   Xn
                          DKL (P1 ∥P0 ) =     E1 DKL (πt ∥Pt ⊗ µ) = In .
                                          t=1

For any level-α test φ ∈ [0, 1], the total-variation bound and Pinsker’s inequality give E1 φ ≤
             (n)  (n)        p
E0 φ + TV(P1 , P0 ) ≤ α + In /2. Power is also at most one, proving (D.1). If In = 0, the two
laws coincide, and the constant randomized test φ = α attains optimal power α. Rearranging the
bound shows that power at least α + ε requires In ≥ 2ε2 .

Proof of Theorem D.6. By the Neyman–Pearson lemma,  √      an upper-tail likelihood-ratio test is opti-
mal. Its level-α null threshold converges to −I∞ + 2I∞ z1−α , with randomization
                                                                               √      at ﬁnite-sample
atoms if needed. The alternative
                           √        Gaussian  limit therefore gives power   Φ(   2I ∞ −  z1−α ). Since
In → I∞ , this equals Φ( 2In − z1−α ) + o(1). When DKL (πt ∥Pt ⊗ µ) = βH(Pt ) almost surely
under H1 at every position, taking expectations and summing gives In = βHn , yielding the second
expression.

Proof of Theorem D.8. Under H0 , the increments ωt (Yt − µ0 ) have conditional mean zero and
accumulated conditional variance s20,n . Dividing their sum by a0,n gives limiting variance one and
the assumed conditional Lindeberg condition. The martingale central limit theorem, followed by
s0,n /a0,n → 1, yields the null limit (Hall and Heyde, 1980).
    Under H1 , write εt = Yt − E1 (Yt | Ft−1 ) and decompose the statistic as
                                                           P
                                                            t ωt εt
                                   Zn (Y ; ω) = ∆n (ω) +              .
                                                            s0,n

The same theorem applied with a1,n gives a centered Gaussian limit with variance τ 2 . Slutsky’s
theorem and ∆n → δ then give N (δ, τ 2 ). Its upper-tail probability at z1−α is the stated power.
                                  P
Finally, Cauchy–Schwarz bounds t ωt dt by ∥ω∥2 ∥d∥2 , with equality when ω is proportional to d.
If every dt = 0, all nonzero weight vectors give zero drift.

Proof of Proposition D.9. At a ﬁxed position and history, let Vt (I) be the largest mean standardized
Gumbel value over couplings with KL divergence at most I. Mixing feasible couplings shows
that Vt is concave, and independence gives Vt (0) = 0. To identify the other endpoint, let Bt
               blk + Z . The Gumbel-max identity gives E max (log P blk + Z ) = γ and B ∼
maximize log Pt,b     t,b                                            b      t,b     t,b           t
Pt , so EZt,Bt = γ + H(P
  blk
                          √t
                             blk ). This deterministic coupling has KL divergence H(P blk ) and
                                                                                             t
mean standardized value 6H(Ptblk )/π. Concavity between the two endpoints therefore gives

                                                  56

## Page 57

textGrain watermarking


         √
Vt (I) ≥ 6I/π for 0 ≤ I ≤ H(Ptblk ). The assumed constrained optimizer attains Vt (I). A KL-
regularized optimizer also attains this value at its achieved KL budget, since a better feasible score
would improve the regularized objective. Substituting I = βH(Pt ) and summing the weighted
positionwise shifts proves the bound. Cauchy–Schwarz shows that its right-hand side is maximized
by ωt ∝ H(Pt ).

G.7    Speculative sampling guarantees
Proof of Proposition E.2. Fix the keyed pseudorandom values at each position. For every preceding
text w<t , Qdt (· | w<t , ξtd ) and Qtt (· | w<t , ξtt ) are then ﬁxed token distributions. They therefore
deﬁne a draft model and a target model to which block veriﬁcation can be applied. Algorithm E.1
samples from the former and uses both in (E.1)–(E.3). With the independent sampling randomness
in Assumption E.1, Sun et al. (2025, Theorem 1) gives the target sequence distribution on the right-
hand side of (E.4).

Proof of Corollary E.3. For a ﬁxed text w1:n , taking expectations on both sides of (E.4) gives

                                                             Y
                                                             n
                            PSD (W1:n = w1:n ) = E   Ξt1:n         Qtt (wt | w<t , Ξtt )
                                                             t=1
                                                    Y
                                                    n
                                                =         EΞtt Qtt (wt | w<t , Ξtt )
                                                    t=1
                                                    Yn
                                                =         Ptt (wt | w<t ).
                                                    t=1

The second equality uses independence across positions, since w1:n is ﬁxed. The last uses the
assumed single-position unbiasedness of the watermarked target distributions.

Proof of Corollary E.4. By Proposition E.2, dividing the probability of w1:t = (w<t , w) by that of
w<t gives
                PSD (Wt = w | W<t = w<t , Ξd1:t = ξ1:t
                                                   d
                                                       , Ξt1:t = ξ1:t
                                                                  t
                                                                      ) = Qtt (w | w<t , ξtt ).
The two conditional distributions therefore have the same entropy. This holds for every choice
    d , since the right-hand side does not depend on the draft pseudorandom values. Taking
of ξ1:t
expectations over the pseudorandomness conditional on W<t = w<t also gives the same average
retained entropy. Independence across positions ensures that conditioning on W<t = w<t does not
change the distribution of Ξtt .


References
Scott Aaronson. Watermarking of large language models. https://simons.berkeley.edu/talks/
  scott-aaronson-ut-austin-openai-2023-08-17, August 2023.

Jason Altschuler, Jonathan Weed, and Philippe Rigollet. Near-linear time approximation algo-
  rithms for optimal transport via sinkhorn iteration. In Advances in Neural Information Process-
  ing Systems, volume 30, 2017.

Jose H. Blanchet, T. Tony Cai, Xiang Li, Hao Liu, Qi Long, and Weijie J. Su. Optimal watermark
  localization in mixed-source large language model texts. arXiv preprint arXiv:2608.14906, 2026.



                                                    57

## Page 58

textGrain watermarking


Soham Bonnerjee, Subhrajyoty Roy, and Sayar Karmakar. Fast segmentation of watermarked
  texts from large language models through an epidemic change-point framework. arXiv preprint
  arXiv:2509.21160, 2025. URL https://arxiv.org/abs/2509.21160.

T Tony Cai, Xiang Li, Qi Long, Weijie J Su, and Garrett G Wen. Optimal detection for language
  watermarks with pseudorandom collision. arXiv preprint arXiv:2510.22007, 2025.

Zhongze Cai, Shang Liu, Hanzhao Wang, Huaiyang Zhong, and Xiaocheng Li. Towards better
  statistical understanding of watermarking LLMs. Journal of the American Statistical Association,
  121(553):247–258, 2026. doi: 10.1080/01621459.2026.2618290.

Charlie Chen, Sebastian Borgeaud, Geoﬀrey Irving, Jean-Baptiste Lespiau, Laurent Sifre, and John
 Jumper. Accelerating large language model decoding with speculative sampling. arXiv preprint
 arXiv:2302.01318, 2023. doi: 10.48550/arXiv.2302.01318.

Ruibo Chen, Yihan Wu, Junfeng Guo, and Heng Huang. Improved unbiased watermark for large
  language models. In Annual Meeting of the Association for Computational Linguistics, pages
 20587–20601, Vienna, Austria, July 2025. Association for Computational Linguistics. doi: 10.
 18653/v1/2025.acl-long.1005. URL https://aclanthology.org/2025.acl-long.1005/.

Xuyang Chen, Xiang Li, Yangxinyu Xie, and Qi Long. Selective disclosure watermarking for large
 language models. In International Conference on Machine Learning, 2026.

Miranda Christ and Sam Gunn. Pseudorandom error-correcting codes. In Annual International
 Cryptology Conference, pages 325–347. Springer, 2024.

Miranda Christ, Sam Gunn, and Or Zamir. Undetectable watermarks for language models. In
 Conference on Learning Theory, pages 1125–1139. PMLR, 2024.

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser,
 Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John
 Schulman. Training Veriﬁers to Solve Math Word Problems. arXiv preprint arXiv:2110.14168,
 2021. URL https://arxiv.org/abs/2110.14168.

Roberto Cominetti and Jaime San Martín. Asymptotic analysis of the exponential penalty tra-
  jectory in linear programming. Mathematical Programming, 67:169–187, 1994. doi: 10.1007/
  BF01582220.

Thomas M. Cover and Joy A. Thomas. Elements of Information Theory. Wiley, Hoboken, NJ, 2nd
 edition, 2006.

Marco Cuturi. Sinkhorn distances: Lightspeed computation of optimal transport. In Advances in
 Neural Information Processing Systems, volume 26. Curran Associates, Inc., 2013.

Datacurve. DeepSWE: Measuring frontier coding agents on original, long-horizon engineering tasks.
 Benchmark, version 1.1, 2026. URL https://deepswe.datacurve.ai/.

Sumanth Dathathri, Abigail See, Sumedh Ghaisas, Po-Sen Huang, Rob McAdam, Johannes Welbl,
  Vandana Bachani, Alex Kaskasoli, Robert Stanforth, Tatiana Matejovicova, et al. Scalable wa-
  termarking for identifying large language model outputs. Nature, 634(8035):818–823, 2024. doi:
  10.1038/s41586-024-08025-4.



                                               58

## Page 59

textGrain watermarking


Arnaud Dessein, Nicolas Papadakis, and Jean-Luc Rouas. Regularized optimal transport and the
  rot mover’s distance. Journal of Machine Learning Research, 19(15):1–53, 2018.

Simone Di Marino and Augusto Gerolin. Optimal transport losses and Sinkhorn algorithm with
  general convex regularization. arXiv preprint arXiv:2007.00976, 2020.

Stephan Eckstein and Marcel Nutz. Convergence rates for regularized optimal transport via quan-
  tization. Mathematics of Operations Research, 49(2):1223–1240, 2024. doi: 10.1287/moor.2022.
  0245.

European Commission. Guidelines on transparency obligations for providers and deployers
  of AI systems, July 2026. URL https://digital-strategy.ec.europa.eu/en/library/
  guidelines-transparency-obligations-providers-and-deployers-ai-systems.          Pub-
  lished 20 July 2026. Guidance on Article 50 of the AI Act.

Angela Fan, Yacine Jernite, Ethan Perez, David Grangier, Jason Weston, and Michael Auli. ELI5:
 Long Form Question Answering. arXiv preprint arXiv:1907.09190, 2019. URL https://arxiv.
 org/abs/1907.09190.

Pierre Fernandez, Antoine Chaﬃn, Karim Tit, Vivien Chappelier, and Teddy Furon. Three bricks
  to consolidate watermarks for large language models. In IEEE International Workshop on Infor-
  mation Forensics and Security, pages 91–99. IEEE, 2023.

Jiayi Fu, Xuandong Zhao, Ruihan Yang, Yuansen Zhang, Jiangjie Chen, and Yanghua Xiao. Gum-
  belSoft: Diversiﬁed language model watermarking via the GumbelMax-trick. In Annual Meeting
  of the Association for Computational Linguistics, pages 5791–5808, Bangkok, Thailand, August
  2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.acl-long.315.

Atefeh Gilani, Sajani Vithana, Carol Xuan Long, Oliver Kosut, Lalitha Sankar, and Flavio P.
  Calmon. ArcMark: Distortion-free multi-byte LLM watermark via optimal transport. arXiv
  preprint arXiv:2602.07235, 2026. URL https://arxiv.org/abs/2602.07235.

Thibaud Gloaguen, Robin Staab, Nikola Jovanović, and Martin Vechev. A uniﬁed framework for
  LLM watermarks. arXiv preprint arXiv:2602.06754, 2026. URL https://arxiv.org/abs/2602.
  06754.

Peter Hall and Christopher C. Heyde. Martingale Limit Theory and Its Application. Academic
  Press, New York, 1980.

Haiyun He, Yepeng Liu, Ziqiao Wang, Yongyi Mao, and Yuheng Bu. Theoretically grounded
  framework for LLM watermarking: A distribution-adaptive approach. In Advances in Neural
 Information Processing Systems, volume 38, pages 114528–114564, 2025a.

Weiqing He, Xiang Li, Tianqi Shang, Li Shen, Weijie J. Su, and Qi Long. On the empirical power
 of goodness-of-ﬁt tests in watermark detection. In Advances in Neural Information Processing
 Systems, volume 38, 2025b.

Weiqing He, Xiang Li, Li Shen, Weijie Su, and Qi Long. Improving the trade-oﬀ between watermark
 strength and speculative sampling eﬃciency for language models. In International Conference
 on Learning Representations, 2026.




                                              59

## Page 60

textGrain watermarking


Rebecca Soskin Hicks, Mikhail Troﬁmov, Dominick Lim, Rahul K. Arora, Foivos Tsimpourlas, Pre-
  ston Bowman, Michael Sharman, Chi Tong, Kavin Karthik, Arnav Dugar, Akshay Jagadeesh,
  Khaled Saab, Johannes Heidecke, Ashley Alexander, Nate Gross, and Karan Singhal. Health-
  Bench Professional: Evaluating large language models on real clinician chats. Technical report,
  OpenAI, 2026. URL https://cdn.openai.com/dd128428-0184-4e25-b155-3a7686c7d744/
  HealthBench-Professional.pdf.

Ari Holtzman, Jan Buys, Li Du, Maxwell Forbes, and Yejin Choi. The curious case of neural text
  degeneration. In International Conference on Learning Representations, 2020.

Abe Hou, Jingyu Zhang, Tianxing He, Yichen Wang, Yung-Sung Chuang, Hongwei Wang, Lingfeng
 Shen, Benjamin Van Durme, Daniel Khashabi, and Yulia Tsvetkov. SemStamp: A semantic wa-
 termark with paraphrastic robustness for text generation. In Conference of the North American
 Chapter of the Association for Computational Linguistics: Human Language Technologies, vol-
 ume 1, pages 4067–4082, 2024.

Zhengmian Hu and Heng Huang. Accelerated speculative sampling based on tree Monte Carlo. In
  International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning
  Research, pages 19216–19251. PMLR, 2024a. URL https://proceedings.mlr.press/v235/
  hu24f.html.

Zhengmian Hu and Heng Huang. Inevitable trade-oﬀ between watermark strength and speculative
  sampling eﬃciency for language models. In Advances in Neural Information Processing Systems,
  2024b.

Zhengmian Hu, Lichang Chen, Xidong Wu, Yihan Wu, Hongyang Zhang, and Heng Huang. Un-
  biased watermark for large language models. In International Conference on Learning Repre-
  sentations, volume 2024, pages 45408–45436, 2024. URL https://openreview.net/forum?id=
  uWVC5FVidc.

Baihe Huang, Banghua Zhu, Hanlin Zhu, Jason Lee, Jiantao Jiao, and Michael Jordan. Towards
  optimal statistical watermarking. In Socially Responsible Language Modelling Research, 2023.
  URL https://openreview.net/forum?id=Fc2FaS9mYJ.

Baihe Huang, Eric Xu, Kannan Ramchandran, Jiantao Jiao, and Michael I Jordan. Towards
  anytime-valid statistical watermarking. arXiv preprint arXiv:2602.17608, 2026.

Jiahao Huo, Shuliang Liu, Bin Wang, Junyan Zhang, Yibo Yan, Aiwei Liu, Xuming
  Hu, and Mingxun Zhou.      PMark: Towards robust and distortion-free semantic-level
  watermarking with channel constraints. In International Conference on Learning Rep-
  resentations, 2026. URL https://proceedings.iclr.cc/paper_files/paper/2026/hash/
  2d8911db9ecedf866015091b28946e15-Abstract-Conference.html.

Mingjia Huo, Sai Ashish Somayajula, Youwei Liang, Ruisi Zhang, Farinaz Koushanfar, and Pengtao
 Xie. Token-speciﬁc watermarking with enhanced detectability and semantic coherence for large
 language models. In International Conference on Machine Learning, 2024.

Wenlong Ji, Weizhe Yuan, Emily Getzen, Kyunghyun Cho, Michael I. Jordan, Song Mei, Jason
 Weston, Weijie J. Su, Jing Xu, and Linjun Zhang. An overview of large language models for
 statisticians. The American Statistician, 2026. doi: 10.1080/00031305.2026.2657480. URL https:
 //doi.org/10.1080/00031305.2026.2657480.


                                               60

## Page 61

textGrain watermarking


John Kirchenbauer, Jonas Geiping, Yuxin Wen, Jonathan Katz, Ian Miers, and Tom Goldstein. A
  watermark for large language models. In International Conference on Machine Learning, volume
  202, pages 17061–17084, 2023.
John Kirchenbauer, Jonas Geiping, Yuxin Wen, Manli Shu, Khalid Saifullah, Kezhi Kong, Kasun
  Fernando, Aniruddha Saha, Micah Goldblum, and Tom Goldstein. On the reliability of wa-
  termarks for large language models. In International Conference on Learning Representations,
  2024.
Rohith Kuditipudi, John Thickstun, Tatsunori Hashimoto, and Percy Liang. Robust distortion-
  free watermarks for language models. Transactions on Machine Learning Research, 2024. ISSN
 2835-8856. URL https://openreview.net/forum?id=FpaCL1MO2C.
Solomon Kullback and Richard A. Leibler. On information and suﬃciency. The Annals of Mathe-
  matical Statistics, 22(1):79–86, 1951. doi: 10.1214/aoms/1177729694.
Yaniv Leviathan, Matan Kalman, and Yossi Matias. Fast inference from transformers via specu-
  lative decoding. In International Conference on Machine Learning, volume 202 of Proceedings
  of Machine Learning Research, pages 19274–19286. PMLR, 2023. URL https://proceedings.
  mlr.press/v202/leviathan23a.html.
Junlong Li, Wenshuo Zhao, Jian Zhao, Weihao Zeng, Haoze Wu, Xiaochen Wang, Rui Ge, Yuxuan
  Cao, Yuzhen Huang, Wei Liu, Junteng Liu, Zhaochen Su, Yiyang Guo, Fan Zhou, Lueyang
  Zhang, Juan Michelini, Xingyao Wang, Xiang Yue, Shuyan Zhou, Graham Neubig, and Junxian
  He. The tool decathlon: Benchmarking language agents for diverse, realistic, and long-horizon
  task execution. In International Conference on Learning Representations, 2026a. URL https:
  //openreview.net/forum?id=z53s5p0qhf.
Xiang Li, Feng Ruan, Huiyuan Wang, Qi Long, and Weijie J Su. A statistical framework of
  watermarks for large language models: Pivot, detection eﬃciency and optimal rules. The Annals
  of Statistics, 53(1):322–351, 2025a. doi: 10.1214/24-AOS2468.
Xiang Li, Garrett G. Wen, Weiqing He, Jiayuan Wu, Qi Long, and Weijie J. Su. Optimal estimation
  of watermark proportions in hybrid AI-human texts. arXiv preprint arXiv:2506.22343, 2025b.
Xiang Li, Feng Ruan, Huiyuan Wang, Qi Long, and Weijie J. Su. Robust detection of watermarks
  for large language models under human edits. Journal of the Royal Statistical Society Series B:
  Statistical Methodology, 88(2):491–515, 2026b. doi: 10.1093/jrsssb/qkaf056.
Xiaoyu Li, Zheng Gao, Xiaoyan Feng, Jiaojiao Jiang, Yulei Sui, and Jiankun Hu. Water-
  mark forensics for generative models: An information-theoretic perspective. arXiv preprint
  arXiv:2607.13003, 2026c. URL https://arxiv.org/abs/2607.13003.
Xingchi Li, Guanxun Li, and Xianyang Zhang. Segmenting watermarked texts from language
  models. In Advances in Neural Information Processing Systems, 2024.
Jiacheng Liang, Zian Wang, Lauren Hong, Shouling Ji, and Ting Wang. Watermark under ﬁre: A
  robustness evaluation of LLM watermarking. In Proceedings of the 2025 Conference on Empirical
  Methods in Natural Language Processing, 2025. URL https://arxiv.org/abs/2411.13425.
Aiwei Liu, Leyi Pan, Yijian Lu, Jingjing Li, Xuming Hu, Xi Zhang, Lijie Wen, Irwin King, Hui
  Xiong, and Philip S. Yu. A survey of text watermarking in the era of large language models.
  ACM Computing Surveys, 57(2), 2024. doi: 10.1145/3691626.

                                               61

## Page 62

textGrain watermarking


Yepeng Liu and Yuheng Bu. Adaptive text watermark for large language models. In International
 Conference on Machine Learning, 2024.

Carol Xuan Long, Dor Tsur, Claudio Mayrink Verdun, Hsiang Hsu, Haim Permuter, and Flavio P
  Calmon. Optimized couplings for watermarking large language models. In IEEE Interna-
 tional Symposium on Information Theory, pages 1–6. IEEE, 2025. doi: 10.1109/ISIT63088.2025.
 11195457.

Chris J Maddison, Daniel Tarlow, and Tom Minka. A* sampling. In Advances in Neural Information
 Processing Systems, volume 27, 2014.

Gonzalo Mena, David Belanger, Scott Linderman, and Jasper Snoek. Learning latent permutations
 with Gumbel–Sinkhorn networks. In International Conference on Learning Representations, 2018.
 URL https://openreview.net/forum?id=Byt3oJ-0W.

Driss Mentagui. Robust optimization: Stabilization methods and well-posedness in mathematical
  programming and saddle point problems. Serdica Mathematical Journal, 44(3–4):243–302, 2018.
  URL https://www.math.bas.bg/serdica/2018/2018-243-302.pdf.

George A. Miller. WordNet: A lexical database for english. Communications of the ACM, 38(11):
 39–41, 1995. doi: 10.1145/219717.219748.

Marcel Nutz. Introduction to entropic optimal transport, 2022. URL https://www.math.columbia.
 edu/~mnutz/docs/EOT_lecture_notes.pdf. Lecture notes, Columbia University. Version of
 December 5, 2022.

OpenAI. OpenAI MRCR: Long context multiple needle in a haystack benchmark. Dataset, 2025a.
 URL https://huggingface.co/datasets/openai/mrcr.

OpenAI. gpt-oss-120b & gpt-oss-20b Model Card, 2025b. URL https://openai.com/index/
 gpt-oss-model-card/.

OpenAI. GPT-5.6 system card. Technical report, OpenAI, July 2026a.             URL https://
 deploymentsafety.openai.com/gpt-5-6.

OpenAI. GPT-6 Astra system card. Technical report, OpenAI, September 2026b. URL https:
 //deploymentsafety.openai.com/gpt-6-astra.

Fabio Petroni, Aleksandra Piktus, Angela Fan, Patrick Lewis, Majid Yazdani, Nicola De Cao,
  James Thorne, Yacine Jernite, Vladimir Karpukhin, Jean Maillard, Vassilis Plachouras, Tim
  Rocktäschel, and Sebastian Riedel. KILT: a benchmark for knowledge intensive language tasks.
  In Proceedings of the 2021 Conference of the North American Chapter of the Association for
  Computational Linguistics: Human Language Technologies, pages 2523–2544, 2021. doi: 10.
  18653/v1/2021.naacl-main.200. URL https://aclanthology.org/2021.naacl-main.200/.

Gabriel Peyré and Marco Cuturi. Computational optimal transport: With applications to data
 science. Foundations and Trends in Machine Learning, 11(5-6):355–607, 2019. doi: 10.1561/
 2200000073.

Julien Piet, Chawin Sitawarin, Vivian Fang, Norman Mu, and David A. Wagner. Mark my words:
  Analyzing and evaluating language model watermarks. In IEEE Conference on Secure and Trust-
  worthy Machine Learning, pages 68–91. IEEE, 2025.


                                             62

## Page 63

textGrain watermarking


Matt Post. A call for clarity in reporting BLEU scores. In Proceedings of the Third Con-
 ference on Machine Translation: Research Papers, pages 186–191, Belgium, Brussels, Octo-
 ber 2018. Association for Computational Linguistics. doi: 10.18653/v1/W18-6319. URL
 https://aclanthology.org/W18-6319/.

Qwen Team. Qwen3-8B and Qwen3-0.6B model cards. https://huggingface.co/Qwen/Qwen3-8B,
 2025. Draft model: https://huggingface.co/Qwen/Qwen3-0.6B. Accessed 5 November 2026.

Qwen Team. Qwen3.5-27B model card. https://huggingface.co/Qwen/Qwen3.5-27B, 2026. Ac-
 cessed 23 September 2026.

David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien
 Dirani, Julian Michael, and Samuel R. Bowman. GPQA: A Graduate-Level Google-Proof
 Q&A Benchmark. arXiv preprint arXiv:2311.12022, 2023. URL https://arxiv.org/abs/2311.
 12022.

Tom Sander, Hongyan Chang, Sylvestre-Alvise Rebuﬃ, Tomáš Souček, Tuan Tran, Valeriu Laca-
  tusu, Alexandre Mourachko, Surya Parimi, Christophe Ropers, Rashel Moritz, Vanessa Stark,
  Hady Elsahar, and Pierre Fernandez. TextSeal: A localized LLM watermark for provenance
  & distillation protection. arXiv preprint arXiv:2605.12456v2, 2026. URL https://arxiv.org/
  abs/2605.12456v2.

Filippo Santambrogio. Optimal Transport for Applied Mathematicians: Calculus of Variations,
  PDEs, and Modeling, volume 87 of Progress in Nonlinear Diﬀerential Equations and Their Ap-
  plications. Birkhäuser, Cham, 2015. doi: 10.1007/978-3-319-20828-2.

Bernhard Schmitzer. Stabilized sparse scaling algorithms for entropy regularized transport problems.
  SIAM Journal on Scientiﬁc Computing, 41(3):A1443–A1481, 2019. doi: 10.1137/16M1106018.

N. Smirnov. Table for estimating the goodness of ﬁt of empirical distributions. The Annals of
  Mathematical Statistics, 19(2):279–281, 1948. doi: 10.1214/aoms/1177730256.

Weijie Su, Ruodu Wang, and Zinan Zhao. Online LLM watermark detection via e-processes. arXiv
 preprint arXiv:2602.14286, 2026. URL https://arxiv.org/abs/2602.14286.

Ziteng Sun, Uri Mendlovic, Yaniv Leviathan, Asaf Aharoni, Jae Hun Ro, Ahmad Beirami, and
  Ananda Theertha Suresh. Block veriﬁcation accelerates speculative decoding. In International
  Conference on Learning Representations, 2025.

Bahar Taşkesen, Soroosh Shaﬁeezadeh-Abadeh, and Daniel Kuhn. Semi-discrete optimal transport:
  hardness, regularization and numerical solution. Mathematical Programming, 199:1033–1106,
  2023. doi: 10.1007/s10107-022-01856-x.

Dávid Terjék and Diego González-Sánchez. Optimal transport with f -divergence regularization
 and generalized Sinkhorn algorithm. In Gustau Camps-Valls, Francisco J. R. Ruiz, and Isabel
 Valera, editors, International Conference on Artiﬁcial Intelligence and Statistics, volume 151 of
 Proceedings of Machine Learning Research, pages 5135–5165. PMLR, March 2022.

Dor Tsur, Carol Long, Claudio Mayrink Verdun, Sajani Vithana, Hsiang Hsu, Richard Chen, Haim
 Permuter, and Flavio Calmon. HeavyWater and SimplexWater: Distortion-free LLM watermarks
 for low-entropy distributions. In Advances in Neural Information Processing Systems, volume 38,
 pages 118653–118705. Curran Associates, Inc., 2025. doi: 10.52202/085713-3575.

                                                63

## Page 64

textGrain watermarking


Aad W Van der Vaart. Asymptotic Statistics, volume 3. Cambridge University Press, 1998.
Cédric Villani. Optimal Transport: Old and New, volume 338 of Grundlehren der Mathematischen
 Wissenschaften. Springer, Berlin, Heidelberg, 2009. doi: 10.1007/978-3-540-71050-9.
Jonathan Weed. An explicit analysis of the entropic penalty in linear programming. In Proceedings
  of the 31st Conference on Learning Theory, volume 75 of Proceedings of Machine Learning Re-
  search, pages 1841–1855. PMLR, 2018. URL https://proceedings.mlr.press/v75/weed18a.
  html.
Jason Wei, Zhiqiang Sun, Spencer Papay, Scott McKinney, Jeﬀrey Han, Isa Fulford, Hyung Won
  Chung, Alex Tachard Passos, William Fedus, and Amelia Glaese. BrowseComp: A simple yet
  challenging benchmark for browsing agents. Technical report, OpenAI, 2025. URL https://cdn.
  openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf.
Edwin B. Wilson. Probable inference, the law of succession, and statistical inference. Journal of the
 American Statistical Association, 22(158):209–212, 1927. doi: 10.1080/01621459.1927.10502953.
Yihan Wu, Zhengmian Hu, Junfeng Guo, Hongyang Zhang, and Heng Huang. A resilient and
  accessible distribution-preserving watermark for large language models. In International Con-
  ference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pages
  53443–53470, 2024.
Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh Jing
  Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan Zhou, Silvio
  Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. OSWorld: Benchmarking multimodal
  agents for open-ended tasks in real computer environments. In Advances in Neural Information
  Processing Systems, volume 37, 2024. URL https://arxiv.org/abs/2404.07972.
Yangxinyu Xie, Xiang Li, Tanwi Mallick, Weijie Su, and Ruixun Zhang. Debiasing watermarks for
  large language models via maximal coupling. Journal of the American Statistical Association,
  120(551):1424–1436, 2025. doi: 10.1080/01621459.2025.2520455.
Jiahao Xu, Rui Hu, Olivera Kotevska, and Zikai Zhang. XMark: Reliable multi-bit watermarking
  for LLM-generated texts. In Annual Meeting of the Association for Computational Linguis-
  tics, pages 14747–14763, San Diego, California, United States, 2026. Association for Computa-
  tional Linguistics. doi: 10.18653/v1/2026.acl-long.672. URL https://aclanthology.org/2026.
  acl-long.672/.
Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. τ -bench: A benchmark for
  tool-agent-user interaction in real-world domains. arXiv preprint arXiv:2406.12045, 2024. URL
  https://arxiv.org/abs/2406.12045.
KiYoon Yoo, Wonhyuk Ahn, Jiho Jang, and Nojun Kwak. Robust multi-bit natural language
  watermarking through invariant features. In Annual Meeting of the Association for Computational
  Linguistics, 2023.
Xiang Yue, Tianyu Zheng, Yuansheng Ni, Yubo Wang, Kai Zhang, Shengbang Tong, Yuxuan
  Sun, Botao Yu, Ge Zhang, Huan Sun, Yu Su, Wenhu Chen, and Graham Neubig. MMMU-Pro:
  A more robust multi-discipline multimodal understanding benchmark. In Proceedings of the
  63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
  pages 15134–15186, 2025. doi: 10.18653/v1/2025.acl-long.736. URL https://aclanthology.
  org/2025.acl-long.736/.

                                                 64

## Page 65

textGrain watermarking


Hanlin Zhang, Benjamin L Edelman, Danilo Francati, Daniele Venturi, Giuseppe Ateniese, and
  Boaz Barak. Watermarks in the sand: Impossibility of strong watermarking for language mod-
  els. In International Conference on Machine Learning, volume 235 of Proceedings of Machine
 Learning Research, pages 58851–58880. PMLR, 2024.

Xuandong Zhao, Prabhanjan Vijendra Ananth, Lei Li, and Yu-Xiang Wang. Provable robust
 watermarking for AI-generated text. In International Conference on Learning Representations,
 2024.

Xuandong Zhao, Sam Gunn, Miranda Christ, Jaiden Fairoze, Andres Fabrega, Nicholas Carlini,
 Sanjam Garg, Sanghyun Hong, Milad Nasr, Florian Tramer, Somesh Jha, Lei Li, Yu-Xiang
 Wang, and Dawn Song. SoK: Watermarking for AI-generated content. In IEEE Symposium on
 Security and Privacy, 2025a. URL https://arxiv.org/abs/2411.18479.

Xuandong Zhao, Chenwen Liao, Yu-Xiang Wang, and Lei Li. Eﬃciently identifying watermarked
 segments in mixed-source texts. In Annual Meeting of the Association for Computational Linguis-
 tics, pages 6304–6316, Vienna, Austria, July 2025b. Association for Computational Linguistics.
 doi: 10.18653/v1/2025.acl-long.316.

Yaoming Zhu, Sidi Lu, Lei Zheng, Jiaxian Guo, Weinan Zhang, Jun Wang, and Yong Yu. Texygen:
  A benchmarking platform for text generation models. In International ACM SIGIR Conference
  on Research and Development in Information Retrieval, pages 1097–1100. ACM, 2018. doi: 10.
  1145/3209978.3210080.




                                              65
