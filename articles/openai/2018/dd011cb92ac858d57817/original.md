# Equivalence Between Policy Gradients and Soft Q-Learning

Source: https://arxiv.org/pdf/1704.06440

## Page 1

Equivalence Between Policy Gradients and Soft Q-Learning
                                                                  John Schulman1 , Xi Chen1,2 , and Pieter Abbeel1,2
                                                                            1              2
                                                                                OpenAI         UC Berkeley, EECS Dept.
                                                                                 {joschu, peter, pieter}@openai.com

                                                                                               Abstract
                                                  Two of the leading approaches for model-free reinforcement learning are policy gradient methods
                                              and Q-learning methods. Q-learning methods can be effective and sample-efficient when they work,
                                              however, it is not well-understood why they work, since empirically, the Q-values they estimate are very
                                              inaccurate. A partial explanation may be that Q-learning methods are secretly implementing policy
                                              gradient updates: we show that there is a precise equivalence between Q-learning and policy gradient




arXiv:1704.06440v4 [cs.LG] 14 Oct 2018
                                              methods in the setting of entropy-regularized reinforcement learning, that “soft” (entropy-regularized)
                                              Q-learning is exactly equivalent to a policy gradient method. We also point out a connection between
                                              Q-learning methods and natural policy gradient methods.
                                                  Experimentally, we explore the entropy-regularized versions of Q-learning and policy gradients, and
                                              we find them to perform as well as (or slightly better than) the standard variants on the Atari benchmark.
                                              We also show that the equivalence holds in practical settings by constructing a Q-learning method that
                                              closely matches the learning dynamics of A3C without using a target network or -greedy exploration
                                              schedule.


                                         1    Introduction
                                         Policy gradient methods (PG) and Q-learning (QL) methods perform updates that are qualitatively similar.
                                         In both cases, if the return following an action at is high, then that action is reinforced: in policy gradient
                                         methods, the probability π(at | st ) is increased; whereas in Q-learning methods, the Q-value Q(st , at ) is
                                         increased. The connection becomes closer when we add entropy regularization to these algorithms. With
                                         an entropy cost added to the returns, the optimal policy has the form π(a | s) ∝ exp(Q(s, a)); hence policy
                                         gradient methods solve for the optimal Q-function, up to an additive constant (Ziebart [2010]). O’Donoghue
                                         et al. [2016] also discuss the connection between the fixed points and updates of PG and QL methods, though
                                         the discussion of fixed points is restricted to the tabular setting, and the discussion comparing updates is
                                         informal and shows an approximate equivalence. Going beyond past work, this paper shows that under
                                         appropriate conditions, the gradient of the loss function used in n-step Q-learning is equal to the gradient
                                         of the loss used in an n-step policy gradient method, including a squared-error term on the value function.
                                         Altogether, the update matches what is typically done in “actor-critic” policy gradient methods such as
                                         A3C, which explains why Mnih et al. [2016] obtained qualitatively similar results from policy gradients and
                                         n-step Q-learning.
                                             Section 2 uses the bandit setting to provide the reader with a simplified version of our main calculation.
                                         (The main calculation applies to the MDP setting.) Section 3 discusses the entropy-regularized formulation
                                         of RL, which is not original to this work, but is included for the reader’s convenience. Section 4 shows that
                                         the soft Q-learning loss gradient can be interpreted as a policy gradient term plus a baseline-error-gradient
                                         term, corresponding to policy gradient instantiations such as A3C [Mnih et al., 2016]. Section 5 draws
                                         a connection between QL methods that use batch updates or replay-buffers, and natural policy gradient
                                         methods.
                                             Some previous work on entropy regularized reinforcement learning (e.g., O’Donoghue et al. [2016],
                                         Nachum et al. [2017]) uses entropy bonuses, whereas we use a penalty on Kullback-Leibler (KL) diver-
                                         gence, which is a bit more general. However, in the text, we often refer to “entropy” terms; this refers to
                                         “relative entropy”, i.e., the KL divergence.


                                         2    Bandit Setting
                                         Let’s consider a bandit problem with a discrete or continuous action space: at each timestep the agent
                                         chooses an action a, and the reward r is sampled according to P (r | a), where P is unknown to the agent. Let


                                                                                                   1

## Page 2

r̄(a) = E [r | a], and let π denote a policy, where
                                                P π(a) is the probability
                                                               R          of action a. Then, the expected per-
timestep reward of the policy π is Ea∼π [r] = a π(a)r̄(a) or da π(a)r̄(a). Let’s suppose we are maximizing
η(π), an entropy-regularized version of this objective:

                                       η(π) = Ea∼π,r [r] − τ DKL [π k π]                                   (1)

where π is some “reference” policy, τ is a “temperature” parameter, and DKL is the Kullback-Leibler
divergence. Note that the temperature τ can be eliminated by rescaling the rewards. However, we will
leave it so that our calculations are checkable through dimensional analysis, and to make the temperature-
dependence more explicit.
    First, let us calculate the policy π that maximizes η. We claim that η(π) is maximized by πr̄B , defined as

                              πr̄B (a) = π(a) exp(r̄(a)/τ )/ Ea0 ∼π [exp(r̄(a0 )/τ )] .                    (2)
                                                             |         {z           }
                                                               normalizing constant


To derive this, consider the KL divergence between π and πr̄B :

                 DKL π πr̄B = Ea∼π log π(a) − log πr̄B (a)
                                                       
                                                                                                           (3)
                               = Ea∼π [log π(a) − log π(a) − r̄(a)/τ + log Ea∼π [exp(r̄(a)/τ )]]           (4)
                               = DKL [π k π] − Ea∼π [r̄(a)/τ ] + log Ea∼π [exp(r̄(a)/τ )]                  (5)

Rearranging and multiplying by τ ,

                                                                                            πr̄B
                                                                                                  
                  Ea∼π [r̄(a)] − τ DKL [π k π] = τ log Ea∼π [exp(r̄(a)/τ )] − τ DKL π                      (6)

Clearly the left-hand side is maximized (with respect to π) when      the KL term on the right-hand side is
minimized (as the other term does not depend on π), and DKL π πr̄B is minimized at π = πr̄B .
                                                                 

    The preceding calculation gives us the optimal policy when r̄ is known, but in the entropy-regularized
bandit problem, it is initially unknown, and the agent learns about it by sampling. There are two approaches
for solving the entropy-regularized bandit problem:
  1. A direct, policy-based approach, where we incrementally update the agent’s policy π based on stochastic
     gradient ascent on η.
  2. An indirect, value-based approach, where we learn an action-value function qθ that estimates and
     approximates r̄, and we define π based on our current estimate of qθ .
For the policy-based approach, we can obtain unbiased estimates the gradient of η. For a parameterized
policy πθ , the gradient is given by

                           ∇θ η(πθ ) = Ea∼πθ ,r [∇θ log πθ (a)r − τ ∇θ DKL [πθ k π]] .                     (7)

We can obtain an unbiased gradient estimate using a single sample (a, r).
  In the indirect, value-based approach approach, it is natural to use a squared-error loss:
                                                        h               i
                                                                      2
                                     Lπ (θ) := 12 Ea∼π,r (qθ (a) − r)                                      (8)

Taking the gradient of this loss, with respect to the parameters of qθ , we get

                                   ∇θ Lπ (θ) = Ea∼π,r [∇θ qθ (a)(qθ (a) − r)]                              (9)

Soon, we will calculate the relationship between this loss gradient and the policy gradient from Equation (7).
   In the indirect, value-based approach, a natural choice for policy π is the one that would be optimal if
qθ = r̄. Let’s denote this policy, called the Boltzmann policy, by πqBθ , where

                             πqBθ (a) = π(a) exp(qθ (a)/τ )/Ea0 ∼π [exp(qθ (a0 )/τ )] .                   (10)


                                                         2

## Page 3

It will be convenient to introduce a bit of notation for the normalizing factor; namely, we define the scalar
                                            vθ = τ log Ea∼π [exp(qθ (a))/τ ]                               (11)
Then the Boltzmann policy can be written as
                                        πqBθ (a) = π(a) exp((qθ (a) − vθ )/τ ).                            (12)
Note that the term τ log Ea∼π [exp(r̄(a)/τ )], appeared earlier in Equation (6)). Repeating the calculation
from Equation (2) through Equation (6), but with qθ instead of r̄,
                                  vθ = Ea∼πqB [qθ (a)] − τ DKL πqBθ π .
                                                                      
                                                                                                       (13)
                                                   θ


Hence, vθ is an estimate of η(πqBθ ), plugging in qθ for r̄.
   Now we shall show the connection between the gradient of the squared-error loss (Equation (9)) and the
policy gradient (Equation (7)). Rearranging Equation (12), we can write qθ in terms of vθ and the Boltzmann
policy πqBθ :
                                                            B 
                                                            πq (a)
                                        qθ (a) = vθ + τ log π(a)
                                                              θ
                                                                                                        (14)

Let’s substitute this expression for qθ into the squared-error loss gradient (Equation (9)).
           ∇θ Lπ (qθ ) = Ea∼π,r [∇θ qθ (a)(qθ (a) − r)]                                                    (15)
                                      B                   B        
                                         πq (a)                  πq (a)
           = Ea∼π,r ∇θ vθ + τ log π(a)     θ
                                                     vθ + τ log π(a)
                                                                   θ
                                                                        −r                                 (16)
                                                  B                            B       
                                                      πq (a)                         πq (a)
           = Ea∼π,r τ ∇θ log πqBθ (a) vθ + τ log π(a)   θ
                                                              − r + ∇θ vθ vθ + τ log π(a)
                                                                                       θ
                                                                                            −r             (17)

Note that we have not yet decided on a sampling distribution π. Henceforth, we’ll assume actions were
sampled by π = πqBθ . Also, note the derivative of the KL-divergence:
                                   Z                B 
                   B                    B          πq (a)
          ∇θ DKL πqθ π = ∇θ da πqθ (a) log π(a)         θ
                                                                                                 (18)
                                Z               B                             
                                                      πq (a)
                              = da ∇θ πqBθ (a) log π(a)   θ
                                                               + πqBθ (a) πB1(a)                 (19)
                                                                           qθ
                                                                                   Z
                                      moving gradient inside and using identity da ∇θ πqBθ (a)=0
                                Z                              B 
                                                                 πq (a)
                              = da πqBθ (a)∇θ log πqBθ (a) log π(a)θ
                                                                                                 (20)
                                                            B 
                                                             πq (a)
                              = Ea∼πqB ∇θ log πqBθ (a) log π(a)θ
                                                                                                 (21)
                                        θ



Continuing from Equation (17) but setting π = πqBθ ,

 ∇θ Lπ (qθ ) π=πB = Ea∼πqB ,r τ ∇θ log πqBθ (a)(vθ − r) + τ 2 ∇θ DKL πqBθ π
                                                                          
                qθ        θ

                              + ∇θ Ea∼πqB ,r vθ vθ + τ DKL πqBθ π − r
                                                                       
                                                                                                           (22)
                                          θ

              = −τ ∇θ Ea∼πqB ,r r − τ DKL πqBθ π + ∇θ Ea∼π,r 12 (vθ − (r − τ DKL [π k π]))2 π=πB
                                                                                      
                                                                                                           (23)
                            θ                                               {z             }   qθ
                   |               {z                 } |
                                policy gradient                           value error gradient

Hence, the gradient of the squared error for our action-value function can be broken into two parts: the first
part is the policy gradient of the Boltzmann policy corresponding to qθ , the second part arises from a squared
error objective, where we are fitting vθ to the entropy-augmented expected reward r̄(a) − τ DKL πqBθ π .
                                                                                                             

    Soon we will derive an equivalent interpretation of Q-function regression in the MDP setting, where we
are approximating the state-value function Qπ,γ . However, we first need to introduce an entropy-regularized
version of the reinforcement learning problem.


                                                           3

## Page 4

3     Entropy-Regularized Reinforcement Learning
We shall consider an entropy-regularized version of the reinforcement learning problem, following various
prior work (Ziebart [2010], Fox et al. [2015], Haarnoja
                                                 P∞        et al. [2017], Nachum et al. [2017]). Specifically, let
us define the entropy-augmented return to be t=0 γ t (rt − τ KLt ) where rt is the reward, γ ∈ [0, 1] is the
discount factor, τ is a scalar temperature coefficient, and KLt is the Kullback-Leibler divergence between the
current policy π and a reference policy π at timestep t: KLt = DKL [π(· | st ) k π(· | st )]. We will sometimes
use the notation KL(s) = DKL [π k π] (s) = DKL [π(· | s) k π(· | s)]. To emulate the effect of a standard
entropy bonus (up to a constant), one can define π to be the uniform distribution. The subsequent sections
will generalize some of the concepts from reinforcement learning to the setting where we are maximizing the
entropy-augmented discounted return.

3.1       Value Functions
We are obliged to alter our definitions of value functions to include the new KL penalty terms. We shall
define the state-value function as the expected return:
                                              "∞                         #
                                               X
                                                    t
                                   Vπ (s) = E      γ (rt − τ KLt ) s0 = s                           (24)
                                                 t=0

and we shall define the Q-function as
                                                 ∞
                                            "                                             #
                                                 X
                                                        t
                            Qπ (s, a) = E r0 +         γ (rt − τ KLt ) s0 = s, a0 = a                        (25)
                                                 t=1

Note that this Q-function does not include the first KL penalty term, which does not depend on the action
a0 . This definition makes some later expressions simpler, and it leads to the following relationship between
Qπ and Vπ :

                                      Vπ (s) = Ea∼π [Qπ (s, a)] − τ KL(s),                                   (26)

which follows from matching terms in the sums in Equations (24) and (25).

3.2       Boltzmann Policy
In standard reinforcement learning, the “greedy policy” for Q is defined as [GQ](s) = arg maxa Q(s, a). With
entropy regularization, we need to alter our notion of a greedy policy, as the optimal policy is stochastic.
Since Qπ omits the first entropy term, it is natural to define the following stochastic policy, which is called
the Boltzmann policy, and is analogous to the greedy policy:
                           B
                          πQ (· | s) = arg max{Ea∼π [Q(s, a)] − τ DKL [π k π] (s)}                           (27)
                                         π
                                   = π(a | s) exp(Q(s, a)/τ )/ Ea0 ∼π [exp(Q(s, a0 )/τ )] .                  (28)
                                                               |          {z            }
                                                                   normalizing constant

where the second equation is analogous to Equation (2) from the bandit setting.
   Also analogously to the bandit setting, it is natural to define VQ (a function of Q) as

                                     VQ (s) = τ log Ea0 ∼π [exp(Q(s, a0 )/τ )]                               (29)

so that
                                  B
                                 πQ (a | s) = π(a | s) exp((Q(s, a) − VQ (s))/τ )                            (30)

Under this definition, it also holds that
                                                                    B         
                                            B (s) [Q(s, a)] − τ DKL πQ
                               VQ (s) = Ea∼πQ                                 π (s)                          (31)


                                                            4

## Page 5

in analogy with Equation (13). Hence, VQ (s) can be interpreted as an estimate of the expected entropy-
                                                B
augmented return, under the Boltzmann policy πQ   .
    Another way to interpret the Boltzmann policy is as the exponentiated advantage function. Defining the
                                                                                                 B
                                                                                                πQ (a | s)
advantage function as AQ (s, a) = Q(s, a) − VQ (s), Equation (30) implies that                   π(a | s) = exp(AQ (s, a)/τ ).


3.3    Fixed-Policy Backup Operators
The Tπ operators (for Q and V ) in standard reinforcement learning correspond to computing the expected
return with a one-step lookahead: they take the expectation over one step of dynamics, and then fall back on
the value function at the next timestep. We can easily generalize these operators to the entropy-regularized
setting. We define

                       [Tπ V ](s) = Ea∼π,(r,s0 )∼P (r,s0 | s,a) [r − τ KL(s) + γV (s0 )]                                   (32)
                                                                                  0    0               0
                     [Tπ Q](s, a) = E(r,s0 )∼P (r,s0 | s,a) [r + γ(E  a0 ∼π   [Q(s , a )] − τ KL(s ))] .                   (33)

   Repeatedly applying the Tπ operator (Tπn V = Tπ (Tπ (. . . Tπ (V )))) corresponds to computing the expected
                                                |    {z        }
                                                            n times
return with a multi-step lookahead. That is, repeatedly expanding the definition of Tπ , we obtain
                        "n−1                                   #
                         X
            n                 t                 n
         [Tπ V ](s) = E      γ (rt − τ KLt ) + γ V (sn ) s0 = s                                                            (34)
                          t=0
                                       "n−1                                                                        #
                                        X
         [Tπn Q](s, a) − τ KL(s) = E            t                     n
                                               γ (rt − τ KLt ) + γ (Q(sn , an ) − τ KLn ) s0 = s, a0 = a .                 (35)
                                         t=0

As a sanity check, note that in P
                                both equations, the left-hand side and right-hand side correspond to estimates
                                  ∞
of the total discounted return t=0 γ t (rt − τ KLt ).
    The right-hand side of these backup formulas can be rewritten using “Bellman error” terms δt . To rewrite
the state-value (V ) backup, define

                                      δt = (rt − τ KLt ) + γV (st+1 ) − V (st )                                            (36)

Then we have
                                                    "n−1                                    #
                                                     X
                                  [Tπn V ](s) = E           t         n
                                                           γ δt + γ V (sn ) s0 = s .                                       (37)
                                                     t=0


3.4    Boltzmann Backups
We can define another set of backup operators corresponding to the Boltzmann policy, π(a|s) ∝ π(a|s) exp(Q(s, a)/τ ).
We define the following Boltzmann backup operator:
                                                                                          

                [T Q](s, a) = E(r,s0 )∼P (r,s0 | s,a) r + γ Ea0 ∼GQ [Q(s, a)] − τ DKL [GQ k π] (s0 )                     (38)
                                                                                                    
                                                             |                  {z                 }
                                                                                      (∗)
                                                                                                  

                            = E(r,s0 )∼P (r,s0 | s,a) r + γ τ log Ea0 ∼π [exp(Q(s0 , a0 )/τ )]                           (39)
                                                                                              
                                                             |              {z                }
                                                                               (∗∗)


where the simplification from (∗) to (∗∗) follows from the same calculation that we performed in the bandit
setting (Equations (11) and (13)).
    The n-step operator Tπn for Q-functions also simplifies in the case that we are executing the Boltzmann
                                                                              B
policy. Starting with the equation for Tπn Q (Equation (35)) and setting π = πQ , and then using Equation (31)


                                                                5

## Page 6

to rewrite the expected Q-function terms in terms of VQ , we obtain
                                     "n−1                                                              #
                                      X
             n
          B ) Q](s, a) − τ KL(s) = E
      [(TπQ                               γ t (rt − τ KLt ) + γ n (Q(sn , an ) − τ KLn ) s0 = s, a0 = a    (40)
                                          t=0
                                         "n−1                                             #
                                          X
                                                 t                         n
                                   =E           γ (rt − τ KLt ) + γ VQ (sn ) s0 = s, a0 = a .              (41)
                                          t=0

                                                                                    n
From now on, let’s denote this n-step backup operator by TπB ,n . (Note TπQ
                                                                          B ,n 6= T   Q, even though TπQ
                                                                                                       B ,1 Q =

T Q, because TπQ
               B depends on Q.)

   One can similarly define the TD(λ) version of this backup operator
                                                                      2
                                B ,λ Q] = (1 − λ)(1 + λTπ B + (λTπ B ) + . . . )Tπ B Q.
                             [TπQ                                                                          (42)
                                                         Q        Q               Q


One can straightforwardly verify by comparing terms that it satisfies
                                                       "∞                       #
                                                        X
                                                              t
                        [TπQ
                           B ,λ Q](s, a) = Q(s, a) + E    (γλ) δt s0 = s, a0 = a ,
                                                                     t=0
                            where    δt = (rt − τ KLt ) + γVQ (st+1 ) − VQ (st ).                          (43)

3.5    Soft Q-Learning
The Boltzmann backup operators defined in the preceding section can be used to define practical variants
of Q-learning that can be used with nonlinear function approximation. These methods, which optimize the
entropy-augmented return, will be called soft Q-learning. Following Mnih et al. [2015], modern implemen-
tations of Q-learning, and n-step Q-learning (see Mnih et al. [2016]) update the Q-function incrementally
to compute the backup against a fixed target Q-function, which we’ll call Q. In the interval between each
target network update, the algorithm is approximately performing the backup operation Q ← T Q (1-step)
or Q ← TπQ  B ,n Q (n-step). To perform this approximate minimization, the algorithms minimize the least

squares loss

                  L(Q) = Et,st ,at 12 (Q(st , at ) − yt )2 , where
                                                         
                                                                                                     (44)
                    yt = rt + γVQ (st+1 )                                         1-step Q-learning        (45)
                                   n−1
                                   X
                    yt = τ KLt +         γ d (rt+d − τ KLt+d ) + γ n VQ (st+n )   n-step Q-learning        (46)
                                   d=0
                                                n−1
                                                X
                      = τ KLt +VQ (st ) +             γ d δt+d
                                                d=0
                        where    δt = (rt − τ KLt ) + γVQ (st+1 ) − VQ (st )                               (47)

In one-step Q-learning (Equation (45)), yt is an unbiased estimator of [T Q](st , at ), regardless of what
behavior policy was used to collect the data. In n-step Q-learning (Equation (46)), for n > 1, yt is only an
                                                                                                    B
unbiased estimator of [TπQ
                         B ,n Q](st , at ) if actions at , at+1 , . . . , at+d−1 are sampled using π .
                                                                                                    Q


3.6    Policy Gradients
Entropy regularization is often used in policy gradient algorithms, with gradient estimators of the form
                                                                                        
                                                          X
                          Et,st ,at ∇θ log πθ (at | st )   rt0 − τ ∇θ DKL [πθ k π] (st )              (48)
                                                             t0 ≥t


(Williams [1992], Mnih et al. [2016]).


                                                                 6

## Page 7

P
    However, these are not proper estimators of the entropy-augmented return t (rt − τ KLt ), since they
don’t account for how actions affect entropy at future timesteps. Intuitively, one can think of the KL terms
as a cost for “mental effort”. Equation (48) only accounts for the instantaneous effect of actions on mental
effort, not delayed effects.
    To compute proper gradient estimators, we need to include the entropy terms in the return. We will
define the discounted policy gradient in the following two equivalent ways—first, in terms of the empirical
return; second, in terms of the value functions Vπ and Qπ :
                       "∞                             ∞
                                                                                                      !#
                        X                             X
                                                         d
          gγ (πθ ) = E      ∇θ log πθ (at | st ) r0 +   γ (rt+d − τ KLt+d ) − τ ∇θ DKL [πθ k π] (st )    (49)
                       t=0                                d=1
                     "∞                                                                                      #
                      X
                =E           ∇θ log πθ (at | st )(Qπ (st , at ) − Vπ (st )) − τ ∇θ DKL [πθ k π] (st )                      (50)
                       t=0

In the special case of a finite-horizon problem—i.e.,
rt = KLt = 0 for all t ≥ T —the undiscounted (γ = 1)
return is finite, and it is meaningful to compute its                                                        ...   sT −1
                                                                              s0                s1
gradient. In this case, g1 (πθ ) equals the undiscounted
policy gradient:
                          "T −1               #
                            X                                                 a0                a1           ...   aT −1
            g1 (π) = ∇θ E       (rt − τ KLt )       (51)
                             t=0

This result is obtained directly by considering the                      r0        r1      ...       rT −1
stochastic computation graph for the loss (Schul-
man et al. [2015a]), shown in the figure on the
right. The edges from θ to the KL loss terms                                               ...
                                                                         k0        k1                kT −1
lead to the ∇θ DKL [πθ k π] (st ) terms in the gradi-
ent; the edges to P the stochastic actions at lead to the
                      T −1
∇θ log πθ (at | st ) t=d (rt+d − τ KLt+d ) terms in the                          θ
gradient.
    Since g1 (πθ ) computes the gradient of the entropy-regularized return, one interpretation of gγ (πθ ) is
that it is an approximation of the undiscounted policy gradient g1 (πθ ), but that it allows for lower-variance
gradient estimators by ignoring some long-term dependencies. A different interpretation of gγ (π) is that it
gives a gradient flow such that π ∗ = πQ B
                                            ∗
                                              is the (possibly unique) fixed point.
    As in the standard MDP setting, one can define approximations to gγ that use a value function to truncate
the returns for variance reduction. These approximations can take the form of n-step methods (Mnih et al.
[2016]) or TD(λ)-like methods (Schulman et al. [2015b]), though we will focus on n-step returns here. Based
on the definition of gγ above, the natural choice of variance-reduced estimator is
                                               "                     n−1
                                                                                #
                                                                     X
                                                                          d
                                      Et,st ,at ∇θ log πθ (at | st )     γ δt+d                            (52)
                                                                        d=0

where δt was defined in Equation (36).
   TheP state-value function V we use in the above formulas should approximate the entropy augmented
         ∞
return t=0 γ t (rt − τ KLt ). We can fit V iteratively by approximating the n-step backup V ← Tπn V , by
minimizing a squared-error loss

                       L(V ) = Et,st 21 (V (st ) − yt )2 ,
                                                       
                                                                                                    (53)
                                             n−1
                                             X                                            n−1
                                                                                          X
                             where    yt =         γ d rt+d + γ d V (st+d ) = V (st ) +         γ d δt+d .                 (54)
                                             d=0                                          d=0




                                                                7

## Page 8

4      Soft Q-learning Gradient Equals Policy Gradient
This section shows that the gradient of the squared-error loss from soft Q-learning (Section 3.5) equals the
policy gradient (in the family of policy gradients described in Section 3.6) plus the gradient of a squared-error
term for fitting the value function. We will not make any assumption about the parameterization of the
Q-function, but we define Vθ and πθ as the following functions of the parameterized Q-function Qθ :

                                           Vθ (s) := τ log Ea [exp(Qθ (s, a)/τ )]                                                 (55)
                                       πθ (a | s) := π(a | s) exp((Qθ (s, a) − Vθ (s))/τ )                                        (56)

Here, πθ is the Boltzmann policy for Qθ , and Vθ is the normalizing factor we described above. From these
definitions, it follows that the Q-function can be written as
                                                                            θ (a | s)
                                               Qθ (s, a) = Vθ (s) + τ log ππ(a  | s)                                              (57)

We will substitute this expression into the squared-error loss function. First, for convenience, let us define
     Pn−1
∆t = d=0 γ d δt+d .
   Now, let’s consider the gradient of the n-step soft Q-learning objective:
                 h                          i
                                          2
  ∇θ Et,st ,at ∼π 12 kQθ (st , at ) − yt k π=π                                                           (58)
                                                   θ

              swap gradient and expectation, treating state-action distribution as fixed:
    = Et,st ,at ∼π [∇θ Qθ (st , at )(Qθ (st , at ) − yt )] π=π                                                                    (59)
                                                              θ

              replace Qθ using Equation (57), and replace Q-value backup yt by Equation (46):
                  h                                                                                        i
                                              t | st )
    = Et,st ,at ∼π ∇θ Qθ (st , at )(τ log π(a
                                          π(at | st ) + Vθ (st ) − (Vθ (st ) + τ DKL [πθ k π] (st ) + ∆t )) π=π                   (60)
                                                                                                                   θ

              cancel out Vθ (st ):
                  h                                                                     i
                                          π(at | st )
    = Et,st ,at ∼π ∇θ Qθ (st , at )(τ log π(a t | st )
                                                       − τ D KL [π θ k π] (st ) − ∆ t )   π=π
                                                                                                                                  (61)
                                                                                                θ

              replace the other Qθ by Equation (57):
                  h                                                                                             i
                                                                   π(at | st )
    = Et,st ,at ∼π (τ ∇θ log πθ (at | st ) + ∇θ Vθ (st )) · (τ log π(at | s t ) − τ D KL [π θ k π] (st ) − ∆ t )  π=π
                                                                                                                                  (62)
                                                                                                                       θ

              expand out terms:
                  h
                                                  θ (at | st )
    = Et,st ,at ∼π τ 2 ∇θ log πθ (at | st ) log ππ(a  t | st )
                                                               − τ 2 ∇θ log πθ (at | st )DKL [πθ k π] (st )
                                                                     |                  {z               }
                                                                                    (∗)
                                                                                                                     i
                                                     θ (at | st )
    − τ ∇θ log πθ (at | st )∆t + τ ∇θ Vθ (st ) log ππ(a  t | st )
                                                                  − τ ∇θ Vθ (st )DKL [πθ k π] (st ) −∇θ Vθ (st )∆t         π=πθ
                                                                                                                                  (63)
                                   |                              {z                                }
                                                                  (∗∗)

              (∗) vanishes because Ea∼πθ (· | st ) [∇θ log πθ (at | st ) · const] = 0
                                                    h               i
                                                      θ (at | st )
              (∗∗) vanishes because Ea∼πθ (· | st ) ππ(a  t | s t )   = DKL [πθ k π] (st )
                  h                                                                            i
    = Et,st ,at ∼π τ 2 ∇θ DKL [πθ k π] (st ) + 0 − τ ∇θ log πθ (at | st )∆t + 0 − ∇θ Vθ (st )∆t π=π                               (64)
                                                                                                              θ

              rearrange terms:
                  h                                                                             2i
    = Et,st ,at ∼π −τ ∇θ log πθ (at | st )∆t + τ 2 ∇θ DKL [πθ k π]](st ) + ∇θ 12 Vθ (st ) − V̂t    π=πθ
                                                                                                                                  (65)
                    |                          {z                     } |           {z          }
                                          policy grad
                                                                                    value function grad

Note that the equivalent policy gradient method multiplies the policy gradient by a factor of τ , relative
to the value function error. Effectively, the value function error has a coefficient of τ −1 , which is larger
than what is typically used in practice (Mnih et al. [2016]). We will analyze this choice of coefficient in the
experiments.


                                                                  8

## Page 9

5     Soft Q-learning and Natural Policy Gradients
The previous section gave a first-order view on the equivalence between policy gradients and soft Q-learning;
this section gives a second-order, coordinate-free view. As previous work has pointed out, the natural
gradient is the solution to a regression problem; here we will explore the relation between that problem and
the nonlinear regression in soft Q-learning.
    The natural gradient is defined as F −1 g, where F is the average Fisher information matrix, F =
Es,a∼π (∇θ log πθ (a | s))T (∇θ log πθ (a | s)) , and g is the policy gradient estimate g ∝ E [∇θ log πθ (a | s)∆],
where ∆ is an estimate of the advantage function. As pointed out by Kakade [2002], the natural gradient
step can be computed as the solution to a least squares problem. Given timesteps t = 1, 2, . . . , T , define
ψt = ∇θ log πθ (at | st ). Define Ψ as the matrix whose tth row is ψt , let ∆ denote the vector whose tth ele-
ment is the advantage estimate ∆t , and let  denote a scalar stepsize parameter. Consider the least squares
problem
                                                                                  2
                                                           min 12 kΨw − ∆k                                                           (66)
                                                            w

                                              −1 T
                                         T
                                                                       T 
The least-squares
        T          solution is w = (Ψ   Ψ)   Ψ   ∆.  Note  that  E  Ψ Ψ is the Fisher information matrix F ,
and E Ψ ∆ is the policy gradient g, so w is the estimated natural gradient.
   Now let us interpret the least-squares problem in Equation (66). Ψw is the vector whose tth row is
∇θ log πθ (a | s) · w. According to the definition of the gradient, if we perform a parameter update with
θ − θold = w, the change in log πθ (a | s) is as follows, to first order in :

                               log πθ (a | s) − log πθold (a | s) ≈ ∇θ log πθ (a | s) · w = ψ · w                                   (67)

Thus, we can interpret the least squares problem (Equation (66)) as solving
                                            T
                                            X
                                                  1                                                   2
                                     min
                                        θ         2 (log πθ (at | st ) − log πθold (at | st ) − ∆t )                                 (68)
                                            t=1

That is, we are adjusting each log-probility log πθold (at | st ) by the advantage function ∆t , scaled by .
   In entropy-regularized reinforcement learning, we have an additional term for the gradient of the KL-
divergence:

                           g ∝ E [∇θ log πθ (at | st )∆t − τ ∇θ KL[πθ , π](st )]                                                      (69)
                                 h                           h                                     ii
                                                                    θ (at | st )
                             = E ∇θ log πθ (at | st ) ∆t − τ log ππ(a   t | st )   − KL[π θ , π](st )                                 (70)

where the second line used the formula for the KL-divergence (Equation (21)) and the identity that
Eat ∼πθ [∇θ log πθ (at | st ) · const] = 0 (where the KL term is the constant.) In this case, the corresponding
least squares problem (to compute F −1 g) is
            T                                                          h                                          i2
                                                                                θ (at | st )
            X
      min         1
                  2   log πθ (at | st ) − log πθold (at | st ) −  ∆t − τ log ππ(a  t | s t )   − KL[π θ old
                                                                                                             , π](st )     .          (71)
       θ
            t=1

   Now let’s consider Q-learning. Let’s assume that the value function is unchanged by optimization, so
Vθ = Vθold . (Otherwise, the equivalence will not hold, since the value function will try to explain the measured
advantage ∆, shrinking the advantage update.)
                                                                                                                            2
                           2                                   θ (at | st )
    1                         1
    2 (Qθ (st , at ) − yt ) = 2      Vθ (st , at ) + τ log ππ(a    t | st )
                                                                               − (V θold
                                                                                         (st ) +  τ KL[π θ old
                                                                                                               , π](st ) + ∆ t )      (72)
                                                                                            2
                                             θ (at | st )
                              = 12 τ log ππ(a    t | st )
                                                            − (∆t + τ KL[πθold , π](st ))                                             (73)

Evidently, we are regressing log πθ (at | st ) towards log πθold (at | st ) + ∆t /τ + KL[πθold , π](st ). This loss is not
equivalent to the natural policy gradient loss that we obtained above.


                                                                      9

## Page 10

We can recover the natural policy gradient by instead solving a damped version of the Q-function regres-
sion problem. Define Q̂t = (1 − )Qθold (st , at ) + Q̂t , i.e., we are interpolating between the old value and the
backed-up value.
Q̂t = (1 − )Qθold (st , at ) + Q̂t = Qθold (st , at ) + (Q̂t − Qθold (st , at ))                                                     (74)
                                                                                                                 
                                                                                                  π old (at | st )
Q̂t − Qθold (st , at ) = (Vθ (st ) + τ KL[πθold , π](st ) + ∆t ) − Vθold (st ) + τ log θπ(a             t | st )
                                                                                                                                         (75)
              h                                           i
                                          π old (at | st )
 = ∆t + τ KL[πθold , π](st ) − log θπ(a         t | st )
                                                                                                                                         (76)
                                                                                       
Qθ (st , at ) − Q̂t = Qθ (st , at ) − Qθold (st , at ) +  Q̂t − Qθold (st , at )                                                       (77)
                                    n                                                  h                                           io
                       θ (at | st )                          π old (at | st )                                           π old (at | st )
 = Vθ (st ) + log ππ(a     t | st )
                                     − Vθold (st ) + log θπ(a      t | st )
                                                                                 +  ∆ + τ KL[πθold , π](st ) − log θπ(a      t | st )
                                                            h                                             i
                                                                     π old (at | st )
 = log πθ (at | st ) − log πθold (at | st ) −  ∆t − τ log θπ(a             t | st )
                                                                                        − KL[πθold , π](st )                             (78)

which exactly matches the expression in the least squares problem in Equation (71), corresponding to entropy-
regularized natural policy gradient. Hence, the “damped” Q-learning update corresponds to a natural
gradient step.


6      Experiments
To complement our theoretical analyses, we designed experiments to study the following questions:
    1. Though one-step entropy bonuses are used in PG methods for neural network policies (Williams [1992],
       Mnih et al. [2016]), how do the entropy-regularized RL versions of policy gradients and Q-learning
       described in Section 3 perform on challenging RL benchmark problems? How does the “proper”
       entropy-regularized policy gradient method (with entropy in the returns) compare to the naive one
       (with one-step entropy bonus)? (Section 6.1)
    2. How do the entropy-regularized versions of Q-learning (with logsumexp) compare to the standard DQN
       of Mnih et al. [2015]? (Section 6.2)
    3. The equivalence between PG and soft Q-learning is established in expectation, however, the actual
       gradient estimators are slightly different due to sampling. Furthermore, soft Q-learning is equivalent
       to PG with a particular penalty coefficient on the value function error. Does the equivalence hold
       under practical conditions? (Section 6.3)

6.1      A2C on Atari: Naive vs Proper Entropy Bonuses
Here we investigated whether there is an empirical effect of including entropy terms when computing returns,
as described in Section 3. In this section, we compare the naive and proper policy gradient estimators:
                                          n−1
                                                              !
                                          X
                                               d
   naive / 1-step:    ∇ log πθ (at | st )     γ rt+d − V (st ) − τ ∇θ DKL [πθ k π] (st )                (79)
                                                    d=0
                                         n−1
                                                                                                 !
                                         X
                                                d
    proper:       ∇ log πθ (at | st )          γ (rt+d − τ DKL [πθ k π] (st+d )) − V (st )           − τ ∇θ DKL [πθ k π] (st )        (80)
                                         d=0

In the experiments on Atari, we take π to be the uniform distribution, which gives a standard entropy bonus
up to a constant.
    We start with a well-tuned (synchronous, deterministic) version of A3C (Mnih et al. [2016]), henceforth
called A2C (advantage actor critic), to optimize the entropy-regularized return. We use the parameter
τ = 0.01 and train for 320 million frames. We did not tune any hyperparameters for the “proper” algorithm—
we used the same hyperparameters that had been tuned for the “naive” algorithm.
    As shown in Figure 1, the “proper” version yields performance that is the same or possibly greater than
the “naive” version. Hence, besides being attractive theoretically, the entropy-regularized formulation could
lead to practical performance gains.


                                                                    10

## Page 11

SpaceInvaders                                       Breakout                                       BeamRider
      1750                   A2C (1-step)                                                          5000       A2C (1-step)
                             A2C (proper)           400                                                       A2C (proper)
      1500
                                                                                                   4000
      1250                                          300
      1000                                                                                         3000
                                                    200
       750                                                                                         2000
       500                                          100
                                                                                A2C (1-step)       1000
       250
                                                      0                         A2C (proper)
             0                        320M                0                              320M             0                              320M
                    Frames                                            Frames                                          Frames
                     Pong                                              Qbert                       2000
                                                                                                                     Seaquest
        20                                        16000       A2C (1-step)
                                                              A2C (proper)                         1750
                                                  14000
        10                                        12000                                            1500
                                                  10000                                            1250
         0                                         8000                                            1000
                                                   6000                                             750
        10                                         4000                                             500
                             A2C (1-step)          2000                                             250                         A2C (1-step)
        20                   A2C (proper)             0                                                                         A2C (proper)
             0                        320M                0                              320M             0                              320M
                    Frames                                            Frames                                          Frames

Figure 1: Atari performance with different RL objectives. EntRL is A2C modified to optimize for return
augmented with entropy (instead of KL penalty). Solid lines are average evaluation return over 3 random
seeds and shaded area is one standard deviation.

6.2      DQN on Atari: Standard vs Soft
Here we investigated whether soft Q-learning (which optimizes the entropy-augmented return) performs
differently from standard “hard” Q-learning on Atari. We made a one-line change to a DQN implementation:
                  yt = rt + γ max  Q(st+1 , a0 )                                                Standard                                        (81)
                                a0
                                   X
                  yt = rt + γ log    exp(Q(st+1 , a0 )/τ ) − log|A|                             “Soft”: KL penalty                              (82)
                                            a0
                                        X
                  yt = rt + γ log                exp(Q(st+1 , a0 )/τ )                          “Soft”: Entropy bonus                           (83)
                                            a0

The difference between the entropy bonus and KL penalty (against uniform) is simply a constant, however,
this constant made a big difference in the experiments, since a positive constant added to the reward
encourages longer episodes. Note that we use the same epsilon-greedy exploration in all conditions; the
only difference is the backup equation used for computing yt and defining the loss function.
    The results of two runs on each game are shown in Figure 2. The entropy-bonus version with τ = 0.1
seems to perform a bit better than standard DQN, however, the KL-bonus version performs worse, so the
benefit may be due to the effect of adding a small constant to the reward. We have also shown the results for
5-step Q-learning, where the algorithm is otherwise the same. The performance is better on Pong and Q-bert
but worse on other games—this is the same pattern of performance found with n-step policy gradients. (E.g.,
see the A2C results in the preceding section.)

6.3      Entropy Regularized PG vs Online Q-Learning on Atari
Next we investigate if the equivalence between soft Q-learning and PG is relevant in practice—we showed
above that the gradients are the same in expectation, but their variance might be different, causing different


                                                                        11

## Page 12

BeamRiderNoFrameskip-v3                             BreakoutNoFrameskip-v3                     EnduroNoFrameskip-v3
             standard, n=5                            600        standard, n=5                              standard, n=5
14000                                                                                           2000
             soft (ent), = 0.1                                   soft (ent), = 0.1                          soft (ent), = 0.1
             soft (KL), = 0.1                         500        soft (KL), = 0.1                           soft (KL), = 0.1
12000
             soft (ent), = 0.01                                  soft (ent), = 0.01             1500        soft (ent), = 0.01
10000        soft (KL), = 0.01                        400        soft (KL), = 0.01                          soft (KL), = 0.01
             standard                                            standard                                   standard
 8000                                                 300                                       1000
 6000
                                                      200
 4000                                                                                            500
                                                      100
 2000
    0                                                   0                                          0
        0                             40M                   0                            40M           0                             40M
                     Frames                                              Frames                                     Frames
              PongNoFrameskip-v3                                 QbertNoFrameskip-v3                       SeaquestNoFrameskip-v3
   20        standard, n=5                                       standard, n=5                              standard, n=5
             soft (ent), = 0.1                      14000        soft (ent), = 0.1             10000        soft (ent), = 0.1
             soft (KL), = 0.1                       12000        soft (KL), = 0.1                           soft (KL), = 0.1
   10        soft (ent), = 0.01                                  soft (ent), = 0.01             8000        soft (ent), = 0.01
             soft (KL), = 0.01                      10000        soft (KL), = 0.01                          soft (KL), = 0.01
             standard                                            standard                       6000        standard
    0                                                8000
                                                     6000                                       4000
   10                                                4000
                                                                                                2000
                                                     2000
   20                                                   0                                          0
        0                             40M                   0                            40M           0                            40M
                     Frames                                              Frames                                     Frames

Figure 2: Different variants of soft Q-learning and standard Q-learning, applied to Atari games. Note that
4 frames = 1 timestep.


learning dynamics. For these experiments, we modified the gradient update rule used in A2C while making
no changes to any algorithmic component, i.e. parallel rollouts, updating parameters every 5 steps, etc. The
Q-function was represented as: Qθ (s, a) = Vθ (s) + τ log πθ (a | s), which can be seen as a form of dueling
architecture with τ log πθ (a | s) being the “advantage stream” (Wang et al. [2015]). Vθ , πθ are parametrized
as the same neural network as A2C, where convolutional layers and the first fully connected layer are shared.
πθ (a | s) is used as behavior policy.
    A2C can be seen as optimizing a combination of a policy surrogate loss and a value function loss, weighted
by hyperparameter c:

                                            Lpolicy = − log πθ (at | st )∆t + τ DKL [πθ k π]](st )                                   (84)
                                                                            2
                                            Lvalue = 21 Vθ (st ) − V̂t                                                               (85)
                                            La2c = Lpolicy + cLvalue                                                                 (86)

In normal A2C, we have found c = 0.5 to be a robust setting that works across multiple environments. On
the other hand, our theory suggests that if we use this Q-function parametrization, soft Q-learning has the
same expected gradient as entropy-regularized A2C with a specific weighting c = τ1 . Hence, for the usual
entropy bonus coefficient setting τ = 0.01, soft Q-learning is implicitly weighting value function loss a lot
more than usual A2C setup (c = 100 versus c = 0.5). We have found that such emphasis on value function
(c = 100) results in unstable learning for both soft Q-learning and entropy-regularized A2C. Therefore, to
make Q-learning exactly match known good hyperparameters used in A2C, we scale gradients that go into
advantage stream by γ1 and scale gradients that go into value function stream by c = 0.5.
   With the same default A2C hyperparameters, learning curves of PG and QL are almost identical in most
games (Figure 3), which indicates that the learning dynamics of both update rules are essentially the same
even when the gradients are approximated with a small number of samples. Notably, the Q-learning method
here demonstrates stable learning without the use of target network or  schedule.


                                                                           12

## Page 13

SpaceInvaders                                     Breakout                                 BeamRider
     1750                            PG            500       PG                                       PG
                                     QL                      QL                          5000         QL
     1500                                          400
     1250                                                                                4000
                                                   300
     1000                                                                                3000
                                                   200
      750
                                                                                         2000
      500                                          100
                                                                                         1000
      250                                            0
                                                                                              0
            0                        320M                0                      320M              0                         320M
                   Frames                                         Frames                                     Frames
                      Pong                                         Qbert                                    Seaquest
       20                                     17500          PG                          1750         PG
                                                             QL                                       QL
                                              15000                                      1500
       10                                     12500                                      1250
                                              10000                                      1000
        0
                                                  7500
                                                                                          750
       10                                         5000
                                                                                          500
                                     PG           2500
                                                                                          250
       20                            QL              0
            0                        320M                0                      320M              0                         320M
                   Frames                                         Frames                                     Frames

Figure 3: Atari performance with policy gradient vs Q-learning update rules. Solid lines are average evalu-
ation return over 3 random seeds and shaded area is one standard deviation.

7     Related Work
Three recent papers have drawn the connection between policy-based methods and value-based methods,
which becomes close with entropy regularization.
    • O’Donoghue et al. [2016] begin with a similar motivation as the current paper: that a possible expla-
      nation for Q-learning and SARSA is that their updates are similar to policy gradient updates. They
      decompose the Q-function into a policy part and a value part, inspired by dueling Q-networks (Wang
      et al. [2015]):
                                            Q(s, a) = V (s) + τ (log π(a | s) + τ S[π(· | s)])                                     (87)
      This form is chosen so that the term multiplying τ has expectation zero under π, which is a property
      that the true advantage function satisfies: Eπ [Aπ ] = 0. Note that our work omits that S term, because
      it is most natural to define the Q-function to not include the first entropy term. The authors show
      that taking the gradient of the Bellman error of the above Q-function leads to a result similar to the
      policy gradient. They then propose an algorithm called PGQ that mixes together the updates from
      different prior algorithms.
    • Nachum et al. [2017] also discuss the entropy-regularized reinforcement learning setting, and develop
      an off-policy method that applies in this setting. Their argument (modified to use our notation and
      KL penalty instead of entropy bonus) is as follows. The advantage function Aπ (s, a) = Qπ (s, a)−Vπ (s)
      lets us define a multi-step consistency equation, which holds even if the actions were sampled from a
      different (suboptimal) policy. In the setting of deterministic dynamics, Qπ (st , at ) = rt + γVπ (st+1 ),
      hence
                n−1
                X                           n−1
                                            X                                           n−1
                                                                                        X
                      γ t Aπ (st , at ) =         γ t (rt + γVπ (st+1 ) − Vπ (st )) =         γ t rt + γ n Vπ (sn ) − Vπ (s0 )     (88)
                t=0                         t=0                                         t=0



                                                                    13

## Page 14

If π is the optimal policy (for the discounted, entropy-augmented return), then it is the Boltzmann
      policy for Qπ , thus
                                          τ (log π(a | s) − log π(a | s)) = AQπ (s, a)                               (89)
      This expression for the advantage can be substituted into Equation (88), giving the consistency equation
                       n−1
                       X                                                   n−1
                                                                           X
                             γ t τ (log π(st , at ) − log π(st , at )) =         γ t rt + γ n Vπ (sn ) − Vπ (s0 ),   (90)
                       t=0                                                 t=0

      which holds when π is optimal. The authors define a squared error objective formed from by taking
      LHS - RHS in Equation (90), and jointly minimize it with respect to the parameters of π and V . The
      resulting algorithm is a kind of Bellman residual minimization—it optimizes with respect to the future
      target values, rather than treating them as fixed Scherrer [2010].
    • Haarnoja et al. [2017] work in the same setting of soft Q-learning as the current paper, and they are
      concerned with tasks with high-dimensional action spaces, where we would like to learn stochastic
      policies that are multi-modal, and we would like to use Q-functions for which there is no closed-form
      way of sampling from the Boltzmann distribution π(a | s) ∝ π(a | s) exp(Q(s, a)/τ ). Hence, they use
      a method called Stein Variational Gradient Descent to derive a procedure that jointly updates the Q-
      function and a policy π, which approximately samples from the Boltzmann distribution—this resembles
      variational inference, where one makes use of an approximate posterior distribution.


8     Conclusion
We study the connection between two of the leading families of RL algorithms used with deep neural net-
works. In a framework of entropy-regularized RL we show that soft Q-learning is equivalent to a policy
gradient method (with value function fitting) in terms of expected gradients (first-order view). In addi-
tion, we also analyze how a damped Q-learning method can be interpreted as implementing natural policy
gradient (second-order view). Empirically, we show that the entropy regularized formulation considered in
our theoretical analysis works in practice on the Atari RL benchmark, and that the equivalence holds in a
practically relevant regime.


9     Acknowledgements
We would like to thank Matthieu Geist for pointing out an error in the first version of this manuscript, Chao
Gao for pointing out several errors in the second version, and colleagues at OpenAI for insightful discussions.


References
Roy Fox, Ari Pakman, and Naftali Tishby. Taming the noise in reinforcement learning via soft updates.
  arXiv preprint arXiv:1512.08562, 2015.
Tuomas Haarnoja, Haoran Tang, Pieter Abbeel, and Sergey Levine. Reinforcement learning with deep
  energy-based policies. arXiv preprint arXiv:1702.08165, 2017.
Sham Kakade. A natural policy gradient. Advances in neural information processing systems, 2:1531–1538,
  2002.
Volodymyr Mnih, Koray Kavukcuoglu, David Silver, Andrei A Rusu, Joel Veness, Marc G Bellemare, Alex
  Graves, Martin Riedmiller, Andreas K Fidjeland, Georg Ostrovski, et al. Human-level control through
  deep reinforcement learning. Nature, 518(7540):529–533, 2015.
Volodymyr Mnih, Adria Puigdomenech Badia, Mehdi Mirza, Alex Graves, Timothy P Lillicrap, Tim Harley,
  David Silver, and Koray Kavukcuoglu. Asynchronous methods for deep reinforcement learning. arXiv
  preprint arXiv:1602.01783, 2016.


                                                              14

## Page 15

Ofir Nachum, Mohammad Norouzi, Kelvin Xu, and Dale Schuurmans. Bridging the gap between value and
  policy based reinforcement learning. arXiv preprint arXiv:1702.08892, 2017.
Brendan O’Donoghue, Remi Munos, Koray Kavukcuoglu, and Volodymyr Mnih. Pgq: Combining policy
  gradient and q-learning. arXiv preprint arXiv:1611.01626, 2016.

Bruno Scherrer. Should one compute the temporal difference fix point or minimize the bellman residual?
  the unified oblique projection view. arXiv preprint arXiv:1011.4362, 2010.
John Schulman, Nicolas Heess, Theophane Weber, and Pieter Abbeel. Gradient estimation using stochastic
  computation graphs. In Advances in Neural Information Processing Systems, pages 3528–3536, 2015a.
John Schulman, Philipp Moritz, Sergey Levine, Michael Jordan, and Pieter Abbeel. High-dimensional
  continuous control using generalized advantage estimation. arXiv preprint arXiv:1506.02438, 2015b.
Ziyu Wang, Nando de Freitas, and Marc Lanctot. Dueling network architectures for deep reinforcement
  learning. arXiv preprint arXiv:1511.06581, 2015.
Ronald J Williams. Simple statistical gradient-following algorithms for connectionist reinforcement learning.
  Machine learning, 8(3-4):229–256, 1992.
Brian D Ziebart. Modeling purposeful adaptive behavior with the principle of maximum causal entropy.
  2010.




                                                     15
