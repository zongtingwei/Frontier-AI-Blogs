# Learning Policy Representations in Multiagent Systems

Source: https://arxiv.org/pdf/1806.06464

## Page 1

Learning Policy Representations in Multiagent Systems


                                                    Aditya Grover 1 Maruan Al-Shedivat 2 Jayesh K. Gupta 1 Yura Burda 3 Harrison Edwards 3


                                                                  Abstract                                  In this work, we propose an unsupervised encoder-decoder
                                                                                                            framework for learning continuous representations of agent
                                              Modeling agent behavior is central to understand-             policies given access to only a few episodes of interaction.
                                              ing the emergence of complex phenomena in mul-




arXiv:1806.06464v2 [cs.MA] 31 Jul 2018
                                                                                                            For any given agent, the representation function is an en-
                                              tiagent systems. Prior work in agent modeling                 coder that learns a mapping from an interaction (i.e., one or
                                              has largely been task-specific and driven by hand-            more episodes of observation and action pairs involving the
                                              engineering domain-specific prior knowledge. We               agent) to a continuous embedding vector. Using such em-
                                              propose a general learning framework for model-               beddings, we condition a policy network (decoder) and train
                                              ing agent behavior in any multiagent system using             it simultaneously with the encoder to imitate other interac-
                                              only a handful of interaction data. Our framework             tions involving the same (or a coupled) agent. Additionally,
                                              casts agent modeling as a representation learning             we can explicitly discriminate between the embeddings cor-
                                              problem. Consequently, we construct a novel ob-               responding to different agents using triplet losses.
                                              jective inspired by imitation learning and agent
                                              identification and design an algorithm for unsu-              For the embeddings to be useful, the representation function
                                              pervised learning of representations of agent poli-           should generalize to both unseen interactions and unseen
                                              cies. We demonstrate empirically the utility of               agents for novel downstream tasks. Generalization is well-
                                              the proposed framework in (i) a challenging high-             understood in the context of supervised learning where a
                                              dimensional competitive environment for continu-              good model is expected to attain similar train and test per-
                                              ous control and (ii) a cooperative environment for            formance. For multiagent systems, we consider a notion of
                                              communication, on supervised predictive tasks,                generalization based on agent-interaction graphs. An agent-
                                              unsupervised clustering, and policy optimization              interaction graph provides an abstraction for distinguishing
                                              using deep reinforcement learning.                            the agents (nodes) and interactions (edges) observed during
                                                                                                            training, validation, and testing.
                                                                                                            Our framework is agnostic to the nature of interactions in
                                         1. Introduction                                                    multiagent systems, and hence broadly applicable to com-
                                                                                                            petitive and cooperative environments. In particular, we
                                         Intelligent agents rarely act in isolation in the real world and
                                                                                                            consider two multiagent environments: (i) a competitive
                                         often seek to achieve their goals through interaction with
                                                                                                            continuous control environment, RoboSumo (Al-Shedivat
                                         other agents. Such interactions give rise to rich, complex
                                                                                                            et al., 2018), and (ii) a ParticleWorld environment
                                         behaviors formalized as per-agent policies in a multiagent
                                                                                                            of cooperative communication where agents collaborate to
                                         system (Ferber, 1999; Wooldridge, 2009). Depending on the
                                                                                                            achieve a common goal (Mordatch & Abbeel, 2018). For
                                         underlying motivations of the agents, interactions could be
                                                                                                            evaluation, we show how representations learned by our
                                         directed towards achieving a shared goal in a collaborative
                                                                                                            framework are effective for downstream tasks that include
                                         setting, opposing another agent in a competitive setting, or
                                                                                                            clustering of agent policies (unsupervised), classification
                                         be a mixture of these in a setting where agents collaborate
                                                                                                            such as win or loss outcomes in competitive systems (super-
                                         in teams to compete against other teams. Learning useful
                                                                                                            vised), and policy optimization (reinforcement). In the case
                                         representations of the policies of agents based on their inter-
                                                                                                            of policy optimization, we show how these representations
                                         actions is an important step towards characterization of the
                                                                                                            can serve as privileged information for better training of
                                         agent behavior and more generally inference and reasoning
                                                                                                            agent policies. In RoboSumo, we train agent policies that
                                         in multiagent systems.
                                                                                                            can condition on the opponent’s representation and achieve
                                            1
                                              Stanford University 2 Carnegie Mellon University 3 OpenAI.    superior win rates much more quickly as compared to an
                                         Correspondence to: Aditya Grover <adityag@cs.stanford.edu>.        equally expressive baseline policy with the same number of
                                                                                                            parameters. In ParticleWorld, we train speakers that
                                         Proceedings of the 35 th International Conference on Machine       can communicate more effectively with a much wider range
                                         Learning, Stockholm, Sweden, PMLR 80, 2018. Copyright 2018
                                         by the author(s).                                                  of listeners given knowledge of their representations.

## Page 2

Learning Policy Representations in Multiagent Systems

2. Preliminaries                                                    work is largely agnostic to the choice of the algorithm, and
                                                                    we restrict our presentation to behavioral cloning, leaving
In this section, we present the necessary background and            other imitation learning paradigms to future work.
notation relevant to the problem setting of this work.
Markov games. We use the classical framework of Markov              3. Learning framework
games (Littman, 1994) to represent multiagent systems.
A Markov game extends the general formulation of par-               The dominant paradigm for unsupervised representation
tially observable Markov decision processes (POMDP) to              learning is to optimize the parameters of a representation
the multiagent setting. In a Markov game, we are given              function that can best explain or generate the observed data.
a set of n agents on a state-space S with action spaces             For instance, the skip-gram objective used for language and
A1 , A2 , · · · , An and observation spaces O1 , O2 , · · · , On    graph data learns representations of words and nodes pre-
respectively. At every time step t, an agent i receives an          dictive of representations of surrounding context (Mikolov
                  (t)                               (t)             et al., 2013; Grover & Leskovec, 2016). Similarly, autoen-
observation oi ∈ Oi and executes an action ai ∈ Ai
based on a stochastic policy π     (i)
                                       : Oi × Ai → [0, 1].          coding objectives, often used for image data, learn represen-
Based on the executed action, the agent receives a reward           tations that can reconstruct the input (Bengio et al., 2009).
  (t)                                             (t+1)
ri : S × Ai → R and the next observation oi               . The     In this work, we wish to learn a representation function
state dynamics are determined by a transition function              that maps episode(s) from an agent policy, π (i) ∈ Π to a
T : S × A1 × · · · × An → S. The agent policies are trained         real-valued vector embedding where Π is a class of repre-
                                                   PH (t)
to maximize their own expected reward r̄i =            t=1 ri       sentable policies. That is, we optimize for the parameters
over a time horizon H.                                              θ for a function fθ : E → Rd where E denotes the space of
                                                                    episodes corresponding to a policy and d is the dimension of
Extended Markov games. In this work, we are interested
                                                                    the embedding. Here, we have assumed the agent policies
in interactions that involve not all but only a subset of agents.
                                                                    are black-boxes, i.e., we can only access them based on
For this purpose, we generalize Markov games as follows.
                                                                    interaction episodes with other agents in a Markov game.
First, we augment the action space of each agent with a
                                                                    Hence, for every agent i, we wish to learn policies using
NO-OP (i.e., no action). Then, we introduce a problem pa-                      (i)          (i)
rameter, 2 ≤ k ≤ n, with the following semantics. During            Ei = ∪j Eij . Here, Eij refers the episode data for inter-
every rollout of the Markov game, all but k agents deter-           actions between agent i and j, but consisting of only the
ministically execute the NO-OP operator while the k agents          observation and action pairs of agent i. For a multiagent sys-
execute actions as per the policies defined on the original         tem, we propose the following auxiliary tasks for learning a
observation and action spaces. Accordingly, we assume that          good representation of an agent’s policy:
each agent receives rewards only in the interaction episode           1. Generative representations. The representation should
it participates in. Informally, the extension allows for multi-          be useful for simulating the agent’s policy.
agent systems where all agents do not necessarily have to             2. Discriminative representations. The representation
participate simultaneously in an interaction. For instance,              should be able to distinguish the agent’s policy with
this allows to consider one-vs-one multiagent tournaments                the policies of other agents.
where only two players participate in any given match.
                                                                    Accordingly, we now propose generative and discriminative
To further introduce the notation, consider a multiagent sys-       objectives for representation learning in multiagent systems.
tem as a generalized Markov game. We denote the set of
agent policies with P = {π (i) }ni=1 , interaction episodes
                                                                    3.1. Generative representations via imitation learning
with E = {EMj }m    j=1 where Mj ⊆ {1, 2, · · · , n}, |Mj | =
k is the set of k agents participating in episode EMj . To sim-     Imitation learning does not require direct access to the re-
plify presentation for the rest of the paper, we assume k = 2       ward signal, making it an attractive task for unsupervised
and, consequently, denote the set of interaction episodes           representation learning. Formally, we are interested in learn-
                                                                                  (i)
between agents i and j as Eij . A single episode, eij ∈ Eij ,       ing a policy πφ : S ×A → [0, 1] for an agent i given access
consists of a sequence of observations and actions for the          to observation and action pairs from interaction episode(s)
specified time horizon, H.                                          involving the agent. For behavioral cloning, we maximize
Imitation learning. Our approach to learning policy repre-          the following (negative)
                                                                                          cross-entropy objective:
                                                                                                                  
sentations relies on behavioral cloning (Pomerleau, 1991)—                                  X h         (i)
                                                                                                                i
a type of imitation learning where we train a mapping from                        Ee∼Ei          log π (a|o) 
                                                                                                        φ
observations to actions in a supervised manner. Although                                  ho,ai∼e

there exist other imitation learning algorithms (e.g., inverse      where the expectation is over interaction episodes of agent i
reinforcement learning, Abbeel & Ng, 2004), our frame-              and the optimization is over the parameters φ.

## Page 3

Learning Policy Representations in Multiagent Systems

Algorithm 1 Learn Policy Embedding Function (fθ )                 tinguish it from other agents. To do so in an unsupervised
input  {Ei }ni=1 – interaction episodes, λ – hyperparameter.      manner, we propose an objective for agent identification
 1: Initialize θ and φ                                            based on the triplet loss directly in the space of embeddings.
 2: for i = 1, 2, . . . , n do                                    To learn a representation for agent i based on interaction
 3:    Sample a positive episode pe ← e+ ∼ Ei                     episodes, we use the representation function fθ to com-
 4:                                e ← e∗ ∼ Ei \e+
       Sample a reference episode rP                              pute three sets of embeddings: (i) a positive embedding
 5:    Compute Im loss ← −             log πφ,θ (a|o, e∗ )        for an episode e+ ∼ Ei involving agent i, (ii) a negative
                                  ho,ai∼e+
                                                                  embedding for an episode e− ∼ Ej involving a random
 6:   for j = 1, 2, . . . , n do
                                                                  agent j 6= i, and (iii) a reference embedding for an episode
 7:      if j 6= i then
                                                                  e∗ ∼ Ei again involving agent i, but different from e+ .
 8:         Sample a negative episode ne ← e− ∼ Ej
                                                                  Given these embeddings, we define the triplet loss:
 9:         Compute Id loss ← dθ (e+ , e− , e∗ )
                                                                        dθ (e+ , e− , e∗ ) =
10:         Set Loss ← Im loss + λ · Id loss                                                                                (2)
                                                                                                                      −2
11:         Update θ and φ to minimize Loss                                   (1 + exp {kre − ne k2 − kre − pe k2 })
12:      end if
                                                                  where pe = fθ (e+ ), ne = fθ (e− ), re = fθ (e∗ ). Intuitively,
13:   end for
                                                                  the loss encourages the positive embedding to be closer
14: end for
                                                                  to the reference embedding than the negative embedding,
output θ
                                                                  which makes the embeddings of the same agent tend to
                                                                  cluster together and be further away from embeddings of
                                                                  other agents. We note that various other notions of distance
Learning individual policies for every agent can be compu-
                                                                  can also be used. The one presented above corresponding
tationally and statistically prohibitive for large-scale multi-
                                                                  to a squared softmax objective (Hoffer & Ailon, 2015).
agent systems, especially when the number of interaction
episodes per agent is small. Moreover, it precludes gener-
                                                                  3.3. Hybrid generative-discriminative representations
alization across the behaviors of such agents. On the other
hand, learning a single policy for all agents increases sam-      Conditional imitation learning encourages fθ to learn repre-
ple efficiency but comes at the cost of reduced modeling          sentations that can learn and simulate the entire policy of the
flexibility in simulating diverse agent behaviors. We offset      agents and agent identification incentivizes representations
this dichotomy by learning a single conditional policy net-       that can distinguish between agent policies. Both objectives
work. To do so, we first specify a representation function,       are complementary, and we combine Eq. (1) and Eq. (2) to
fθ : E → Rd , with parameters θ, where E represents the           get the final objective
                                                                                        used  for representation learning:
space of episodes. We use this embedding to condition the
                                                                                            X                                
                                                                                                   log πφ,θ (a|o, e∗ ) −
policy network. Formally, the policy network is denoted by                              ho,ai∼e                             
                                                                                                 +
πφ,θ : S × A × E → [0, 1] and φ are parameters for the
                                                                                                                            
                                                                        n              |             {z            }        
function mapping the agent observation and embedding to a           1 X                            imitation                
                                                                                                                              (3)
                                                                           Ee+ ∼Ei ,       X
distribution over the agent’s actions.                              n i=1 e∗ ∼Ei \e+  λ
                                                                                       
                                                                                                Ee− ∼Ej [dθ (e+ , e− , e∗ )]
                                                                                                                             
                                                                                                                            
                                                                                        j6=i
The parameters θ and φ for the conditional policy network
                                                                                                                             
                                                                                            |               {z             }
are learned jointly by maximizing the following objective:                                          agent identification
                                                 
          n                                                       where λ > 0 is a tunable hyperparameter that controls
       1X               X
            Ee1 ∼Ei ,    log πφ,θ (a|o, e2 )             (1)    the relative weights of the discriminative and generative
       n i=1 e2 ∼Ei \e1
                           ho,ai∼e1                               terms. The pseudocode for the proposed algorithm is given
For every agent, the objective function samples two distinct      in Algorithm 1. In experiments, we parameterize the condi-
episodes e1 and e2 . The observation and action pairs from        tional policy πθ,φ using neural networks and use stochastic
e2 are used to learn an embedding fθ (e2 ) that conditions        gradient-based methods for optimization.
the policy network trained on observation and action pairs
from e1 . The conditional policy network shares statistical
strength through a common set of parameters for the policy
                                                                  4. Generalization in MAS
network and the representation function across all agents.        Generalization is well-understood for supervised learning—
                                                                  models that shows similar train and test performance exhibit
3.2. Discriminative representations via identification            good generalization. To measure the quality of the learned
                                                                  representations for a multiagent system (MAS), we intro-
An intuitive requirement for any representation function
                                                                  duce a graphical formalism for reasoning about agents and
learned for a multiagent system is that the embeddings
                                                                  their interactions.
should reflect characteristics of an agent’s behavior that dis-

## Page 4

Learning Policy Representations in Multiagent Systems

                 E
                                                                                             1     0 0 1 0    target landmark
                         A            C                                                          Speaker 1
       F
                                                                                                                      N
                                                                                             0 11 0 0 1
                                                                                                                  W       E
                         B            D                                                       Speaker 2
             G                                                                                                        S Listener

        (a) Agent-Interaction Graph                  (b) The RoboSumo environment.          (c) The ParticleWorld environment.
Figure 1: An example of a graph used for evaluating generalization in a multiagent system (a). Illustrations for the
environments used in our experiments: competitive (b) and cooperative (c).

4.1. Generalization across agents & interactions                        Bob (green edges) and generalization is evaluated on unseen
                                                                        interactions involving Charlie and Davis (blue edges). The
In many scenarios, we are interested in generalization of
                                                                        test graph adds both nodes and edges to the train graph.
the policy representation function fθ across novel agents
and interactions in a multiagent system. For instance, we               For brevity, we skip discussion of weaker forms of general-
would like fθ to output useful embeddings for a downstream              ization that involves evaluation of the test performance on
task, even when evaluated with respect to unseen agents and             unseen episodes of an existing training edge (black edge).
interactions. This notion of generalization is best understood
using agent-interaction graphs (Grover et al., 2018).                   4.2. Generalization across tasks
The agent-interaction graph describes interactions between              Since the representation function is learned using an un-
a set of agent policies P and a set of interaction episodes I           supervised auxiliary objective, we test its generalization
through a graph G = (P, I).1 An example graph is shown                  performance by evaluating the usefulness of these embed-
in Figure 1a. The graph represents a multiagent system con-             dings for various kinds downstream tasks described below.
sisting of interactions between pairs of agents, and we will
especially focus on the interactions involving Alice, Bob,              Unsupervised. These embeddings can be used for cluster-
Charlie, and Davis. The interactions could be competitive               ing, visualization, and interpretability of agent policies in
(e.g., a match between two agents) or cooperative (e.g., two            a low-dimensional space. Such semantic associations be-
agents communicating for a navigation task).                            tween the learned embeddings can be defined for a single
                                                                        agent wherein we expect representations for the same agent
We learn the representation function fθ on a subset of the              based on distinct episodes to be embedded close to each
interactions, denoted by the solid black edges in Figure 1a.            other, or across agents wherein agents with similar policies
At test time, fθ is evaluated on some downstream task of                will have similar embeddings on average.
interest. The agents and interactions observed at test time
can be different from those used for training. In particular,           Supervised. Deep neural network representations are es-
we consider the following cases:                                        pecially effective for predictive modeling. In a multiagent
                                                                        setting, the embeddings serve as useful features for learning
Weak generalization.2 Here, we are interested in the gen-               agent properties and interactions, including assignment of
eralization performance of the representation function on               role categories to agents with different skills in a collab-
an unseen interaction between existing agents, all of which             orative setting, or prediction of win or loss outcomes of
are observed during training. This corresponds to the red               interaction matches between agents in a competitive setting.
edge representing the interaction between Alice and Bob in
Figure 1a. From the context of an agent-interaction graph,              Reinforcement. Finally, we can use the learned represen-
the test graph adds only edges to the train graph.                      tation functions to improve generalization of the policies
                                                                        learned from a reinforcement signal in competitive and coop-
Strong generalization. Generalization can also be evalu-                erative settings. We design policy networks that, in addition
ated with respect to unseen agents (and their interactions).            to observations, take embedding vectors of the opposing
This corresponds to the addition of agents Charlie and Davis            agents as inputs. The embeddings are computed from the
in Figure 1a. Akin to a few shot learning setting, we observe           past interactions of the opposing agent either with the agent
a few of their interactions with existing agents Alice and              being trained or with other agents using the representation
   1                                                                    function (Figure 2). Such embeddings play the role of privi-
     If we have more than two participating agents per interaction
episode, we could represent the interactions using a hypergraph.        leged information and allow us to train a policy network that
   2
     Also referred to as intermediate generalization by Grover et al.   uses this information to learn faster and generalize better to
(2018).                                                                 opponents or cooperators unseen at training time.

## Page 5

Learning Policy Representations in Multiagent Systems
                                                                  Table 1: Intra-inter clustering ratios (IICR) and accuracies
                                              previous            for outcome prediction (Acc) for weak (W) and strong (S)
       πψt           et            πA
                                              interactions        generalization on RoboSumo.

                                                                                  IICR (W)        IICR (S)   Acc (W)    Acc(S)
                                        t−1
                                     et−1
                                       t−1                         Emb-Im            0.24           0.23      0.71       0.60
       fθ                         eeet−1          πψt−1            Emb-Id            0.25           0.27      0.67       0.56
                                                                   Emb-Hyb          0.22            0.21      0.73       0.56
                                                                  The maximum length (or horizon) of any episode is 500
Figure 2: Illustration of the proposed model for optimizing a     time steps, after which the episode is declared a draw. To
policy πψ that conditions on an embedding of the opponent         evaluate weak generalization, we sample a connected sub-
policy πA . At time t, the pre-trained representation func-       graph for training with approximately 60% of the edges
tion fθ computes the opponent embedding based on a past           preserved for training, and remaining split equally for vali-
interaction et−1 . We optimize πψ to maximize the expected        dation and testing. For strong generalization, we preserve
rewards in its current interactions et with the opponent.         15 agents and their interactions with each other for training,
                                                                  and similarly, 5 agents and their within-group interactions
5. Evaluation methodology & results                               each for validation and testing.

We evaluate the proposed framework for both compet-               5.1.1. E MBEDDING ANALYSIS
itive and collaborative environments on various down-
stream machine learning tasks. In particular, we use the          To evaluate the robustness of the embeddings, we compute
RoboSumo and ParticleWorld environments for the                   multiple embeddings for each policy based on different
competitive and collaborative scenarios, respectively. We         episodes of interaction at test time. Our evaluation metric
consider the embedding objectives in Eq. (1), Eq. (2),            is based on the intra- and inter-cluster Euclidean distances
and Eq. (3) independently and refer to them as Emb-Im,            between embeddings. The intra-cluster distance for an agent
Emb-Id, and Emb-Hyb respectively. The hyperparam-                 is the average pairwise distance between its embeddings
eter λ for Emb-Hyb is chosen by grid search over λ ∈              computed on the set of test interaction episodes involving
{0.01, 0.05, 0.1, 0.5} on a held-out set of interactions.         the agent. Similarly, the inter-cluster distance is the average
                                                                  pairwise distance between the embeddings of an agent with
In all our experiments, the representation function fθ is spec-                                        (i) i
                                                                  those of other agents. Let Ti = {tc }nc=1     denote the set of
ified through a multi-layer perceptron (MLP) that takes as        test interactions involving agent i. We define the intra-inter
input an episode and outputs an embedding of that episode.        cluster ratio (IICR) as:
In particular, the MLP takes as input a single (observa-                           1
                                                                                      Pn 1 Pni Pni             (i)     (i)
tion, action) pair to output an intermediate embedding. We                        n    i=1 n2i   a=1     b=1 kta − tb k2
                                                                      IICR =                                                    .
average the intermediate embeddings for all (observation,                            1
                                                                                         n P
                                                                                         P    n
                                                                                                  1
                                                                                                      Pi n
                                                                                                      n    Pj (i)        (j)
                                                                                 n(n−1)         ni nj         kt a  −  t b   k2
action) pairs in an episode to output an episode embedding.                            i=1 j6=i       a=1 b=1
To condition a policy network on the embedding, we sim-
ply concatenate the observation fed as input to the network       The intra-inter clustering ratios are reported in Table 1. A
with the embedding. Experimental setup and other details          ratio less than 1 suggests that there is signal that identi-
beyond what we state below are deferred to the Appendix.          fies the agent, and the signal is stronger for lower ratios.
                                                                  Even though this task might seem especially suited for the
                                                                  agent identification objective, we interestingly find that the
5.1. The RoboSumo environment
                                                                  Emb-Im attains lower clustering ratios than Emb-Id for
For the competitive environment, we use RoboSumo (Al-             both weak and strong generalization. Emb-Hyb outper-
Shedivat et al., 2018)—a 3D environment with simulated            forms both these methods. We qualitatively visualize the
physics (based on MuJoCo (Todorov et al., 2012)) that al-         embeddings learned using Emb-Hyb by projecting them on
lows agents to control multi-legged 3D robots and compete         the leading principal components, as shown in Figures 3a
against each other in continuous-time wrestling games (Fig-       and 3b for 10 test interaction episodes of 5 randomly se-
ure 1b). For our analysis, we train a diverse collection of       lected agents in the weak and strong generalization settings
25 agents, some of which are trained via self-play and oth-       respectively.
ers are trained in pairs concurrently using Proximal Policy
Optimization (PPO) algorithm (Schulman et al., 2017).             5.1.2. O UTCOME PREDICTION
We start with a fully connected agent-interaction graph           We can use these embeddings directly for training a classi-
(clique) of 25 agents. Every edge in this graph corresponds       fier to predict the outcome of an episode (win/loss/draw).
to 10 rollout episodes involving the corresponding agents.        For classification, we use an MLP with 3 hidden layers

## Page 6

Learning Policy Representations in Multiagent Systems




            third eigenvector                                            third eigenvector                                                       third eigenvector                                          third eigenvector


                sec                                                          sec                                                                     sec                                                        sec
                           ond                                                          ond                                                                     ond                                                        ond
                                eige                                                         eige                                                                    eige                                                       eige
                                  nve                       ctor                               nve                      ctor                                           nve                      ctor                              nve                      ctor
                                       ctor   first eigenve                                         ctor   first eigenve                                                    ctor   first eigenve                                       ctor   first eigenve

                                (a) RoboSumo: Weak                                     (b) RoboSumo: Strong                                 (c) ParticleWorld: Weak (d) ParticleWorld: Strong
 Figure 3: Embeddings learned using Emb-Hyb for 10 test interaction episodes of 5 agents projected on the first three
 principal components for RoboSumo and ParticleWorld. Color denotes agent policy.

                                              Train                                                        Test                                                                     Train                                                       Test
           1.00                                                          0.8                                                                     1.00                                                       1.00
                                                                         0.6

Win rate                                                                                                                              Win rate
           0.75                                                                                                                                  0.75                                                       0.75
                                                                                                                                                                                     PPO
                                                 PPO                     0.4                                                                                                         PPO + Emb-online
           0.50                                                                                                                                  0.50                                                       0.50
                                                 PPO + Emb-Im                                                                                                                        PPO + Emb-offline
                                                 PPO + Emb-Id                                                                                                                        PPO + Emb-zero
           0.25                                                          0.2                                                                     0.25                                                       0.25
                                                 PPO + Emb-Hyb                                                                                                                       PPO + Emb-rand

                                 0            1000                 2000       0                            1000                2000                                    0             1000              2000       0                             1000              2000
                                                                     Iteration                                                                                                                           Iteration
 Figure 4: Average win rates of the newly trained agents against 5 training agent and 5 testing agents. The left two charts
 compare baseline with policies that make use of Emb-Im, Emb-Id, and Emb-Hyb (all computed online). The right two
 charts compare different embeddings used at evaluation time (all embedding-conditioned policies use Emb-Hyb). At each
 iteration, win rates were computed based on 50 1-on-1 games. Each agent was trained 3 times, each time from a different
 random initialization. Shaded regions correspond to 95% CI.

 of 100 units each and the learning objective minimizes the                                                                                  dings for each opponent are either computed online, i.e.,
 cross entropy error. The input to the classifier are the embed-                                                                             based on an interaction episode rolled out during training at
 dings of the two agents involved in the episode. The results                                                                                a previous time step (Figure 2), or offline, i.e., pre-computed
 are reported in Table 1. Again, imitation based methods                                                                                     before training the new agent using only interactions be-
 seem more suited for this task with Emb-Hyb and Emb-Im                                                                                      tween the pre-trained opponents.
 outperforming other methods for weak and strong general-
                                                                                                                                             Figure 4 shows the average win rates against the set of train-
 ization respectively.
                                                                                                                                             ing and testing opponents for the baseline and our agents
                                                                                                                                             that use different types of embeddings. While every new
 5.1.3. P OLICY OPTIMIZATION
                                                                                                                                             agent is able to achieve almost 100% win rate against the
Here we ask whether embeddings can be used to improve                                                                                        training opponents, we see that the agents that condition
learned policies in a reinforcement learning setting both in                                                                                 their policies on the opponent’s embeddings perform better
terms of end performance and generalization. To this end,                                                                                    on the held-out set of opponents, i.e., generalize better, with
we select 5 training, 5 validation, and 5 testing opponents                                                                                  the best performance achieved with Emb-Hyb. We also
from the pool of 25 pre-trained agents. Next, we train a new                                                                                 note that embeddings computed offline turn out to lead to
agent with reinforcement learning to compete against the                                                                                     better performance than if computed online3 . As an ablation
selected 5 training opponents; the agent is trained concur-                                                                                  test, we also evaluate our agents when they are provided
rently against all 5 opponents using a distributed version of                                                                                an incorrect embedding (either all zeros, Emb-zero, or
PPO algorithm, as described in Al-Shedivat et al. (2018).                                                                                    an embedding selected for a different random opponent,
Throughout training, we evaluate new agents on the 5 testing                                                                                 Emb-rand) and observe that such embeddings lead to a
opponents and record the average win and draw rates.                                                                                         degradation in performance4 .
                                                                                                                                                3
 Using this setup, we compare a baseline agent with                                                                                               Perhaps, this is due to differences in the interactions of the
 MLP-based policy with an agent whose policy takes 100-                                                                                      opponents between themselves and with the new agent that the
 dimensional embeddings of the opponents as additional in-                                                                                   embedding network was not able to capture entirely.
                                                                                                                                                4
                                                                                                                                                  Performance decrease is most significant for Emb-zero,
 puts at each time step and uses that information to condition
                                                                                                                                             which is an out-of-distribution all-zeros vector.
 its behavior on the opponent’s representation. The embed-

## Page 7

Learning Policy Representations in Multiagent Systems

                 Emb-Hyb vs. PPO      Emb-Hyb vs. Emb-Im          Emb-Hyb vs. Emb-Id         Emb-Im vs. PPO    Emb-Im vs. Emb-Id        Emb-Id vs. PPO
       1.0


Rate   0.5


       0.0
             0             1000           0          1000         0          1000        0            1000    0           1000      0            1000
                     Win           Loss            Draw                             Iteration

Figure 5: Win, loss, and draw rates plotted for the first agent in each pair. Each pair of agents was evaluated after each
training iteration on 50 1-on-1 games; curves are based on 5 evaluation runs. Shaded regions correspond to 95% CI.

                                                                                       Table 2: Intra-inter clustering ratios (IICR) for weak (W)
                           PPO - 1    0.51    0.44        0.36   0.32
                                                                                       and strong (S) generalization on ParticleWorld. Lower
                  PPO + Emb-Im - 2    0.55    0.49        0.55   0.36                  is better.
                                                                                                                  IICR (W) IICR (S)
                   PPO + Emb-Id - 3   0.62    0.44        0.50   0.42                              Emb-Im            0.58        0.86
                                                                                                   Emb-Id           0.50         0.82
                 PPO + Emb-Hyb - 4    0.67    0.61        0.57   0.48                              Emb-Hyb           0.54        0.85
                                          1    2           3      4
                                                                                       Table 3: Average train and test rewards for speaker policies
Figure 6: Win rates for agents specified in each row at                                on ParticleWorld.
computed at iteration 1000.                                                                                               Train       Test
                                                                                            MADDPG                       −11.66 −18.99
Finally, to evaluate strong generalization in the RL set-                                   MADDPG + Emb-Im              −11.68 −17.75
ting, we pit the newly trained baseline and agents with                                     MADDPG + Emb-Id              −11.68 −17.68
embedding-conditional policies against each other. Since                                    MADDPG + Emb-Hyb −11.77 −17.20
the embedding network has never seen the new agents, it
must exhibit strong generalization to be useful in such set-                           and vice-versa, giving an extremely sparse agent-interaction
ting. The results are give in Figures 5 and 6. Even though                             graph. We explicitly encoded diversity in these speakers
the margin is not very large, the agents that use Emb-Hyb                              and listener agents by masking bits in the communication
perform the best on average.                                                           channel. In particular, we masked 1 or 2 randomly selected
                                                                                       bits
                                                                                          for 7every  speaker agent in the graph to give a total of
                                                                                        7
                                                                                                 
5.2. The ParticleWorld environment                                                      1   +   2  =  28 distinct speaker agents. Depending on the
                                                                                       neighboring speaker agents in the agent-interaction graph,
For the collaborative setting, we evaluate the framework on
                                                                                       the listener agents also show diversity in the learned policies.
the ParticleWorld environment for cooperative com-
                                                                                       The policies are learned using multiagent deep deterministic
munication (Mordatch & Abbeel, 2018; Lowe et al., 2017).
                                                                                       policy gradients (MADDPG, Lowe et al., 2017).
The environment consists of a continuous 2D grid with 3
landmarks and two kinds of agents collaborating to navigate                            In this environment, the speakers and listeners are tightly
to a common landmark goal (Figure 1c). At the beginning                                coupled. Hence we vary the setup used previously in the
of every episode, the speaker agent is shown the RGB color                             competitive scenario. We wish to learn embeddings of lis-
of a single target landmark on the grid. The speaker then                              teners based on their interactions with speakers. Since the
communicates a fixed length binary message to the listener                             agent-interaction graph is bipartite, we use the embeddings
agent. Based on the received messages, the listener agent                              of listener agents to condition a shared policy network for
the moves in a particular direction. The final reward, shared                          the respective speaker agents.
across the speaker and listener agents, is the distance of the
listener to the target landmark after a fixed time horizon.                            5.2.1. E MBEDDING ANALYSIS
The agent-interaction graph for this environment is bipar-                             For the weak generalization setting, we remove an outgoing
tite with only cross edges between speaker and listener                                edge from every listener agent in the original graph to obtain
agents. Every interaction edge in this graph corresponds                               the training graph. In the case of strong generalization, we
to 1000 rollout episodes where the maximum length of any                               set aside 7 listener agents (and their outgoing edges) each
episode is 25 steps. We pretrain 28 MLP parameterized                                  for validation and testing while the representation function
speaker and listener agent policies. Every speaker learns                              is learned on the remaining 14 listener agents and their
through communication with only two different listeners                                interactions. The intra-inter clustering ratios are shown

## Page 8

Learning Policy Representations in Multiagent Systems

in Table 2, and the projections of the embeddings learned               useful for several downstream tasks. This extends the use of
using Emb-Hyb are visualized in Figure 3c and Figure 3d                 deep neural networks in multiagent systems to applications
for weak and strong generalization respectively. In spite of            beyond traditional reinforcement learning and predictive
the high degree of sparsity in the training graph, the intra-           modeling (Mnih et al., 2015; Hoshen, 2017).
inter clustering ratio for the test interaction embeddings is
                                                                        Both the generative and discriminative components of our
less than unity suggesting an agent-specific signal. Emb-id
                                                                        framework have been explored independently in prior work.
works particularly well in this environment, achieving best
                                                                        Imitation learning has been extensively studied in the single-
results for both weak and strong generalization.
                                                                        agent setting and recent work by Le et al. (2017) proposes an
                                                                        algorithm for imitation in a coordinated multiagent system.
5.2.2. P OLICY OPTIMIZATION
                                                                        Wang et al. (2017) proposed an imitation learning algorithm
Here, we are interested in learning speaker agents that can             for learning robust controllers with few expert demonstra-
communicate more effectively with a much wider range of                 tions in a single-agent setting that conditions the policy
listeners given knowledge of their embeddings. Referring                network on an inference network, similar to the encoder
back to Figure 2, we learn a policy πψ for a speaker agent              in our framework. In another recent work, Li et al. (2017)
that conditions on the representation function fθ for the               propose an algorithm for learning interpretable representa-
listener agents. For cooperative communication, we con-                 tions using generative adversarial imitation learning. Agent
sider interactions with 14 pre-trained listener agents split            identification which represents the discriminative term in
as 6 training, 4 validation, and 4 test agents.5 Similar to             the learning objective is inspired from triplet losses and
the competitive setting, we compare performance against                 Siamese networks that are used for learning representations
a baseline speaker agent that does not have access to any               of data using distance comparisons (Hoffer & Ailon, 2015).
privilege information about the listeners. We summarize
                                                                        A key contribution of this work is a principled methodology
the results for the best validated models during training and
                                                                        for evaluating generalization of representations in multia-
100 interaction episodes per test listener agent across 5 ini-
                                                                        gent systems based on the graphs of the agent interactions.
tializations in Table 3. From the results, we observe that
                                                                        Graphs are a fundamental abstraction for modeling rela-
online embedding based methods can generalize better than
                                                                        tional data, such as the interactions arising in multiagent
the baseline methods. The baseline MADDPG achieves the
                                                                        systems (Zhou et al., 2016a;b; Chen et al., 2017; Battaglia
lowest training error, but fails to generalize well enough and
                                                                        et al., 2016; Hoshen, 2017) and concurrent work proposes
incurs a low average reward for the test listener agents.
                                                                        to learn such graphs directly from data (Kipf et al., 2018).

6. Discussion & Related Work                                            7. Conclusion & Future Work
Agent modeling is a well-studied topic within multiagent
                                                                        In this work, we presented a framework for learning rep-
systems. See Albrecht & Stone (2017) for an excellent
                                                                        resentations of agent policies in multiagent systems. The
recent survey on this subject. The vast majority of literature
                                                                        agent policies are accessed using a few interaction episodes
concerns with learning models for a specific predictive task.
                                                                        with other agents. Our learning objective is based on a novel
Predictive tasks are typically defined over actions, goals,
                                                                        combination of a generative component based on imitation
and beliefs of other agents (Stone & Veloso, 2000). In
                                                                        learning and a discriminative component for distinguish-
competitive domains such as Poker and Go, such tasks are
                                                                        ing the embeddings of different agent policies. Our overall
often integrated with domain-specific heuristics to model
                                                                        framework is unsupervised, sample-efficient, and domain-
opponents and learn superior policies (Rubin & Watson,
                                                                        agnostic, and hence can be readily extended to many en-
2011; Mnih et al., 2015). Similarly, intelligent tutoring
                                                                        vironments and downstream tasks. Most importantly, we
systems take into account pedagogical features of students
                                                                        showed the role of these embeddings as privileged infor-
and teachers to accelerate learning of desired behaviors in a
                                                                        mation for learning more adaptive agent policies in both
collaborative environment (McCalla et al., 2000).
                                                                        collaborative and competitive settings.
In this work, we proposed an approach for modeling agent
                                                                        In the future, we would like to explore multiagent systems
behavior in multiagent systems through unsupervised rep-
                                                                        with more than two agents participating in the interactions.
resentational learning of agent policies. Since we sidestep
                                                                        Semantic interpolation of policies directly in the embedded
any domain specific assumptions and learn in an unsuper-
                                                                        space in order to obtain a policy with desired behaviors
vised manner, our framework learns representations that are
                                                                        quickly is another promising direction. Finally, it would be
   5
     None of the methods considered were able to learn a non-           interesting to extend and evaluate the proposed framework to
trivial speaker agent when trained simultaneously with all 28 lis-      learn representations for history dependent policies such as
tener agents. Hence, we simplified the problem by considering the       those parameterized by long short-term memory networks.
14 listener agents that attained the best rewards during pretraining.

## Page 9

Learning Policy Representations in Multiagent Systems

Acknowledgements                                               Hoshen, Y. VAIN: Attentional multi-agent predictive mod-
                                                                 eling. In Advances in Neural Information Processing
We are thankful to Lisa Lee, Daniel Levy, Jiaming Song, and      Systems, 2017.
everyone at OpenAI for helpful comments and discussion.
AG is supported by a Microsoft Research PhD Fellowship.        Kingma, D. P. and Ba, J. Adam: A method for stochastic
MA is partially supported by NIH R01GM114311. JKG                optimization. In International Conference on Learning
is partially supported by the Army Research Laboratory           Representations, 2015.
through the Army High Performance Computing Research
Center under Cooperative Agreement W911NF-07-2-0027.           Kipf, T., Fetaya, E., Wang, K.-C., Welling, M., and Zemel,
                                                                 R. Neural relational inference for interacting systems. In
                                                                 International Conference on Machine Learning, 2018.
References
                                                               Le, H. M., Yue, Y., and Carr, P. Coordinated multi-agent im-
Abbeel, P. and Ng, A. Y. Apprenticeship learning via inverse
                                                                 itation learning. In International Conference on Machine
  reinforcement learning. In International Conference on
                                                                 Learning, 2017.
  Machine Learning, 2004.
                                                               Li, Y., Song, J., and Ermon, S. Inferring the latent struc-
Al-Shedivat, M., Bansal, T., Burda, Y., Sutskever, I., Mor-      ture of human decision-making from raw visual inputs.
  datch, I., and Abbeel, P. Continuous adaptation via meta-      In Advances in Neural Information Processing Systems,
  learning in nonstationary and competitive environments.        2017.
  In International Conference on Learning Representations,
  2018.                                                        Littman, M. L. Markov games as a framework for multi-
                                                                 agent reinforcement learning. In International Confer-
Albrecht, S. V. and Stone, P. Autonomous agents modeling         ence on Machine Learning, 1994.
  other agents: A comprehensive survey and open problems.
  arXiv preprint arXiv: 1709.08071, 2017.                      Lowe, R., Wu, Y., Tamar, A., Harb, J., Abbeel, P., and Mor-
                                                                 datch, I. Multi-agent actor-critic for mixed cooperative-
Battaglia, P., Pascanu, R., Lai, M., Rezende, D. J., et al.      competitive environments. In Advances in Neural Infor-
  Interaction networks for learning about objects, relations     mation Processing Systems, 2017.
  and physics. In Advances in Neural Information Process-      McCalla, G., Vassileva, J., Greer, J., and Bull, S. Active
  ing Systems, 2016.                                            learner modelling. In Intelligent tutoring systems, pp.
                                                                53–62. Springer, 2000.
Bengio, Y. et al. Learning deep architectures for ai. Foun-
  dations and trends R in Machine Learning, 2(1):1–127,        Mikolov, T., Sutskever, I., Chen, K., Corrado, G. S., and
  2009.                                                         Dean, J. Distributed representations of words and phrases
                                                                and their compositionality. In Advances in Neural Infor-
Chen, M., Zhou, Z., and Tomlin, C. J. Multiplayer reach-        mation Processing Systems, 2013.
  avoid games via pairwise outcomes. IEEE Transactions
  on Automatic Control, 62(3):1451–1457, 2017.                 Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness,
                                                                J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidje-
Ferber, J. Multi-agent systems: An introduction to dis-         land, A. K., Ostrovski, G., et al. Human-level control
  tributed artificial intelligence, volume 1. Addison-Wesley    through deep reinforcement learning. Nature, 518(7540):
  Reading, 1999.                                                529–533, 2015.

Grover, A. and Leskovec, J. node2vec: Scalable feature         Mordatch, I. and Abbeel, P. Emergence of grounded com-
  learning for networks. In SIGKDD Conference on Knowl-         positional language in multi-agent populations. In AAAI
  edge Discovery and Data Mining, 2016.                         Conference on Artificial Intelligence, 2018.

Grover, A., Al-Shedivat, M., Gupta, J. K., Burda, Y., and      Pomerleau, D. A. Efficient training of artificial neural net-
  Edwards, H. Evaluating generalization in multiagent            works for autonomous navigation. Neural Computation,
  systems using agent-interaction graphs. In International       3(1):88–97, 1991.
  Conference on Autonomous Agents and Multiagent Sys-          Rubin, J. and Watson, I. Computer poker: A review. Artifi-
  tems, 2018.                                                    cial intelligence, 175(5-6):958–987, 2011.
Hoffer, E. and Ailon, N. Deep metric learning using triplet    Schulman, J., Wolski, F., Dhariwal, P., Radford, A., and
  network. In International Workshop on Similarity-Based         Klimov, O. Proximal policy optimization algorithms.
 Pattern Recognition, pp. 84–92. Springer, 2015.                 arXiv preprint arXiv:1707.06347, 2017.

## Page 10

Learning Policy Representations in Multiagent Systems

Stone, P. and Veloso, M. Multiagent systems: A survey from   Wooldridge, M. An introduction to multiagent systems. John
  a machine learning perspective. Autonomous Robots, 8        Wiley & Sons, 2009.
  (3):345–383, 2000.
                                                             Zhou, Z., Bambos, N., and Glynn, P. Dynamics on linear in-
Todorov, E., Erez, T., and Tassa, Y. MuJoCo: A physics         fluence network games under stochastic environments. In
  engine for model-based control. In International Confer-     International Conference on Decision and Game Theory
  ence on Intelligent Robots and Systems, 2012.                for Security, 2016a.
Wang, Z., Merel, J., Reed, S., Wayne, G., de Freitas, N.,    Zhou, Z., Yolken, B., Miura-Ko, R. A., and Bambos, N. A
 and Heess, N. Robust imitation of diverse behaviors.          game-theoretical formulation of influence networks. In
 In Advances in Neural Information Processing Systems,         American Control Conference, 2016b.
 2017.

## Page 11

Learning Policy Representations in Multiagent Systems

A. Experimental Setup                                            ParticleWorld Environment
RoboSumo Environment                                             The overall continuous observation and discrete action space
                                                                 for the speaker agents are 3 and 7 dimensions respectively.
To limit the scope of our study, we restrict agent morpholo-     For the listener agents, the observation and action spaces
gies to only 4-leg robots. During the game, observations of      are 15 and 5 dimensions respectively.
each agent were represented by a 120-dimensional vector
comprised of positions and velocities of its own body and        N ETWORK A RCHITECTURE
positions of the opponent’s body; agent’s actions were 8-
dimensional vectors that represented torques applied to the      Agent policies and shared critic (i.e., a value function) are
corresponding joints.                                            parameterized as multi-layer perceptrons (MLPs) with 2
                                                                 hidden layers of 64 units each. The observation space for
N ETWORK A RCHITECTURE                                           the speaker is small (3 dimensions), and a small embedding
                                                                 of size 5 for the listener policy gives good performance.
Agent policies are parameterized as multi-layer perceptrons      For the embedding network, we again used an MLP with 2
(MLPs) with 2 hidden layers of 90 units each. For the            hidden layers of 100 units each.
embedding network, we used another MLP network with 2
hidden layers of 100 units each to give an embedding of size     P OLICY O PTIMIZATION
100. For the conditioned policy network we also reduce the
hidden layer size to 64 units each.                              For learning the initial population of listener and agent poli-
                                                                 cies, we use multiagent deep deterministic policy gradi-
P OLICY O PTIMIZATION                                            ents (MADDPG) as the base algorithm (Lowe et al., 2017).
                                                                 Adam optimizer (Kingma & Ba, 2015) with a learning rate
For learning the population of agents, we use the distributed    of 4 × 10−3 was used for optimization. Replay buffer size
version of PPO algorithm as described in (Al-Shedivat et al.,    was set to 106 timesteps.
2018) with 2 × 10−3 learning rate,  = 0.2, 16,000 time
steps per update with 6 epochs 4,000 time steps per batch.       T RAINING
T RAINING                                                        We first train 28 speaker-listener pairs using the MADDPG
                                                                 algorithm. From this collection of 28 speakers, we train
For our analysis, we train a diverse collection of 25 agents,    another set of 28 listeners, each trained to work with a
some of which are trained via self-play and others are trained   speaker pair, forming a bipartite agent-interaction graph.
in pairs concurrently, forming a clique agent-interaction        We choose the best 14 listeners for later experiments.
graph.

                              1                                              Speaker                       Listener
                10                         2



        9                                          3                         1                                    1


                                                                             2                                    2

        8                                          4                        3                                     3


                                                                             4                                    4
                 7                         5
                              6
                                                                            5                                     5
Figure 7: An example clique agent interaction graph with
10 agents.
                                                                 Figure 8: An example bipartite agent interaction graph with
                                                                 5 speakers and 5 listeners.
