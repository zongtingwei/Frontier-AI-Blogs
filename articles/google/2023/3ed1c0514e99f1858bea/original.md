# SARA-RT: Scaling up Robotics Transformers with Self-Adaptive Robust Attention

Source: https://arxiv.org/pdf/2312.01990

## Page 1

SARA-RT: Scaling up Robotics Transformers with
                                                                            Self-Adaptive Robust Attention
                                                     Isabel Leal∗ , Krzysztof Choromanski∗ , Deepali Jain∗ , Avinava Dubey∗ , Jake Varley∗ ,
                                                Michael Ryoo, Yao Lu, Frederick Liu, Vikas Sindhwani, Quan Vuong, Tamas Sarlos, Ken Oslund,
                                                                                Karol Hausman, Kanishka Rao
                                                                        isabelleal, kchoro, jaindeepali, avinavadubey, jakevarley, mryoo, yaolug, frederickliu,
                                                                      sindhwani, quanhovuong, stamas, kenoslund, karolhausman, kanishkarao; @google.com
                                                                                                                     Google
                                                                            1600 Amphitheatre Parkway Mountain View, CA 94043, *equal contribution




arXiv:2312.01990v1 [cs.RO] 4 Dec 2023
                                                                        open bottom drawer




                                            pick water bottle (wb)                               knock wb over




                                              pick catnip toy            pick octopus toy    place 7up can upright


                                        Fig. 1: Robotics Transformer policies obtained via Self-Adaptive Robust Attention (SARA) in action for three different modalities: vision,
                                        language and point clouds and varying sequence lengths (from ∼ 200 to few thousand). Left: A 5B vision-language-action model from
                                        the RT-2 class [1] (sequence length: L = 196). The manipulation policy is conditioned on the text instruction. Right: A Point Cloud
                                        Transformer (PCT) ([2]) for grasping (point cloud sizes L ∈ [800, 4000]) and an exemplary PC input. Both policies use linear attention
                                        up-trained with SARA and provide computational speedups while maintaining high quality.

                                           Abstract— We present Self-Adaptive Robust Attention for                       [12]), multi-modal sensor fusion [16], finally the first vision-
                                        Robotics Transformers (SARA-RT): a new paradigm for ad-                          language-action robotic manipulation powered by massive
                                        dressing the emerging challenge of scaling up Robotics Trans-                    vision language models [1]. Interestingly, even when not fine-
                                        formers (RT) for on-robot deployment. SARA-RT relies on the
                                        new method of fine-tuning proposed by us, called up-training. It                 tuned, Transformer models trained on massive web corpus
                                        converts pre-trained or already fine-tuned Transformer-based                     seem to learn structural reinforcement learning priors that
                                        robotic policies of quadratic time complexity (including massive                 can be leveraged to conduct trajectory optimization for
                                        billion-parameter vision-language-action models or VLAs), into                   certain control tasks via in-context learning ([17], [18]) with
                                        their efficient linear-attention counterparts maintaining high                   carefully designed prompts, as very recently shown in [19].
                                        quality. We demonstrate the effectiveness of SARA-RT by
                                        speeding up: (a) the class of recently introduced RT-2 models                       Is the Transformer-driven revolution in Robotics a straight-
                                        [1], the first VLA robotic policies pre-trained on internet-                     forward path to AGI and all that is left is to train larger and
                                        scale data, as well as (b) Point Cloud Transformer (PCT)                         deeper models, pre-trained on even more massive datasets ?
                                        robotic policies operating on large point clouds. We complement
                                                                                                                         One of the challenges that is still not addressed, yet is of
                                        our results with the rigorous mathematical analysis providing
                                        deeper insight into the phenomenon of SARA.                                      critical practical importance in Robotics, is a prohibitively
                                                                                                                         expensive space and time complexity of the aforementioned
                                                I. INTRODUCTION & RELATED WORK                                           models. For example, the 35M-size parameter RT-1 model
                                           The unprecedented semantic reasoning capabilities offered                     [20], providing dramatic generalization improvements over
                                        by Transformers ([3], [4], [5], [6], [7], [8], [9], [10]) for                    non-Transformer approaches and marking the birth of the
                                        Robotics gave rise to the new field of machine learning,                         class of Robotics Transformer architectures (RTs), even
                                        exploring Transformer-based models, often pre-trained on the                     though of modest size, already operates with the frequency
                                        internet-scale data, for robotic controllers. Those controllers                  at most 3Hz. The problem only deepens for larger 1B+
                                        enable abstract reasoning from the multi-modal input and                         parameter models such as RT-2 [1].
                                        have already led to several recent breakthroughs in Robotics,                       In this work we make a step towards solving it. We present
                                        including: high-level planning with large language models                        Self-Adaptive Robust Attention for Robotics Transformers
                                        (LLMs) ([11], [12], [13], [14]), policies transforming natural                   (SARA-RT): a new paradigm for addressing the emerging
                                        language commands into on-robot executable code ([15],                           challenge of scaling up Robotics Transformers for on-robot

## Page 2

ReLU                                                   regular softmax / SARA-ReLU



      0    1     2    3    4     5


      6    7     8    9    10    11



     12    13   14   15    16    17
                                                                                             exp




                                                                                       ReLU-Gaussian




                                                                                        exp-Gaussian

                                              regular softmax / SARA-ReLU      ReLU                 exp         ReLU-Gaussian        exp-Gaussian


Fig. 2: VR navigation via VL attention models on Matterport environments ([21]). The top-down view of the scene is in the lower-left
corner. The agent’s initial view with indexed image patches is right above. For each view, we highlight three patches with highest attention
scores and present the distribution of the attention scores over all the patches. At any given point of time, the agent chooses one of them
with probability proportional to the score. The initial parts of the executed trajectories are visualized. The trajectories are also included in
the top-down view. The agent is given a text command: ”Go to the table” (or the corresponding image). The ReLU-variant (pink block)
directly leads to the collision with the wall. For the exp-variant the agent can navigate, but is temporarily distracted by the unrelated
object in the lower-right corner of the initial view. Both variants with Gaussian-matrix pre-processing (blue and brown blocks) apply
m = 2048 (patch/text embedding dimensionality for CLIP with ViT-B is d = 512) and lead to efficient navigation. The attention scores
distribution for the ReLU-Gaussian remains flat though. The SARA variant with m = d, and where matrix G is trained to mimic regular
softmax-attention for every new view, produces indistinguishable (spiky) attention scores and leads to efficient navigation (black block).
In practical applications involving Transformers, SARA-training is conducted once in the so-called up-training process (see: Sec. II-C).

deployment. SARA-RT relies on the new method of fine-                       manner for steering the agent. We take the VR environments
tuning proposed by us, called up-training. It leverages it                  from the Matterport ([21]) real estate virtual tour sites.
to convert pre-trained or already fine-tuned Transformer-                      We consider a purely zero-shot attention-based control
based robotic policies of quadratic space and time complex-                 mechanism, where the action ai of the agent corresponding
ity (including massive billion-parameter vision-language-                   to the particular target ti (i = 1, ..., M ) is defined as follows:
action models or VLAs), into their efficient linear-attention                                 (        PN
counterparts maintaining high quality. We demonstrate the                                       ai = j=1 s(i, j)āj ,
                                                                                                              K(qi ,kj )                    (1)
effectiveness of SARA-RT by speeding up: (a) the class                                          s(i, j) = PN K(q       ,k )
                                                                                                               l=1     i   l
of the aforementioned RT-2 models, the first VLA robotic
                                                                            and: (1) N stands for the number of the patches of the patchi-
policies pre-trained on internet-scale data, as well as (b)
                                                                            fied version of the input image, (2) {ki }i=1,...,N ⊆ RdQK is
Point Cloud Transformer (PCT) [2] robotic policies operating
                                                                            the set of their latent embeddings (keys), (3) qi ∈ RdQK
on large point clouds (see: Fig. 1). We complement our
                                                                            is the embedding of the target image (or the corresponding
results with the rigorous mathematical analysis explaining
                                                                            text command) (query), (4) K : RdQK × RdQK → R is the
the phenomenon of the effectiveness of SARA-RT’s.
                                                                            kernel function (similarity measure) defining how the agent
  II. SELF-ADAPTIVE ROBUST ATTENTION VIA                                    attends and (5) āj are base actions (e.g. left/right turns, going
        THE KERNELIZATION VIEWPOINT                                         forward/back). We call the coefficients s(i, j) the attention
                                                                            scores. We inherit the embeddings from the pre-trained CLIP
A. Developing intuition: zero-shot navigation via VL models                 model [7] with the ViT-B vision backend.
   Consider a vision-based VR navigation agent, conditioned                    CLIP model as a zero-shot navigation agent is presented
on the images of the target objects: t1 , ..., tM or the cor-               in Fig. 2 (top black block). As a baseline, we applied
                                                                                                          def
responding natural language commands (e.g. ”Go to the                       the softmax-kernel K(x, y) = exp(x⊤ y), a default choice
table”). For simplicity, we will assume that the targets do                 for attention. To visualize the main concepts, we interpret
not need to be visited in any particular order. First we show               ai as the expected base action over discrete probabilistic
that vision-language (VL) models can be used in a zero-shot                 distribution with probabilities (s(i, j))j=1,...,N and sample

## Page 3

a base action from its variant truncated to the three top-          matrix with entries taken i.i.d from N (0, 1) (sampled once
score actions. The base action corresponds to ”clicking” on         and used for all inputs z) and f is applied element-wise.
the random pixel of the corresponding patch. As we see, the            As we show in Fig. 2 (blue- and brown-border boxes),
baseline agent can reach the target without any additional          this modification enables both the ReLU and exp variants
task-specific fine-tuning of the CLIP embeddings.                   to reach their targets with no distractions and furthermore
   Now consider the hypothetical case when the set of targets       already leads to spiking attention patterns for the exp variant.
is large, even comparable with N . In that case, quadratic          This will become more clear later. In Sec. III, we show that
space and time complexity O(M N ) might become pro-                 ϕrandom
                                                                      exp    is intrinsically related to the unbiased estimators of
hibitively expensive. This can be addressed algorithmically if      the original softmax-attention.
K admits a bi-linearization, i.e. can be re-written as a linear     C. The birth of SARA: learnable pre-processing
(dot-product) kernel in the new input-space:
                                                                       Randomized mappings ϕrand f    in Fig. 2 apply m = 2048
                  K(x, y) = E[ϕ(x)⊤ ϕ(y)]                    (2)    and thus, as we discussed before, may not be relevant for
                                                                    tasks with M, N < 1K. The core idea behind Self-Adaptive
for some (randomized) map: ϕ : RdQK → Rm . In that case,            Robust Attention is that rather than being Gaussian, matrix
each ai can be approximated as:                                     G can be learned. We define SARA mapping ϕSARA           , acting
                                                                                                                      f
                       Ψϕ(qi )                                      on the raw d-dimensional embeddings: (xi )M               N
                                                                                                                   i=1 , (yj )j=1 of
                
                       Γϕ(qi ) ,
                ãi = P
                
                                                                                                                  M         N
                         N                                          objects/tokens (rather than queries/keys (qi )i=1 /(kj )j=1 that
                  Ψ = j=1 āj ϕ⊤ (kj ),              (3)
                     PN                                            for instance for Transformers are obtained from the former
                                ⊤
                  Γ = j=1 ϕ (kj )
                
                                                                    by linear projections WQ and WK ) as follows for learnable
and thus all ãi can be computed in time & space O(M + N )          v ∈ Rm , GQ , GK ∈ Rm×d and a Hadamard product ⊙:
(by computing Ψ and Γ first). Linear attention mechanisms            ϕSARA
                                                                      f,1  (z) = v ⊙ f (GQ z), ϕSARA
                                                                                                f,2  (z) = v ⊙ f (GK z) (4)
is an area of active research ([22], [23], [24], [25], [26],
                                                                    The kernel values K(xi , yj ) (for: K : Rd × Rd → R) are
[27], [28], [29], [30]), yet most of the theoretical focus is
                                                                    then expressed as dot-products ϕSARA
                                                                                                       f,1   (xi )⊤ ϕSARA
                                                                                                                     f,2  (yj ), as
on developing low-variance variants unbiasedly approximat-
                                                                    in Eq. 2. Instead of one mapping ϕ, now there are two:
ing original softmax-kernel attention (known as particularly
                                                                    ϕ1 , ϕ2 , but we have perfect equivalence since in Eq. 2,
expressive due to its combinatorial nature with spiking atten-
                                                                    x/y corresponds to the query/key qi /kj obtained by two
tion patterns). Those apply random ϕ via random Gaussian
                                                                    different mapping from xi /yj . Furthermore, the analogous
projections. This computational overhead makes them prac-
                                                                    computational complexity analysis follows.
tically attractive only for M, N large enough (usually 4K+).
                                                                       It turns out that then one can take m = dQK , making
Besides, linear attention usually produces some performance
                                                                    SARA a practical mechanism even for M, N < 1K. And
gap as compared to its brute-force softmax counterpart.
                                                                    indeed, even though M, N > 1K for our point clouds
   On the other side of the spectrum are linear attention mod-
                                                                    empirical results in Sec. IV-A, the speed improvements for
els with ϕ = ϕf given as: ϕf (z) = (f (z1 ), ..., f (zdQK ))⊤ for
                                                                    the RT-2 from Sec. IV-B were obtained for M, N < 200.
some f : R → R, where f is an easy to compute function,
                                                                    As showed in Fig. 2, with learnable G and m = dQK (here
such as: ReLU or exp. Those are in practice very fast and
                                                                    d = dQK ), one can learn linear attention mechanisms that
provide computational gains for M, N as small as 128, but
                                                                    for all practical purposes produce indistinguishable attention
are well known for being less accurate than the variants
                                                                    patterns as compared with the regular softmax-attention, thus
providing unbiased estimation. For that reason, they were
                                                                    leading to the same navigation trajectories for our VR tasks.
not of much theoretical interests.
                                                                       The VL navigation is a convenient ”macroscopic” case
   At first glance, we confirm these findings for the zero-
                                                                    study, but our main targets are Transformer-architectures
shot VL navigation. The results for ϕf with f = ReLU
                                                                    for Robotics, where queries for the whole images or text
and f = exp are presented in Fig. 2 in the pink- and green-
                                                                    instructions are replaced by their counterparts for image-
border box respectively. The ReLU-variant leads to the agent
                                                                    patches, text-tokens or even individual point of the point
hitting the wall and the exp-variant, even though reaches the
                                                                    clouds (PCs), produced by the Transformer-encoded policies.
target, is distracted from it at some point, attending to the          We thus propose the process of the self-adaptation of
unrelated object. Finally, none of them provides distinctive        their attention modules, that we refer to as up-training,
attention spikes, characteristic for the regular softmax-variant    which can be implemented as replacing regular softmax-
(sharply attending to the most relevant image regions), but a       attention with its ϕf -encoded variants and fine-tuning them
relatively flat distribution of the attention scores.               on data from the downstream robotic tasks. Learnable pre-
B. Improving ϕf for zero-shot navigation via randomization          processing corresponds here to fine-tuning matrices WQ and
                                                                    WK ([3]) from Transformers’ attention modules, but in the
   There exists however a very simple trick that improves
                                                                    linear attention context.
ϕf , making our agent a more efficient zero-shot navigator. It
suffices to preprocess the input to ϕf by the random matrix.              III. THE MATHEMATICS OF SARA-RT S
To be more specific, we define the randomized version of ϕf           As a warm-up, we show that a linear attention mechanism
as: ϕrand
      f   (z) = f (Gz), where G ∈ Rm×dQK is a Gaussian              using ϕrandom
                                                                           exp     : RdQK → Rm leads to the unbiased

## Page 4

ϕSARA (xi )⊤ ϕSARA (yj )
estimation of the softmax-kernel up to the fixed constant if              4.2. from [28], the probability that | f,1           f,2
                                                                                                                       m exp(r 2 )        −
the inputs to the softmax-kernel have fixed length (e.g. CLIP                                                           mτ ϵ2 2
                                                                          K(qi , kj )| > τ ϵ is at most rτ ϵ = 2 exp(− 2 exp( A )).   r2
embeddings that are by default L2 -normalized).                           Thus, by the union bound, we get: pϵ ≤ M N rτ ϵ . Note that
   Lemma 3.1: The following holds for x, y ∈ RdQK with                    if E(ϵ) does not hold, then |Ai,j − A b i,j | ≤ ϵρ for every
∥x∥ = ∥y∥ = r and softmax-kernel K : RdQK ×RdQK → R:                      i, j. That completes the proof, since for m defined in the
  m · exp(r2 ) · K(x, y) = E[(ϕrandom
                                exp   (x))⊤ ϕrandom
                                              exp    (y)] (5)
                                                                          statement of the theorem, pϵ < 1.
     Proof: Note that the positive random feature vector
ϕ+ (z) from [22] is of the following form for any z ∈ dQK :                                       IV. EXPERIMENTS
                                           2                              A. Robotic Point Cloud Transformers
                      1         ∥z∥
           ϕ+ (z) = √ exp(−           ) exp(Gz)          (6)
                      m           2                                          In our first set of experiments, we trained robotic grasping
By Lemma 1 from [22]: K(x, y) = E[ϕ+ (x)⊤ ϕ+ (y)]. That                   Transformer policies operating on the point cloud (PC) data.
implies Eq. 5 and completes the proof.                                    Since Point Cloud Transformers ([2]) usually use relatively
One can also derive corresponding concentration results.                  long 1K+ sequences, even for simple objects, the unscalabil-
                                                       m                  ity of the brute-force quadratic attention is a severe problem.
   Lemma 3.2: Given the conditions
                           p        from Lemma 3.1, gr,t  =
√t exp(r 2 (2 cos(θ) + 1)) (1 − exp(−2r 2 (1 + cos(θ))))
  m
for an angle θ between x, y, the following holds for t > 0:
     (ϕrandom
        exp    (x))⊤ ϕrandom
                          exp      (y)                  m        1
 P[|                      2
                                       − K(x, y)| > gr,t   ] ≤ 2 (7)
              m exp(r )                                         t
      Proof: By Lemma 2 from [22], the variance of the es-
timator K(x,
          b    y) = ϕ+ (x)⊤ ϕ+ (y) satisfies: Var(K(x,    b      y)) =
 1              2           2               2             2
m   exp(−(∥x∥   2 +   ∥y∥   2 ))(exp(2∥z∥   2 ) − exp(∥z∥ 2 )) for z=
x + y. To complete the proof, it suffices to note that                    Fig. 3: The simulator used to train PC-input grasping policies and
             (ϕrandom (x))⊤ ϕrandom (y)                                   the successful coke can grasp with corresponding reward r = 1.
K(x,
b     y) = exp m exp(r2exp       )        , ∥z∥22 = 2r2 (1 + cos(θ))
and apply Chebyshev’s Inequality [31].
   Our main result shows that for the appropriate v, G, f ,
mappings ϕSARA        (u = 1, 2) lead to the accurate approxima-
                                                                          reward
             f,u
                                                           j=1,...,N
tion of the attention score matrix A = [K(qi , kj )]i=1,...,M        ∈
   M ×N
R        in the Transformer, importantly with the number of
trainable parameters at most logarithmic in A size.
                                                                                            iterations                       iterations
   Theorem 3.3: Consider normalized Transformer’s atten-
tion layer with queries (qi )M                         N
                                    i=1 and keys (kj )j=1 of length
r. Denote: τ = mini,j K(qi , kj ), ρ = maxi,j K(qi , kj ).
                                                                          reward
                      2
                                                r2
   Take m = ⌈ δ2ρ  2 τ 2 log(2M N ) exp(− A )⌉ + 1 for A < 0,

δ > 0. Then there exist v ∈ Rm , G1 , G2 ∈ Rm×d , f : R →
R such that the approximate attention matrix A         b (implicitly)
                                SARA
given by the mappings ϕf,u satisfies:                                                       iterations                       iterations


                            ∥A − A∥  b ∞≤δ                          (8)   Fig. 4: Training regular PCT policy as well as three variants of
                                                                          SARA with f ∈ {ReLU, exp, sqrt} (up-training from the regular
       Proof: Take f = exp. We will show that if:                         PCT checkpoint). The adaptation process of the linear attention
               √                      √                                   for the ReLU variant is highlighted. For each of the five objects to
         G1 = 1 − 4AGWQ , G2 = 1 − 4AGWK ,                                grasp, an agent receives a binary reward (1: grasp, 0: no grasp). The
                  dQK                                              (9)    reported reward is computed as their average over 100 trials. For
 v = (1 − 4A)      4    (exp(A∥g1 ∥2 ), ..., exp(A∥gm ∥2 ))⊤ ,            all the variants, all the checkpoints (even in the preliminary stage
                                                                          of up-training) provide good quality policies (the y-axis for SARA-
where G ∈ Rm×dQK is a Gaussian matrix with iid entries                    plots is the magnified version of the short high-reward interval of
from N (0, 1) and g1 , ..., gm are its rows, then the resulting           the y-axis for the regular PCT training.)
Ab satisfies the condition with nonzero probability for m
given in the statement. Here WQ and WK are standard lin-                     1) The setting: A grasping policy receives a PC from a
ear projections of the raw embeddings (xi )M                 N            Realsense camera. A pass-through filter removes all points
                                                i=1 and (yj )j=1 ,
defining queries (qi )M                     N                             except for those of table top objects. These points are
                       i=1 and keys (kj )j=1 and we assume
                                                                          hierarchically clustered into objects. A single object PC is
that attention matrix entries Ãi,j before row-normalization
                                                                          then passed into a PCT policy to produce a grasp pose offset
satisfy: Ãi,j = K(qi , kj ) = exp(q⊤ i kj ) (softmax attention).
                                                                          from the center of the object point cloud. The observation
   Take ϵ = ρδ . Denote by pϵ the probability of an event
                                                                          space has 3 components: (1) cloud: N × 3 point cloud with
E(ϵ) = {∃i,j | bK(qi , kj ) − K(qi , kj )| > ϵK(qi , kj )}. Note          the workspace origin at the mean of the object’s cloud;
                                       ϕSARA (xi )⊤ ϕSARA (yj )
that by Theorem 3.1 from [28], f,1 m exp(rf,2 2)      is an               (2) center: (x, y, z) cloud center in workspace frame of
unbiased estimator of K(qi , kj ). Furthermore, by Theorem                reference; (3) major axis: (x, y, z) representing the major

## Page 5

axis of the points in the object frame. The grasp pose action           SARA-PCT encoder for input sequences of different lengths.
is represented by the fingertip position relative to the object         Both encoders consist of t = 2 Transformer layers with 16-
center, the approach direction vector in the workspace frame,           dimensional latent embeddings. The actual sequence length
and the robot arm wrist roll angle. The grasp is then executed          for the on-robot deployment varies from scene to scene,
open-loop with a Kuka IIWA robotic arm and Weiss gripper.               but can easily exceed 1K. As showed in Fig. 6, SARA-
   PCT policy training is conducted in the simulator (Fig. 3)           PCT provides significant speedups, guaranteeing practically
via blackbox optimization ([32], [33], [34], [35]). The BGS             constant inference ≈ 100ms (regardless of the point cloud
variant ([34]) with l = 50 perturbation-directions, Gaussian            size), with the attention module not being a computational
smoothing parameter σ = 0.02, step size η = 0.02, τ = 30%               bottleneck anymore. On the contrary, for the regular PCT
top directions is applied. In training, an agent sees only k = 5        the attention module remains a bottleneck and leads to the
different objects: a coke can, a water bottle, a chalkboard             substantial slowdowns even for relatively small point clouds.
eraser, a banana and an octopus soft toy. Policies learned
in sim were ready for the on-robot fine-tuning (also with
blackbox methods), but it was not necessary (no major sim-                              0.8

to-real gap was observed). Objects encountered in testing


                                                                           time [sec]
included several of shapes never seen in training.                                      0.6


                                                                                        0.4


                                                                                        0.2



                                                                                        0.0
                                                                                              0   1000   2000   3000   4000    5000

                                                                                                   point cloud size
                                                                        Fig. 6: Speed tests for SARA-PCT and regular PCT. Reported are
                                                                        mean inference times (averaged over l = 10 random seeds) for
                                                                        PCT encoders (as well as the corresponding standard deviations;
                                                                        see: shaded regions) as functions of the point cloud size.
                                                                        B. RT-2 vision-language-action models
                                                                           1) The setting: Next we consider the class of RT-2 archi-
                                                                        tectures from [1]. Those apply PaLI-X [36]) vision-language-
                                                                        model (VLM) backbones to encode policies taking vision
                                                                        input and conditioned on natural language instructions. We
                                                                        focus on the 5B PaLI-X variant, as more practical for the
                                                                        on-robot deployment than the 55B variant. As described
                                                                        in [1], the action space consists of 6-DoF positional and
Fig. 5: Upper row: The AB-test setup. Different configurations          rotational displacement of the robot end-effector, as well as
can vary by the number of objects of the table and their shapes.        the level of extension of the robot gripper and a special
Lower rows: One of the grasps performed by SARA-ReLU in the
                                                                        discrete command for terminating the episode, which should
low-reachability-area setting (target object close to the robotic arm
base), requiring careful PC-input-based control of the robotic arm.     be triggered by the policy to signal successful completion.
                                                                        The VLM takes a text instruction and an image (or a history
   2) SARA-PCT vs regular PCT: We trained in sim reg-                   of images) and produces a sequence of text tokens that can
ular PCT policy till convergence for s = 1000 iterations.               be then converted to actions (see: Sec. IV-B.2 for details).
In the SARA setting, we then conducted up-training with                    The pre-trained VLM is fine-tuned on the robotic data
f ∈ {exp, ReLU, sqrt : x → x2 }, the all-one vector v                   from [20]. It consists of expert demonstrations collected
and m = d. The results are presented in Fig. 4. We see                  with a mobile manipulation robot. Each demonstration is
almost immediate adaptation of the linear attention for all             mapped to the natural language instruction from one of
SARA variants. Thus we chose (here and for the RT-2                     the following classes: ”pick object”, ”knock object over”,
experiments) the simplest ReLU (that can be thought of as               ”open/close drawer” , ”place object into receptacle”, ”place
the tamed version of the exp variant), on-robot deployed it             object upright”, ”move object near object”, ”pick object
and compared with the regular PCT in the AB-test. The test              from receptacle and place on the counter” (details in [20]).
consisted of N = 200 random object configurations (see:                    For SARA variants (with f = ReLU and all-one vector v),
Fig. 5), where for each configurations either SARA-PCT or               up-training is conducted after the fine-tuning phase. There
regular PCT policy is randomly selected. The agent gets a               are two natural places to inject linear attention in PaLI-X
binary reward r ∈ {0, 1} for each grasp (success or failure).           models: the ViT encoder and the fuser, where tokens from
The average reward obtained by the regular PCT agent is:                all the frames as well as text ones are concatenated (self-
 reg                                          SARA
rave = 0.64 and by the SARA-PCT agent: rave        = 0.75.              attention modules in both) (see: Fig. 7). In this work, we
   We then run speed tests for the regular PCT encoder and              chose the former, leaving testing the latter to future work.

## Page 6

pick coke can from middle
 drawer and place on countertop
                                                                          TT                                  FUSER



             sViT                       sViT                 sViT



Fig. 7: The scheme of some of the key elements of the PaLI-X backbone of RT-2 from the computational viewpoint, accompanied with the
real robot performing text instruction using SARA model. This example applies three-frame history with each frame partitioned into four
patches (in practice the number of patches is much larger). Frames are encoded via SARA variants of the ViTs (sViT). Text instruction is
separately pre-processed by the text Transformer (TT). In the fuser, all resulting embeddings are concatenated and interacting with each
other via self-attention. This self-attention block is yet another good candidate for injecting SARA variants. We leave it to future work.
TABLE I: Comparison of different variants of the RT-2 models with the PaLI-5B VLM backbones. The comparison is conducted on
the six regular manipulation task and an additional task measuring generalization level (diverse pick). The mean accuracies for all three
models are: 65.8%, 65.1% and 76.4% (up-down). The first two models differ only by the applied attention module (regular or linear).
                                                                 pick   knock    open/close drawer   drawer place   upright   move   diverse pick
        RT-2 (PaLI-5B), no history + action tokens               81%    86%            67%              39%          57%      98%       33%
     SARA-RT-2 (PaLI-5B), no history + action tokens             83%    91%            78%              31%          46%      79%       48%
   SARA-RT-2 (PaLI-5B), history + vector representation         100%    91%            89%              56%          51%      81%       67%
                number of trials per eval                         36     35             18               36           35       48        21

   2) Action representation: Each action can be represented                     (providing better performance on four of them). Both variants
as a vector consisting of: positional and rotational displace-                  have very similar mean accuracy, though SARA variant
ments, a scalar tracking gripper’s extension level and a sub-                   generalizes better. Besides, regular RT-2 controller needs
vector encoding episode termination command. Traditionally                      53.2 ms (TPU) for the forward pass, while SARA’s: 45.7 ms
(see: [1] for details), each continuous dimension is quantized                  (TPU) (14% speedup). Finally, we combine SARA with the
into one of the 256 bins, leading to an action given by a                       new tokenizer from IV-B.2 and the history of H = 3 frames.
sequence of integers, tokenized by PaLI-X (the so-called ac-                    The latter two techniques provide farther accuracy boost, but
tion tokens). We propose an alternative (vector representation                  are more demanding computationally, and thus challenging
of the action space), where each continuous dimension is                        for direct on-robot deployment. It turns out that the resulting
rounded up to four decimal places, leading to the string that                   ViT-linear-attention hybrid RT-2 variant (third row in Table
can be text-tokenized as usually. We noticed that the vector                    I) provides 12%+ mean accuracy improvement, excelling in
representation of actions results in higher quality models.                     certain tasks (e.g. 100% accuracy on the 36 pick tasks).
                 40
                                                                                   We run additional speed tests, comparing SARA-based
                                                                                ViT of the RT-2 model’s PaLI backbone with its regular
                 35
                                                                                counterpart for images of different resolutions (on CPUs).
                 30
                                                                                The results are presented in Fig. 8. The ViT encoder of

    time [sec]
                 25
                                                                                PaLI is computationally bottlenecked by its attention module.
                 20
                                                                                SARA remains a feasible approach even for high resolution
                 15                                                             images, while the regular variant does not. We plan to exer-
                 10                                                             cise this feature of SARA by using much higher resolution
                 5                                                              images (a challenge for regular RT-2 models) in future work.
                 0
                      200   300   400     500   600    700     800
                                    image resolution                                                 V. CONCLUSION
Fig. 8: Speed tests (on a CPU). Reported numbers are as in Fig.
7, but for PaLI-ViT encoders as functions of the resolution of the
                                                                                   We introduced SARA-RT, a new paradigm for adapting
image (xvalue × xvalue ) for the default 16 × 16 patch size.                    Transformer-based robotic controllers to their more practical
                                                                                linear-attention deployable counterparts. We have provided
  3) SARA-RT-2 vs regular RT-2: We start by comparing                           its comprehensive evaluation on real robots, including im-
RT-2 variant using one frame (no history) and old tokenizer                     proving the inference of the VLA class of RT-2 models and
with its SARA counterpart. Both use L = 196 vision tokens.                      controllers applying Point Cloud Transformers. We consider
As we show in Table I (first two rows), SARA variant                            it one of the first steps towards addressing practical chal-
maintains good performance across all seven tested tasks                        lenges of using Transformer-based robotic controllers.

## Page 7

R EFERENCES                                       [10] A. Zeng, M. Attarian, B. Ichter, K. M. Choromanski, A. Wong,
                                                                                   S. Welker, F. Tombari, A. Purohit, M. S. Ryoo, V. Sindhwani,
[1] A. Brohan, N. Brown, J. Carbajal, Y. Chebotar, X. Chen, K. Choro-              J. Lee, V. Vanhoucke, and P. Florence, “Socratic models: Composing
    manski, T. Ding, D. Driess, A. Dubey, C. Finn, P. Florence, C. Fu,             zero-shot multimodal reasoning with language,” in The Eleventh
    M. G. Arenas, K. Gopalakrishnan, K. Han, K. Hausman, A. Her-                   International Conference on Learning Representations, ICLR 2023,
    zog, J. Hsu, B. Ichter, A. Irpan, N. Joshi, R. Julian, D. Kalash-              Kigali, Rwanda, May 1-5, 2023. OpenReview.net, 2023. [Online].
    nikov, Y. Kuang, I. Leal, L. Lee, T.-W. E. Lee, S. Levine, Y. Lu,              Available: https://openreview.net/pdf?id=G2Q2Mh3avow
    H. Michalewski, I. Mordatch, K. Pertsch, K. Rao, K. Reymann,              [11] B. Ichter, A. Brohan, Y. Chebotar, C. Finn, K. Hausman, A. Herzog,
    M. Ryoo, G. Salazar, P. Sanketi, P. Sermanet, J. Singh, A. Singh,              D. Ho, J. Ibarz, A. Irpan, E. Jang, R. Julian, D. Kalashnikov,
    R. Soricut, H. Tran, V. Vanhoucke, Q. Vuong, A. Wahid, S. Welker,              S. Levine, Y. Lu, C. Parada, K. Rao, P. Sermanet, A. Toshev,
    P. Wohlhart, J. Wu, F. Xia, T. Xiao, P. Xu, S. Xu, T. Yu, and                  V. Vanhoucke, F. Xia, T. Xiao, P. Xu, M. Yan, N. Brown, M. Ahn,
    B. Zitkovich, “Rt-2: Vision-language-action models transfer web                O. Cortes, N. Sievers, C. Tan, S. Xu, D. Reyes, J. Rettinghouse,
    knowledge to robotic control,” 2023.                                           J. Quiambao, P. Pastor, L. Luu, K. Lee, Y. Kuang, S. Jesmonth, N. J.
[2] M. Guo, J. Cai, Z. Liu, T. Mu, R. R. Martin, and S. Hu, “PCT: point            Joshi, K. Jeffrey, R. J. Ruano, J. Hsu, K. Gopalakrishnan, B. David,
    cloud transformer,” Comput. Vis. Media, vol. 7, no. 2, pp. 187–199,            A. Zeng, and C. K. Fu, “Do as I can, not as I say: Grounding
    2021. [Online]. Available: https://doi.org/10.1007/s41095-021-0229-5           language in robotic affordances,” in Conference on Robot Learning,
[3] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N.               CoRL 2022, 14-18 December 2022, Auckland, New Zealand, ser.
    Gomez, L. Kaiser, and I. Polosukhin, “Attention is all you need,”              Proceedings of Machine Learning Research, K. Liu, D. Kulic, and
    in Advances in Neural Information Processing Systems 30: Annual                J. Ichnowski, Eds., vol. 205. PMLR, 2022, pp. 287–318. [Online].
    Conference on Neural Information Processing Systems 2017, Decem-               Available: https://proceedings.mlr.press/v205/ichter23a.html
    ber 4-9, 2017, Long Beach, CA, USA, I. Guyon, U. von Luxburg,             [12] A. Zeng, B. Ichter, F. Xia, T. Xiao, and V. Sindhwani, “Demonstrating
    S. Bengio, H. M. Wallach, R. Fergus, S. V. N. Vishwanathan, and                large language models on robots,” in Robotics: Science and Systems
    R. Garnett, Eds., 2017, pp. 5998–6008.                                         XIX, Daegu, Republic of Korea, July 10-14, 2023, K. E. Bekris,
[4] A. Chowdhery, S. Narang, J. Devlin, M. Bosma, G. Mishra,                       K. Hauser, S. L. Herbert, and J. Yu, Eds., 2023. [Online]. Available:
    A. Roberts, P. Barham, H. W. Chung, C. Sutton, S. Gehrmann,                    https://doi.org/10.15607/RSS.2023.XIX.024
    P. Schuh, K. Shi, S. Tsvyashchenko, J. Maynez, A. Rao, P. Barnes,         [13] A. Z. Ren, A. Dixit, A. Bodrova, S. Singh, S. Tu, N. Brown, P. Xu,
    Y. Tay, N. Shazeer, V. Prabhakaran, E. Reif, N. Du, B. Hutchinson,             L. Takayama, F. Xia, J. Varley, Z. Xu, D. Sadigh, A. Zeng, and
    R. Pope, J. Bradbury, J. Austin, M. Isard, G. Gur-Ari, P. Yin, T. Duke,        A. Majumdar, “Robots that ask for help: Uncertainty alignment for
    A. Levskaya, S. Ghemawat, S. Dev, H. Michalewski, X. Garcia,                   large language model planners,” 2023.
    V. Misra, K. Robinson, L. Fedus, D. Zhou, D. Ippolito, D. Luan,           [14] W. Huang, F. Xia, T. Xiao, H. Chan, J. Liang, P. Florence, A. Zeng,
    H. Lim, B. Zoph, A. Spiridonov, R. Sepassi, D. Dohan, S. Agrawal,              J. Tompson, I. Mordatch, Y. Chebotar, P. Sermanet, T. Jackson,
    M. Omernick, A. M. Dai, T. S. Pillai, M. Pellat, A. Lewkowycz,                 N. Brown, L. Luu, S. Levine, K. Hausman, and B. Ichter, “Inner
    E. Moreira, R. Child, O. Polozov, K. Lee, Z. Zhou, X. Wang,                    monologue: Embodied reasoning through planning with language
    B. Saeta, M. Diaz, O. Firat, M. Catasta, J. Wei, K. Meier-Hellstern,           models,” in Conference on Robot Learning, CoRL 2022, 14-18
    D. Eck, J. Dean, S. Petrov, and N. Fiedel, “Palm: Scaling language             December 2022, Auckland, New Zealand, ser. Proceedings of
    modeling with pathways,” CoRR, vol. abs/2204.02311, 2022. [Online].            Machine Learning Research, K. Liu, D. Kulic, and J. Ichnowski,
    Available: https://doi.org/10.48550/arXiv.2204.02311                           Eds., vol. 205. PMLR, 2022, pp. 1769–1782. [Online]. Available:
[5] T. B. Brown, B. Mann, N. Ryder, M. Subbiah, J. Kaplan, P. Dhari-               https://proceedings.mlr.press/v205/huang23c.html
    wal, A. Neelakantan, P. Shyam, G. Sastry, A. Askell, S. Agarwal,          [15] J. Liang, W. Huang, F. Xia, P. Xu, K. Hausman, B. Ichter,
    A. Herbert-Voss, G. Krueger, T. Henighan, R. Child, A. Ramesh,                 P. Florence, and A. Zeng, “Code as policies: Language model
    D. M. Ziegler, J. Wu, C. Winter, C. Hesse, M. Chen, E. Sigler,                 programs for embodied control,” CoRR, vol. abs/2209.07753, 2022.
    M. Litwin, S. Gray, B. Chess, J. Clark, C. Berner, S. McCandlish,              [Online]. Available: https://doi.org/10.48550/arXiv.2209.07753
    A. Radford, I. Sutskever, and D. Amodei, “Language models are few-        [16] D. Driess, F. Xia, M. S. M. Sajjadi, C. Lynch, A. Chowdhery,
    shot learners,” in Advances in Neural Information Processing Systems           B. Ichter, A. Wahid, J. Tompson, Q. Vuong, T. Yu, W. Huang,
    33: Annual Conference on Neural Information Processing Systems                 Y. Chebotar, P. Sermanet, D. Duckworth, S. Levine, V. Vanhoucke,
    2020, NeurIPS 2020, December 6-12, 2020, virtual, H. Larochelle,               K. Hausman, M. Toussaint, K. Greff, A. Zeng, I. Mordatch,
    M. Ranzato, R. Hadsell, M. Balcan, and H. Lin, Eds., 2020.                     and P. Florence, “Palm-e: An embodied multimodal language
[6] J. Wei, Y. Tay, R. Bommasani, C. Raffel, B. Zoph, S. Borgeaud,                 model,” ICML 2023, vol. abs/2303.03378, 2023. [Online]. Available:
    D. Yogatama, M. Bosma, D. Zhou, D. Metzler, E. H. Chi,                         https://doi.org/10.48550/arXiv.2303.03378
    T. Hashimoto, O. Vinyals, P. Liang, J. Dean, and W. Fedus,                [17] J. von Oswald, E. Niklasson, E. Randazzo, J. Sacramento,
    “Emergent abilities of large language models,” Trans. Mach. Learn.             A. Mordvintsev, A. Zhmoginov, and M. Vladymyrov, “Transformers
    Res., vol. 2022, 2022. [Online]. Available: https://openreview.net/            learn in-context by gradient descent,” CoRR, vol. abs/2212.07677,
    forum?id=yzkSU5zdwD                                                            2022. [Online]. Available: https://doi.org/10.48550/arXiv.2212.07677
[7] A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal,         [18] Y. Bai, F. Chen, H. Wang, C. Xiong, and S. Mei, “Transformers as
    G. Sastry, A. Askell, P. Mishkin, J. Clark, G. Krueger, and                    statisticians: Provable in-context learning with in-context algorithm
    I. Sutskever, “Learning transferable visual models from natural                selection,” CoRR, vol. abs/2306.04637, 2023. [Online]. Available:
    language supervision,” in Proceedings of the 38th International                https://doi.org/10.48550/arXiv.2306.04637
    Conference on Machine Learning, ICML 2021, 18-24 July 2021,               [19] S. Mirchandani, F. Xia, P. Florence, B. Ichter, D. Driess, M. G. Arenas,
    Virtual Event, ser. Proceedings of Machine Learning Research,                  K. Rao, D. Sadigh, and A. Zeng, “Large language models as general
    M. Meila and T. Zhang, Eds., vol. 139. PMLR, 2021, pp. 8748–8763.              pattern machines,” 2023.
    [Online]. Available: http://proceedings.mlr.press/v139/radford21a.html    [20] A. Brohan, N. Brown, J. Carbajal, Y. Chebotar, J. Dabis, C. Finn,
[8] J. Alayrac, J. Donahue, P. Luc, A. Miech, I. Barr, Y. Hasson, K. Lenc,         K. Gopalakrishnan, K. Hausman, A. Herzog, J. Hsu, J. Ibarz,
    A. Mensch, K. Millican, M. Reynolds, R. Ring, E. Rutherford,                   B. Ichter, A. Irpan, T. Jackson, S. Jesmonth, N. J. Joshi, R. Julian,
    S. Cabi, T. Han, Z. Gong, S. Samangooei, M. Monteiro, J. L. Menick,            D. Kalashnikov, Y. Kuang, I. Leal, K. Lee, S. Levine, Y. Lu,
    S. Borgeaud, A. Brock, A. Nematzadeh, S. Sharifzadeh, M. Binkowski,            U. Malla, D. Manjunath, I. Mordatch, O. Nachum, C. Parada,
    R. Barreira, O. Vinyals, A. Zisserman, and K. Simonyan, “Flamingo:             J. Peralta, E. Perez, K. Pertsch, J. Quiambao, K. Rao, M. S. Ryoo,
    a visual language model for few-shot learning,” in NeurIPS, 2022.              G. Salazar, P. R. Sanketi, K. Sayed, J. Singh, S. Sontakke, A. Stone,
[9] X. Chen, X. Wang, S. Changpinyo, A. J. Piergiovanni, P. Padlewski,             C. Tan, H. Tran, V. Vanhoucke, S. Vega, Q. Vuong, F. Xia, T. Xiao,
    D. Salz, S. Goodman, A. Grycner, B. Mustafa, L. Beyer,                         P. Xu, S. Xu, T. Yu, and B. Zitkovich, “RT-1: robotics transformer
    A. Kolesnikov, J. Puigcerver, N. Ding, K. Rong, H. Akbari, G. Mishra,          for real-world control at scale,” in Robotics: Science and Systems
    L. Xue, A. V. Thapliyal, J. Bradbury, W. Kuo, M. Seyedhosseini,                XIX, Daegu, Republic of Korea, July 10-14, 2023, K. E. Bekris,
    C. Jia, B. K. Ayan, C. Riquelme, A. Steiner, A. Angelova, X. Zhai,             K. Hauser, S. L. Herbert, and J. Yu, Eds., 2023. [Online]. Available:
    N. Houlsby, and R. Soricut, “Pali: A jointly-scaled multilingual               https://doi.org/10.15607/RSS.2023.XIX.025
    language-image model,” CoRR, vol. abs/2209.06794, 2022. [Online].         [21] S. K. Ramakrishnan, A. Gokaslan, E. Wijmans, O. Maksymets,
    Available: https://doi.org/10.48550/arXiv.2209.06794                           A. Clegg, J. Turner, E. Undersander, W. Galuba, A. Westbury,

## Page 8

A. X. Chang, M. Savva, Y. Zhao, and D. Batra, “Habitat-                        Systems XIX, Daegu, Republic of Korea, July 10-14, 2023, K. E.
     matterport 3d dataset (HM3D): 1000 large-scale 3d environments for             Bekris, K. Hauser, S. L. Herbert, and J. Yu, Eds., 2023. [Online].
     embodied AI,” CoRR, vol. abs/2109.08238, 2021. [Online]. Available:            Available: https://doi.org/10.15607/RSS.2023.XIX.006
     https://arxiv.org/abs/2109.08238                                          [36] X. Chen, J. Djolonga, P. Padlewski, B. Mustafa, S. Changpinyo, J. Wu,
[22] K. M. Choromanski, V. Likhosherstov, D. Dohan, X. Song, A. Gane,               C. R. Ruiz, S. Goodman, X. Wang, Y. Tay, S. Shakeri, M. Dehghani,
     T. Sarlós, P. Hawkins, J. Q. Davis, A. Mohiuddin, L. Kaiser,                  D. Salz, M. Lucic, M. Tschannen, A. Nagrani, H. Hu, M. Joshi,
     D. B. Belanger, L. J. Colwell, and A. Weller, “Rethinking                      B. Pang, C. Montgomery, P. Pietrzyk, M. Ritter, A. J. Piergiovanni,
     attention with performers,” in 9th International Conference on                 M. Minderer, F. Pavetic, A. Waters, G. Li, I. Alabdulmohsin, L. Beyer,
     Learning Representations, ICLR 2021, Virtual Event, Austria,                   J. Amelot, K. Lee, A. P. Steiner, Y. Li, D. Keysers, A. Arnab,
     May 3-7, 2021. OpenReview.net, 2021. [Online]. Available:                      Y. Xu, K. Rong, A. Kolesnikov, M. Seyedhosseini, A. Angelova,
     https://openreview.net/forum?id=Ua6zuk0WRH                                     X. Zhai, N. Houlsby, and R. Soricut, “Pali-x: On scaling up a
[23] H. Peng, N. Pappas, D. Yogatama, R. Schwartz, N. A. Smith,                     multilingual vision and language model,” CoRR, vol. abs/2305.18565,
     and L. Kong, “Random feature attention,” in 9th International                  2023. [Online]. Available: https://doi.org/10.48550/arXiv.2305.18565
     Conference on Learning Representations, ICLR 2021, Virtual Event,
     Austria, May 3-7, 2021. OpenReview.net, 2021. [Online]. Available:
     https://openreview.net/forum?id=QtTKTdVrFBB
[24] A. Gupta, Y. Yuan, Y. Zhou, and C. Mendis, “Flurka: Fast fused
     low-rank & kernel attention,” CoRR, vol. abs/2306.15799, 2023.
     [Online]. Available: https://doi.org/10.48550/arXiv.2306.15799
[25] L. Zheng, J. Yuan, C. Wang, and L. Kong, “Efficient attention
     via control variates,” in The Eleventh International Conference
     on Learning Representations, ICLR 2023, Kigali, Rwanda, May
     1-5, 2023. OpenReview.net, 2023. [Online]. Available: https:
     //openreview.net/pdf?id=G-uNfHKrj46
[26] I. Schlag, K. Irie, and J. Schmidhuber, “Linear transformers are
     secretly fast weight programmers,” in Proceedings of the 38th
     International Conference on Machine Learning, ICML 2021, 18-24
     July 2021, Virtual Event, ser. Proceedings of Machine Learning
     Research, M. Meila and T. Zhang, Eds., vol. 139. PMLR, 2021, pp.
     9355–9366. [Online]. Available: http://proceedings.mlr.press/v139/
     schlag21a.html
[27] K. Irie, I. Schlag, R. Csordás, and J. Schmidhuber, “Going beyond
     linear transformers with recurrent fast weight programmers,” in
     Advances in Neural Information Processing Systems 34: Annual
     Conference on Neural Information Processing Systems 2021, NeurIPS
     2021, December 6-14, 2021, virtual, M. Ranzato, A. Beygelzimer,
     Y. N. Dauphin, P. Liang, and J. W. Vaughan, Eds., 2021, pp.
     7703–7717. [Online]. Available: https://proceedings.neurips.cc/paper/
     2021/hash/3f9e3767ef3b10a0de4c256d7ef9805d-Abstract.html
[28] V. Likhosherstov, K. M. Choromanski, K. A. Dubey,
     F. Liu, T. Sarlós, and A. Weller, “Chefs’ random
     tables: Non-trigonometric random features,” in NeurIPS, 2022.
     [Online]. Available: http://papers.nips.cc/paper files/paper/2022/hash/
     df2d62b96a4003203450cf89cd338bb7-Abstract-Conference.html
[29] V. Likhosherstov, K. Choromanski, A. Dubey, F. Liu, T. Sarlós, and
     A. Weller, “Favor#: Sharp attention kernel approximations via new
     classes of positive random features,” CoRR, vol. abs/2302.00787,
     2023. [Online]. Available: https://doi.org/10.48550/arXiv.2302.00787
[30] Z. Qin, W. Sun, H. Deng, D. Li, Y. Wei, B. Lv, J. Yan, L. Kong, and
     Y. Zhong, “cosformer: Rethinking softmax in attention,” in The Tenth
     International Conference on Learning Representations, ICLR 2022,
     Virtual Event, April 25-29, 2022. OpenReview.net, 2022. [Online].
     Available: https://openreview.net/forum?id=Bl8CQrx2Up4
[31] S. Boucheron, G. Lugosi, and P. Massart, Concentration Inequalities:
     A Nonasymptotic Theory of Independence. Oxford University
     Press, 02 2013. [Online]. Available: https://doi.org/10.1093/acprof:
     oso/9780199535255.001.0001
[32] T. Salimans, J. Ho, X. Chen, S. Sidor, and I. Sutskever, “Evolution
     Strategies as a Scalable Alternative to Reinforcement Learning,”
     arXiv:1703.03864, 2017.
[33] H. Mania, A. Guy, and B. Recht, “Simple random search provides
     a competitive approach to reinforcement learning,” arXiv preprint
     arXiv:1803.07055, 2018.
[34] S. Abeyruwan, L. Graesser, D. B. D’Ambrosio, A. Singh, A. Shankar,
     A. Bewley, D. Jain, K. Choromanski, and P. R. Sanketi, “i-Sim2Real:
     Reinforcement learning of robotic policies in tight human-robot inter-
     action loops,” Conference on Robot Learning (CoRL), 2022.
[35] D. B. D’Ambrosio, N. Jaitly, V. Sindhwani, K. Oslund, P. Xu,
     N. Lazic, A. Shankar, T. Ding, J. Abelian, E. Coumans, G. Kouretas,
     T. Nguyen, J. Boyd, A. Iscen, R. Mahjourian, V. Vanhoucke,
     A. Bewley, Y. Kuang, M. Ahn, D. Jain, S. Kataoka, O. E. Cortes,
     P. Sermanet, C. Lynch, P. R. Sanketi, K. Choromanski, W. Gao,
     J. Kangaspunta, K. Reymann, G. Vesom, S. Q. Moore, A. Singh,
     S. W. Abeyruwan, and L. Graesser, “Robotic table tennis: A case
     study into a high speed learning system,” in Robotics: Science and
