# Successor Features for Transfer in Reinforcement Learning

Source: https://arxiv.org/pdf/1606.05312

## Page 1

Successor Features for
                                                          Transfer in Reinforcement Learning


                                                         André Barreto, Will Dabney, Rémi Munos, Jonathan J. Hunt,
                                                                Tom Schaul, Hado van Hasselt, David Silver
                                                 {andrebarreto,wdabney,munos,jjhunt,schaul,hado,davidsilver}@google.com




arXiv:1606.05312v2 [cs.AI] 12 Apr 2018
                                                                                        DeepMind



                                                                                        Abstract

                                                  Transfer in reinforcement learning refers to the notion that generalization should
                                                  occur not only within a task but also across tasks. We propose a transfer frame-
                                                  work for the scenario where the reward function changes between tasks but the
                                                  environment’s dynamics remain the same. Our approach rests on two key ideas:
                                                  successor features, a value function representation that decouples the dynamics of
                                                  the environment from the rewards, and generalized policy improvement, a general-
                                                  ization of dynamic programming’s policy improvement operation that considers
                                                  a set of policies rather than a single one. Put together, the two ideas lead to an
                                                  approach that integrates seamlessly within the reinforcement learning framework
                                                  and allows the free exchange of information across tasks. The proposed method
                                                  also provides performance guarantees for the transferred policy even before any
                                                  learning has taken place. We derive two theorems that set our approach in firm
                                                  theoretical ground and present experiments that show that it successfully promotes
                                                  transfer in practice, significantly outperforming alternative methods in a sequence
                                                  of navigation tasks and in the control of a simulated robotic arm.


                                         1   Introduction
                                         Reinforcement learning (RL) provides a framework for the development of situated agents that learn
                                         how to behave while interacting with the environment [21]. The basic RL loop is defined in an abstract
                                         way so as to capture only the essential aspects of this interaction: an agent receives observations
                                         and selects actions to maximize a reward signal. This setup is generic enough to describe tasks of
                                         different levels of complexity that may unroll at distinct time scales. For example, in the task of
                                         driving a car, an action can be to turn the wheel, make a right turn, or drive to a given location.
                                         Clearly, from the point of view of the designer, it is desirable to describe a task at the highest level of
                                         abstraction possible. However, by doing so one may overlook behavioral patterns and inadvertently
                                         make the task more difficult than it really is. The task of driving to a location clearly encompasses the
                                         subtask of making a right turn, which in turn encompasses the action of turning the wheel. In learning
                                         how to drive an agent should be able to identify and exploit such interdependencies. More generally,
                                         the agent should be able to break a task into smaller subtasks and use knowledge accumulated in any
                                         subset of those to speed up learning in related tasks. This process of leveraging knowledge acquired
                                         in one task to improve performance on other tasks is called transfer [25, 11].
                                         In this paper we look at one specific type of transfer, namely, when subtasks correspond to different
                                         reward functions defined in the same environment. This setup is flexible enough to allow transfer
                                         to happen at different levels. In particular, by appropriately defining the rewards one can induce
                                         different task decompositions. For instance, the type of hierarchical decomposition involved in the
                                         driving example above can be induced by changing the frequency at which rewards are delivered:

                                         31st Conference on Neural Information Processing Systems (NIPS 2017), Long Beach, CA, USA.

## Page 2

a positive reinforcement can be given after each maneuver that is well executed or only at the final
destination. Obviously, one can also decompose a task into subtasks that are independent of each
other or whose dependency is strictly temporal (that is, when tasks must be executed in a certain
order but no single task is clearly “contained” within another).
The types of task decomposition discussed above potentially allow the agent to tackle more complex
problems than would be possible were the tasks modeled as a single monolithic challenge. However,
in order to apply this divide-and-conquer strategy to its full extent the agent should have an explicit
mechanism to promote transfer between tasks. Ideally, we want a transfer approach to have two
important properties. First, the flow of information between tasks should not be dictated by a rigid
diagram that reflects the relationship between the tasks themselves, such as hierarchical or temporal
dependencies. On the contrary, information should be exchanged across tasks whenever useful.
Second, rather than being posed as a separate problem, transfer should be integrated into the RL
framework as much as possible, preferably in a way that is almost transparent to the agent.
In this paper we propose an approach for transfer that has the two properties above. Our method builds
on two conceptual pillars that complement each other. The first is a generalization of Dayan’s [7]
successor representation. As the name suggests, in this representation scheme each state is described
by a prediction about the future occurrence of all states under a fixed policy. We present a generaliza-
tion of Dayan’s idea which extends the original scheme to continuous spaces and also facilitates the
use of approximation. We call the resulting scheme successor features. As will be shown, successor
features lead to a representation of the value function that naturally decouples the dynamics of the
environment from the rewards, which makes them particularly suitable for transfer.
The second pillar of our framework is a generalization of Bellman’s [3] classic policy improvement
theorem that extends the original result from one to multiple decision policies. This novel result
shows how knowledge about a set of tasks can be transferred to a new task in a way that is completely
integrated within RL. It also provides performance guarantees on the new task before any learning
has taken place, which opens up the possibility of constructing a library of “skills” that can be reused
to solve previously unseen tasks. In addition, we present a theorem that formalizes the notion that an
agent should be able to perform well on a task if it has seen a similar task before—something clearly
desirable in the context of transfer. Combined, the two results above not only set our approach in
firm ground but also outline the mechanics of how to actually implement transfer. We build on this
knowledge to propose a concrete method and evaluate it in two environments, one encompassing a
sequence of navigation tasks and the other involving the control of a simulated two-joint robotic arm.

2    Background and problem formulation
As usual, we assume that the interaction between agent and environment can be modeled as a Markov
decision process (MDP, Puterman, [19]). An MDP is defined as a tuple M ≡ (S, A, p, R, γ). The sets
S and A are the state and action spaces, respectively; here we assume that S and A are finite whenever
such an assumption facilitates the presentation, but most of the ideas readily extend to continuous
spaces. For each s ∈ S and a ∈ A the function p(·|s, a) gives the next-state distribution upon taking
action a in state s. We will often refer to p(·|s, a) as the dynamics of the MDP. The reward received at
              a
             → s0 is given by the random variable R(s, a, s0 ); usually one is interested in the expected
transition s −
value of this variable, which we will denote by r(s, a, s0 ) or by r(s, a) = ES 0 ∼p(·|s,a) [r(s, a, S 0 )].
The discount factor γ ∈ [0, 1) gives smaller weights to future rewards.
The objective of the agent in RL is to find a policy π—a mapping from states P             to actions—that
                                                                                             ∞
maximizes the expected discounted sum of rewards, also called the return Gt = i=0 γ i Rt+i+1 ,
where Rt = R(St , At , St+1 ). One way to address this problem is to use methods derived from
dynamic programming (DP), which heavily rely on the concept of a value function [19]. The
action-value function of a policy π is defined as
                                 Qπ (s, a) ≡ Eπ [Gt | St = s, At = a] ,                                   (1)
          π
where E [·] denotes expected value when following policy π. Once the action-value function of a
particular policy π is known, we can derive a new policy π 0 which is greedy with respect to Qπ (s, a),
that is, π 0 (s) ∈ argmaxa Qπ (s, a). Policy π 0 is guaranteed to be at least as good as (if not better than)
policy π. The computation of Qπ (s, a) and π 0 , called policy evaluation and policy improvement,
define the basic mechanics of RL algorithms based on DP; under certain conditions their successive
application leads to an optimal policy π ∗ that maximizes the expected return from every s ∈ S [21].


                                                     2

## Page 3

In this paper we are interested in the problem of transfer, which we define as follows. Let T , T 0 be
two sets of tasks such that T 0 ⊂ T , and let t be any task. Then there is transfer if, after training on
T , the agent always performs as well or better on task t than if only trained on T 0 . Note that T 0 can
be the empty set. In this paper a task will be defined as a specific instantiation of the reward function
R(s, a, s0 ) for a given MDP. In Section 4 we will revisit this definition and make it more formal.

3   Successor features
In this section we present the concept that will serve as a cornerstone for the rest of the paper. We
start by presenting a simple reward model and then show how it naturally leads to a generalization of
Dayan’s [7] successor representation (SR).
Suppose that the expected one-step reward associated with transition (s, a, s0 ) can be computed as
                                      r(s, a, s0 ) = φ(s, a, s0 )> w,                                 (2)
                0        d                        0                d
where φ(s, a, s ) ∈ R are features of (s, a, s ) and w ∈ R are weights. Expression (2) is not
restrictive because we are not making any assumptions about φ(s, a, s0 ): if we have φi (s, a, s0 ) =
r(s, a, s0 ) for some i, for example, we can clearly recover any reward function exactly. To simplify
the notation, let φt = φ(st , at , st+1 ). Then, by simply rewriting the definition of the action-value
function in (1) we have
              Qπ (s, a) = Eπ [rt+1 + γrt+2 + ... | St = s, At = a]
                             h                                           i
                        = Eπ φ> t+1 w  + γφ >
                                            t+2 w  + ... | St = s, At = a
                           π P∞ i−t
                                                                 >
                                         φi+1 | St = s, At = a w = ψ π (s, a)> w.
                             
                        =E       i=t γ                                                                (3)
The decomposition (3) has appeared before in the literature under different names and interpretations,
as discussed in Section 6. Since here we propose to look at (3) as an extension of Dayan’s [7] SR, we
call ψ π (s, a) the successor features (SFs) of (s, a) under policy π.
The ith component of ψ π (s, a) gives the expected discounted sum of φi when following policy π
starting from (s, a). In the particular case where S and A are finite and φ is a tabular representation
                                                               2
of S × A × S—that is, φ(s, a, s0 ) is a one-hot vector in R|S| |A| —ψ π (s, a) is the discounted sum
of occurrences, under π, of each possible transition. This is essentially the concept of SR extended
from the space S to the set S × A × S [7].
One of the contributions of this paper is precisely to generalize SR to be used with function approx-
imation, but the exercise of deriving the concept as above provides insights already in the tabular
                                                                        2
case. To see this, note that in the tabular case the entries of w ∈ R|S| |A| are the function r(s, a, s0 )
and suppose that r(s, a, s0 ) 6= 0 in only a small subset W ⊂ S × A × S. From (2) and (3), it is
clear that the cardinality of W, and not of S × A × S, is what effectively defines the dimension of
the representation ψ π , since there is no point in having d > |W|. Although this fact is hinted at by
Dayan [7], it becomes more apparent when we look at SR as a particular case of SFs.
SFs extend SR in two other ways. First, the concept readily applies to continuous state and action
spaces without any modification. Second, by explicitly casting (2) and (3) as inner products involving
feature vectors, SFs make it evident how to incorporate function approximation: as will be shown,
these vectors can be learned from data.
The representation in (3) requires two components to be learned, w and ψ π . Since the latter is
the expected discounted sum of φ under π, we must either be given φ or learn it as well. Note
that approximating r(s, a, s0 ) ≈ φ(s, a, s0 )> w̃ is a supervised learning problem, so we can use
well-understood techniques from the field to learn w̃ (and potentially φ̃, too) [9]. As for ψ π , we note
that
                    ψ π (s, a) = φt+1 + γE π [ψ π (St+1 , π(St+1 )) | St = s, At = a],                (4)
that is, SFs satisfy a Bellman equation in which φi play the role of rewards—something also noted
by Dayan [7] regarding SR. Therefore, in principle any RL method can be used to compute ψ π [24].
The SFs ψ π summarize the dynamics induced by π in a given environment. As shown in (3), this
allows for a modular representation of Qπ in which the MDP’s dynamics are decoupled from its


                                                      3

## Page 4

rewards, which are captured by the weights w. One potential benefit of having such a decoupled
representation is that only the relevant module must be relearned when either the dynamics or the
reward changes, which may serve as an argument in favor of adopting SFs as a general approximation
scheme for RL. However, in this paper we focus on a scenario where the decoupled value-function
approximation provided by SFs is exploited to its full extent, as we discuss next.


4         Transfer via successor features

We now return to the discussion about transfer in RL. As described, we are interested in the scenario
where all components of an MDP are fixed, except for the reward function. One way to formalize
this model is through (2): if we suppose that φ ∈ Rd is fixed, any w ∈ Rd gives rise to a new MDP.
Based on this observation, we define

                   Mφ (S, A, p, γ)≡ {M (S, A, p, r, γ) | r(s, a, s0 )= φ(s, a, s0 )> w},                   (5)

that is, Mφ is the set of MDPs induced by φ through all possible instantiations of w. Since what
differentiates the MDPs in Mφ is essentially the agent’s goal, we will refer to Mi ∈ Mφ as a task.
The assumption is that we are interested in solving (a subset of) the tasks in the environment Mφ .
Definition (5) is a natural way of modeling some scenarios of interest. Think, for example, how the
desirability of water or food changes depending on whether an animal is thirsty or hungry. One way
to model this type of preference shifting is to suppose that the vector w appearing in (2) reflects the
taste of the agent at any given point in time [17]. Further in the paper we will present experiments
that reflect this scenario. For another illustrative example, imagine that the agent’s goal is to produce
and sell a combination of goods whose production line is relatively stable but whose prices vary
considerably over time. In this case updating the price of the products corresponds to picking a new
w. A slightly different way of motivating (5) is to suppose that the environment itself is changing,
that is, the element wi indicates not only desirability, but also availability, of feature φi .
In the examples above it is desirable for the agent to build on previous experience to improve its
performance on a new setup. More concretely, if the agent knows good policies for the set of tasks
M ≡ {M1 , M2 , ..., Mn }, with Mi ∈ Mφ , it should be able to leverage this knowledge to improve
its behavior on a new task Mn+1 —that is, it should perform better than it would had it been exposed
to only a subset of the original tasks, M0 ⊂ M. We can assess the performance of an agent on
task Mn+1 based on the value function of the policy followed after wn+1 has become available but
before any policy improvement has taken place in Mn+1 .1 More precisely, suppose that an agent has
been exposed to each one of the tasks Mi ∈ M0 . Based on this experience, and on the new wn+1 ,
the agent computes a policy π 0 that will define its initial behavior in Mn+1 . Now, if we repeat the
                                                                                               0
experience replacing M0 with M, the resulting policy π should be such that Qπ (s, a) ≥ Qπ (s, a)
for all (s, a) ∈ S × A.
Now that our setup is clear we can start to describe our solution for the transfer problem discussed
above. We do so in two stages. First, we present a generalization of DP’s notion of policy improvement
whose interest may go beyond the current work. We then show how SFs can be used to implement
this generalized form of policy improvement in an efficient and elegant way.

4.1       Generalized policy improvement

One of the fundamental results in RL is Bellman’s [3] policy improvement theorem. In essence, the
theorem states that acting greedily with respect to a policy’s value function gives rise to another policy
whose performance is no worse than the former’s. This is the driving force behind DP, and most RL
algorithms that compute a value function are exploiting Bellman’s result in one way or another.
In this section we extend the policy improvement theorem to the scenario where the new policy is
to be computed based on the value functions of a set of policies. We show that this extension can
be done in a natural way, by acting greedily with respect to the maximum over the value functions
available. Our result is summarized in the theorem below.
      1
    Of course wn+1 can, and will be, learned, as discussed in Section 4.2 and illustrated in Section 5. Here we
assume that wn+1 is given to make our performance criterion clear.


                                                      4

## Page 5

Theorem 1. (Generalized Policy Improvement) Let π1 , π2 , ..., πn be n decision policies and let
Q̃π1 , Q̃π2 , ..., Q̃πn be approximations of their respective action-value functions such that
               |Qπi (s, a) − Q̃πi (s, a)| ≤  for all s ∈ S, a ∈ A, and i ∈ {1, 2, ..., n}.           (6)
Define
                                    π(s) ∈ argmax max Q̃πi (s, a).                                    (7)
                                                a       i
Then,
                                                             2
                                 Qπ (s, a) ≥ max Qπi (s, a) −                                        (8)
                                           i               1−γ
for any s ∈ S and a ∈ A, where Qπ is the action-value function of π.
The proofs of our theoretical results are in the supplementary material. As one can see, our theorem
covers the case where the policies’ value functions are not computed exactly, either because function
approximation is used or because some exact algorithm has not be run to completion. This error is
captured by  in (6), which re-appears as a penalty term in the lower bound (8). Such a penalty is
inherent to the presence of approximation in RL, and in fact it is identical to the penalty incurred in
the single-policy case (see e.g. Bertsekas and Tsitsiklis’s Proposition 6.1 [5]).
In order to contextualize generalized policy improvement (GPI) within the broader scenario of DP,
suppose for a moment that  = 0. In this case Theorem 1 states that π will perform no worse than
all of the policies π1 , π2 , ..., πn . This is interesting because in general maxi Qπi —the function used
to induce π—is not the value function of any particular policy. It is not difficult to see that π will
be strictly better than all previous policies if no single policy dominates all other policies, that is,
if argmaxi maxa Q̃πi (s, a) ∩ argmaxi maxa Q̃πi (s0 , a) = ∅ for some s, s0 ∈ S. If one policy does
dominate all others, GPI reduces to the original policy improvement theorem.
If we consider the usual DP loop, in which policies of increasing performance are computed in
sequence, our result is not of much use because the most recent policy will always dominate all others.
Another way of putting it is to say that after Theorem 1 is applied once adding the resulting π to the
set {π1 , π2 , ..., πn } will reduce the next improvement step to standard policy improvement, and thus
the policies π1 , π2 , ..., πn can be simply discarded. There are however two situations in which our
result may be of interest. One is when we have many policies πi being evaluated in parallel. In this
case GPI provides a principled strategy for combining these policies. The other situation in which
our result may be useful is when the underlying MDP changes, as we discuss next.

4.2     Generalized policy improvement with successor features

We start this section by extending our notation slightly to make it easier to refer to the quantities
involved in transfer learning. Let Mi be a task in Mφ defined by wi ∈ Rd . We will use πi∗ to refer
                                            π∗
to an optimal policy of MDP Mi and use Qi i to refer to its value function. The value function of πi∗
                                                   π∗
when executed in Mj ∈ Mφ will be denoted by Qj i .
Suppose now that an agent has computed optimal policies for the tasks M1 , M2 , ..., Mn ∈ Mφ . Sup-
                                                                             π1∗     π2∗          ∗
                                                                                                 πn
pose further that when presented with a new task Mn+1 the agent computes {Qn+1    , Qn+1 , ..., Qn+1 },
the evaluation of each πi∗ under the new reward function induced by wn+1 . In this case, applying the
GPI theorem to the newly-computed set of value functions will give rise to a policy that performs at
least as well as a policy based on any subset of these, including the empty set. Thus, this strategy
satisfies our definition of successful transfer.
There is a caveat, though. Why would one waste time computing the value functions of π1∗ , π2∗ , ...,
πn∗ , whose performance in Mn+1 may be mediocre, if the same amount of resources can be allocated
to compute a sequence of n policies with increasing performance? This is where SFs come into play.
                                              π∗
Suppose that we have learned the functions Qi i using the representation scheme shown in (3). Now, if
the reward changes to rn+1 (s, a, s0 ) = φ(s, a, s0 )> wn+1 , as long as we have wn+1 we can compute
                                                       π∗              ∗
the new value function of πi∗ by simply making Qn+1     i
                                                          (s, a) = ψ πi (s, a)> wn+1 . This reduces the
                      π∗
computation of all Qn+1i
                          to the much simpler supervised problem of approximating wn+1 .
                        π∗
Once the functions Qn+1
                     i
                        have been computed, we can apply GPI to derive a policy π whose
performance on Mn+1 is no worse than the performance of π1∗ , π2∗ , ..., πn∗ on the same task. A


                                                    5

## Page 6

question that arises in this case is whether we can provide stronger guarantees on the performance
of π by exploiting the structure shared by the tasks in Mφ . The following theorem answers this
question in the affirmative.
                                             π∗
Theorem 2. Let Mi ∈ Mφ and let Qi j be the action-value function of an optimal policy of
                                                      π∗      π∗           π∗
Mj ∈ Mφ when executed in Mi . Given approximations {Q̃i 1 , Q̃i 2 , ..., Q̃i n } such that
                                        π∗                π∗
                                      Qi j (s, a) − Q̃i j (s, a) ≤                                   (9)
                                                                                   π∗
for all s ∈ S, a ∈ A, and j ∈ {1, 2, ..., n}, let π(s) ∈ argmaxa maxj Q̃i j (s, a). Finally, let
φmax = maxs,a ||φ(s, a)||, where || · || is the norm induced by the inner product adopted. Then,
                     π∗                             2
                   Qi i (s, a) − Qπi (s, a) ≤          (φ   minj ||wi − wj || + ) .                 (10)
                                                  1 − γ max

Note that we used Mi rather than Mn+1 in the theorem’s statement to remove any suggestion of
order among the tasks. Theorem 2 is a specialization of Theorem 1 for the case where the set of value
functions used to compute π are associated with tasks in the form of (5). As such, it provides stronger
guarantees: instead of comparing the performance of π with that of the previously-computed policies
πj , Theorem 2 quantifies the loss incurred by following π as opposed to one of Mi ’s optimal policies.
                                 π∗
As shown in (10), the loss Qi i (s, a) − Qπi (s, a) is upper-bounded by two terms. The term
2φmax minj ||wi − wj ||/(1 − γ) is of more interest here because it reflects the structure of Mφ . This
term is a multiple of the distance between wi , the vector describing the task we are currently interested
in, and the closest wj for which we have computed a policy. This formalizes the intuition that the
agent should perform well in task wi if it has solved a similar task before. More generally, the term in
question relates the concept of distance in Rd with difference in performance in Mφ . Note that this
correspondence depends on the specific set of features φ used, which raises the interesting question
of how to define φ such that tasks that are close in Rd induce policies that are also similar in some
sense. Regardless of how exactly φ is defined, the bound (10) allows for powerful extrapolations.
For example, by covering the relevant subspace of Rd with balls of appropriate radii centered at wj
we can provide performance guarantees for any task w [14]. This corresponds to building a library of
options (or “skills”) that can be used to solve any task in a (possibly infinite) set [22]. In Section 5
we illustrate this concept with experiments.
Although Theorem 2 is inexorably related to the characterization of Mφ in (5), it does not depend
on the definition of SFs in any way. Here SFs are the mechanism used to efficiently apply the
protocol suggested by Theorem 2. When SFs are used the value function approximations are given by
  π∗             π∗                             π∗
Q̃i j (s, a) = ψ̃ j (s, a)> w̃i . The modules ψ̃ j are computed and stored when the agent is learning
the tasks Mj ; when faced with a new task Mi the agent computes an approximation of wi , which is
                                                                                                    π∗
a supervised learning problem, and then uses the GPI policy π defined in Theorem 2 to learn ψ̃ i .
                                              ∗                                                      π∗
Note that we do not assume that either ψ πj or wi is computed exactly: the effect of errors in ψ̃ j
and w̃i are accounted for by the term  appearing in (9). As shown in (10), if  is small and the agent
has seen enough tasks the performance of π on Mi should already be good, which suggests it may
                                          π∗
also speed up the process of learning ψ̃ i .
Interestingly, Theorem 2 also provides guidance for some practical algorithmic choices. Since in an
                                                               π∗
actual implementation one wants to limit the number of SFs ψ̃ j stored in memory, the corresponding
                                                                                               π∗
vectors w̃j can be used to decide which ones to keep. For example, one can create a new ψ̃ i only
when minj ||w̃i − w̃j || is above a given threshold; alternatively, once the maximum number of SFs
                                     π∗
has been reached, one can replace ψ̃ k , where k = argminj ||w̃i − w̃j || (here wi is the current task).

5   Experiments
In this section we present our main experimental results. Additional details, along with further results
and analysis, can be found in Appendix B of the supplementary material.
The first environment we consider involves navigation tasks defined over a two-dimensional continu-
ous space composed of four rooms (Figure 1). The agent starts in one of the rooms and must reach a


                                                      6

## Page 7

goal region located in the farthest room. The environment has objects that can be picked up by the
agent by passing over them. Each object belongs to one of three classes determining the associated
reward. The objective of the agent is to pick up the “good” objects and navigate to the goal while
avoiding “bad” objects. The rewards associated with object classes change at every 20 000 transitions,
giving rise to very different tasks (Figure 1). The goal is to maximize the sum of rewards accumulated
over a sequence of 250 tasks, with each task’s rewards sampled uniformly from [−1, 1]3 .
We defined a straightforward instantia-
tion of our approach in which both w̃
       π
and ψ̃ are computed incrementally in
order to minimize losses induced by (2)
and (4). Every time the task changes the
           πi                        πi+1
current ψ̃ is stored and a new ψ̃
is created. We call this method SFQL
as a reference to the fact that SFs are
learned through an algorithm analogous
to Q-learning (QL)—which is used as a
baseline in our comparisons [27]. As a Figure 1: Environment layout and some examples of opti-
more challenging reference point we re- mal trajectories associated with specific tasks. The shapes
port results for a transfer method called of the objects represent their classes; ‘S’ is the start state
probabilistic policy reuse [8]. We adopt and ‘G’ is the goal.
a version of the algorithm that builds on
QL and reuses all policies learned. The resulting method, PRQL, is thus directly comparable to
SFQL. The details of QL, PRQL, and SFQL, including their pseudo-codes, are given in Appendix B.
We compared two versions of SFQL. In the first one, called SFQL-φ, we assume the agent has access
to features φ that perfectly predict the rewards, as in (2). The second version of our agent had to
learn an approximation φ̃ ∈ Rh directly from data collected by QL in the first 20 tasks. Note that
h may not coincide with the true dimension of φ, which in this case is 4; we refer to the different
instances of our algorithm as SFQL-h. The process of learning φ̃ followed the multi-task learning
protocol proposed by Caruana [6] and Baxter [2], and described in detail in Appendix B.
The results of our experiments can be seen in Figure 2. As shown, all versions of SFQL significantly
outperform the other two methods, with an improvement on the average return of more than 100%
when compared to PRQL, which itself improves on QL by around 100%. Interestingly, SFQL-h
seems to achieve good overall performance faster than SFQL-φ, even though the latter uses features
that allow for an exact representation of the rewards. One possible explanation is that, unlike their
counterparts φi , the features φ̃i are activated over most of the space S × A × S, which results in a
dense pseudo-reward signal that facilitates learning.
The second environment we consider is a set of control tasks defined in the MuJoCo physics
engine [26]. Each task consists in moving a two-joint torque-controlled simulated robotic arm to a


                                                                                              SFQL-8


                                                                                      SFQL-𝜙 / SFQL-4


                                                                                               PRQL
                                                                                           Q-Learning




Figure 2: Average and cumulative return per task in the four-room domain. SFQL-h receives no
reward during the first 20 tasks while learning φ̃. Error-bands show one standard error over 30 runs.


                                                   7

## Page 8

Normalized Return
                                                                                                        SFDQN




     Normalized Return
                                                                                                        DQN


                                                                                        Tasks Trained

                                                                   (b) Average performance on test tasks.



                                                          Task 1
                                                          Task 2
                                                          Task 3
                                                          Task 4


                            Tasks Trained
    (a) Performance on training tasks (faded dotted lines in the     (c) Colored and gray circles depict
    background are DQN’s results).                                 training and test targets, respectively.

Figure 3: Normalized return on the reacher domain: ‘1’ corresponds to the average result achieved
by DQN after learning each task separately and ‘0’ corresponds to the average performance of a
randomly-initialized agent (see Appendix B for details). SFDQN’s results were obtained using the
GPI policies πi (s) defined in the text. Shading shows one standard error over 30 runs.


specific target location; thus, we refer to this environment as “the reacher domain.” We defined 12
tasks, but only allowed the agents to train in 4 of them (Figure 3c). This means that the agent must be
able to perform well on tasks that it has never experienced during training.
In order to solve this problem, we adopted essentially the same algorithm as above, but we replaced
QL with Mnih et al.’s DQN—both as a baseline and as the basic engine underlying the SF agent [15].
The resulting method, which we call SFDQN, is an illustration of how our method can be naturally
combined with complex nonlinear approximators such as neural networks. The features φi used by
SFDQN are the negation of the distances to the center of the 12 target regions. As usual in experiments
of this type, we give the agents a description of the current task: for DQN the target coordinates are
given as inputs, while for SFDQN this is provided as an one-hot vector wt ∈ R12 [12]. Unlike in the
                                                                                       πi
previous experiment, in the current setup each transition was used to train all four ψ̃ through losses
derived from (4). Here πi is the GPI policy on the ith task: πi (s) ∈ argmaxa maxj ψ̃ j (s, a)> wi .
Results are shown in Figures 3a and 3b. Looking at the training curves, we see that whenever a
task is selected for training SFDQN’s return on that task quickly improves and saturates at near-
optimal performance. The interesting point to be noted is that, when learning a given task, SFDQN’s
performance also improves in all other tasks, including the test ones, for which it does not have
specialized policies. This illustrates how the combination of SFs and GPI can give rise to flexible
agents able to perform well in any task of a set of tasks with shared dynamics—which in turn can be
seen as both a form of temporal abstraction and a step towards more general hierarchical RL [22, 1].

6         Related work
Mehta et al.’s [14] approach for transfer learning is probably the closest work to ours in the literature.
There are important differences, though. First, Mehta et al. [14] assume that both φ and w are always
observable quantities provided by the environment. They also focus on average reward RL, in which
the quality of a decision policy can be characterized by a single scalar. This reduces the process of
selecting a policy for a task to one decision made at the outset, which is in clear contrast with GPI.


                                                      8

## Page 9

The literature on transfer learning has other methods that relate to ours [25, 11]. Among the algorithms
designed for the scenario considered here, two approaches are particularly relevant because they also
reuse old policies. One is Fernández et al.’s [8] probabilistic policy reuse, adopted in our experiments
and described in Appendix B. The other approach, by Bernstein [4], corresponds to using our method
                     πi
but relearning all ψ̃ from scratch at each new task.
When we look at SFs strictly as a representation scheme, there are clear similarities with Littman
et al.’s [13] predictive state representation (PSR). Unlike SFs, though, PSR tries to summarize the
dynamics of the entire environment rather than of a single policy π. A scheme that is perhaps closer
to SFs is the value function representation sometimes adopted in inverse RL [18].
SFs are also related to Sutton et al.’s [23] general value functions (GVFs), which extend the notion of
value function to also include “pseudo-rewards.” If we see φi as a pseudo-reward, ψiπ (s, a) becomes
a particular case of GVF. Beyond the technical similarities, the connection between SFs and GVFs
uncovers some principles underlying both lines of work that, when contrasted, may benefit both. On
one hand, Sutton et al.’s [23] and Modayil et al.’s [16] hypothesis that relevant knowledge about the
world can be expressed in the form of many predictions naturally translates to SFs: if φ is expressive
enough, the agent should be able to represent any relevant reward function. Conversely, SFs not only
provide a concrete way of using this knowledge, they also suggest a possible criterion to select the
pseudo-rewards φi , since ultimately we are only interested in features that help in the approximation
φ(s, a, s0 )> w̃ ≈ r(s, a, s0 ).
Another generalization of value functions that is related to SFs is Schaul et al.’s [20] universal value
function approximators (UVFAs). UVFAs extend the notion of value function to also include as an
argument an abstract representation of a “goal,” which makes them particularly suitable for transfer.
                      π∗
The function maxj ψ̃ j (s, a)> w̃ used in our framework can be seen as a function of s, a, and w̃—the
latter a generic way of representing a goal—, and thus in some sense this representation is a UVFA.
The connection between SFs and UVFAs raises an interesting point: since under this interpretation w̃
is simply the description of a task, it can in principle be a direct function of the observations, which
opens up the possibility of the agent determining w̃ even before seeing any rewards.
As discussed, our approach is also related to temporal abstraction and hierarchical RL: if we look
at ψ π as instances of Sutton et al.’s [22] options, acting greedily with respect to the maximum over
their value functions corresponds in some sense to planning at a higher level of temporal abstraction
(that is, each ψ π (s, a) is associated with an option that terminates after a single step). This is the
view adopted by Yao et al. [28], whose universal option model closely resembles our approach in
some aspects (the main difference being that they do not do GPI).
Finally, there have been previous attempts to combine SR and neural networks. Kulkarni et al.
                                                                            π
[10] and Zhang et al. [29] propose similar architectures to jointly learn ψ̃ (s, a), φ̃(s, a, s0 ) and w̃.
Although neither work exploits SFs for GPI, they both discuss other uses of SFs for transfer. In
principle the proposed (or similar) architectures can also be used within our framework.

7   Conclusion
This paper builds on two concepts, both of which are generalizations of previous ideas. The first
one is SFs, a generalization of Dayan’s [7] SR that extends the original definition from discrete to
continuous spaces and also facilitates the use of function approximation. The second concept is GPI,
formalized in Theorem 1. As the name suggests, this result extends Bellman’s [3] classic policy
improvement theorem from a single to multiple policies.
Although SFs and GPI are of interest on their own, in this paper we focus on their combination to
induce transfer. The resulting framework is an elegant extension of DP’s basic setting that provides a
solid foundation for transfer in RL. As a complement to the proposed transfer approach, we derived
a theoretical result, Theorem 2, that formalizes the intuition that an agent should perform well on
a novel task if it has seen a similar task before. We also illustrated with a comprehensive set of
experiments how the combination of SFs and GPI promotes transfer in practice.
We believe the proposed ideas lay out a general framework for transfer in RL. By specializing the
basic components presented one can build on our results to derive agents able to perform well across
a wide variety of tasks, and thus extend the range of environments that can be successfully tackled.


                                                    9

## Page 10

Acknowledgments
The authors would like to thank Joseph Modayil for the invaluable discussions during the development
of the ideas described in this paper. We also thank Peter Dayan, Matt Botvinick, Marc Bellemare,
and Guy Lever for the excellent comments, and Dan Horgan and Alexander Pritzel for their help with
the experiments. Finally, we thank the anonymous reviewers for their comments and suggestions to
improve the paper.

References
 [1] Andrew G. Barto and Sridhar Mahadevan. Recent advances in hierarchical reinforcement
     learning. Discrete Event Dynamic Systems, 13(4):341–379, 2003.
 [2] Jonathan Baxter. A model of inductive bias learning. Journal of Artificial Intelligence Research,
     12:149–198, 2000.
 [3] Richard E. Bellman. Dynamic Programming. Princeton University Press, 1957.
 [4] Daniel S. Bernstein. Reusing old policies to accelerate learning on new MDPs. Technical report,
     Amherst, MA, USA, 1999.
 [5] Dimitri P. Bertsekas and John N. Tsitsiklis. Neuro-Dynamic Programming. Athena Scientific,
     1996.
 [6] Rich Caruana. Multitask learning. Machine Learning, 28(1):41–75, 1997.
 [7] Peter Dayan. Improving generalization for temporal difference learning: The successor repre-
     sentation. Neural Computation, 5(4):613–624, 1993.
 [8] Fernando Fernández, Javier García, and Manuela Veloso. Probabilistic policy reuse for inter-task
     transfer learning. Robotics and Autonomous Systems, 58(7):866–871, 2010.
 [9] Trevor Hastie, Robert Tibshirani, and Jerome Friedman. The Elements of Statistical Learning:
     Data Mining, Inference, and Prediction. Springer, 2002.
[10] Tejas D. Kulkarni, Ardavan Saeedi, Simanta Gautam, and Samuel J Gershman. Deep successor
     reinforcement learning. arXiv preprint arXiv:1606.02396, 2016.
[11] Alessandro Lazaric. Transfer in Reinforcement Learning: A Framework and a Survey. Rein-
     forcement Learning: State-of-the-Art, pages 143–173, 2012.
[12] Timothy P. Lillicrap, Jonathan J. Hunt, Alexander Pritzel, Nicolas Heess, Tom Erez, Yuval
     Tassa, David Silver, and Daan Wierstra. Continuous control with deep reinforcement learning.
     arXiv preprint arXiv:1509.02971, 2015.
[13] Michael L. Littman, Richard S. Sutton, and Satinder Singh. Predictive representations of state.
     In Advances in Neural Information Processing Systems (NIPS), pages 1555–1561, 2001.
[14] Neville Mehta, Sriraam Natarajan, Prasad Tadepalli, and Alan Fern. Transfer in variable-reward
     hierarchical reinforcement learning. Machine Learning, 73(3), 2008.
[15] Volodymyr Mnih, Koray Kavukcuoglu, David Silver, Andrei A. Rusu, Joel Veness, Marc G.
     Bellemare, Alex Graves, Martin Riedmiller, Andreas K. Fidjeland, Georg Ostrovski, Stig Pe-
     tersen, Charles Beattie, Amir Sadik, Ioannis Antonoglou, Helen King, Dharshan Kumaran, Daan
     Wierstra, Shane Legg, and Demis Hassabis. Human-level control through deep reinforcement
     learning. Nature, 518(7540):529–533, 2015.
[16] Joseph Modayil, Adam White, and Richard S. Sutton. Multi-timescale nexting in a reinforcement
     learning robot. Adaptive Behavior, 22(2):146–160, 2014.
[17] Sriraam Natarajan and Prasad Tadepalli. Dynamic preferences in multi-criteria reinforcement
     learning. In Proceedings of the International Conference on Machine Learning (ICML), pages
     601–608, 2005.


                                                 10

## Page 11

[18] Andrew Ng and Stuart Russell. Algorithms for inverse reinforcement learning. In Proceedings
     of the International Conference on Machine Learning (ICML), pages 663–670, 2000.
[19] Martin L. Puterman. Markov Decision Processes—Discrete Stochastic Dynamic Programming.
     John Wiley & Sons, Inc., 1994.
[20] Tom Schaul, Daniel Horgan, Karol Gregor, and David Silver. Universal Value Function
     Approximators. In International Conference on Machine Learning (ICML), pages 1312–1320,
     2015.
[21] Richard S. Sutton and Andrew G. Barto. Reinforcement Learning: An Introduction. MIT Press,
     1998.
[22] Richard S. Sutton, Doina Precup, and Satinder Singh. Between MDPs and semi-MDPs: a
     framework for temporal abstraction in reinforcement learning. Artificial Intelligence, 112:
     181–211, 1999.
[23] Richard S. Sutton, Joseph Modayil, Michael Delp, Thomas Degris, Patrick M. Pilarski, Adam
     White, and Doina Precup. Horde: A scalable real-time architecture for learning knowledge from
     unsupervised sensorimotor interaction. In International Conference on Autonomous Agents and
     Multiagent Systems, pages 761–768, 2011.
[24] Csaba Szepesvári. Algorithms for Reinforcement Learning. Synthesis Lectures on Artificial
     Intelligence and Machine Learning. Morgan & Claypool Publishers, 2010.
[25] Matthew E. Taylor and Peter Stone. Transfer learning for reinforcement learning domains: A
     survey. Journal of Machine Learning Research, 10(1):1633–1685, 2009.
[26] Emanuel Todorov, Tom Erez, and Yuval Tassa. MuJoCo: A physics engine for model-based
     control. In IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), pages
     5026–5033, 2012.
[27] Christopher Watkins and Peter Dayan. Q-learning. Machine Learning, 8:279–292, 1992.
[28] Hengshuai Yao, Csaba Szepesvári, Richard S Sutton, Joseph Modayil, and Shalabh Bhatnagar.
     Universal option models. In Advances in Neural Information Processing Systems (NIPS), pages
     990–998. 2014.
[29] Jingwei Zhang, Jost Tobias Springenberg, Joschka Boedecker, and Wolfram Burgard. Deep
     reinforcement learning with successor features for navigation across similar environments.
     CoRR, abs/1612.05533, 2016.




                                               11

## Page 12

Successor Features for
                Transfer in Reinforcement Learning
                               Supplementary Material

               André Barreto, Will Dabney, Rémi Munos, Jonathan J. Hunt,
                       Tom Schaul, Hado van Hasselt, David Silver
         {andrebarreto,wdabney,munos,jjhunt,schaul,hado,davidsilver}@google.com
                                              DeepMind

                                              Abstract

         In this supplement we give details of the theory and experiments that had to be
         left out of the main paper due to the space limit. For the convenience of the
         reader the statements of the theoretical results are reproduced before the respective
         proofs. We also provide a thorough description of the protocol used to carry out our
         experiments, present details of the algorithms, including their pseudo-code, and
         report additional empirical analysis that could not be included in the paper. The
         numbering of sections, equations, and figures resume that used in the main paper,
         so we refer to these elements as if paper and supplement were a single document.
         We also cite references listed in the main paper.



A    Proofs of theoretical results

Theorem 1. (Generalized Policy Improvement) Let π1 , π2 , ..., πn be n decision policies and let
Q̃π1 , Q̃π2 , ..., Q̃πn be approximations of their respective action-value functions such that

              |Qπi (s, a) − Q̃πi (s, a)| ≤  for all s ∈ S, a ∈ A, and i ∈ {1, 2, ..., n}.

Define

                                   π(s) ∈ argmax max Q̃πi (s, a).
                                               a             i


Then,
                                                                         2
                                Qπ (s, a) ≥ max Qπi (s, a) −                
                                               i                        1−γ

for any s ∈ S and any a ∈ A, where Qπ is the action-value function of π.



Proof. To simplify the notation, let

              Qmax (s, a) = maxi Qπi (s, a)        and           Q̃max (s, a) = maxi Q̃πi (s, a).

We start by noting that for any s ∈ S and any a ∈ A the following holds:

|Qmax (s, a) − Q̃max (s, a)| = | max Qπi (s, a) − max Q̃πi (s, a)| ≤ max |Qπi (s, a) − Q̃πi (s, a)| ≤ .
                                  i                      i                       i


                                                   12

## Page 13

For all s ∈ S, a ∈ A, and i ∈ {1, 2, ..., n} we have
                                                   X
                  T π Q̃max (s, a) = r(s, a) + γ          p(s0 |s, a)Q̃max (s0 , π(s0 ))
                                                    s0
                                                   X
                                   = r(s, a) + γ          p(s0 |s, a) max Q̃max (s0 , b)
                                                                       b
                                                    s0
                                                   X
                                   ≥ r(s, a) + γ          p(s0 |s, a) max Qmax (s0 , b) − γ
                                                                       b
                                                    s0
                                                   X
                                   ≥ r(s, a) + γ          p(s0 |s, a)Qmax (s0 , πi (s0 )) − γ
                                                    s0
                                                   X
                                   ≥ r(s, a) + γ          p(s0 |s, a)Qπi (s0 , πi (s0 )) − γ
                                                    s0
                                   = T πi Qπi (s, a) − γ
                                   = Qπi (s, a) − γ.



Since T π Q̃max (s, a) ≥ Qπi (s, a) − γ for any i, it must be the case that

                                 T π Q̃max (s, a) ≥ max Qπi (s, a) − γ
                                                         i
                                                  = Qmax (s, a) − γ
                                                  ≥ Q̃max (s, a) −  − γ.

Let e(s, a) = 1 for all s, a ∈ S × A. It is well known that T π (Q̃max (s, a) + ce(s, a)) =
T π Q̃max (s, a) + γc for any c ∈ R. Using this fact together with the monotonicity and contrac-
tion properties of the Bellman operator T π , we have

                                 Qπ (s, a) = lim (T π )k Q̃max (s, a)
                                               k→∞
                                                            1+γ
                                            ≥ Q̃max (s, a) −     
                                                            1−γ
                                                                1+γ
                                            ≥ Qmax (s, a) −  −     .
                                                                1−γ




Lemma 1. Let δij = maxs,a |ri (s, a) − rj (s, a)|. Then,

                                      π∗             π∗             2δij
                                    Qi i (s, a) − Qi j (s, a) ≤          .
                                                                    1−γ



                                                         π∗
Proof. To simplify the notation, let Qji (s, a) ≡ Qi j (s, a). Then,

                Qii (s, a) − Qji (s, a) = Qii (s, a) − Qjj (s, a) + Qjj (s, a) − Qji (s, a)
                                       ≤ |Qii (s, a) − Qjj (s, a)| + |Qjj (s, a) − Qji (s, a)|.          (11)

Our strategy will be to bound |Qii (s, a) − Qjj (s, a)| and |Qjj (s, a) − Qji (s, a)|. Note that |Qii (s, a) −
Qjj (s, a)| is the difference between the value functions of two MDPs with the same transition function


                                                      13

## Page 14

but potentially different rewards. Let ∆ij = maxs,a |Qii (s, a) − Qjj (s, a)|. Then, 2

                                             X                                                             X
|Qii (s, a) − Qjj (s, a)| = ri (s, a) + γ          p(s0 |s, a) max Qii (s0 , b) − rj (s, a) − γ                  p(s0 |s, a) max Qjj (s0 , b)
                                                                      b                                                        b
                                              s0                                                            s0

                                                            X                                                       
                            = ri (s, a) − rj (s, a) + γ              p(s0 |s, a) max Qii (s0 , b) − max Qjj (s0 , b)
                                                                                             b               b
                                                             s0
                                                            X
                            ≤ |ri (s, a) − rj (s, a)| + γ            p(s0 |s, a) max Qii (s0 , b) − max Qjj (s0 , b)
                                                                                         b                   b
                                                                s0
                                                            X
                            ≤ |ri (s, a) − rj (s, a)| + γ            p(s0 |s, a) max Qii (s0 , b) − Qjj (s0 , b)
                                                                                         b
                                                                s0
                            ≤ δij + γ∆ij .                                                                                            (12)

Since (12) is valid for any s, a ∈ S × A, we have shown that ∆ij ≤ δij + γ∆ij . Solving for ∆ij we
get
                                                                      1
                                                        ∆ij ≤            δij .                                                        (13)
                                                                     1−γ

We now turn our attention to |Qjj (s, a) − Qji (s, a)|. Following the previous steps, define ∆0ij =
maxs,a |Qii (s, a) − Qji (s, a)|. Then,

                                                   X                                                                X
|Qjj (s, a) − Qji (s, a)| = rj (s, a) + γ                p(s0 |s, a)Qjj (s0 , πj∗ (s0 )) − ri (s, a) − γ                  p(s0 |s, a)Qji (s0 , πj∗ (s0 ))
                                                   s0                                                                s0
                                                                     X                                                                  
                              = ri (s, a) − rj (s, a) + γ                      p(s0 |s, a) Qjj (s0 , πj∗ (s0 )) − Qji (s0 , πj∗ (s0 ))
                                                                      s0
                                                                     X
                              ≤ |ri (s, a) − rj (s, a)| + γ                    p(s0 |s, a) Qjj (s0 , πj∗ (s0 )) − Qji (s0 , πj∗ (s0 ))
                                                                          s0
                              ≤ δij + γ∆0ij .

Solving for ∆0ij , as above, we get
                                                                      1
                                                        ∆0ij ≤           δij .                                                        (14)
                                                                     1−γ
Plugging (13) and (14) back in (11) we get the desired result.

                                                   π∗
Theorem 2. Let Mi ∈ Mφ and let Qi j be the value function of an optimal policy of Mj ∈ Mφ
                                       π∗      π∗           π∗
when executed in Mi . Given the set {Q̃i 1 , Q̃i 2 , ..., Q̃i n } such that

                       π∗             π∗
                     Qi j (s, a) − Q̃i j (s, a) ≤  for all s ∈ S, a ∈ A, and j ∈ {1, 2, ..., n},

let
                                                                                    π∗
                                           π(s) ∈ argmax max Q̃i j (s, a).
                                                            a              j


Finally, let φmax = maxs,a ||φ(s, a)||, where || · || is the norm induced by the inner product adopted.
Then,
                                               2
                   Q∗i (s, a) − Qπi (s, a) ≤         (φ      minj ||wi − wj || + ) .
                                             1 − γ max
      2
          We follow the steps of Strehl and Littman [31].


                                                                     14

## Page 15

Proof. The result is a direct application of Theorem 1 and Lemma 1. For any j ∈ {1, 2, ..., n}, we
have
                                          π∗            2
 Q∗i (s, a) − Qπi (s, a) ≤ Q∗i (s, a) − Qi j (s, a) +                                             (Theorem 1)
                                                      1−γ
                               2                                     2
                         ≤         maxs,a |ri (s, a) − rj (s, a)| +                                (Lemma 1)
                            1−γ                                     1−γ
                               2                                              2
                         =         maxs,a |φ(s, a)> wi − φ(s, a)> wj | +         
                            1−γ                                              1−γ
                               2                                       2
                         =         maxs,a |φ(s, a)> (wi − wj )| +          
                            1−γ                                      1−γ
                               2                                        2
                         ≤         maxs,a ||φ(s, a)|| ||wi − wj || +              (Cauchy-Schwarz’s inequality)
                            1−γ                                       1−γ
                            2φmax                     2
                         =          ||wi − wj || +         .
                             1−γ                    1−γ



B     Details of the experiments
In this section we provide additional information about our experiments. We start with the four-room
environment and then we discuss the reacher domain. In both cases the structure of the discussion is
the same: we start by giving a more in depth description of the environment itself, both at a conceptual
level and at a practical level, then we provide a thorough description of the algorithms used, and,
finally, we explain the protocol used to carry out the experiments.

B.1     Four-room environment

B.1.1    Environment
In Section 5 of the paper we gave an intuitive description of the four-room domain used in our
experiments. In this section we provide a more formal definition of the environment M as a family
of Markov decision processes (MDPs) M , each one associated with a task.
The environment has objects that can be picked up by the agent by passing over them. There is a total
of no objects, each belonging to one of nc ≤ no classes. The class of an object determines the reward
rc associated with it. An episode ends when the agent reaches the goal, upon which all the objects
re-appear. We assume that rg is always 1 but rc may vary: a specific instantiation of the rewards rc
defines a task. Every time a new task starts the rewards rc are sampled from a uniform distribution
over [−1, 1]. Figure 1 shows the specific environment layout used, in which no = 12 and nc = 3.
We now focus on a single task M ∈ M. We start by describing the state and action spaces, and the
transition dynamics. The agent’s position at any instant in time is a point {sx , sy } ∈ [0, 1]2 . There
are four actions available, A ≡ {up, down, left, right}. The execution of one of the actions moves
the agent 0.05 units in the desired direction, and normal random noise with zero mean and standard
deviation 0.005 is added to the position of the agent (that is, a move along the x axis would be
s0x = sx ± N (0.05, 0.005), where N (0.05, 0.005) is a normal variable with mean 0.05 and standard
deviation 0.005). If after a move the agent ends up outside of the four rooms or on top of a wall
the move is undone. Otherwise, if the agent lands on top of an object it picks it up, and if it lands
on the goal region the episode is terminated (and all objects re-appear). In the specific instance of
the environment shown in Figure 1 objects were implemented as circles of radius 0.04, the goal is a
circle of radius 0.1 centered at one of the extreme points of the map, and the walls are rectangles of
width 0.04 traversing the environment’s range.
As described in the paper, within an episode each of the no objects can be present or absent, and since
they define the reward function a well defined Markov state must distinguish between all possible
2no object configurations. Therefore, the state space of our MDP is S ≡ {0, 1}no × R2 . An intuitive
way of visualizing S is to note that each of the 2no object configurations is potentially associated
with a different value function over the continuous space [0, 1]2 .
Having already described S, A, and p(·|s, a), we only need to define the reward function R(s, a, s0 )
and the discount factor γ in order to conclude the formulation of the MDP M . As discussed in


                                                  15

## Page 16

Section 5, the reward R(s, a, s0 ) is a deterministic function of s0 : if the agent is over an object of
class c in s0 it gets a reward of rc , and if it is in the goal region it gets a reward of rg = 1; in all other
cases the reward is zero. In our experiments we fixed γ = 0.95.
By mapping each object onto its class, it is possible to construct features φ(s, a, s0 ) that perfectly
predicts the reward for all tasks M in the environment Mφ , as in (2) and (5). Let φc (s, a, s0 ) ≡ δ{is
the agent over an object of class c in s0 ?}, where δ{false} = 0 and δ{true} = 1. Similarly, let
φg (s, a, s0 ) ≡ δ{is the agent over the goal region in s0 ?}. By concatenating the nc functions φc and
φg we get the vector φ(s, a, s0 ) ∈ {0, 1}nc +1 ; now, if we make wc = rc for all c and wnc +1 = rg ,
it should be clear that r(s, a, s0 ) = φ(s, a, s0 )> w, as desired.
Since r(s, a, s0 ) can be written in the form of (2), the definition of M can be naturally extended to
M, as in (5). In our experiments we assume that the agents receive a signal from M whenever the
task changes (see Algorithms 1, 2, and 3 and discussion below).

B.1.2   Algorithms
We assume that the agents know their position {sx , sy } ∈ [0, 1]2 and also have an “object detector”
o ∈ {0, 1}no whose ith component is 1 if and only if the agent is over object i. Using this information
the agents build two vectors of features. The vector ϕp (s) ∈ R100 is composed of the activations of a
regular 10 × 10 grid of radial basis functions at the point {sx , sy }. Specifically, in our experiments
we used Gaussian functions, that is:
                                              (sx − ci1 )2 + (sy − ci2 )2
                                                                         
                          ϕpi (s) = exp −                                    ,                      (15)
                                                           σ
where ci ∈ R2 is the center of the ith Gaussian. As explained in Section B.1.3, the value of σ was
determined in preliminary experiments with QL; all algorithms used σ = 0.1. In addition to ϕp (s),
using o the agents build an “inventory” ϕi (s) ∈ {0, 1}no whose ith component indicates whether
the ith object has been picked up or not. The concatenation of ϕi (s) and ϕp (s) plus a constant term
gives rise to the feature vector ϕ(s) ∈ RD used by all the agents to represent the value function:
Q̃π (s, a) = ϕ(s)> zπa , where zπa ∈ RD are learned weights.
It is instructive to take a closer look at how exactly SFQL represents the value function. Note
that, even though our algorithm also represents Q̃π as a linear combination of the features ϕ(s), it
                                                                        π
never explicitly computes zπa . Specifically, SFQL represent SFs as ψ̃ (s, a) = ϕ(s)> Zπa , where
                                                           π
Zπa ∈ RD×d , and the value function as Q̃π (s, a) = ψ̃ (s, a)> w̃ = ϕ(s)> Zπa w̃. By making
zπa = Zπa w̃, it becomes clear that SFQL unfolds the problem of learning zπa into the sub-problems of
learning Zπa and w̃. These parameters are learned via gradient descent in order to minimize losses
induced by (4) and (2), respectively (see below).
The pseudo-codes of QL, PRQL, and SFQL are given in Algorithms 1, 2, and 3, respectively. As
one can see, all algorithms used an -greedy policy to explore the environment, with  = 0.15 [21].
Two design choices deserve to be discussed here. First, as mentioned in Section B.1.1, the agents
“know” when the task changes. This makes it possible for the algorithms to take measures like
reinitializing the weights zπa or adding a new representative to the set of decision policies. Another
design choice, this one specific to PRQL and SFQL, was not to limit the number of decision policies
      πi
(or ψ̃ ) stored. It is not difficult to come up with strategies to avoid both an explicit end-of-task
signal and an ever-growing set of policies. For example, in Section 4.2 we discuss how w̃ can be
                         πi
used to select which ψ̃ to keep in the case of limited memory. Also, by monitoring the error in
the approximation φ̃(s, a, s0 )> w̃ one can detect when the task has changed in a significant way.
Although these are interesting extensions, given the introductory character of this paper we refrained
from overspecializing the algorithms in order to illustrate the properties of the proposed approach in
the clearest way possible.

SFQL
We now discuss some characteristics of the specific SFQL algorithm used in the experiments. First,
note that errors in the value-function approximation can potentially have a negative effect on GPI,
since an overestimated Q̃πi (s, a) may be the function determining the action selected by π in (7). One


                                                      16

## Page 17

Algorithm 1 QL
              exploration parameter for -greedy strategy
Require:
             α learning rate
 1: for t ← 1, 2, ..., num_tasks do
 2:   za ← small random initial values for all a ∈ A
 3:   new_episode ← true
 4:   for i ← 1, 2, ..., num_steps do
 5:      if new_episode then
 6:         new_episode ← false
 7:         s ← initial state
 8:      end if
 9:      sel_rand_a ∼ Bernoulli()              // Sample from a Bernoulli distribution with parameter 
10:      if sel_rand_a then a ∼ Uniform ({1, 2, ..., |A|})              // -greedy exploration strategy
11:      else a ← argmaxb Q(s, b)
12:      Take action a and observe reward r and next state s0
13:      if s0 is a terminal state then
14:         γ←0
15:         new_episode ← true
16:      end if
17:      za ← za + α(r + γ maxa0 Q(s0 , a0 ) − Q(s, a))∇z Q(s, a)
                                                            // For Q(s, a) = ϕ(s)> za , ∇z Q(s, a) = ϕ(s)
                0
18:      s←s
19:   end for
20: end for


way of keeping this phenomenon from occurring indefinitely is to continue to update the functions
Q̃πi (s, a) that are relevant for action selection. In the context of SFs this corresponds to constantly
             πi
refining ψ̃ , which can be done as long as we have access to πi . In the scenario considered here
                                                                             πi
we can recover πi by keeping the weights w̃i used to learn the SFs ψ̃ (line 2 of Algorithm 3).
                                                                πi
Note that with this information one can easily update any ψ̃ off-policy; as shown in lines 25–30 of
                                                                                        πi
Algorithm 3, in the version of SFQL used in the experiments we always update the ψ̃ that achieves
the maximum in (7) (line 10 of the pseudo-code).
                                             π
Next we discuss the details of how w̃ and ψ̃ are learned. We start by showing the loss function used
to compute w̃:                                                          2 
                                                      0             0 >
                     Lw (w̃) = E(s,a,s0 )∼D r(s, a, s ) − φ̃(s, a, s ) w̃      ,                (16)

where D is a distribution over S × A × S which in RL is usually the result of executing a policy under
the environment’s dynamics p(·|s, a). The minimization of (16) is done in line 21 of Algorithm 3. As
                                  πi
discussed, SFQL keeps a set of ψ̃ , each one associated with a policy πi . The loss function used to
                 πi
compute each ψ̃ is
                                                                                     2 
           πi           πi                             0       πi 0 0          πi
     LZ (ψ̃ ) ≡ LZ (Za ) = E(s,a,s0 )∼D φ̃(s, a, s ) + γ ψ̃ (s , a ) − ψ̃ (s, a)
                                                                                       2      (17)
                                                       0          0 >  πi         >   πi
                              = E(s,a,s0 )∼D φ̃(s, a, s ) + γϕ(s ) Za0 − ϕ(s) Za              ,

                                                 πi
where a0 = argmaxb Q̃πi (s0 , b) = argmaxb ψ̃ (s0 , b)> w̃. Note that the policy that induces D is not
                            πi
necessarily πi —that is, ψ̃ (s, a) can be learned off-policy, as discussed above. As usual in RL, the
target φ̃(s, a, s0 ) + γϕ(s0 )> Zπa0i is considered fixed, i.e., the loss LZ is minimized with respect to
Zπa i only. The minimization of (17) is done in lines 23 and 28 of Algorithm 3.
As discussed in Section 5, we used two versions of SFQL in our experiments. In the first one,
SFQL-φ, we assume that the agent knows how to construct a vector of features φ that perfectly
predicts the reward for all tasks M in the environment Mφ . The other version of our algorithm,
SFQL-h, uses an approximate φ̃ learned from data. We now give details of how φ̃ was computed


                                                      17

## Page 18

Algorithm 2 PRQL
              exploration parameter for -greedy strategy
             α learning rate
Require:
             η parameter to control probability to reuse old policy
             τ parameter to control bias in favor of stronger policies
 1: for t ← 1, 2, ..., num_tasks do
 2:   for k ← 1, 2, ..., t do
 3:      scorek ← 0                                              // scorek is the score associated with policy πk
 4:      usedk ← 0                                        // usedk is the number of times policy πk was used
 5:   end for
 6:   c←t                                                    // c is the index of the policy currently being used
 7:   zta ← small random initial values
 8:   curr_score ← 0
 9:   new_episode ← true
10:   for i ← 1, 2, ..., num_steps do
11:      if new_episode then
                        scorec × usedc + curr_score
12:         scorec ←                                              // Update score for policy currently being used
                                  usedc + 1
                                                          t
            for k ← 1, 2, ..., t do pk ← eτ ×scorek / j=1 eτ ×scorej
                                                      P
13:                                                                               // Turn scores into probabilities
14:         c ∼ Multinomial(p1 , p2 , ..., pt )                             // Select policy c with probability pc
15:         usedc ← usedc + 1                              // Update number of times policy πc has been used
16:         curr_score ← 0
17:         new_episode ← false
18:         s ← initial state
19:      end if
20:      if t 6= c then use_prev_policy ∼ Bernoulli(η) else use_prev_policy ← false
21:      if use_prev_policy then                    // Action will be selected by πc , the policy being reused
22:         a ← argmaxa0 Qc (s, a0 )
23:      else                                         // Action will be selected by πc , the most recent policy
24:         sel_rand_a ∼ Bernoulli()
25:         if sel_rand_a then a ∼ Uniform ({1, 2, ..., |A|}) else a ← argmaxa0 Qt (s, a0 )
                                                                                  // -greedy exploration strategy
26:       end if
27:       Take action a and observe reward r and next state s0
28:       if s0 is a terminal state then
29:          γ←0
30:          new_episode ← true
31:       end if
32:       zta ← zta + α(r + γ maxa0 Qt (s0 , a0 ) − Qt (s, a))∇z Qt (s, a)
                                                               // For Qt (s, a) = ϕ(s)> zta , ∇z Qt (s, a) = ϕ(s)
33:      curr_score ← curr_score + r
34:      s ← s0
35:   end for
36: end for


in this case. In order to learn φ̃, we used the samples (si , ai , ri , s0i )t collected by QL in the first
t = 1, 2, ..., 20 tasks. Since this results in an unbalanced dataset in which most of the transitions have
ri = 0, we kept all the samples with ri 6= 0 and discarded 75% of the remaining samples. We then
used the resulting dataset to minimize the following loss:
                                               h                         2 i
    LH (φ̃) ≡ LH (H, wt ) = E(s,s0 ,r)∼Dt0 ς(ϕ(s, s0 )> H)> wt − r              for t = 1, 2, ..., 20, (18)

where Dt0 reflects the down-sampling of zero rewards. The vector of features ϕ(s, s0 ) is the con-
catenation of ϕ(s) and ϕ(s0 ), and ς(·) is a sigmoid function applied element-wise. We note that
o(s0 ) = ϕi (s0 ) − ϕi (s), from which it is possible to compute an “exact” φ̃ = φ. In order to
minimize (18) we used the multi-task framework proposed by Caruana [6]. Simply put, Caruana’s [6]
approach consists in looking at ς(ϕ(s, s0 )> H)> wt as a neural network with one hidden layer and 20


                                                        18

## Page 19

Algorithm 3 SFQL
                  exploration parameter for -greedy strategy
            α      learning rate for ψ’s parameters
Require:
           αw learning rate for w
            φ features to be predicted by SFs
 1: for t ← 1, 2, ..., num_tasks do
 2:   wt ← small random initial values
 3:   Zta ← small random initial values in RD×h if t = 1 else Zat−1
                   // The kth column of Zta , ztk
                                               a , are the parameters of the k
                                                                              th
                                                                                 component of ψ̃ t , (ψ̃ t )k ≡ ψ̃ tk
 4:    new_episode ← true
 5:    for i ← 1, 2, ..., num_steps do
 6:      if new_episode then
 7:          new_episode ← false
 8:          s ← initial state
 9:      end if
10:      c ← argmaxk∈{1,2,...,t} maxb ψ̃ k (s, b)> wt
                                                   // c is the index of the ψ̃ associated with the largest value in s
11:       sel_rand_a ∼ Bernoulli()                // Sample from a Bernoulli distribution with parameter 
12:       if sel_rand_a then a ∼ Uniform ({1, 2, ..., |A|})                  // -greedy exploration strategy
13:       else a ← argmaxb ψ̃ c (s, b)> wt
14:       Take action a and observe reward r and next state s0
15:       if s0 is a terminal state then
16:          γ←0
17:          new_episode ← true
18:       else
19:          a0 ← argmaxb maxk∈{1,2,...,t} ψ̃ k (s0 , b)> wt // a0 is the action with the highest value in s0
20:       end if
          wt ← wt + αw r − φ(s, a, s0 )> w φ(s, a, s0 )
                                            
21:                                                                                             // Update w
22:       for k ← 1, 2, ..., dh do                                       i
                                         0           0 0
23:          ztk        tk
               a ← za + α φk (s, a, s ) + γ ψ̃ tk (s , a ) − ψ̃ tk (s, a) ∇z ψ̃ tk (s, a)
                                                               // For ψ̃ t (s, a) = ϕ(s)> Zta , ∇z ψ̃ tk (s, a) = ϕ(s)
24:      end for
25:      if c 6= t then
26:         a0 ← argmaxb ψ̃ c (s0 , b)> wc         // a0 is selected according to reward function induced by wc
27:         for k ← 1, 2, ..., dhdo                                                i
                        ck                   0                0 0
28:             zck
                 a  ← z a  +  α  φk (s, a, s   ) + γ  ψ̃ ck (s , a ) − ψ̃ ck (s, a)  ∇z ψ̃ ck (s, a) // Update ψ̃ c
29:         end for
30:      end if
31:      s ← s0
32:   end for
33: end for




outputs, that is, w̃ is replaced with W̃ ∈ Rh×20 and a reward r received in the tth task is extended
into a 20-dimensional vector in which the tth component is r and all other components are zero. One
can then minimize (18) with respect to the parameters H and wt through gradient descent.
Although this strategy of using the k first tasks to learn φ̃ is feasible, in practice one may want to
replace this arbitrary decision with a more adaptive approach, such as updating φ̃ online until a
                                                                                                    πi
certain stop criterion is satisfied. Note though that a significant change in φ̃ renders the SFs ψ̃
outdated, and thus the benefits of refining the former should be weighed against the overhead of
constantly updating the latter, potentially off-policy.
As one can see in this section, we tried to keep the methods as simple as possible in order to not
obfuscate the main message of the paper, which is not to propose any particular algorithm but rather
to present a general framework for transfer based on the combination of SFs and GPI.


                                                        19

## Page 20

B.1.3    Experimental setup
In this section we describe the precise protocol adopted to carry out our experiments. Our initial
step was to use QL, the basic algorithm behind all three algorithms, to make some decisions that
apply to all of them. First, in order to define the features ϕ(s) used by the algorithms, we checked
the performance of QL when using different configurations of the vector ϕp (s) giving the position of
the agent. Specifically, we tried two-dimensional grids of Gaussians with 5, 10, 15, and 20 functions
per dimension. Since the improvement in QL’s performance when using a number of functions larger
than 10 was not very significant, we adopted a 10 × 10 grid of Gaussians in our experiments. We
also varied the value of the parameter σ appearing in (15) in the set {0.01, 0.1, 0.3}. Here the best
performance of QL was obtained with σ = 0.1, which was then the value adopted throughout the
experiments. The parameter  used for -greedy exploration was also set based on QL’s performance.
Specifically, we varied  in the set {0.15, 0.2, 0.3} and verified that the best results were obtained
with  = 0.15 (we tried relatively large values for  because of the non-stationarity of the underlying
environment). Finally, we tested two variants of QL: one that resets the weights zπa every time a new
task starts, as in line 2 of Algorithm 1, and one that keeps the old values. Since the performance of
the former was significantly better, we adopted this strategy for all algorithms.
QL, PRQL, and SFQL depend on different sets of parameters, as shown in Algorithms 1, 2, and 3.
In order to properly configure the algorithms we tried three different values for each parameter and
checked the performance of the corresponding agents under each resulting configuration. Specifically,
we tried the following sets of values for each parameter:
                        Parameter      Algorithms             Values
                            α          QL, PRQL, SFQL         {0.01, 0.05, 0.1}
                           αw          SFQL                   {0.01, 0.05, 0.1}
                            η          PRQL                   {0.1, 0.3, 0.5}
                            τ          PRQL                   {1, 10, 100}
The cross-product of the values above resulted in 3 configurations of QL, 27 configurations of PRQL,
and 9 configurations of SFQL. The results reported correspond to the best performance of each
algorithm, that is, for each algorithm we picked the configuration that lead to the highest average
return over all tasks.

B.2     Reacher environment

B.2.1    Environment
The reacher environment is a two-joint torque-controlled robotic arm simulated using the MuJoCo
physics engine [26]. It is based on one of the domains used by Lillicrap et al. [12]. This is a
particularly appropriate domain to illustrate our ideas because it is straightforward to define multiple
tasks (goal locations) sharing the same dynamics.
The problem’s state space S ⊂ R4 is composed of the angle and angular velocities of the two
joints. The two-dimensional continuous action space A was discretized using 3 values per dimension
(maximum positive, maximum negative or zero torque for each actuator), resulting in a total of 9
discrete actions. We adopted a discount factor of γ = 0.9.
The reward received at each time step was −δ, where δ is the Euclidean distance between the target
position and the tip of the arm. The start state at each episode was defined as follows during training:
the inner joint angle was sampled from an uniform distribution over [0, 2π], the outer joint was
sampled from an uniform distribution over {−π/2, π/2}, and both angular velocities were set to 0
(during the evaluation phase two fixed start states were used—see below). We used a time step of
0.02s and episodes lasted for 10s (500 time steps). We defined 12 target locations, 4 of which we
used for training and 8 were reserved for testing (see Figure 3).

B.2.2    Algorithms
The baseline method used for comparisons in the reacher domain was the DQN algorithm by Mnih
et al. [15]. In order to make it possible for DQN to generalize across tasks we provided the target
locations as part of the state description. The action-value function Q̃ was represented by a multi-layer
perceptron (MLP) with two hidden layers of 256 linear units followed by tanh non-linearities. The


                                                   20

## Page 21

output of the network was a vector in R9 with the estimated value associated with each action. The
replay buffer adopted was large enough to retain all the transitions seen by the agent—that is, we
never removed transitions from the buffer (this helps prevent DQN from “forgetting” previously
seen tasks when learning new ones). Each value-function update used a mini-batch of 32 transitions
sampled uniformly from the replay buffer, and the associated minimization (line 17 of Algorithm 1)
was carried out using the Adam optimizer with a learning rate of 10−3 [30].
SFDQN is similar to SFQL, whose pseudo-code is shown in Algorithm 3, with a few modifications
to make learning with nonlinear function approximators more stable. The vector of features φ ∈ R12
used by SFDQN was composed of the negation of the distances to all target locations.3 We used
a separate MLP to represent each of the four ψ̃ i . The MLP architecture was the same as the one
adopted with DQN, except that in this case the output of the network was a matrix Ψ̃i ∈ R9×12
representing ψ̃ i (s, a) ∈ R12 for each a ∈ A. This means that the parameters Zi in Algorithm 3
should now be interpreted as weights of a nonlinear neural network. The final output of the network
                      >
was computed as ψ̃ i wt , where wt ∈ R12 is an one-hot vector indicating the task t currently active.
Analogously to the the target locations given as inputs to DQN, here we assume that wt is provided
by the environment. Again making the connection with Algorithm 3, this means that line 21 would
be skipped.
Following Mnih et al. [15], in order to make the training of the neural network more stable we updated
ψ̃ using a target network. This corresponds to replacing (17) with the following loss:
                                                                                                     2 
                πi                                                         πi              πi
         LZ (ψ̃ ) ≡ LZ (Zπi ) = E(s,a,s0 )∼D            φ(s, a, s0 ) + γ ψ̃ − (s0 , a0 ) − ψ̃ (s, a)          ,

          πi
where ψ̃ − is a target network that remained fixed during updates and was periodically replaced
      πi
by ψ̃ at every 1000 steps (the same configuration used for DQN). For each transition we up-
dated all four MLPs ψ̃ i in order to minimize losses derived from (4). As explained in Sec-
tion 5, the policies πi (s) used in (4) were the GPI policies associated with each training task,
πi (s) ∈ argmaxa maxj ψ̃ j (s, a)> wi . An easy way to modify Algorithm 3) to reflect this update
strategy would be to select the action a0 in line 26 using πi (s) and then repeat the block in lines 25–30
for all wi , with i ∈ {1, 2, 3, 4} and i 6= t, where t is the current task.

B.2.3    Experimental setup

The agents were trained for 200 000 transitions on each of the 4 training tasks. Data was collected
using an -greedy policy with  = 0.1 (for SFDQN, this corresponds to lines 12 and 13 of Algorithm 3).
As is common in fixed episode-length control tasks, we excluded the terminal transitions during
training to make the value of states independent of time, which corresponds to learning continuing
policies [12].
During the entire learning process we monitored the performance of the agents on all 12 tasks when
using an -greedy policy with  = 0.03. The results shown in Figure 3 reflect the performance of this
policy. Specifically, the return shown in the figure is the sum of rewards received by the 0.03-greedy
policy over two episodes starting from fixed states. Since the maximum possible return varies across
tasks, we normalized the returns per task based on the performance of standard DQN on separate
experiments (this is true for both training and test tasks). Specifically, we carried out the normalization
as follows. First, we ran DQN 30 times on each task and recorded the algorithm’s performance before
and after training. Let Ḡb and Ḡa be the average performance of DQN over the 30 runs before and
after training, respectively. Then, if during our actual experiments DQN or SFDQN got a return of
G, the normalized version of this metric was obtained as Gn = (G − Ḡb )/(Ḡa − Ḡb ). These are
the values shown in Figure 3. Visual inspection of videos extracted from the experiments with DQN
alone suggests that the returns used for normalization were obtained by near-optimal policies that
reach the targets almost directly.

    3
      In fact, instead of the negation of the distances −δ we used 1 − δ in the definition of both the rewards and
the features φi . Since in our domain δ < 1, this change made the rewards always positive. This helps preventing
randomly-initialized value function approximations from dominating the ‘max’ operation in (7).


                                                        21

## Page 22

Figure 4: Understanding how much each type of transfer promoted by SFs helps in performance.
Results averaged over 30 runs; standard errors are shown as shadowed regions but are almost
imperceptible at this scale. PRQL’s results are shown for reference.


C     Additional empirical analysis

In this section we report empirical results that had to be left out of the main paper due to the space limit.
Specifically, the objective of the experiments described here is to provide a deeper understanding of
SFQL, in particular, and of SFs, more generally. We use the four-room environment to carry out our
empirical investigation.

C.1   Understanding the types of transfer promoted by SFs

We start by asking why exactly SFQL performed so much better than QL and PRQL in our experiments
(see Figure 2). Note that there are several possible reasons for that to be the case. As shown in (3),
SFQL uses a decoupled representation of the value function in which the environment’s dynamics
are dissociated from the rewards. If the reward function of a given environment can be non-trivially
decomposed in the form (2) assumed by SFQL, the algorithm can potentially build on this knowledge
to quickly learn the value function and to adapt to changes in the environment, as discussed in
Section 3. In our experiments not only did we know that such a non-trivial decomposition exists,
we actually provided such an information to SFQL— either directly, through a handcrafted φ, or
indirectly, by providing features that allow for φ to be recovered exactly. Although this fact should
help explain the good results of SFQL, it does not seem to be the main reason for the difference in
performance. Observe in Figure 2 how the advantage of SFQL over the other methods only starts to
show up in the second task, and it only becomes apparent from the third task on. This suggests that
the the algorithm’s good performance is indeed due to some form of transfer.
But what kind of transfer, exactly? We note that SFQL naturally promotes two forms of transfer. The
first one is of course a consequence of GPI. As discussed in the paper, SFQL applies GPI by storing a
               πi
set of SFs ψ̃ . Note though that SFs promote a weaker form of transfer even when only a single
   π                                                π
ψ̃ exists. To see why this is so, observe that if ψ̃ persists from task t to t + 1, instead of arbitrary
approximations Q̃π one will have reasonable estimates of π’s value function under the current w̃. In
                  π
other words, ψ̃ will transfer knowledge about π from one task to the other.
In order to have a better understanding of the two types of transfer promoted by SFs, we carried
out experiments in which we tried to isolate as much as possible each one of them. Specifically, we
repeated the experiments shown in Figure 2 but now running SFQL with and without GPI (we can
turn off GPI by replacing c with t in line 10 of Algorithm 3).
The results of our experiments are shown in Figure 4. It is interesting to note that even without GPI
SFQL initially outperforms PRQL. This is probably the combined effect of the two factors discussed
                                                                                                   π
above: the decoupled representation of the value function plus the weak transfer promoted by ψ̃ .
Note though that, although these factors do give SFQL a head-start, eventually both algorithms reach
the same performance level, as clear by the slope of the respective curves. In contrast, SFQL with
GPI consistently outperforms the other two methods, which is evidence in favor of the hypothesis
that GPI is indeed a crucial component of the proposed approach. Another evidence in this direction


                                                    22

## Page 23

φ̃(s, a, s0 )> w̃t   max ψ̃ i (s, a)> w̃t   max ψ̃ i (s, a)> w̃t
                                        a,i<t                  a,i≤t

Figure 5: Functions computed by SFQL after 200 transitions into three randomly selected tasks (all
objects present).

is given in Figure 5, which shows all the functions computed by the SFQL agent. Note how after
only 200 transitions into a new task SFQL already has a good approximation of the reward function,
                                                         πi
which, combined with the set of previously computed ψ̃ , with i < t, provide a very informative
                                          πt
value function even without the current ψ̃ .

C.2   Analyzing the robustness of SFs

As discussed in the previous section, part of the benefits provided by SFs come from the decoupled
representation of the value function shown in (3), which depends crucially on a decomposition of the
reward function φ̃(s, a, s0 )> w ≈ r(s, a, s0 ). In Section 5 we illustrated two ways in which such a
decomposition can be obtained: by handcrafting φ̃ based on prior knowledge about the environment
or by learning it from data. When φ̃ is learned it is obviously not reasonable to expect an exact
decomposition of the reward function, but even when it is handcrafted the resulting reward model can
be only an approximation (for example, the “object detector” used by the agents in the experiments
with the four-room environment could be noisy). Regardless of the source of the imprecision, we do
not want SFQL in particular, and more generally any method using SFs, to completely break with
the addition of noise to φ̃. In Section 5 we saw how an approximate φ̃ can in fact lead to very good
performance. In this section we provide a more systematic investigation of this matter by analyzing
the performance of SFQL with φ̃ corrupted in different ways.
Our first experiment consisted in adding spurious features to φ that do not help in any way in the
approximation of the reward function. This reflects the scenario where the agent’s set of predictions
is a superset of the features needed to compute the reward (see in Section 6 the connection with
Sutton et al.’s GVFs, 2011). In order to implement this, we added objects to our environment that
                                                             π
always lead to zero reward—that is, even though the SFs ψ̃ learned by SFQL would predict the
occurrence of these objects, such predictions would not help in the approximation of the reward
function. Specifically, we added to our basic layout 15 objects belonging to 6 classes, as shown
in Figure 6, which means that in this case SFQL used a φ̃ ∈ R10 . In addition to adding spurious
features, we also corrupted φ̃ by adding to each of its components, in each step, a sample from a
normal distribution with mean zero and different standard deviations σ.
The outcome of our experiment is shown in Figure 7. Overall, the results are as expected, with
both spurious features and noise hurting the performance of SFQL. Interestingly, the two types
of perturbations do not seem to interact very strongly, since their effects seem to combine in an


                                                   23

## Page 24

Figure 6: Environment layout with additional objects. Spurious objects are represented as diamonds;
numbers indicate the classes of the objects.




Figure 7: Analyzing SFQL’s robustness to distortions in φ̃. PRQL’s and QL’s results are shown for
reference. Results averaged over 30 runs; standard errors are shown on top of each bar.


additive way. More important, SFQL’s performance seems to degrade gracefully as a result of either
intervention, which corroborate our previous experiments showing that the proposed approach is
robust to approximation errors in φ̃.

References
[30] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. arXiv preprint
     arXiv:1412.6980, 2014.
[31] Alexander L. Strehl and Michael L. Littman. A theoretical analysis of model-based interval
     estimation. In Proceedings of the International Conference on Machine Learning (ICML), pages
     857–864, 2005.




                                                24
