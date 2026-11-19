# Multi-agent Reinforcement Learning in Sequential Social Dilemmas

Source: https://storage.googleapis.com/deepmind-media/papers/multi-agent-rl-in-ssd.pdf

## Page 1

Multi-agent Reinforcement Learning in
                               Sequential Social Dilemmas

                     Joel Z. Leibo1                          Vinicius Zambaldi1                     Marc Lanctot
                  DeepMind, London, UK                       DeepMind, London, UK               DeepMind, London, UK
                      jzl@google.com                         vzambaldi@google.com                lanctot@google.com

                                            Janusz Marecki                        Thore Graepel
                                         DeepMind, London, UK                 DeepMind, London, UK
                                           tartel@google.com                    thore@google.com


ABSTRACT                                                                    The theory of repeated general-sum matrix games pro-
Matrix games like Prisoner’s Dilemma have guided research                vides a framework for understanding social dilemmas. Fig.
on social dilemmas for decades. However, they necessarily                1 shows payoff matrices for three canonical examples: Pris-
treat the choice to cooperate or defect as an atomic action.             oner’s Dilemma, Chicken, and Stag Hunt. The two actions
In real-world social dilemmas these choices are temporally               are interpreted as cooperate and defect respectively. The
extended. Cooperativeness is a property that applies to poli-            four possible outcomes of each stage game are R (reward
cies, not elementary actions. We introduce sequential social             of mutual cooperation), P (punishment arising from mu-
dilemmas that share the mixed incentive structure of matrix              tual defection), S (sucker outcome obtained by the player
game social dilemmas but also require agents to learn poli-              who cooperates with a defecting partner), and T (tempta-
cies that implement their strategic intentions. We analyze               tion outcome achieved by defecting against a cooperator).
the dynamics of policies learned by multiple self-interested             A matrix game is a social dilemma when its four payoffs
independent learning agents, each using its own deep Q-                  satisfy the following social dilemma inequalities (this formu-
network, on two Markov games we introduce here: 1. a fruit               lation from [3]):
Gathering game and 2. a Wolfpack hunting game. We char-
                                                                            1. R > P        Mutual cooperation is preferred to mutual
acterize how learned behavior in each domain changes as a
                                                                               defection.                                         (1)
function of environmental factors including resource abun-
dance. Our experiments show how conflict can emerge from                    2. R > S        Mutual cooperation is preferred to being
competition over shared resources and shed light on how                        exploited by a defector.                          (2)
the sequential nature of real world social dilemmas affects
cooperation.                                                                3. 2R > T + S This ensures that mutual cooperation is
                                                                               preferred to an equal probability of unilateral cooper-
                                                                               ation and defection.                                (3)
CCS Concepts
•Computing methodologies → Multi-agent reinforce-                           4. either greed : T > R      Exploiting a cooperator is
ment learning; Agent / discrete models; Stochastic games;                      preferred over mutual cooperation
                                                                               or     fear : P > S     Mutual defection is preferred
                                                                               over being exploited.                             (4)
Keywords
Social dilemmas, cooperation, Markov games, agent-based                     Matrix Game Social Dilemmas (MGSD) have been fruit-
social simulation, non-cooperative games                                 fully employed as models for a wide variety of phenomena
                                                                         in theoretical social science and biology. For example, there
                                                                         is a large and interesting literature concerned with mecha-
1.     INTRODUCTION                                                      nisms through which the socially preferred outcome of mu-
  Social dilemmas expose tensions between collective and                 tual cooperation can be stabilized, e.g., direct reciprocity [4,
individual rationality [1]. Cooperation makes possible bet-              5, 6, 7], indirect reciprocity [8], norm enforcement [9, 10],
ter outcomes for all than any could obtain on their own.                 simple reinforcement learning variants [3], multiagent rein-
However, the lure of free riding and other such parasitic                forcement learning [11, 12, 13, 14, 15], spatial structure [16],
strategies implies a tragedy of the commons that threatens               emotions [17], and social network effects [18, 19].
the stability of any cooperative venture [2].                               However, the MGSD formalism ignores several aspects of
                                                                         real world social dilemmas which may be of critical impor-
1
    These authors contributed equally.                                   tance.

                                                                            1. Real world social dilemmas are temporally extended.
Appears in: Proceedings of the 16th International Confer-
ence on Autonomous Agents and Multiagent Systems (AA-
MAS 2017), S. Das, E. Durfee, K. Larson, M. Winikoff                        2. Cooperation and defection are labels that apply to poli-
(eds.), May 8–12, 2017, São Paulo, Brazil.                                    cies implementing strategic decisions.
Copyright © 2017, International Foundation for Autonomous Agents and
Multiagent Systems (www.ifaamas.org). All rights reserved.                  3. Cooperativeness may be a graded quantity.

## Page 2

C      D            Chicken    C      D          Stag Hunt    C      D          Prisoners    C      D
          C    R, R   S, T            C       3, 3   1, 4           C        4, 4   0, 3            C       3, 3   0, 4
          D    T, S   P, P            D       4, 1   0, 0           D        3, 0   1, 1            D       4, 0   1, 1


Figure 1: Canonical matrix game social dilemmas. Left: Outcome variables R, P , S, and T are mapped to
cells of the game matrix. Right: The three canonical matrix game social dilemmas. By convention, a cell of
X, Y represents a utility of X to the row player and Y to the column player. In Chicken, agents may defect out
of greed. In Stag Hunt, agents may defect out of fear of a non-cooperative partner. In Prisoner’s Dilemma,
agents are motivated to defect out of both greed and fear simultaneously.


  4. Decisions to cooperate or defect occur only quasi-si-
     multaneously since some information about what player
     2 is starting to do can inform player 1’s decision and
     vice versa.


  5. Decisions must be made despite only having partial
     information about the state of the world and the ac-
     tivities of the other players.

   We propose a Sequential Social Dilemma (SSD) model to
better capture the above points while, critically, maintaining
the mixed motivation structure of MGSDs. That is, analo-
gous inequalities to (1) – (4) determine when a temporally-
extended Markov game is an SSD.
   To demonstrate the importance of capturing sequential
structure in social dilemma modeling, we present empiri-           Figure 2: Venn diagram showing the relationship
cal game-theoretic analyses [20, 21] of SSDs to identify the       between Markov games, repeated matrix games,
empirical payoff matrices summarizing the outcomes that            MGSDs, and SSDs. A repeated matrix game is an
would arise if cooperate and defect policies were selected as      MGSD when it satisfies the social dilemma inequal-
one-shot decisions. The empirical payoff matrices are them-        ities (eqs. 1 – 4). A Markov game with |S| > 1 is
selves valid matrix games. Our main result is that both            an SSD when it can be mapped by empirical game-
of the SSDs we considered, Gathering and Wolfpack, have            theoretic analysis (EGTA) to an MGSD. Many SSDs
empirical payoff matrices that are Prisoner’s Dilemma (PD).        may map to the same MGSD.
This means that if one were to adhere strictly to the MGSD-
modeling paradigm, PD models should be proposed for both
situations. Thus any conclusions reached from simulating           2.    DEFINITIONS AND NOTATION
them would necessarily be quite similar in both cases (and            We model sequential social dilemmas as general-sum Markov
to other studies of iterated PD). However, when viewed as          (simultaneous move) games with each agent having only a
SSDs, the formal equivalence of Gathering and Wolfpack             partial observation onto their local environment. Agents
disappears. They are clearly different games. In fact, there       must learn an appropriate policy while coexisting with one
are simple experimental manipulations that, when applied           another. A policy is considered to implement cooperation
to Gathering and Wolfpack, yield opposite predictions con-         or defection by properties of the realizations it generates. A
cerning the emergence and stability of cooperation.                Markov game is an SSD if and only if it contains outcomes
   More specifically, we describe a factor that promotes the       arising from cooperation and defection policies that satisfy
emergence of cooperation in Gathering while discouraging           the same inequalities used to define MGSDs (eqs. 1 – 4).
its emergence in Wolfpack, and vice versa. The straight-           This definition is stated more formally in sections 2.1 and
forward implication is that, for modeling real-world social        2.2 below.
dilemmas with SSDs, the choice of whether to use a Gathering-
like or Wolfpack-like model is critical. And the differences       2.1    Markov Games
between the two cannot be captured by MGSD modeling.                  A two-player partially observable Markov game M is de-
   Along the way to these results, the present paper also          fined by a set of states S and an observation function O :
makes a small methodological contribution. Owing to the            S ×{1, 2} → Rd specifying each player’s d-dimensional view,
greater complexity arising from their sequential structure, it     along with two sets of actions allowable from any state A1
is more computationally demanding to find equilibria of SSD        and A2 , one for each player, a transition function T : S ×
models than it is for MGSD models. Thus the standard evo-          A1 × A2 → ∆(S), where ∆(S) denotes the set of discrete
lution and learning approaches to simulating MGSDs cannot          probability distributions over S, and a reward function for
be applied to SSDs. Instead, more sophisticated multiagent         each player: ri : S × A1 × A2 → R for player i. Let Oi =
reinforcement learning methods must be used (e.g [22, 23,          {oi | s ∈ S, oi = O(s, i)} be the observation space of player i.
24]). In this paper we describe how deep Q-networks (e.g           To choose actions, each player uses policy πi : Oi → ∆(Ai ).
[25]) may be applied to this problem of finding equilibria of         For temporal discount factor γ ∈ [0, 1] we can define the
SSDs.                                                              long-term payoff Vi~π (s0 ) to player i when the joint policy

## Page 3

~π = (π1 , π2 ) is followed starting from state s0 ∈ S.

                                                    "∞                 #
                                                     X
 Vi~π (s0 ) = E~at ∼~π(O(st )),st+1 ∼T (st ,~at )           t
                                                          γ ri (st , ~at ) . (5)
                                                    t=0

  Matrix games are the special case of two-player perfectly
observable (Oi (s) = s) Markov games obtained when |S| =
1. MGSDs also specify A1 = A2 = {C, D}, where C and D
are called (atomic) cooperate and defect respectively.
  The outcomes R(s), P (s), S(s), T (s) that determine when
                                                                                   Figure 3: Left: Gathering. In this frame the blue
a matrix game is a social dilemma are defined as follows.
                                                                                   player is directing its beam at the apple respawn
                                C   C               C   C
                R(s) := V1π ,π (s) = V2π ,π (s),                            (6)    location. The red player is approaching the apples
                            D  D         D  D
                                                                                   from the south. Right: Wolfpack. The size of the
                P (s) := V1π ,π (s) = V2π ,π (s),                           (7)    agent’s view relative to the size of the map is il-
                           C  D         D  C                                       lustrated. If an agent is inside the blue diamond-
                S(s) := V1π ,π (s) = V2π ,π (s),                            (8)
                                                                                   shaped region around the prey when a capture
                            D  C         C  D
                T (s) := V1π ,π (s) = V2π ,π (s),                           (9)    occurs—when one agent touches the prey—both it
                                                                                   and its partner receive a reward of rteam .
  where π C and π D are cooperative and defecting policies as
described next. Note that a matrix game is a social dilemma
when R, P, S, T satisfy the inequalities (1) – (4).
                                                                                   cyclic strategy composed of several policies obtained through
                                                                                   multiple state space sweeps [35]. Researchers have also stud-
2.2     Definition of Sequential Social Dilemma                                    ied the emergence of multi-agent coordination in the decen-
   This definition is based on a formalization of empirical                        tralized, partially observable MDP framework [36, 37, 38].
game-theoretic analysis [20, 21]. We define the outcomes                           However, that approach relies on knowledge of the underly-
(R, P, S, T ) := (R(s0 ), P (s0 ), S(s0 ), T (s0 )) induced by ini-                ing Markov model, an unrealistic assumption for modeling
tial state s0 , and two policies π C , π D , through their long-                   real-world social dilemmas.
term expected payoff (5) and the definitions (6) – (9). We                            In contrast, we take a descriptive view, and aim to answer
refer to the game matrix with R, P , S, T organized as in                          “what social effects emerge when each agent uses a partic-
Fig. 1-left. as an empirical payoff matrix following the ter-                      ular learning rule?” The purpose here then is to study and
minology of [21].                                                                  characterize the resulting learning dynamics, as in e.g., [13,
   Definition:        A sequential social dilemma is a tuple                       15], rather than on designing new learning algorithms. It is
(M, ΠC , ΠD ) where ΠC and ΠD are disjoint sets of poli-                           well-known that the resulting “local decision process” could
cies that are said to implement cooperation and defection                          be non-Markovian from each agent’s perspective [39]. This
respectively. M is a Markov game with state space S. Let                           is a feature, not a bug in descriptive work since it is a prop-
the empirical payoff matrix (R(s), P (s), S(s), T (s)) be in-                      erty of the real environment that the model captures.
duced by policies (π C ∈ ΠC , π D ∈ ΠD ) via eqs. (5) – (9).                          We use deep reinforcement learning as the basis for each
A Markov game is an SSD when there exist states s ∈ S                              agent in part because of its recent success with solving com-
for which the induced empirical payoff matrix satisfies the                        plex problems [25, 40]. Also, temporal difference predictions
social dilemma inequalities (1) – (4).                                             have been observed in the brain [41] and this class of rein-
   Remark: There is no guarantee that ΠC ΠD = Π, the
                                                    S                              forcement learning algorithm is seen as a candidate theory
set of all legal policies. This reflects the fact that, in practice                of animal habit-learning [42].
for sequential behavior, cooperativeness is usually a graded
property. Thus we are forced to define ΠC and ΠD by thresh-                        3.1    Deep Multiagent Reinforcement Learning
olding a continuous social behavior metric. For example, to                           Modern deep reinforcement learning methods take the
construct an SSD for which a policy’s level of aggressiveness                      perspective of an agent that must learn to maximize its cu-
α : Π → R is the relevant social behavior metric, we pick                          mulative long-term reward through trial-and-error interac-
threshold values αc and αd so that α(π) < αc ⇐⇒ π ∈ ΠC                             tions with its environment [43, 44].
and α(π) > αd ⇐⇒ π ∈ ΠD .                                                             In the multi-agent setting, the i-th agent stores a function
                                                                                   Qi : Oi × Ai → R represented by a deep Q-network (DQN).
                                                                                   See [25] for details in the single agent case. In our case
3.    LEARNING ALGORITHMS                                                          the true state s is observed differently by each player, as
   Most previous work on finding policies for Markov games                         oi = O(s, i). However for consistency of notation, we use a
takes the prescriptive view of multiagent learning [26]: that                      shorthand: Qi (s, a) = Qi (O(s, i), a).
is, it attempts to answer “what should each agent do?” Sev-                           During learning, to encourage exploration we parameter-
eral algorithms and analyses have been developed for the                           ize the i-th agent’s policy by
two-player zero-sum case [22, 27, 28, 29, 30]. The general-                                    
sum case is significantly more challenging [31], and algo-                                         argmaxa∈Ai Qi (s, a)   with probability 1 − 
                                                                                    πi (s) =
rithms either have strong assumptions or need to either track                                      U(Ai )                 with probability 
several different potential equilibria per agent [32, 33], model
other players to simplify the problem [34], or must find a                         where U(Ai ) denotes a sample from the uniform distribution

## Page 4

over Ai . Each agent updates its policy given a stored batch1
of experienced transitions {(s, a, ri , s0 )t : t = 1, . . . T } such
that
                                                                  
                                                 0  0
 Qi (s, a) ← Qi (s, a) + α ri + γ max
                                   0
                                           Qi (s , a ) − Qi (s, a)
                                     a ∈Ai

   This is a “growing batch” approach to reinforcement learn-
ing in the sense of [45]. However, it does not grow in an un-
bounded fashion. Rather, old data is discarded so the batch
can be constantly refreshed with new data reflecting more
recent transitions. We compared batch sizes of 1e5 (our
default) and 1e6 in our experiments (see Sect. 5.3). The
network representing the function Q is trained through gra-
dient descent on the mean squared Bellman residual with the
expectation taken over transitions uniformly sampled from
the batch (see [25]). Since the batch is constantly refreshed,
the Q-network may adapt to the changing data distribution
arising from the effects of learning on π1 and π2 .
   In order to make learning in SSDs tractable, we make
the extra assumption that each individual agent’s learning
depends only on the other agent’s learning via the (slowly)
changing distribution of experience it generates. That is, the
two learning agents are “independent” of one another and
each regard the other as part of the environment. From the
perspective of player one, the learning of player two shows
up as a non-stationary environment. The independence as-
sumption can be seen as a particular kind of bounded ratio-
nality: agents do no recursive reasoning about one another’s            Figure 4: Social outcomes are influenced by envi-
learning. In principle, this restriction could be dropped               ronment parameters. Top: Gathering. Shown is
through the use of planning-based reinforcement learning                the beam-use rate (aggressiveness) as a function of
methods like those of [24].                                             re-spawn time of apples Napple (abundance) and re-
                                                                        spawn time of agents Ntagged (conflict-cost). These
4.      SIMULATION METHODS                                              results show that agents learn aggresssive policies in
   Both games studied here were implemented in a 2D grid-               environments that combine a scarcity of resources
world game engine. The state st and the joint action of all             with the possibility of costly action. Less aggressive
players ~a determines the state at the next time-step st+1 .            policies emerge from learning in relatively abundant
Observations O(s, i) ∈ R3×16×21 (RGB) of the true state st              environments with less possibility for costly action.
depended on the player’s current position and orientation.              Bottom: Wolfpack. Shown is two minus the aver-
The observation window extended 15 grid squares ahead                   age number of wolves per capture as a function of
and 10 grid squares from side to side (see Fig. 3B). Ac-                the capture radius and group capture benefit (rteam ).
tions a ∈ R8 were agent-centered: step forward, step back-              Again as expected, greater group benefit and larger
ward, step left, step right, rotate left, rotate right, use beam        capture radius lead to an increase in wolves per cap-
and stand still. Each player appears blue in its own local              ture, indicating a higher degree of cooperation.
view, light-blue in its teammates view and red in its oppo-
nent’s view. Each episode lasted for 1, 000 steps. Default
neural networks had two hidden layers with 32 units, in-                an apple it receives a reward of 1 and the apple is temporar-
terleaved with rectified linear layers which projected to the           ily removed from the map. The apple respawns after Napple
output layer which had 8 units, one for each action. During             frames. Players can direct a beam in a straight line along
training, players implemented epsilon-greedy policies, with             their current orientation. A player hit by the beam twice
epsilon decaying linearly over time (from 1.0 to 0.1). The              is “tagged” and removed from the game for Ntagged frames.
default per-time-step discount rate was 0.99.                           No rewards are delivered to either player for tagging. The
                                                                        only potential motivation for tagging is competition over the
5.      RESULTS                                                         apples. Refer to the Gathering gameplay video2 for demon-
                                                                        stration.
   In this section, we describe three experiments: one for                 Intuitively, a defecting policy in this game is one that
each game (Gathering and Wolfpack), and a third experi-                 is aggressive—i.e., involving frequent attempts to tag rival
ment investigating parameters that influence the emergence              players to remove them from the game. Such a policy is mo-
of cooperation versus defection.                                        tivated by the opportunity to take all the apples for oneself
5.1      Experiment 1: Gathering                                        that arises after eliminating the other player. By contrast,
                                                                        a cooperative policy is one that does not seek to tag the
  The goal of the Gathering game is to collect apples, repre-           other player. This suggests the use of a social behavior met-
sented by green pixels (see Fig. 3A). When a player collects
1                                                                       2
    The batch is sometimes called a “replay buffer” e.g. [25].              https://goo.gl/2xczLc

## Page 5

ric (section 2.2) that measures a policy’s tendency to use            chance.
the beam action as the basis for its classification as defec-
tion or cooperation. To this end, we counted the number               5.2     Experiment 2: Wolfpack
of beam actions during a time horizon and normalized it by               The Wolfpack game requires two players (wolves) to chase
the amount of time in which both agents were playing (not             a third player (the prey). When either wolf touches the prey,
removed from the game).                                               all wolves within the capture radius (see Fig. 3B) receive a
   By manipulating the rate at which apples respawn after             reward. The reward received by the capturing wolves is pro-
being collected, Napple , we could control the abundance of           portional to the number of wolves in the capture radius. The
apples in the environment. Similarly, by manipulating the             idea is that the prey is dangerous, a lone wolf can overcome
number of timesteps for which a tagged agent is removed               it, but is at risk of losing the carcass to scavengers. How-
from the game, Ntagged , we could control the cost of po-             ever, when the two wolves capture the prey together, they
tential conflict. We wanted to test whether conflict would            can better protect the carcass from scavengers and hence re-
emerge from learning in environments where apples were                ceive a higher reward. A lone-wolf capture provides a reward
scarce. We considered the effect of abundance (Napple ) and           of rlone and a capture involving both wolves is worth rteam .
conflict-cost (Ntagged ) on the level of aggressiveness (beam-        Refer to the Wolfpack gameplay video4 for demonstration.
use rate) that emerges from learning. Fig. 4A shows the                  The wolves learn to catch the prey over the course of train-
beam-use rate that evolved after training for 40 million steps        ing. Fig. 4B shows the effect on the average number of
as a function of abundance (Napple ) and conflict-cost (Ntagged ).    wolves per capture obtained from training in environments
Supplementary video 3 shows how such emergent conflict                with varying levels of group capture bonus rteam /rlone and
evolves over the course of learning. In this case, differences        capture radius. Supplementary video 5 shows how this de-
in beam-use rate (proxy for the tendency to defect) learned           pendency evolves over learning time. Like in the Gathering
in the different environments emerge quite early in training          game, these results show that environment parameters in-
and mostly persist throughout. When learning does change              fluence how cooperative the learned policies will be. It is
beam-use rate, it is almost always to increase it.                    interesting that two different cooperative policies emerged
   We noted that the policies learned in environments with            from these experiments. On the one hand, the wolves could
low abundance or high conflict-cost were highly aggressive            cooperate by first finding one another and then moving to-
while the policies learned with high abundance or low conflict-       gether to hunt the prey, while on the other hand, a wolf
cost were less aggressive. That is, the Gathering game pre-           could first find the prey and then wait for the other wolf to
dicts that conflict may emerge from competition for scarce            arrive before capturing it.
resources, but is less likely to emerge when resources are               Analogous to our analysis of the Gathering game, we choose
plentiful.                                                            ΠC and ΠD for Wolfpack to be the sets of policies learned
   To further characterize the mixed motivation structure             in the high radius / group bonus and low radius /group
of the Gathering game, we carried out the empirical game-             bonus environments respectively. The procedure for esti-
theoretic analysis suggested by the definition of section 2.2.        mating R, P, S, and T was the same as in section 5.1. Fig.
We chose the set of policies ΠC that were trained in the high         6B summarizes these results. Interestingly, it turns out that
abundance / low conflict-cost environments (low aggression            all three classic MGSDs, chicken, stag hunt, and prisoner’s
policies) and ΠD as policies trained in the low abundance             dilemma can be found in the empirical payoff matrices of
and high conflict-cost environments (high aggression poli-            Wolfpack.
cies), and used these to compute empirical payoff matrices
as follows. Two pairs of policies (π1C , π1D ) and (π2C , π2D ) are   5.3     Experiment 3: Agent parameters influenc-
sampled from ΠC and ΠD and matched against each other                         ing the emergence of defection
in the Gathering game for one episode. The resulting re-
                                                                         So far we have described how properties of the environ-
wards are assigned to individual cells of a matrix game, in
                                                                      ment influence emergent social outcomes. Next we consider
which πiC corresponds the cooperative action for player i,
                                                                      the impact of manipulating properties of the agents. Psy-
and πjD , the defective action for player j. This process is
                                                                      chological research attempting to elucidate the motivational
repeated until convergence of the cell values, and generates
                                                                      factors underlying human cooperation is relevant here. In
estimates of R, P, S, and T for the game corresponding to
                                                                      particular, Social Psychology has advanced various hypothe-
each abundance / conflict-cost (Napple , Ntagged ) level tested.
                                                                      ses concerning psychological variables that may influence co-
See Figure 5 for an illustration of this workflow. Fig. 6A
                                                                      operation and give rise to the observed individual differences
summarizes the types of empirical games that were found
                                                                      in human cooperative behavior in laboratory-based social
given our parameter spectrum. Most cases where the social
                                                                      dilemmas [2]. These factors include consideration-of-future-
dilemma inequalities (1) – (4) held, i.e., the strategic sce-
                                                                      consequences [46], trust [47], affect (interestingly, it is nega-
nario was a social dilemma, turned out to be a prisoner’s
                                                                      tive emotions that turn out to promote cooperation [48]),
dilemma. The greed motivation reflects the temptation to
                                                                      and a personality variable called social value orientation
take out a rival and collect all the apples oneself. The fear
                                                                      characterized by other-regarding-preferences. The latter has
motivation reflected the danger of being taken out oneself
                                                                      been studied in a similar Markov game social dilemma setup
by a defecting rival. P is preferred to S in the Gathering
                                                                      to our SSD setting by [49].
game because mutual defection typically leads to both play-
                                                                         Obviously the relatively simple DQN learning agents we
ers alternating tagging one another, so each gets some time
                                                                      consider here do not have internal variables that directly cor-
alone to collect apples. Whereas the agent receiving the out-
                                                                      respond to the factors identified by Social Psychology. Nor
come S does not try to tag its rival and thus never gets this
                                                                      4
                                                                          https://goo.gl/AgXtTn
3                                                                     5
    https://goo.gl/w2VqlQ                                                 https://goo.gl/vcB8mU

## Page 6

Figure 5: Workflow to obtain empirical payoff matrices from Markov games. Agents are trained under
different environmental conditions, e.g., with high or low abundance (Gathering case) or team capture bonus
(Wolfpack case) resulting in agents classified as cooperators (π C ∈ ΠC ) or defectors (π D ∈ ΠD ). Empirical
game payoffs are estimated by sampling (π1 , π2 ) from ΠC × ΠC , ΠC × ΠD , ΠD × ΠC , and ΠD × ΠD . By repeatedly
playing out the resulting games between the sampled π1 and π2 , and averaging the results, it is possible to
estimate the payoffs for each cell of the matrix.


should they be expected to capture the full range of human       greater opportunity to learn to coordinate to jointly catch
individual differences in laboratory social dilemmas. Never-     the prey.
theless, it is interesting to consider just how far one can go      Possibly the most interesting effect on behavior comes
down this road of modeling Social Psychology hypotheses          from the number of hidden units in the neural network be-
using such simple learning agents6 . Recall also that DQN        hind the agents, which may be interpreted as their cogni-
is in the class of reinforcement learning algorithms that is     tive capacity. Curves for tendency to defect are shown in
generally considered to be the leading candidate theory of       the right column of Fig. 7, comparing two different network
animal habit-learning [50, 42]. Thus, the interpretation of      sizes. For Gathering, an increase in network size leads to
our model is that it only addresses whatever part of coop-       an increase in the agent’s tendency to defect, whereas for
erative behavior arises “by habit” as opposed to conscious       Wolfpack the opposite is true: Greater network size leads to
deliberation.                                                    less defection.
   Experimental manipulations of DQN parameters yield con-          This can be explained as follows. In Gathering, defec-
sistent and interpretable effects on emergent social behavior.   tion behavior is more complex and requires a larger network
Each plot in Fig. 7 shows the relevant social behavior metric,   size to learn than cooperative behavior. This is the case
conflict for Gathering and lone-wolf behavior for Wolfpack,      because defection requires the difficult task of targeting the
as a function of an environment parameter: Napple , Ntagged      opposing agent with the beam whereas peacefully collecting
(Gathering) and rteam /rlone (Wolfpack). The figure shows        apples is almost independent of the opposing agent’s behav-
that in both games, agents with greater discount parame-         ior. In Wolfpack, cooperation behavior is more complex and
ter (less time discounting) more readily defect than agents      requires a larger network size because the agents need to co-
that discount the future more steeply. For Gathering this        ordinate their hunting behaviors to collect the team reward
likely occurs because the defection policy of tagging the        whereas the lone-wolf behavior does not require coordina-
other player to temporarily remove them from the game only       tion with the other agent and hence requires less network
provides a delayed reward in the form of the increased op-       capacity.
portunity to collect apples without interference. However,          Note that the qualitative difference in effects for network
when abundance is very high, even the agents with higher         size supports our argument that the richer framework of
discount factors do not learn to defect. In such paradisia-      SSDs is needed to capture important aspects of real social
cal settings, the apples respawn so quickly that an individ-     dilemmas. This rather striking difference between Gathering
ual agent cannot collect them quickly enough. As a con-          and Wolfpack is invisible to the purely matrix game based
sequence, there is no motivation to defect regardless of the     MGSD-modeling. It only emerges when the different com-
temporal discount rate. Manipulating the size of the stored-     plexities of cooperative or defecting behaviors, and hence the
and-constantly-refreshed batch of experience used to train       difficulty of the corresponding learning problems is modeled
each DQN agent has the opposite effect on the emergence of       in a sequential setup such as an SSD.
defection. Larger batch size translates into more experience
with the other agent’s policy. For Gathering, this means         6.   DISCUSSION
that avoiding being tagged becomes easier. Evasive action
                                                                    In the Wolfpack game, learning a defecting lone-wolf pol-
benefits more from extra experience than the ability to tar-
                                                                 icy is easier than learning a cooperative pack-hunting pol-
get the other agent. For Wolfpack, larger batch size allows
                                                                 icy. This is because the former does not require actions
6
  The contrasting approach that seeks to build more struc-       to be conditioned on the presence of a partner within the
ture into the reinforcement learning agents to enable more       capture radius. In the Gathering game the situation is re-
interpretable experimental manipulations is also interesting     versed. Cooperative policies are easier to learn since they
and complementary e.g., [24].                                    need only be concerned with apples and may not depend

## Page 7

Figure 6: Summary of matrix games discovered within Gathering (Left) and Wolfpack (Right) through
extracting empirical payoff matrices. The games are classified by social dilemma type indicated by color and
quandrant. With the x-axis representing fear = P − S and the y-axis representing greed = T − R, the lower
right quadrant contains Stag Hunt type games (green), the top left quadrant Chicken type games (blue),
and the top right quadrant Prisoner’s Dilemma type games (red). Non-SSD type games, which either violate
social dilemma condition (1) or do not exhibit fear or greed are shown as well.


on the rival player’s actions. However, optimally efficient       Occam’s razor demands we prefer the simpler one. If SSDs
cooperative policies may still require such coordination to       were just more realistic models that led to the same conclu-
prevent situations where both players simultaneously move         sions as MGSDs then they would not be especially useful.
on the same apple. Cooperation and defection demand dif-          This however, is not the case. We argue the implication of
fering levels of coordination for the two games. Wolfpack’s       the results presented here is that standard evolutionary and
cooperative policy requires greater coordination than its de-     learning-based approaches to modeling the trial and error
fecting policy. Gathering’s defection policy requires greater     process through which societies converge on equilibria of so-
coordination (to successfully aim at the rival player).           cial dilemmas are unable to address the following important
   Both the Gathering and Wolfpack games contain embed-           learning related phenomena.
ded MGSDs with prisoner’s dilemma-type payoffs. The MGSD
model thus regards them as structurally identical. Yet,             1. Learning which strategic decision to make, abstractly,
viewed as SSDs, they make rather different predictions. This           whether to cooperate or defect, often occurs simulta-
suggests a new dimension on which to investigate classic               neously with learning how to efficiently implement said
questions concerning the evolution of cooperation. For any             decision.
to-be-modeled phenomenon, the question now arises: which
SSD is a better description of the game being played? If            2. It may be difficult to learn how to implement an effec-
Gathering is a better model, then we would expect coop-                tive cooperation policy with a partner bent on defection—
eration to be the easier-to-learn “default” policy, probably           or vice versa.
requiring less coordination. For situations where Wolfpack
                                                                    3. Implementing effective cooperation or defection may
is the better model, defection is the easier-to-learn “default”
                                                                       involve solving coordination subproblems, but there is
behavior and cooperation is the harder-to-learn policy re-
                                                                       no guarantee this would occur, or that cooperation and
quiring greater coordination. These modeling choices are
                                                                       defection would rely on coordination to the same ex-
somewhat orthogonal to the issue of assigning values to the
                                                                       tent. In some strategic situations, cooperation may
various possible outcomes (the only degree of freedom in
                                                                       require coordination, e.g., standing aside to allow a
MGSD-modeling), yet they make a large difference to the
                                                                       partner’s passage through a narrow corridor while in
results.
                                                                       others defection may require coordination e.g. block-
   SSD models address similar research questions as MGSD
                                                                       ing a rival from passing.
models, e.g. the evolution of cooperation. However, SSD
models are more realistic since they capture the sequential         4. Some strategic situations may allow for multiple dif-
structure of real-world social dilemmas. Of course, in mod-            ferent implementations of cooperation, and each may
eling, greater verisimilitude is not automatically virtuous.           require coordination to a greater or lesser extent. The
When choosing between two models of a given phenomenon,                same goes for multiple implementations of defection.

## Page 8

0.12
                         0.12                                               0.11
                                                                                                                         0.10




                                                                                   _
                                                                            0.10




Aggressiveness
                         0.10
                                                                            0.09




                                     +                                                                                           +
                                                                                                                         0.08
                         0.08                                               0.08
                                                                            0.07
                         0.06                                                                                            0.06
                                                                            0.06
                                                          Discount: 0.99    0.05
                                                                                                     Batch size: 1e+04                                 Network size: 16
                         0.04                             Discount: 0.995                            Batch size: 1e+05   0.04                          Network size: 64
                                                                            0.04
                                               Scarcity                                      Scarcity                                       Scarcity
                         0.70                                               0.75                                         0.70
                         0.68
                                                          Discount: 0.99                             Batch size: 1e+04                                 Network size: 16
                                                          Discount: 0.995                            Batch size: 1e+05                                 Network size: 64




Lone-wolf capture rate
                                                                            0.70                                         0.65
                         0.66




                                                                                   _                                              _
                                                                                                                         0.60
                         0.64                                               0.65




                                     +
                         0.62                                                                                            0.55
                         0.60                                               0.60
                                                                                                                         0.50
                         0.58
                                                                            0.55                                         0.45
                         0.56
                         0.54                                               0.50                                         0.40
                                             Group benefit                                 Group benefit                                 Group benefit

                                Figure 7: Factors influencing the emergence of defecting policies. Top row: Gathering. Shown are plots
                                of average beam-use rate (aggressiveness) as a function of Napple (scarcity) Bottom row: Wolfpack. Shown
                                are plots of (two minus) average-wolves-per-capture (Lone-wolf capture rate) as a function of rteam (Group
                                Benefit). For both Gathering and Wolfpack we vary the following factors: temporal discount (left), batch size
                                (centre), and network size (right). Note that the effects of discount factor and batch size on the tendency to
                                defect point in the same direction for Gathering and Wolfpack, network size has the opposite effect (see text
                                for discussion.)


                                  5. The complexity of learning how to implement effec-             REFERENCES
                                     tive cooperation and defection policies may not be               [1] Anatol Rapoport. Prisoner’s dilemma–recollections
                                     equal. One or the other might be significantly easier                and observations. In Game Theory as a Theory of a
                                     to learn—solely due to implementation complexity—                    Conflict Resolution, pages 17–34. Springer, 1974.
                                     in a manner that cannot be accounted for by adjusting
                                                                                                      [2] Paul AM Van Lange, Jeff Joireman, Craig D Parks,
                                     outcome values in an MGSD model.
                                                                                                          and Eric Van Dijk. The psychology of social dilemmas:
                                   Our general method of tracking social behavior metrics                 A review. Organizational Behavior and Human
                                in addition to reward while manipulating parameters of the                Decision Processes, 120(2):125–141, 2013.
                                learning environment is widely applicable. One could use              [3] Michael W Macy and Andreas Flache. Learning
                                these techniques to simulate the effects of external inter-               dynamics in social dilemmas. Proceedings of the
                                ventions on social equilibria in cases where the sequential               National Academy of Sciences, 99(suppl 3):7229–7236,
                                structure of cooperation and defection are important. No-                 2002.
                                tice that several of the examples in Schelling’s seminal book         [4] Robert L. Trivers. The evolution of reciprocal
                                Micromotives and Macrobehavior [51] can be seen as tempo-                 altruism. Quarterly Review of Biology, pages 35–57,
                                rally extended social dilemmas for which policies have been               1971.
                                learned over the course of repeated interaction, including            [5] Robert Axelrod. The Evolution of Cooperation. Basic
                                the famous opening example of lecture hall seating behav-                 Books, 1984.
                                ior. It is also possible to define SSDs that model the extrac-        [6] Martin A Nowak and Karl Sigmund. Tit for tat in
                                tion of renewable vs non-renewable resources and track the                heterogeneous populations. Nature,
                                sustainability of the emergent social behaviors while taking              355(6357):250–253, 1992.
                                into account the varying difficulties of learning sustainable         [7] Martin Nowak, Karl Sigmund, et al. A strategy of
                                (cooperating) vs. non-sustainable (defecting) policies. Ef-               win-stay, lose-shift that outperforms tit-for-tat in the
                                fects stemming from the need to learn implementations for                 prisoner’s dilemma game. Nature, 364(6432):56–58,
                                strategic decisions may be especially important for informed              1993.
                                policy-making concerning such real-world social dilemmas.             [8] Martin A Nowak and Karl Sigmund. Evolution of
                                                                                                          indirect reciprocity by image scoring. Nature,
                                Acknowledgments                                                           393(6685):573–577, 1998.
                                The authors would like to thank Chrisantha Fernando, Toby             [9] Robert Axelrod. An evolutionary approach to norms.
                                Ord, and Peter Sunehag for fruitful discussions in the lead-              American political science review, 80(04):1095–1111,
                                up to this work, and Charles Beattie, Denis Teplyashin, and               1986.
                                Stig Petersen for software engineering support.

## Page 9

[10] Samhar Mahmoud, Simon Miles, and Michael Luck.               and joint intentions in social interaction. In
     Cooperation emergence under resource-constrained             Proceedings of the 38th Annual Conference of the
     peer punishment. In Proceedings of the 2016                  Cognitive Science Society, 2016.
     International Conference on Autonomous Agents &         [25] V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu,
     Multiagent Systems, pages 900–908. International             J. Veness, M. G. Bellemare, A. Graves, M. Riedmiller,
     Foundation for Autonomous Agents and Multiagent              A. K. Fidjeland, G. Ostrovski, S. Petersen, C. Beattie,
     Systems, 2016.                                               A. Sadik, I. Antonoglou, H. King, D. Kumaran,
[11] T.W. Sandholm and R.H. Crites. Multiagent                    D. Wierstra, S. Legg, and D. Hassabis. Human-level
     reinforcement learning in the iterated prisoner’s            control through deep reinforcement learning. Nature,
     dilemma. Biosystems, 37(1–2):147–166, 1996.                  518(7540):529–533, 2015.
[12] Enrique Munoz de Cote, Alessandro Lazaric, and          [26] Y. Shoham, R. Powers, and T. Grenager. If
     Marcello Restelli. Learning to cooperate in                  multi-agent learning is the answer, what is the
     multi-agent social dilemmas. In Proceedings of the           question? Artificial Intelligence, 171(7):365–377, 2007.
     Fifth International Joint Conference on Autonomous      [27] M. G. Lagoudakis and R. Parr. Value function
     Agents and Multiagent Systems (AAMAS), 2006.                 approximation in zero-sum Markov games. In
[13] M. Wunder, M. Littman, and M. Babes. Classes of              Proceedings of the 18th Conference on Uncertainty in
     multiagent Q-learning dynamics with greedy                   Artificial Intelligence (UAI), pages 283–292, 2002.
     exploration. In Proceedings of the 27th International   [28] J. Pérolat, B. Scherrer, B. Piot, and O. Pietquin.
     Conference on Machine Learning, 2010.                        Approximate dynamic programming for two-player
[14] Erik Zawadzki, Asher Lipson, and Kevin                       zero-sum Markov games. In Proceedings of the
     Leyton-Brown. Empirically evaluating multiagent              International Conference on Machine Learning
     learning algorithms. CoRR, abs/1401.8074, 2014.              (ICML), 2015.
[15] Daan Bloembergen, Karl Tuyls, Daniel Hennes, and        [29] J. Pérolat, B. Piot, M. Geist, B. Scherrer, and
     Michael Kaisers. Evolutionary dynamics of                    O. Pietquin. Softened approximate policy iteration for
     multi-agent learning: A survey. Journal of Artificial        Markov games. In Proceedings of the International
     Intelligence Research, 53:659–697, 2015.                     Conference on Machine Learning (ICML), 2016.
[16] Martin A Nowak and Robert M May. Evolutionary           [30] Branislav Bošanský, Viliam Lisý, Marc Lanctot, Jiřı́
     games and spatial chaos. Nature, 359(6398):826–829,          Čermák, and Mark H.M. Winands. Algorithms for
     1992.                                                        computing strategies in two-player simultaneous move
[17] Chao Yu, Minjie Zhang, Fenghui Ren, and Guozhen              games. Artificial Intelligence, 237:1–40, 2016.
     Tan. Emotional multiagent reinforcement learning in     [31] M. Zinkevich, A. Greenwald, and M. Littman. Cyclic
     spatial social dilemmas. IEEE Transactions on Neural         equilibria in Markov games. In Neural Information
     Networks and Learning Systems, 26(12):3083–3096,             Processing Systems, 2006.
     2015.                                                   [32] J. Hu and M. P. Wellman. Multiagent reinforcement
[18] Hisashi Ohtsuki, Christoph Hauert, Erez Lieberman,           learning: Theoretical framework and an algorithm. In
     and Martin A Nowak. A simple rule for the evolution          Proceedings of the 15th International Conference on
     of cooperation on graphs and social networks. Nature,        Machine Learning (ICML), pages 242–250, 1998.
     441(7092):502–505, 2006.                                [33] A. Greenwald and K. Hall. Correlated-Q learning. In
[19] Francisco C Santos and Jorge M Pacheco. A new route          Proceedings of the 20th International Conference on
     to the evolution of cooperation. Journal of                  Machine Learning (ICML), pages 242–249, 2003.
     Evolutionary Biology, 19(3):726–733, 2006.              [34] Michael Littman. Friend-or-foe Q-learning in
[20] William E Walsh, Rajarshi Das, Gerald Tesauro, and           general-sum games. In Proceedings of the Eighteenth
     Jeffrey O Kephart. Analyzing complex strategic               International Conference on Machine Learning, pages
     interactions in multi-agent systems. In AAAI-02              322–328, 2001.
     Workshop on Game-Theoretic and Decision-Theoretic       [35] J. Pérolat, B. Piot, B. Scherrer, and O. Pietquin. On
     Agents, pages 109–118, 2002.                                 the use of non-stationary strategies for solving
[21] Michael Wellman. Methods for empirical                       two-player zero-sum Markov games. In Proceedings of
     game-theoretic analysis (extended abstract). In              the 19th International Conference on Artificial
     Proceedings of the National Conference on Artificial         Intelligence and Statistics, 2016.
     Intelligence (AAAI), pages 1552–1555, 2006.             [36] Piotr J Gmytrasiewicz and Prashant Doshi. A
[22] M. L. Littman. Markov games as a framework for               framework for sequential planning in multi-agent
     multi-agent reinforcement learning. In Proceedings of        settings. Journal of Artificial Intelligence Research,
     the 11th International Conference on Machine                 24:49–79, 2005.
     Learning (ICML), pages 157–163, 1994.                   [37] Pradeep Varakantham, Jun-young Kwak, Matthew E
[23] Ann Nowé, Peter Vrancx, and Yann-Michaël De                Taylor, Janusz Marecki, Paul Scerri, and Milind
     Hauwere. Game theory and multiagent reinforcement            Tambe. Exploiting coordination locales in distributed
     learning. In Marco Wiering and Martijn van Otterlo,          POMDPs via social model shaping. In Proceedings of
     editors, Reinforcement Learning: State-of-the-Art,           the 19th International Conference on Automated
     chapter 14. Springer, 2012.                                  Planning and Scheduling, ICAPS, 2009.
[24] Max Kleiman-Weiner, M K Ho, J L Austerweil,             [38] Raphen Becker, Shlomo Zilberstein, Victor Lesser, and
     Michael L Littman, and Josh B Tenenbaum.                     Claudia V Goldman. Solving transition independent
     Coordinate to cooperate or compete: abstract goals           decentralized Markov decision processes. Journal of

## Page 10

Artificial Intelligence Research, 22:423–455, 2004.
[39] Guillaume J. Laurent, Laëtitia Matignon, and N. Le
     Fort-Piat. The world of independent learners is not
     Markovian. Int. J. Know.-Based Intell. Eng. Syst.,
     15(1):55–64, 2011.
[40] David Silver, Aja Huang, Chris J. Maddison, Arthur
     Guez, Laurent Sifre, George van den Driessche, Julian
     Schrittwieser, Ioannis Antonoglou, Veda
     Panneershelvam, Marc Lanctot, Sander Dieleman,
     Dominik Grewe, John Nham, Nal Kalchbrenner, Ilya
     Sutskever, Timothy Lillicrap, Madeleine Leach, Koray
     Kavukcuoglu, Thore Graepel, and Demis Hassabis.
     Mastering the game of Go with deep neural networks
     and tree search. Nature, 529:484–489, 2016.
[41] W. Schultz, P. Dayan, and P.R. Montague. A neural
     substrate of prediction and reward. Science,
     275(5306):1593–1599, 1997.
[42] Y. Niv. Reinforcement learning in the brain. The
     Journal of Mathematical Psychology, 53(3):139–154,
     2009.
[43] Richard S. Sutton and Andrew G. Barto. Introduction
     to Reinforcement Learning. MIT Press, 1998.
[44] Michael L Littman. Reinforcement learning improves
     behaviour from evaluative feedback. Nature,
     521(7553):445–451, 2015.
[45] Sascha Lange, Thomas Gabel, and Martin Riedmiller.
     Batch reinforcement learning. In Reinforcement
     learning, pages 45–73. Springer, 2012.
[46] Katherine V Kortenkamp and Colleen F Moore. Time,
     uncertainty, and individual differences in decisions to
     cooperate in resource dilemmas. Personality and
     Social Psychology Bulletin, 32(5):603–615, 2006.
[47] Craig D Parks and Lorne G Hulbert. High and low
     trusters’ responses to fear in a payoff matrix. Journal
     of Conflict Resolution, 39(4):718–730, 1995.
[48] Hui Bing Tan and Joseph P Forgas. When happiness
     makes us selfish, but sadness makes us fair: Affective
     influences on interpersonal strategies in the dictator
     game. Journal of Experimental Social Psychology,
     46(3):571–576, 2010.
[49] Joseph L. Austerweil, Stephen Brawner, Amy
     Greenwald, Elizabeth Hilliard, Mark Ho, Michael L.
     Littman, James MacGlashan, and Carl Trimbach. How
     other-regarding preferences can promote cooperation
     in non-zero-sum grid games. In Proceedings of the
     AAAI Symposium on Challenges and Opportunities in
     Multiagent Learning for the Real World, 2016.
[50] Nathaniel D Daw, Yael Niv, and Peter Dayan.
     Uncertainty-based competition between prefrontal and
     dorsolateral striatal systems for behavioral control.
     Nature neuroscience, 8(12):1704–1711, 2005.
[51] Thomas C. Schelling. Micromotives and
     macrobehavior. WW Norton & Company, 1978 Rev.
     2006.
