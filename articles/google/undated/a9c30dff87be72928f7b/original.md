# Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Source: https://arxiv.org/pdf/1607.00215

## Page 1

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?


                                                                                      Ian Osband 1 2 Benjamin Van Roy 1


                                                                    Abstract                                mate of future value and selects the action with the greatest
                                                                                                            estimate. If a selected action is not near-optimal, the es-
                                                Computational results demonstrate that posterior
                                                                                                            timate must be overly optimistic, in which case the agent
                                                sampling for reinforcement learning (PSRL)




arXiv:1607.00215v3 [stat.ML] 13 Jun 2017
                                                                                                            learns from the experience. Efficiency relative to less so-
                                                dramatically outperforms existing algorithms
                                                                                                            phisticated exploration arises as the agent avoids actions
                                                driven by optimism, such as UCRL2. We pro-
                                                                                                            that can neither yield high value nor informative data.
                                                vide insight into the extent of this performance
                                                boost and the phenomenon that drives √it. We                An alternative approach, based on Thompson sampling
                                                leverage this insight to establish an Õ(H SAT )            (Thompson, 1933), involves sampling a statistically plau-
                                                Bayesian regret bound for PSRL in finite-horizon            sibly set of action values and selecting the maximizing
                                                episodic Markov decision processes. This im-                action. These values can be generated, for example, by
                                                proves upon the √  best previous Bayesian regret            sampling from the posterior distribution over MDPs and
                                                bound of Õ(HS AT ) for any reinforcement                   computing the state-action value function of the sampled
                                                learning algorithm. Our theoretical results are             MDP. This approach, originally proposed in Strens (2000),
                                                supported by extensive empirical evaluation.                is called posterior sampling for reinforcement learning
                                                                                                            (PSRL). Computational results from Osband et al. (2013)
                                                                                                            demonstrate that PSRL dramatically outperforms existing
                                           1. Introduction                                                  algorithms based on OFU. The primary aim of this paper is
                                                                                                            to provide insight into the extent of this performance boost
                                           We consider the reinforcement learning problem in which
                                                                                                            and the phenomenon that drives it.
                                           an agent interacts with a Markov decision process with the
                                           aim of maximizing expected cumulative reward (Burnetas           We show that, in Bayesian expectation and up to constant
                                           & Katehakis, 1997; Sutton & Barto, 1998). Key to per-            factors, PSRL matches the statistical efficiency of any stan-
                                           formance is how the agent balances between exploration           dard algorithm for OFU-RL. We highlight two key short-
                                           to acquire information of long-term benefit and exploita-        comings of existing state of the art algorithms for OFU
                                           tion to maximize expected near-term rewards. In princi-          (Jaksch et al., 2010) and demonstrate that PSRL does not
                                           ple, dynamic programming can be applied to compute the           suffer from these √ inefficiencies. We leverage this insight
                                           Bayes-optimal solution to this problem (Bellman & Kal-           to produce an Õ(H SAT ) bound for the Bayesian regret
                                           aba, 1959). However, this is computationally intractable         of PSRL in finite-horizon episodic Markov decision pro-
                                           for anything beyond the simplest of toy problems and di-         cesses where H is the horizon, S is the number of states,
                                           rect approximations can fail spectacularly poorly (Munos,        A is the number of actions and T is the time elapsed.
                                                                                                                                                              √ This
                                           2014). As such, researchers have proposed and analyzed a         improves upon the best previous bound of Õ(HS AT ) for
                                           number of heuristic reinforcement learning algorithms.           any RL algorithm.√We discuss why we believe PSRL sat-
                                                                                                            isfies a tighter Õ( HSAT ), though we have not proved
                                           The literature on efficient reinforcement learning offers sta-
                                                                                                            that. We complement our theory with computational exper-
                                           tistical efficiency guarantees for computationally tractable
                                                                                                            iments that highlight the issues we raise; empirical results
                                           algorithms. These provably efficient algorithms (Kearns
                                                                                                            match our theoretical predictions.
                                           & Singh, 2002; Brafman & Tennenholtz, 2002) predom-
                                           inantly address the exploration-exploitation trade-off via       More importantly, we highlights a tension in OFU RL be-
                                           optimism in the face of uncertainty (OFU): at any state, the     tween statistical efficiency and computational tractability.
                                           agent assigns to each action an optimistically biased esti-      We argue that any OFU algorithm that matches PSRL in
                                             1
                                                                                                            statistical efficiency would likely be computationally in-
                                               Stanford University, California, USA 2 Deepmind, London,     tractable. We provide proof of this claim in a restricted
                                           UK. Correspondence to: Ian Osband <ian.osband@gmail.com>.
                                                                                                            setting. Our key insight, and the potential benefits of ex-
                                           Proceedings of the 34 th International Conference on Machine     ploration guided by posterior sampling, are not restricted
                                           Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017       to the simple tabular MDPs we analyze.
                                           by the author(s).

## Page 2

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

2. Problem formulation                                          2.1. Relating performance guarantees
We consider the problem of learning to optimize a ran-          For the most part, the literature on efficient RL is sharply
dom finite-horizon MDP M ∗ =(S,A,R∗,P ∗,H,ρ) over re-           divided between the frequentist and Bayesian perspective
peated episodes of interaction, where S = {1, .., S} is         (Vlassis et al., 2012). By volume, most papers focus on
the state space, A = {1, .., A} is the action space, H is       minimax regret bounds that hold with high probability for
the horizon, and ρ is the initial state distribution. In each   any M ∗ ∈ M some class of MDPs (Jaksch et al., 2010).
time period h = 1, .., H within an episode, the agent ob-       Bounds on the BayesRegret are generally weaker analyt-
serves state sh ∈ S, selects action ah ∈ A, receives a          ical statements than minimax bounds on regret. A regret
reward rh ∼ R∗ (sh , ah ), and transitions to a new state       bound for any M ∗ ∈ M implies an identical bound on the
sh+1 ∼ P ∗ (sh , ah ). We note that this formulation, where     BayesReget for any φ with support on M. A partial con-
the unknown MDP M ∗ is treated as itself a random vari-         verse is available for M ∗ drawn with non-zero probability
able, is often called Bayesian reinforcement learning.          under φ, but does not hold in general (Osband et al., 2013).
A policy µ is a mapping from state s ∈ S and period h =         Another common notion of performance guarantee is given
1, .., H to action a ∈ A. For each MDP M and policy µ           by so-called “sample-complexity” or PAC analyses that
we define the state-action value function for each period h:    bound the number of -sub-optimal decisions taken by an
                                                              algorithm (Kakade, 2003; Dann & Brunskill,
                                                                                                     √       2015). In
                         H
                         X                                      general, optimal bounds on regret Õ( T ) imply optimal
  QM µ,h (s,a) := EM,µ
                          rM (sj ,aj ) sh = s,ah = a , (1)    bounds on sample complexity Õ(−2 ), whereas optimal
                       j=h
                                                                bounds on the sample complexity give only an Õ(T 2/3 )
                                                                bound on regret (Osband, 2016).
 where rM (s,a) = E[r|r ∼ RM (s,a)]. The subscript µ in-
dicates that actions over periods h + 1,...,H are selected      Our formulation focuses on the simple setting on finite
                                    M
according to the policy µ. Let Vµ,h   (s) := QM
                                              µ,h (s,µ(s,h)).
                                                                horizon MDPs, but there are several other problems of in-
                      M
We say a policy µ is optimal for the MDP M if                   terest in the literature. Common formulations include the
µM ∈ argmaxµ Vµ,h M
                     (s) for all s ∈ S and h = 1,...,H.         discounted setting1 and problems with infinite horizon un-
                                                                der some connectedness assumption (Bartlett & Tewari,
Let Ht denote the history of observations made prior            2009). This paper may contain insights that carry over to
to time t.      To highlight this time evolution within         these settings, but we leave that analysis to future work.
episodes, with some abuse of notation, we let skh = st for
t = (k − 1)H + h, so that skh is the state in period h of       Our analysis focuses upon Bayesian expected regret in fi-
episode k. We define Hkh analogously. An RL algorithm           nite horizon MDPs. We find this criterion amenable to (rel-
is a deterministic sequence {πk |k = 1,2,...} of functions,     atively) simple analysis and use it obtain actionable insight
each mapping Hk1 to a probability distribution πk (Hk1 )        to the design of practical algorithms. We absolutely do not
over policies, from which the agent samples a policy µk         “close the book” on the exploration/exploitation problem -
for the kth episode. We define the regret incurred by an RL     there remain many important open questions. Nonetheless,
algorithm π up to time T to be                                  our work may help to develop understanding within some
                                    dT /He
                                     X                          of the outstanding issues of statistical and computational
              Regret(T,π,M ∗ ) :=          ∆k ,          (2)    efficiency in RL. In particular, we shed some light on how
                                     k=1                        and why posterior sampling performs so much better than
                                                                existing algorithms for OFU-RL. Crucially, we believe that
where ∆k denotes regret over the kth episode, defined with      many of these insights extend beyond the stylized problem
respect to true MDP M ∗ by                                      of finite tabular MDPs and can help to guide the design of
                  X            ∗             ∗                  practical algorithms for generalization and exploration via
            ∆k :=   ρ(s)(VµM∗ ,1 (s) − VµMk ,1 (s))    (3)      randomized value functions (Osband, 2016).
                   S
              ∗
with µ∗ = µM . We note that the regret in (2) is random,        3. Posterior sampling as stochastic optimism
since it depends on the unknown MDP M ∗ , the learning
algorithm π and through the history Ht on the sampled           There is a well-known connection between posterior sam-
transitions and rewards. We define                              pling and optimistic algorithms (Russo & Van Roy, 2014).
                                                                In this section we highlight the similarity of these ap-
  BayesRegret(T,π,φ) := E[Regret(T,π,M ∗ ) | M ∗ ∼ φ], (4)
                                                                proaches. We argue that posterior sampling can be thought
as the Bayesian expected regret for M ∗ distributed accord-     of as a stochastically optimistic algorithm.
ing to the prior φ. We will assess and compare algorithm           1
                                                                       Discount γ = 1 − 1/H gives an effective horizon O(H).
performance in terms of the regret and BayesRegret.

## Page 3

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Before each episode, a typical OFU algorithm constructs           3.2. Anything OFU can do, PSRL can expect to do too
a confidence set to represent the range of MDPs that are
                                                                  In this section, we highlight the connection between poste-
statistically plausible given prior knowledge and observa-
                                                                  rior sampling and any optimistic algorithm in the spirit of
tions. Then, a policy is selected by maximizing value si-
                                                                  Section 3.1. Central to our analysis will be the following
multaneously over policies and MDPs in this set. The agent
                                                                  notion of stochastic optimism (Osband et al., 2014).
then follows this policy over the episode. It is interesting to
contrast this approach against PSRL where instead of max-         Definition 1 (Stochastic optimism).
imizing over a confidence set, PSRL samples a single sta-         Let X and Y be real-valued random variables with finite
tistically plausible MDP and selects a policy to maximize         expectation. We will say that X is stochastically optimistic
value for that MDP.                                               for Y if for any convex and increasing u : R → R:

Algorithm 1 OFU RL                                                                    E[u(X)] ≥ E[u(Y )].                    (5)
Input: confidence set constructor Φ
                                                                  We will write X <so Y for this relation.
 1: for episode k = 1,2,.. do
 2:   Construct confidence set Mk = Φ(Hk1 )                       This notion of optimism is dual to second order stochastic
                                       M
 3:   Compute µk ∈ argmaxµ,M ∈Mk Vµ,1                             dominance (Hadar & Russell, 1969), X <so Y if and only
 4:   for timestep h = 1,..,H do                                  if −Y <ssd −X. We say that PSRL is a stochastically opti-
 5:      take action akh = µk (skh ,h)                            mistic algorithm since the random imagined value function
 6:      update Hkh+1 = Hkh ∪ (skh ,akh ,rkh ,skh+1 )             VµMk ,1
                                                                       k
                                                                          is stochastically optimistic for the true optimal value
 7:   end for                                                                     ∗
                                                                  function VµM∗ ,1 conditioned upon any possible history Hk1
 8: end for
                                                                  (Russo & Van Roy, 2014). This observation leads us to a
                                                                  general relationship between PSRL and the BayesRegret of
Algorithm 2 PSRL                                                  any optimistic algorithm.
Input: prior distribution φ
                                                                  Theorem 1 (PSRL matches OFU-RL in BayesRegret).
 1: for episode k = 1,2,.. do                                     Let π opt be any optimistic algorithm for reinforcement
 2:   Sample MDP Mk ∼ φ(· | Hk1 )                                 learning in the style of Algorithm 1. If π opt satisfies re-
                                 Mk
 3:   Compute µk ∈ argmaxµ Vµ,1                                   gret bounds such that, for any M ∗ any T > 0 and any δ > 0
 4:   for timestep h = 1,..,H do                                  the regret is bounded with probability at least 1 − δ
 5:      take action akh = µk (skh ,h)
                                                                              Regret(T,π opt ,M ∗ ) ≤ f (S,A,H,T,δ).          (6)
 6:      update Hkh+1 = Hkh ∪ (skh ,akh ,rkh ,skh+1 )
 7:   end for                                                      Then, if φ is the distribution of the true MDP M ∗ and the
 8: end for                                                       proof of (6) follows Section 3.1, then for all T > 0

                                                                    BayesRegret(T,π PSRL ,φ) ≤ 2f (S,A,H,T,δ=T −1 ) + 2. (7)
3.1. The blueprint for OFU regret bounds
The general strategy for the analysis of optimistic algo-         Sketch proof. This result is established in Osband et al.
rithms follows a simple recipe (Strehl & Littman, 2005;           (2013) for the special case of π opt = π UCRL2 . We include
Szita & Szepesvári, 2010; Munos, 2014):                           this small sketch as a refresher and a guide for high level
                                                                  intuition. First, note that conditioned upon any data Hk1 ,
1. Design confidence sets (via concentration inequality)          the true MDP M ∗ and the sampled Mk are identically
   such that M ∗ ∈ Mk for all k with probability ≥ 1 − δ.         distributed. This means that E[∆opt |Hk1 ] ≤ 0 for all k.
2. Decompose the regret in each episode                           Therefore, to establish a bound upon the Bayesian regret
                                                                                                    PdT /He
              ∗        ∗          ∗                         ∗     of PSRL, we just need to bound k=1 E[∆conc      k  | Hk ].
   ∆k = VµM∗ ,1 − VµMk ,1 = VµM∗ ,1 − VµMk ,1
                                           k
                                              +VµMk ,1
                                                    k
                                                       − VµM,1
                            |       {z      } |        {z k }     We can use that M ∗ | Hk1 =D Mk | Hk1 again in step (1.)
                                   ∆opt
                                    k
                                                   ∆conc
                                                    k             from Section 3.1 to say that both M ∗ ,Mk lie within Mk
                                                                  for all k with probability at least 1 − 2δ via a union bound.
   where Mk is the imagined optimistic MDP.                       This means we can bound the concentration error in PSRL,
3. By step (1.) ∆opt
                 k ≤ 0 for all k with probability ≥ 1 − δ.                                    dT /He
                                                                                               X
4. Use concentration results with a pigeonhole argument           BayesRegret(T,π PSRL ,φ)≤            E[∆conc
                                                                                                          k    |M ∗ ,Mk ∈Mk ]+2δT
   over all possible trajectories {H11 ,H21 ,..} to bound,                                     k=1
   with probability at least 1 − δ,
                                                                   The final step follows from decomposing ∆conc    k     by
                        dT /He
                           X                                      adding and subtracting the imagined optimistic value Ṽk
   Regret(T,π,M ∗ )≤             ∆conc
                                  k    |M ∗ ∈Mk ≤f (S,A,H,T,δ).
                           k=1
                                                                  generated by π opt . Through an application of the triangle

## Page 4

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

inequality, ∆conck   ≤ |VµMk ,1
                             k
                                − Ṽk | + |Ṽk − Vµ∗k ,1 | we can
mirror step (4.) to bound the regret from concentration,
PdT /He
   k=1   E[∆conc
               k   | M ∗ ,Mk ∈ Mk ] ≤ 2f (S,A,H,T,δ).
This result (and proof strategy) was established in multi-
armed bandits by Russo & Van Roy (2014). We complete
the proof of Theorem 1 with the choice δ = T −1 and that
the regret is uniformly bounded by T .

Theorem 1 suggest that, according to Bayesian expected re-
                                                                           Figure 1. MDPs to illustrate the scaling with S.
gret, PSRL performs within a factor of 2 of any optimistic
algorithm whose analysis follows Section 3.1. This in-
cludes the algorithms UCRL2 (Jaksch et al., 2010), UCFH
(Dann & Brunskill, 2015), MORMAX (Szita & Szepesvári,
2010) and many more.
Importantly, and unlike existing OFU approaches, the al-
gorithm performance is separated from the analysis of the
confidence sets Mk . This means that PSRL even attains
the big O scaling of as-yet-undiscovered approaches to
OFU, all at a computational cost no greater than solving
a single known MDP - even if the matched OFU algorithm
π opt is computationally intractable.                                      Figure 2. MDPs to illustrate the scaling with H.


4. Some shortcomings of existing OFU-RL
In this section, we discuss how and why existing OFU al-
gorithms forgo the level of statistical efficiency enjoyed by
PSRL. At a high level, this lack of statistical efficiency
emerges from sub-optimal construction of the confidence
sets Mk . We present several insights that may prove cru-
cial to the design of improved algorithms for OFU. More
worryingly, we raise the question that perhaps the optimal
statistical confidence sets Mk would likely be computa-
tionally intractable. We argue that PSRL offers a compu-
tationally tractable approximation to this unknown “ideal”
optimistic algorithm.
Before we launch into a more mathematical argument it
is useful to take intuition from a simple estimation prob-
lem, without any decision making. Consider an MDP with              Figure 3. Union bounds give loose rectangular confidence sets.
A = 1,H = 2,S = 2N + 1 as described in Figure 1. Every
episode the agent transitions from s = 0 uniformly to s ∈
{1,..,2N } and receives a deterministic reward from {0,1}           these independent bounds form a rectangular√    confidence
depending upon this state. The simplicity of these exam-            set. The corners of this rectangle will be S misspecified
ples means even a naive monte-carlo
                                √     estimate of the value         to the underlying distribution, an ellipse, when combined
should concentrate 1/2 ± Õ(1/ n) after n episodes of in-           across S independent estimates (Figure 3).
teraction. Nonetheless, the confidence sets suggested by
                                                                    Several algorithms for OFU-RL do exist which address
state of the art OFU-RL algorithm UCRL (Jaksch et al.,
                                                                    this loose dependence upon S (Strehl et al., 2006; Szita
2010) become incredibly mis-calibrated as S grows.
                                                                    & Szepesvári, 2010). However, these algorithms depend
To see how this problem occurs, consider any algorithm for          upon a partitioning of data for future value, which leads
for model-based OFU-RL that builds up confidence sets for           to a poor dependence upon the horizon H or equivalently
                                                                                            1
each state and action independently, such as UCRL. Even             the effective horizon 1−γ   in discounted problems. We can
if the estimates are tight in each state and action, the result-    use a similar toy example from Figure 2 to understand
ing optimistic MDP, simultaneously optimistic across each           why combining independently optimistic estimates through
state and action, may be far too optimistic. Geometrically          time will contribute to a loose bound in H.

## Page 5

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

The natural question to ask is, “Why don’t we simply apply
these observations to design an optimistic algorithm which
is simultaneously efficient in S and H?”. The first imped-
iment is that designing such an algorithm requires some
new intricate concentration inequalities and analysis. Do-
ing this rigorously may be challenging, but we believe it
will be possible through a more careful application of ex-
isting tools to the insights we raise above. The bigger chal-
lenge is that, even if one were able to formally specify such
                                                                Figure 4. R known, P unknown, vary N in the MDP Figure 1.
an algorithm, the resulting algorithm may in general not be
computationally tractable.
A similar observation to this problem of optimistic opti-
mization has been shown in the setting of linear bandits
(Dani et al., 2008; Russo & Van Roy, 2014). In these works
they show that the problem of efficient optimization over
ellipsoidal confidence sets can be NP-hard. This means that
computationally tractable implementations of OFU have to
rely upon inefficient
               √      rectangular confidence sets that give
up a factor of D where D is the dimension of the underly-
ing problem. By contrast, Thompson sampling approaches          Figure 5. P known, R unknown, vary N in the MDP Figure 1.
remain computationally tractable (since they require solv-
ing only a single problem instance) and so do not suffer
from the loose confidence set construction. It remains an
open question whether such an algorithm can be designed
for finite MDPs. However, these previous results in the
simpler bandit setting H = 1 show that these problems with
OFU-RL cannot be overcome in general.

4.1. Computational illustration
In this section we present a simple series of computational         Figure 6. R,P unknown, vary H in the MDP Figure 2
results to demonstrate this looseness in both S and H.
We sample K = 1000 episodes of data from the MDP and
then examine the optimistic/sampled Q-values for UCRL2          5. Better optimism by sampling
and PSRL. We implement a version of UCRL2 optimized
for finite horizon MDPs and implement PSRL with a uni-          Until now, all analyses of PSRL have come via comparison
form Dirichlet prior over the initial dynamics P (0,1) =        to some existing algorithm for OFU-RL. Previous work,
(p1 ,..,p2N ) and a N (0,1) prior over rewards updating as if   in the spirit of Theorem 1, leveraged √ the existing analy-
rewards had N (0,1) noise. For both algorithms, if we say       sis for UCRL2 to establish an Õ(HS AT ) bound upon
that R or P are known then we mean that we use the true R       the Bayesian regret (Osband et al., 2013). In this section,
or P inside UCRL2 or PSRL. In each experiment, the es-          we present a new√ result that bounds the expected regret
timates guided by OFU become extremely mis-calibrated,          of PSRL Õ(H SAT ). We also include a conjecture that
while PSRL remains stable.                                      improved
                                                                   √      analysis could result in a Bayesian regret bound
                                                                Õ( HSAT ) for PSRL, and that this result would be unim-
The results of Figure 5 are particularly revealing. They        provable (Osband & Van Roy, 2016).
demonstrates the potential pitfalls of OFU-RL even when
the underlying transition dynamics entirely known. Sev-                          √
                                                                5.1. From S to       S
eral OFU algorithms have been proposed to remedy the
loose UCRL-style L1 concentration from transitions (Fil-        In this section we present a new analysis√  that improves the
ippi et al., 2010; Araya et al., 2012; Dann & Brunskill,        bound on the Bayesian regret from S to S. The proof of
2015) but none of these address the inefficiency from           this result is somewhat technical, but the essential argument
hyper-rectangular confidence sets. As expected, these loose     comes from the simple observation of the loose rectangular
confidence sets lead to extremely poor performance in           confidence sets from Section 4. The key to this analysis
terms of the regret. We push full results to Appendix C         is a technical lemma on Gaussian-Dirichlet concentration
along with comparison to several other OFU approaches.          (Osband & Van Roy, 2017).

## Page 6

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Theorem 2. Let M ∗ be the true MDP distributed accord-               Lemma 2 (Gaussian-Dirichlet dominance).
ing to prior φ with any independent Dirichlet prior over             For all fixed V ∈ [0,1]N , α ∈ [0,∞)N with αT 1 ≥ 2,
transitions. Then the regret for PSRL is bounded                     if X ∼ N (α> V /α> 1,1/α> 1) and Y = P T V for
                                        √                          P ∼ Dirichlet(α) then X <so Y .
       BayesRegret(T,π PSRL ,φ) = Õ H SAT .         (8)
                                                                     We can use Lemma 2 to establish a similar concentration
                                                                     bound on the error from sampling whP (x).
Our proof of Theorem 2 mirrors the standard OFU-
                                                                     Lemma 3 (Transition concentration). For any independent
RL analysis from Section 3.1. To condense our no-
                                                                     prior over rewards with r ∈ [0,1], additive sub-Gaussian
                                         k
tation we write xkh :=(skh ,akh ) and Vk,h  :=VµMk ,h
                                                   k
                                                      . Let
                                               ∗                     noise and an independent Dirichlet prior over transitions
the posterior mean of rewards r̂k (x):=E[r (x)|Hk1 ],
                                                                     at state-action pair xkh , then
transitions P̂k (x):=E[P ∗ (x)|Hk1 ] with respective devi-                                      s
ations from sampling noise wR (x):=rk (x)−r̂k (x) and                                                  2log(2/δ)
                                                                                  P
whP (x):=(Pk (x)−P̂k (x))T Vkh+1
                              k
                                 .                                             wh (xkh ) ≤ 2H                             (11)
                                                                                                   max(nk (xkh ) − 2,1)
We note that, conditional upon the data Hk1 the true
reward and transitions are independent of the rewards                with probability at least 1 − δ.
and transitions sampled by PSRL, so that E[r∗ (x)|Hk1 ] =
                                                                     Sketch proof. Our proof relies heavily upon some techni-
r̂k (x),E[P ∗ (x)|Hk1 ] = P̂k (x) for any x.        However,
                                                                     cal results from the note from Osband & Van Roy (2017).
E[wR (x)|Hk1 ] and E[whP (x)|Hk1 ] are generally non-zero,
since the agent chooses its policy to optimize its reward un-        We cannot apply Lemma 2 directly to wP , since the fu-
                                                                                   k
der Mk . We can rewrite the regret from concentration via            ture value Vkh+1  is itself be a random variable whose value
the Bellman operator (section 5.2 of Osband et al. (2013)),          depends on the sampled transition Pk (xkh ). However, al-
                                                                               k
        h
           k     ∗
                        i                                            though Vkh+1    can vary with Pk , the structure of the MDP
       E Vk1 −Vk1  |Hk1
                                                                     means that resultant wP (xkh ) is still no more optimistic
                                                                     than the most optimistic possible fixed V ∈ [0,H]S .
        h                                                        i
  =    E (rk −r∗ )(xk1 )+Pk (xk1 )T Vk2 k
                                          −P ∗ (xk1 )T Vk2
                                                         ∗
                                                           | Hk1
                                              T                   We begin this proof only for the simply family of MDPs
  =    E (rk −r∗ )(xk1 )+ Pk (xk1 )−P̂k (xk1 ) Vk2    k
                                                                     with S = 2, which we call M2 . We write p := Pk (xkh )(1)
                                                                    for the first component of the unknown transition at xkh
          h                               i
       + E Vk2 k
                 −Vk2∗
                        (s0 )|s0 ∼P ∗ (xk1 ) |Hk1                    and similarly p̂ := P̂k (xkh )(1). We can then bound the tran-
                                                                     sition concentration,
  =    ...
            PH                                                          |whP (xkh )|   =   |(Pk (xkh ) − P̂k (xkh ))T Vkh+1
                                                                                                                        k
                                                                                                                            |
                               ∗
  =    E     h=1 {r k (xk1 )−r̂ (xk1 )}                                                                  k           k
                                                                                       ≤   |(p − p̂)||(Vkh+1 (1) − Vkh+1 (2))|
                                                                                                            k           k
                                      T           
          PH                                k                                          ≤   |p − p̂| sup |(Vkh+1 (1) − Vkh+1 (2))|
       + h=1 Pk (xkh )−P̂k (xkh ) Vkh | Hk1                                                       Rk ,Pk
          hP
             H      R          PH       P
                                                      i                                ≤   |(p − p̂)|H                           (12)
  ≤    E     h=1 |w (xkh )|+     h=1 |wh (xkh )| | Hk1 .       (9)
                                                                      Lemma 2 now implies that for any α ∈ R+ with αT 1 ≥ 2,
We can bound the contribution from unknown rewards                   the random variables p ∼ Dirichlet(α) and X ∼ N (0,σ 2 =
wkR (xkh ) with a standard argument from earlier work                1/αT 1) are ordered,
(Buldygin & Kozachenko, 1980; Jaksch et al., 2010).                     X <so p − p̂ =⇒ |X|H <so |p − p̂|H <so |whP (xkh )|.
Lemma 1 (Sub-Gaussian tail bounds).                                                                                          (13)
Let x1 ,..,xn be independent samples from sub-Gaussian               We conclude the proof for M ∈ M2 through an application
random variables. Then, for any δ > 0                                of Lemma 1. To extend this argument to multiple states
                   n
                           r           !                             S > 2 we consider the marginal distribution of Pk over any
                1 X          2log(2/δ)
            P         xi ≥               ≤ δ.       (10)             subset of states, which is Beta distributed similar to (12).
                n i=1             n                                  We push the details to Appendix A.

The key piece of our new analysis will beP   to show that the        To complete the proof of Theorem 2 we combine Lemma 1
                                               H
contribution from the transition estimate h=1 |wP (xkh )|            with Lemma 3. We rescale δ ← δ/2SAT so that these con-
concentrates at a rate independent of S. At the root of              fidence sets hold at each R(s,a),P (s,a) via union bound
our argument is the notion of stochastic optimism (Osband,           with probability at least 1 − T1 ,
2016), which introduces a partial ordering over random                            hP                                      i
                                                                                      H  R                   P
variables. We make particular use of Lemma 2, that re-                          E     h=1 |w (xkh )| + |wh (xkh )| | Hk1
lates the concentration of a Dirichlet posterior with that of a                 PH                q
                                                                                                        2log(4SAT )
matched Gaussian distribution (Osband & Van Roy, 2017).                    ≤       h=1 2(H  +  1)    max(nk (xkh )−2,1) .  (14)

## Page 7

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?
                                                                                                                 √
We can now use (14) together with a pigeonhole principle         strongest lower bound with a correct proof is Ω( HSAT )
over the number of visits to each state and action:              (Jaksch et al., 2010). It remains an open question whether
     BayesRegret(T,π PSRL ,φ)                                    such a lower bound applies to Bayesian regret over the class
     PdT /He PH            q                                     of priors we analyze in Theorem 2.
                              2log(4SAT )
   ≤   k=1    h=1 2(H + 1)      nk (xkh ) + 2SA + 1
         p                                                       One particularly interesting aspect of Conjecture 1 is that
   ≤ 10H SAT log(4SAT ).                                         we can construct another algorithm that satisfies the proof
                                                                 of Theorem 2 but would not satisfy the argument for Con-
This completes the proof of Theorem 2.                           jecture 1 of Appendix B. We call this algorithm Gaussian
Prior work has designed similar OFU approaches that im-          PSRL, since it operates in a manner similar to PSRL but ac-
prove the learning scaling with S. MORMAX (Szita &               tually uses the Gaussian sampling we use for the analysis
Szepesvári, 2010) and delayed Q-learning (Strehl et al.,         of PSRL in its algorithm.
2006), in particular, come with sample complexity bounds
that are linear in S, and match lower bounds. But even in        Algorithm 3 Gaussian PSRL
terms of sample complexity, these algorithms are not neces-      Input: Posterior MAP estimates rk , P̂k , visit counts nk
sarily an improvement over UCRL2 or its variants (Dann &         Output: Random Qk,h (s,a)<so Q∗h (s,a) for all (s,a,h)
Brunskill, 2015). For clarity,
                           we compare these algorithms           1: Initialize Qk,H+1 (s,a)←0 for all (s,a)
in terms of T π () := min T | T1 BayesRegret(T,π,φ) ≤  .        2: for timestep h=H,H−1,..,1 do
                                                    PSRL          3: Vk,h+1 (s)←maxα Qk,h+1   (s,α)
    DelayQ       MORMAX               UCRL2                                                                      2
                                                                                                                    
     9            7                2 2      Theorem
                                                     2    2     4:   Sample wk (s,a,h)∼N 0, max(n(H+1)
                                                                                                    k (s,a)−2,1)
  Õ H 4SA      Õ H 2SA       Õ    H S A
                                         2       Õ H 2SA       5: Qk,h (s,a)←r k (s,a)+P̂k (s,a)T V +wk (s,a,h) ∀(s,a)
                                                                  6: end for
     Table 1. Learning times compared in terms of T π ().
                                        2
                                                                 Algorithm 3 presents the method for sampling random Q-
Theorem 1 implies T PSRL () = Õ( H 2SA ). MORMAX and          values according to Gaussian PSRL, the algorithm then
delayed Q-learning reduces the S-dependence of UCRL2,            follows these samples greedily for the duration of the
but this comes at the expense of worse dependence on H,          episode, similar to PSRL. Interestingly, we find that
                                                                                                                   √ our
and the resulting algorithms are not practical.                  experimental  evaluation is consistent with Õ(HS   AT ),
                                                                      √                 √
                 √                                               Õ(H SAT ) and Õ( HSAT ) for UCRL2, Gaussian
5.2. From H to H                                                 PSRL and PSRL respectively.
Recent analyses (Lattimore & Hutter, 2012; Dann & Brun-
skill, 2015) suggest√that simultaneously reducing the de-        5.3. An empirical investigation
pendence of H to H may be possible. They note that
                                                                 We now discuss a computational study designed to illus-
“local value variance” satisfies a Bellman equation. Intu-
                                                                 trate how learning times scale with S and H, and to em-
itively this captures that if we transition to a bad state V ≃
                                                                 pirically investigate Conjecture 1. The class of MDPs we
0, then we cannot transition anywhere much    PH worse dur-      consider involves a long chain of states with S = H = N
ing this episode. This relation means that h=1 whP (xkh )
                                                                 and with two actions: left and right. Each episode the agent
should
    √ behave more as if they were independent and grow           begins in state 1. The optimal policy is to head right at ev-
O( H), unlike our analysis which crudely upper bounds
                                                                 ery timestep, all other policies have zero expected reward.
them each in turn O(H). We present a sketch towards an
                                                                 Inefficient exploration strategies will take Ω(2N ) episodes
analysis of Conjecture 1 in Appendix B.
                                                                 to learn the optimal policy (Osband et al., 2014).
Conjecture 1. For any prior over rewards with r ∈ [0,1],
additive sub-Gaussian noise and any independent Dirichlet
prior over transitions, we conjecture that
                                     √      
    E Regret(T,π PSRL ,M ∗ ) = Õ
                              
                                         HSAT ,      (15)
                                                                 Figure 7. MDPs that highlight the need for efficient exploration.
and that this matches the lower bounds for any algorithm
up to logarithmic factors.                                       We evaluate several learning algorithms from ten random
                                                                 seeds and N = 2,..,100 for up to ten million episodes each.
The results of (Bartlett & Tewari, 2009) adapted √to finite      Our goal is to investigate their empirical performance and
horizon MDPs would suggest a lower bound Ω(H SAT )               scaling. We believe this is the first ever large scale empir-
on the minimax regret for any algorithm. However, the as-        ical investigation into the scaling properties of algorithms
sociated proof is incorrect (Osband & Van Roy, 2016). The        for efficient exploration.

## Page 8

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?
                                                       √
We highlight results for three algorithms with Õ( T )             Remarkably, these high level predictions match our empiri-
Bayesian regret bounds: UCRL2, Gaussian PSRL and                   cal results almost exactly, as we show in Figure 9. These re-
PSRL. We implement UCRL2 with confidence sets opti-                sults provide some support to Conjecture 1 and even, since
mized for finite horizon MDPs. For the Bayesian algo-              the spirit of these environments is similar example used
rithms we use a uniform Dirichlet prior for transitions and        in existing proofs, the ongoing questions of fundamental
N (0,1) prior for rewards. We view these priors as simple          lower bounds (Osband & Van Roy, 2016). Further, we note
ways to encode very little prior knowledge. Full details and       that every single seed of PSRL and Gaussian PSRL learned
a link to source code are available in Appendix D.                 the optimal policy for every single N . We believe that this
                                                                   suggests it may be possible to extend our Bayesian analy-
Figure 8 display the regret curves for these algorithms for
                                                                   sis to provide minimax regret bounds of the style in UCRL2
N ∈ {5,10,30,50}. As suggested by our analysis, PSRL
                                                                   for suitable choice of diffuse uninformative prior.
outperforms Gaussian PSRL which outperforms UCRL2.
These differences seems to scale with the length of the
chain N and that even for relatively small MDPs, PSRL
is many orders of magnitude more efficient than UCRL2.




                                                                   Figure 9. Empirical scaling matches our conjectured analysis.

                                                                   6. Conclusion
                                                                   PSRL is orders of magnitude more statistically efficient
                                                                   than UCRL and the same computational cost as solving a
                                                                   known MDP. We believe that analysts will be able to for-
                                                                   mally specify an OFU approach to RL whose statistical ef-
                                                                   ficiency matches PSRL. However, we argue that the result-
Figure 8. PSRL outperforms other methods by large margins.         ing confidence sets which address both the coupling over H
                                                                   and S may result in a computationally intractable optimiza-
We investigate the empirical scaling of these algorithms           tion problem. Posterior sampling offers a computationally
with respect to N . The results of Theorem 2 and Conjec-           tractable approach to statistically efficient exploration.
ture 1 only bound the Bayesian regret according to the prior
φ. The family of environments we consider in this exam-            We should stress that the finite tabular setting we analyze is
ple are decidedly not from this uniform distribution; in fact      not a reasonable model for most problems of interest. Due
they are chosen to be as difficult as possible. Nevertheless,      to the curse of dimensionality, RL in practical settings will
the results of Theorem 2 and Conjecture 1 provide remark-          require generalization between states and actions. The goal
ably good description for the behavior we observe.                 of this paper is not just to improve a mathematical bound
                                      n      PK                o   in a toy example (although we do also do that). Instead,
                                           1
Define learning time(π,N ) := min K | K         k=1 ∆k ≤ 0.1       we hope this simple setting can highlight some shortcom-
for the algorithm π on the MDP from √   Figure 7 with size N .     ings of existing approaches to “efficient RL” and provide
For any Bπ > 0, the regret bound Õ( Bπ T ) would imply            insight into why algorithms based on sampling may offer
log(learning time)(π,N ) = Bπ H × log(N ) + o(log(N )).            important advantages. We believe that these insights may
In the cases
        √     of Figure√7 with H = S = N  √ then the bounds        prove valuable as we move towards algorithms that solve
Õ(HS AT ), Õ(H SAT ) and Õ( HSAT ) would                        the problem we really care about: synthesizing efficient ex-
suggest a slope Bπ of 5,4 and 3 respectively.                      ploration with powerful generalization.

## Page 9

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Acknowledgements                                               Filippi, Sarah, Cappé, Olivier, and Garivier, Aurélien. Op-
                                                                  timism in reinforcement learning and kullback-leibler di-
This work was generously supported by DeepMind, a re-             vergence. In Communication, Control, and Computing
search grant from Boeing, a Marketing Research Award              (Allerton), 2010 48th Annual Allerton Conference on,
from Adobe, and a Stanford Graduate Fellowship, cour-             pp. 115–122. IEEE, 2010.
tesy of PACCAR. The authors would like to thank Daniel
Russo for many hours of discussion and insight leading to      Fonteneau, Raphaël, Korda, Nathan, and Munos, Rémi.
this research, Shipra Agrawal and Tor Lattimore for point-       An optimistic posterior sampling strategy for Bayesian
ing out several flaws in some early proof steps, anonymous       reinforcement learning. In NIPS 2013 Workshop on
reviewers for their helpful comments and many more col-          Bayesian Optimization (BayesOpt2013), 2013.
leagues at DeepMind including Remi Munos, Mohammad
Azar and more for inspirational conversations.                 Gopalan, Aditya and Mannor, Shie. Thompson sampling
                                                                 for learning parameterized Markov decision processes.
                                                                 arXiv preprint arXiv:1406.7498, 2014.
References
Araya, Mauricio, Buffet, Olivier, and Thomas, Vincent.         Hadar, Josef and Russell, William R. Rules for ordering
  Near-optimal brl using optimistic local transitions. arXiv     uncertain prospects. The American Economic Review,
  preprint arXiv:1206.4613, 2012.                                pp. 25–34, 1969.

Asmuth, John, Li, Lihong, Littman, Michael L, Nouri, Ali,      Jaksch, Thomas, Ortner, Ronald, and Auer, Peter. Near-
  and Wingate, David. A Bayesian sampling approach to            optimal regret bounds for reinforcement learning. Jour-
  exploration in reinforcement learning. In Proceedings of       nal of Machine Learning Research, 11:1563–1600,
  the Twenty-Fifth Conference on Uncertainty in Artificial       2010.
  Intelligence, pp. 19–26. AUAI Press, 2009.
                                                               Kakade, Sham. On the Sample Complexity of Reinforce-
Bartlett, Peter L. and Tewari, Ambuj. REGAL: A regu-             ment Learning. PhD thesis, University College London,
  larization based algorithm for reinforcement learning in       2003.
  weakly communicating MDPs. In Proceedings of the
                                                               Kearns, Michael J. and Singh, Satinder P. Near-optimal
  25th Conference on Uncertainty in Artificial Intelligence
                                                                 reinforcement learning in polynomial time. Machine
  (UAI2009), pp. 35–42, June 2009.
                                                                 Learning, 49(2-3):209–232, 2002.
Bellman, Richard and Kalaba, Robert. On adaptive control       Kolter, J Zico and Ng, Andrew Y. Near-Bayesian explo-
  processes. IRE Transactions on Automatic Control, 4(2):        ration in polynomial time. In Proceedings of the 26th
  1–9, 1959.                                                     Annual International Conference on Machine Learning,
                                                                 pp. 513–520. ACM, 2009.
Brafman, Ronen I. and Tennenholtz, Moshe. R-max - a
  general polynomial time algorithm for near-optimal re-       Lattimore, Tor and Hutter, Marcus. PAC bounds for dis-
  inforcement learning. Journal of Machine Learning Re-          counted MDPs. In Algorithmic learning theory, pp. 320–
  search, 3:213–231, 2002.                                       334. Springer, 2012.
Buldygin, Valerii V and Kozachenko, Yu V. Sub-gaussian         Munos, Rémi. From bandits to monte-carlo tree search:
  random variables. Ukrainian Mathematical Journal, 32          The optimistic principle applied to optimization and
  (6):483–489, 1980.                                            planning. 2014.
Burnetas, Apostolos N and Katehakis, Michael N. Optimal        Osband, Ian. Deep Exploration via Randomized Value
  adaptive policies for Markov decision processes. Math-         Functions. PhD thesis, Stanford, 2016.
  ematics of Operations Research, 22(1):222–255, 1997.
                                                               Osband, Ian and Van Roy, Benjamin. Model-based rein-
Dani, Varsha, Hayes, Thomas P., and Kakade, Sham M.              forcement learning and the eluder dimension. In Ad-
  Stochastic linear optimization under bandit feedback. In       vances in Neural Information Processing Systems, pp.
  COLT, pp. 355–366, 2008.                                       1466–1474, 2014a.

Dann, Christoph and Brunskill, Emma. Sample complex-           Osband, Ian and Van Roy, Benjamin. Near-optimal rein-
  ity of episodic fixed-horizon reinforcement learning. In       forcement learning in factored MDPs. In Advances in
  Advances in Neural Information Processing Systems, pp.         Neural Information Processing Systems, pp. 604–612,
  TBA, 2015.                                                     2014b.

## Page 10

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Osband, Ian and Van Roy, Benjamin. On lower bounds
  for regret in reinforcement learning. arXiv preprint
  arXiv:1608.02732, 2016.
Osband, Ian and Van Roy, Benjamin. Gaussian-dirichlet
  posterior dominance in sequential learning.  arXiv
  preprint arXiv:1702.04126, 2017.

Osband, Ian, Russo, Daniel, and Van Roy, Benjamin.
  (More) efficient reinforcement learning via posterior
  sampling. In NIPS, pp. 3003–3011. Curran Associates,
  Inc., 2013.
Osband, Ian, Van Roy, Benjamin, and Wen, Zheng. Gen-
  eralization and exploration via randomized value func-
  tions. arXiv preprint arXiv:1402.0635, 2014.
Russo, Daniel and Van Roy, Benjamin. Learning to opti-
  mize via posterior sampling. Mathematics of Operations
  Research, 39(4):1221–1243, 2014.

Strehl, Alexander L and Littman, Michael L. A theoretical
  analysis of model-based interval estimation. In Proceed-
  ings of the 22nd international conference on Machine
  learning, pp. 856–863. ACM, 2005.
Strehl, Alexander L., Li, Lihong, Wiewiora, Eric, Lang-
  ford, John, and Littman, Michael L. PAC model-free
  reinforcement learning. In ICML, pp. 881–888, 2006.
Strens, Malcolm J. A. A Bayesian framework for reinforce-
  ment learning. In ICML, pp. 943–950, 2000.

Sutton, Richard and Barto, Andrew. Reinforcement Learn-
  ing: An Introduction. MIT Press, March 1998.
Szita, István and Szepesvári, Csaba. Model-based rein-
  forcement learning with nearly tight exploration com-
  plexity bounds. In Proceedings of the 27th International
  Conference on Machine Learning (ICML-10), pp. 1031–
  1038, 2010.
Thompson, W.R. On the likelihood that one unknown prob-
  ability exceeds another in view of the evidence of two
  samples. Biometrika, 25(3/4):285–294, 1933.

Vlassis, Nikos, Ghavamzadeh, Mohammad, Mannor, Shie,
  and Poupart, Pascal. Bayesian reinforcement learning. In
  Reinforcement Learning, pp. 359–386. Springer, 2012.

## Page 11

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

                                                   APPENDICES
A. Proof of Lemma 3
This section centers around the proof of Lemma 3, which we reproduce below for completeness. In the main paper we
present a simple sketch for the special case of S = 2. We now extend this argument to general MDPs with S > 2. The main
strategy for this proof is to proceed via an inductive argument and consider the contribution of each component of Pk in
turn. We will see that, for any choice of component, the resultant random variable is dominated by a matched Gaussian
random variable just as in (12).
Lemma 3 (Transition concentration). For any independent prior over rewards with r ∈ [0,1], additive sub-Gaussian noise
and an independent Dirichlet prior over transitions at state-action pair xkh , then
                                                         s
                                                                  2log(2/δ)
                                         whP (xkh ) ≤ 2H                                                          (11)
                                                            max(nk (xkh ) − 2,1)

with probability at least 1 − δ.

Our analysis of Lemma 3 will rely heavily upon the technical analysis of Osband & Van Roy (2017). We first reproduce
Lemma 2 from Osband & Van Roy (2017) in terms of stochastic optimism, rather than second order stochastic dominance.
Lemma 4 (Beta vs Dirichlet dominance).
Let X = P > v for the random variable P ∼ Dirichlet(α) and constants v ∈ RS and α ∈ RS+ . Without loss of generality,
                                    Ps                                        Pd
assume v1 ≤ v2 ≤ ··· ≤ vS . Let α̃ = i=1 αi (vi − v1 )/(vd − v1 ) and β̃ = i=1 αi (vd − vi )/(vd − v1 ). Then, there exists a
random variable P̃ ∼ Beta(α̃, β̃) such that, for X̃ = P̃ vd + (1 − P̃ )v1 , E[X̃|X] = X and X̃ <so X.
                                                                                                  Pd
Proof. Let γi = Gamma(α,1) be independent and identically distributed and let γ = i=1 γi , so that P ≡D γ/γ. Let
αi0 = αi (vi − v1 )/(vd − v1 ) and αi1 = αi (vd − vi )/(vd − v1 ) so that α = α0 + α1 . Define independent random variables
γ 0 ∼ Gamma(αi0 ,1) and γ 1 ∼ Gamma(αi1 ,1) so that γ ≡D γ 0 + γ 1 .
                                                                                                                 Pd
Take γ 0 and γ 1 to be independent, and couple these variables with γ so that γ = γ 0 + γ 1 . Note that β̃ = i=1 αi0 and
     Pd                      d                  d
α̃ = i=1 αi1 . Let γ 0 = i=1 γi0 and γ 1 = i=1 γi1 , so that 1 − P̃ ≡D γ 0 /γ and P̃ ≡D γ 1 /γ. Couple these variables so that
                         P                   P
           0              1
1 − P̃ = γ /γ and P̃ = γ /γ. We can now say,

                                                                         v1 γ 0 v d γ 1
                                                                                          
                       E[X̃|X] = E[(1 − P̃ )v1 + P̃ vd |X] = E                 +        X
                                                                            γ      γ
                                               v1 γ 0 + vd γ 1                   v1 E[γ 0 |γ] + vd E[γ 1 |γ]
                                                                                                          
                                  = E E                         γ,X X = E                                    X
                                                      γ                                       γ
                                         " P                                               #
                                                 d                   Pd
                                           v1 i=1 E[γi0 |γi ] + vd i=1 xp[γi1 |γi ]
                                  = E                                                   X
                                                                 γ
                                         " P                                             #
                                                 d                   Pd
                                  (a)      v1 i=1 γi αi0 /αi + vd i=1 γi αi1 /αi
                                  = E                                                  X
                                                                 γ
                                         " P                                                   #
                                                 d                      Pd
                                           v1 i=1 γi (vi − v1 ) + vd i=1 γi (vd − vi )
                                  = E                                                        X
                                                               γ(vd − v1 )
                                         "P                 #      " d          #
                                              d
                                              i=1 γi vi
                                                                    X
                                  = E                    X =E           pi vi X = X,
                                                γ                   i=1


where (a) follows from elementary properties of Gamma distribution (Osband & Van Roy, 2017). Therefore, X̃ is a
mean-preserving spread of X and so by definition of stochastic optimism X̃ <so X.

## Page 12

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

Next, consider any fixed Pk (xkh ) and let Rk and Pk (x 6= xkh ) vary in any arbitrary way to maximize the variation from
transition wkP (xkh ) = (Pk (xkh ) − P̂ (xkh ))T Vkh+1
                                                   k                                               k
                                                       through their effects on the future value Vkh+1 ∈ [0,H]S . We can then
                                                                                                   S
upper bound the deviation from transitions by the deviation under the worst possible v ∈ [0,H] .


                whP (xkh ) ≤        max       (Pk (xkh ) − P̂k (xkh ))T Vkh+1
                                                                          k
                                                                              ≤ max (Pk (xkh ) − P̂k (xkh ))T v.         (16)
                               Rk ,Pk (x6=xkh )                               v∈[0,H]S



We can then apply Lemma 4 to (16): for any possible value of v ∈ [0,H]S there is a matched Beta random variable that
                               P
              optimistic for wh (xkh ). This means that we can then apply Lemma 2 to show that there is a matched
is stochastically
          2
X ∼ 0, αHT 1 <so whP (xkh ). To complete the proof of Lemma 3 we apply the Gaussian tail concentration Lemma 1.

                    √
B. Conjecture of Õ( HSAT ) bounds
                                                                               PH     P
The key remaining loose piece of our analysis concerns the
                                                        q summation              h=1 wh (xkh ).   Our current proof of
                                                                                                                    q Theorem
                                                                      H                                              H
2 bounds each whP (xkh ) independently.  Each term is Õ(          nk (xkh ) ) and we bound the resulting sum Õ(Hnk (xkh ) ).
However, this approach is very loose and pre-supposes that each timestep could be maximally bad during a single episode.
To repeat our geometric intuition, we have assumed a worst-case hyper-rectangle
                                                                            √      over all timesteps H when the actual
geometry should be an ellipse. We therefore suffer an additional term of Õ( H) in exactly the style of Figure 3.
In fact, it is not even possible to sequentially get the “worst-case” transitions O(H) at each and every timestep during an
episode, since once your sample gets one such transition then there will be no more √future value to deplete. Rather than just
being independent per timestep, which would be enough for us to end up with an Õ( H) saving, they actually have some
kind of anti-correlation property through the law of total variance. A very similar observation is used by recent analyses in
the sample complexity setting (Lattimore & Hutter, 2012) and also finite horizon MDPs (Dann & Brunskill, 2015). This
seems to suggest that it should be √  possible to √
                                                 combine the insights of Lemma 3 with, for example, Lemma 4 of (Dann &
Brunskill, 2015) to remove both the S and the H from our bounds to prove Conjecture 1.
We note that this informal argument would not apply Gaussian PSRL, since it generates wP from some Gaussian posterior
which does not satisfy the Bellman operators. Therefore, we should be able to find some evidence for this conjecture if we
find domains where UCRL, Gaussian PSRL and PSRL all demonstrate their (unique) predicted scalings. We present some
evidence of this effect in Section 5.3 and find that that our empirical results are consistent with this conjecture.

C. Estimation experiments
In this section we expand upon the simple examples given by Section 4.1 to a full decision problem with two actions. We
define an MDP similar to Figures 1 and 2 but now with two actions. The first action is identical to Figure 1, but the second
action modifies the transition probabilities to favor the rewarding states with probability 0.6/N and assigning only 0.4/N
to the non-rewarding states.
We now investigate the regret of several learning algorithms which we adapt to this setting. These algorithms are based
upon BEB (Kolter & Ng, 2009), BOLT (Araya et al., 2012), -greedy with  = 0.1, Gaussian PSRL (see Algorithm 3),
Optimistic PSRL (which takes K = 10 samples and takes the maximum over sampled Q-values similar to BOSS (Asmuth
et al., 2009)), PSRL (Strens, 2000), UCFH (Dann & Brunskill, 2015) and UCRL2 (Jaksch et al., 2010). We link to the full
code for implementation in Appendix D.
We see that the loose estimates in OFU algorithms from Figures 4 and 5 lead to bad performance in a decision problem.
This poor scaling with the number of successor states N occurs when either the rewards or the transition function is
unknown. We note that in stochastic environments the PAC-Bayes algorithm BOLT, which relies upon optimistic fake
prior data, can sometimes concentrate too quickly and so incur the maximum linear regret. In general, although BOLT is
PAC-Bayes, it concentrates too fast to be PAC-MDP just like BEB (Kolter & Ng, 2009).
In Figure 12 we see a similar effect as we increase the episode length H. We note the second order UCFH modification
improves upon UCRL2’s miscalibration with H, as is reflected in their bounds (Dann & Brunskill, 2015). We note that
both BEB and BOLT scale poorly with the horizon H.

## Page 13

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?




                          Figure 10. Known rewards R and unknown transitions P , similar to Figure 4.




                          Figure 11. Unknown rewards R and known transitions P , similar to Figure 5.




                              Figure 12. Unknown rewards R and transitions P , similar to Figure 6.


D. Chain experiments
All of the code and experiments used in this paper are available in full on github. As per the review request we have removed
the link to this code, but instead include an anonymized excerpt of the some of the code in our submission file. We hope
that researchers will find this simple codebase useful for quickly prototyping and experimenting in tabular reinforcement
learning simulations.

## Page 14

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

In addition to the results already presented we also investigate the scaling of similar Bayesian learning algorithms BEB
(Kolter & Ng, 2009) and BOLT (Araya et al., 2012). We see that neither algorithms scale as gracefully as PSRL, although
BOLT comes close. However, as observed in Appendix C, BOLT can perform poorly in highly stochastic environments.
BOLT also requires S-times more computational cost than PSRL or BEB. We include these algorithms in Figure 13.




                                        Figure 13. Scaling of more learning algorithms.


D.1. Rescaling confidence sets
It is well known that provably-efficient OFU algorithms can perform poorly in practice. In response to this observation,
many practitioners suggest rescaling confidence sets to obtain better empirical performance (Szita & Szepesvári, 2010;
Araya et al., 2012; Kolter & Ng, 2009). In Figure 14 we present the performance of several algorithms with confidence sets
rescaled ∈ {0.01,0.03,0.1,0.3,1}. We can see that rescaling for tighter confidence sets can sometimes give better empirical
performance. However, it does not change the fundamental scaling of the algorithm. Also, for aggressive scalings some
seeds may not converge at all.




                             Figure 14. Rescaled proposed algorithms for more aggressive learning.

## Page 15

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

D.2. Prior sensitivities
We ran all of our Bayesian algorithms with uninformative independent priors for rewards and transitions. For rewards, we
use r(s,a) ∼ N (0,1) and updated as if the observed noise were Gaussian with precision τ = σ12 = 1. For transitions, we use
a uniform Dirichlet prior P (s,a) ∼ Dirchlet(α). In Figures 15 and 16 we examine the performance of Gaussian PSRL and
PSRL on a chain of length N = 10 as we vary τ and α = α0 1.




                                        Figure 15. Prior sensitivity in Gaussian PSRL.




                                            Figure 16. Prior sensitivity in PSRL.

We find that both of the algorithms are extremely robust over several orders of magnitude. Only large values of τ (which
means that the agent updates it reward prior too quickly) caused problems for some seeds in this environment. Developing
a more clear frequentist analysis of these Bayesian algorithms is a direction for important future research.

D.3. Optimistic posterior sampling
We compare our implementation of PSRL with a similar optimistic variant which samples K ≥ 1 samples from the posterior
and forms the optimistic Q-value over the envelope of sampled Q-values. This algorithm is sometimes called “optimistic
posterior sampling” (Fonteneau et al., 2013). We experiment with this algorithm over several values of K but find that the
resultant algorithm performs very similarly to PSRL, but at an increased computational cost. We display this effect over
several magnitudes of K in Figures 17 and 18.

## Page 16

Why is Posterior Sampling Better than Optimism for Reinforcement Learning?




                             Figure 17. PSRL with multiple samples is almost indistinguishable.




                             Figure 18. PSRL with multiple samples is almost indistinguishable.


This algorithm “Optimistic PSRL” is spiritually very similar to BOSS (Asmuth et al., 2009) and previous work had sug-
gested that K > 1 could lead to improved performance. We believe that an important difference is that PSRL, unlike
Thompson sampling, should not resample every timestep but previous implementations had compared to this faulty bench-
mark (Fonteneau et al., 2013).
