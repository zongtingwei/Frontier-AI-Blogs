# Neural MMO: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents

Source: https://arxiv.org/pdf/1903.00784

## Page 1

Neural MMO: A Massively Multiagent Game Environment
                                                             for Training and Evaluating Intelligent Agents


                                                                        Joseph Suarez Yilun Du Phillip Isola Igor Mordatch


                                                                Abstract                               number of players, and a seeming “open-endedness”, where
                                                                                                       ever new and more complex species emerge over time, with




arXiv:1903.00784v1 [cs.MA] 2 Mar 2019
                                             The emergence of complex life on Earth is of-             no end in sight (Stanley et al., 2017).
                                             ten attributed to the arms race that ensued from a
                                             huge number of organisms all competing for finite         Our aim is to develop a simulation platform (see Figure 1)
                                             resources. We present an artificial intelligence re-      that captures important properties of life on Earth, while
                                             search environment, inspired by the human game            also borrowing from the interpretability and abstractions of
                                             genre of MMORPGs (Massively Multiplayer On-               human-designed games. To this end, we turn to the game
                                             line Role-Playing Games, a.k.a. MMOs), that               genre of Massively Multiplayer Online Role-Playing Games
                                             aims to simulate this setting in microcosm. As            (MMORPGs, or MMOs for short). These games involve
                                             with MMORPGs and the real world alike, our en-            a large, variable number of players competing to survive
                                             vironment is persistent and supports a large and          and prosper in persistent and far-flung environments. Our
                                             variable number of agents. Our environment is             platform simulates a “Neural MMO” – an MMO in which
                                             well suited to the study of large-scale multiagent        each agent is a neural net that learns to survive using RL.
                                             interaction: it requires that agents learn robust         We demonstrate the capabilities of this platform through a
                                             combat and navigation policies in the presence            series of experiments that investigate emergent complexity
                                             of large populations attempting to do the same.           as a function of the number of agents and species that com-
                                             Baseline experiments reveal that population size          pete in the simulation. We find that large populations act
                                             magnifies and incentivizes the development of             as competitive pressure that encourages exploration of the
                                             skillful behaviors and results in agents that out-        environment and the development of skillful behavior. In
                                             compete agents trained in smaller populations.            addition, we find that when agents are organized into species
                                             We further show that the policies of agents with          (share policy parameters), each species naturally diverges
                                             unshared weights naturally diverge to fill different      from the others to occupy its own behavioral niche. Upon
                                             niches in order to avoid competition.                     publication, we will opensource the platform in full.


                                        1. Introduction                                                2. Background and Related Work
                                                                                                       Artificial Life and Multiagent Reinforcement Learning
                                        Life on Earth can be viewed as a massive multiagent compe-
                                                                                                       Research in “Artificial life” aims to model evolution and
                                        tition. The cheetah evolves an aerodynamic profile in order
                                                                                                       natural selection in biological life; (Langton, 1997; Ficici
                                        to catch the gazelle, the gazelle develops springy legs to
                                                                                                       & Pollack, 1998). Such projects often consider open-ended
                                        run even faster: species have evolved ever new capabilities
                                                                                                       skill learning (Yaeger, 1994) and general morphology evo-
                                        in order to outcompete their adversaries. The success of
                                                                                                       lution (Sims, 1994) as primary objectives. Similar problems
                                        biological evolution has inspired many attempts at creating
                                                                                                       have recently resurfaced within multiagent reinforcement
                                        “artificial life” in silico.
                                                                                                       learning where the continual co-adaptation of agents can
                                        In recent years, the field of deep reinforcement learning      introduce additional nonstationarity that is not present in
                                        (RL) has embraced a related approach: train agents by hav-     single agent environments. While there have been multiple
                                        ing them compete in simulated games (Silver et al., 2016;      attempts to formalize the surrounding theory (Hernández-
                                        OpenAI, 2018; Jaderberg et al., 2018). Such games are          Orallo et al., 2011; Strannegrd et al., 2018), we primarily
                                        immediately interpretable and provide easy metrics derived     consider environment-driven works. These typically con-
                                        from the game’s “score” and win conditions. However, pop-      sider either complex tasks with 2-10 agents (Bansal et al.,
                                        ular game benchmarks typically define a narrow, episodic       2017; OpenAI, 2018; Jaderberg et al., 2018) or much sim-
                                        task with a small fixed number of players. In contrast, life   pler environments with tens to upwards of a million agents
                                        on Earth involves a persistent environment, an unbounded

## Page 2

Neural MMO




Figure 1. Our Neural MMO platform provides a procedural environment generator and visualization tools for value functions, map tile
visitation distribution, and agent-agent dependencies of learned policies. Baselines are trained with policy gradients over 100 worlds.


(Lowe et al., 2017; Mordatch & Abbeel, 2017; Bansal et al.,           hour, lack persistence, and lack the game mechanics sup-
2017; Lanctot et al., 2017; Yang et al., 2018a; Zheng et al.,         porting large persistent populations – there is still a large
2017; Jaderberg et al., 2018). Most such works further focus          gap in environment complexity compared to the real world.
on learning a specific dynamic, such as predator-prey Yang
et al. (2018b) or are more concerned with the study than              Role-playing games (RPGs) such as Pokemon and Final
the learning of behavior, and use hard-coded rewards Zheng            Fantasy, are in-depth experiences designed to engage human
et al. (2017). In contrast, our work focuses on large agent           players for hundreds of hours of persistent gameplay. Like
populations in complex environments.                                  the real world, problems in RPGs have many valid solutions
                                                                      and choices have long term consequences.
Game Platforms for Intelligent Agents The Arcade
                                                                      MMORPGs are the (massively) multiplayer analogs to
Learning Environment (ALE) (Bellemare et al., 2013) and
                                                                      RPGs. They are typically run across several persistent
Gym Retro (Nichol et al., 2018) provide 1000+ limited
                                                                      servers, each of which contains a copy of the environment
scope arcade games most often used to test individual re-
                                                                      and supports hundreds to millions of concurrent players.
search ideas or generality across many games. Better per-
                                                                      Good MMOs require increasingly clever, team-driven usage
formance at a large random subset of games is a reasonable
                                                                      of the game systems: players attain the complex skills and
metric of quality. However, recent results have brought into
                                                                      knowledge required for the hardest challenges only through
question the overall complexity each individual environment
                                                                      a curriculum of content spanning hundreds of hours of game-
(Cuccu et al., 2018), and strong performance in such tasks
                                                                      play. Such a curriculum is present in many game genres,
is not particularly difficult for humans.
                                                                      but only MMOs contextualize it within persistent social and
More recent work has demonstrated success on multiplayer              economic structures approaching the scale of the real world.
games including Go (Silver et al., 2016), the Multiplayer On-
line Battle Arena (MOBA) game DOTA2 (OpenAI, 2018),                   3. Neural MMO
and Quake 3 Capture the Flag (Jaderberg et al., 2018). Each
of these projects has advanced our understanding of a class          We present a persistent and massively multiagent environ-
of algorithms. However, these games are limited to 2-12              ment that defines foraging and combat systems over pro-
players, are episodic, with game rounds on the order of an           cedurally generated maps. The Supplement provides full

## Page 3

Neural MMO




Figure 2. Our platform includes an animated 3D client and a toolbox used to produce the visuals in this work. Agents compete for food
and water while engaging in strategic combat. See the Neural MMO section for a brief overview and the Supplement for full details.

environment details and Figure 2 shows a snapshot. The               direction. Our environment is designed as such. Instead
core features are support for a large and variable number of         of rewarding agents for achieving particular objectives op-
agents, procedural generation of tile-based terrain, a food          timize only for survival time: they receive reward rt = 1
and water foraging system, a strategic combat system, and            for each time step alive. Competition for finite resources
inbuilt visualization tools for analyzing learned policies           mandates that agents must learn intelligent strategies for
                                                                     gathering food and water in order to survive.
Agents (players) may join any of several servers (environ-
ment instances). Each server contains an automatically gen-          One purpose of the platform is to discover game mechanics
erated tile-based environment of configurable size. Some             that support complex behavior and agent populations that
tiles, such as food-bearing forest tiles and grass tiles, are        can learn to make use of them. In human MMOs, developers
traversable. Others, such as water and solid stone, are not.         aim to create balanced mechanics while players aim to max-
Upon joining a server, agents spawn at a random location             imize their skill in utilizing them. The initial configurations
along the edges of the environment. In order remain healthy          of our systems are the results of several iterations of balanc-
(maintain their health statistic), agents must obtain food and       ing, but are by no means fixed: every numeric parameter
water – they die upon reaching reaching 0 health. At each            presented is editable within a simple configuration file.
server tick (time step), agents may move one tile and make
an attack. Stepping on a forest tile or next to a water tile         4. Architecture and Training
refills a portion of the agent’s food or water supply, respec-
tively. However, forest tiles have a limited supply of food;        Agents are controlled by policies parameterized by neural
once exhausted, food has a 2.5 percent chance to regenerate         networks. Agents make observations ot of the game state
each tick. This means that agents must compete for food             st and follow a policy π(ot ) → at in order to make ac-
tiles while periodically refilling their water supply from in-      tions at . We maximize a return function R over trajectory
finite water tiles. They may attack each other using any            τ = (ot , at , rt , ..., oT , aT , rT ). This is a discounted sum
                                                                                                          PT
of three attack options, each with different damage values          of survival rewards: R(τ ) = t γ t rt where γ = 0.99, T
and tradeoffs. Precise foraging and combat mechanics are            is the time at death and the survival reward rt equals 1, as
detailed in the Supplement.                                         motivated previously. The policy π may be different for
Agents observe local game state and decide on an action             each agent or shared. Algorithm 1 shows high level training
each game tick. The environment does not make any further           logic. The Supplement details the tile-based game state st
assumptions on the source of that decision, be it a neural          and hyperparameters (Table 1).
network or a hardcoded algorithm. We have tested the envi-
ronment with up to 100 million agent trajectories (lifetimes)
on 100 cores in 1 week. Real and virtual worlds alike
are open-ended tasks where complexity arises with little

## Page 4

Neural MMO




Figure 3. Maximum population size at train time varies in (16, 32, 64, 128). At test time, we merge the populations learned in pairs of
experiments and evaluate lifetimes at a fixed population size. Agents trained in larger populations always perform better.




                       Figure 4. Population size magnifies exploration: agents spread out to avoid competition.




Figure 5. Populations count (number of species) magnifies niche formation. Visitation maps are overlaid over the game map; different
colors correspond to different species. Training a single population tends to produce a single deep exploration path. Training eight
populations results in many shallower paths: populations spread out to avoid competition among species.

## Page 5

Neural MMO

Algorithm 1 Neural MMO logic for one game tick. See               loss and optimize with Adam. It was possible to obtain
Experiments (Technical details) for spawning logic. The al-       good performance without discounting, but training was
gorithm below makes two omissions for simplicity. First, we       less stable. We provide full details in the supplements.
use multiple policies and sample a policy π ∼ π1 , . . . , πN
from the set of all policies when spawning a new agent.           5. Experiments
Second, instead of performing a policy gradient update ev-
ery game tick, we maintain experience buffers from each           We present an initial series of experiments using our plat-
environment and perform an update once all buffers are full.      form to explore multiagent interactions in large popula-
  for each environment server do                                  tions. We find that agent competence scales with population
     if number of agents alive < spawn cap then                   size. In particular, increasing the maximum number of con-
         spawn an agent                                           current players (Nent ) magnifies exploration and increas-
     end if                                                       ing the maximum number of populations with unshared
     for each agent do                                            weights (Npop ) magnifies niche formation. Agents poli-
         i ← population index of the agent                        cies are sampled uniformly from a number of “populations”
         Make observation ot , decide action πi (ot ) → at        π ∼ π1 , . . . , πN . Agents in different populations have the
         Environment processes at , computes rt , and updates     same architecture but do not share weights.
         agent health, food, etc.                                 Technical details We run each experiment using 100 worlds.
         if agent is dead then                                    We define a constant C over the set of worlds W . For each
              remove agent                                        world w ∈ W , we uniformly sample a c ∈ (1, 2, ...C).
         end if                                                   We define ”spawn cap” such that if world w has a spawn
     end for                                                      cap c, the number of agents in w cannot exceed c. In each
     Update environment state st+1 → f (st , at )                 world w, one agent is spawned per game tick provided that
  end for                                                         doing so would exceed the spawn cap c of w. To match
  Perform a policy gradient update on policies π ∼                standard MMOs, we would fix Nent = Npop (humans are
  π1 , . . . , πN using ot , at , rt from all agents across all   independent networks with unshared weights). However,
  environment servers                                             this incurs sample complexity proportional to number of
                                                                  populations. We therefore share parameters across groups
                                                                  of up to 16 agents for efficiency.
Input We set the observation state ot equal to the crop of
tiles within a fixed L1 distance of the current agent. This       5.1. Server Merge Tournaments
includes tile terrain types and the select properties (such
as health, food, water, and position) of occupying agents.        We perform four experiments to evaluate the effects on
Our choice of ot is an equivalent representation of what a        foraging performance of training with larger populations and
human sees on the screen, but our environment supports            with a greater number of populations. For each experiment,
other choices as well. Note that computing observations           we fix Npop ∈ (1, 2, 4, 8) and a spawn cap (the maximum
does not require rendering.                                       number of concurrent agents) c = 16 × Npop , such that c ∈
                                                                  (16, 32, 64, 128). We train for a fixed number of trajectories
Output Agents output action choices at for the next time          per population.
step (game tick). Actions consist of one movement and
one attack. Movement options are: North, South, East,             Evaluating the influence of these variables is nontrivial. The
West, and Pass (no movement). Attack options are labeled:         task difficulty is highly dependent on the size and com-
Melee, Range, and Mage, with each attack option applying          petence of populations in the environment: mean agent
a specific preset amount of damage at a preset effective dis-     lifetime is not comparable across experiments. Furthermore,
tance. The environment will attempt to execute both actions.      there is no standard procedure among MMOs for evaluating
Invalid actions, (e.g. moving into stone), are ignored.           relative player competence across multiple servers. How-
                                                                  ever, MMO servers sometimes undergo merges whereby the
Our policy architecture preprocesses the local environment        player bases from multiple servers are placed within a single
by embedding it and flattening it into a single fixed length      server. As such, we propose tournament style evaluation
vector. We then apply a linear layer followed by linear           in order to directly compare policies learned in different
output heads for movement and attack decisions. New types         experiment settings. Tournaments are formed by simply
of action choices can be included by adding additional heads.     concatenating the player bases of each experiment. Figure
We also train a value function to estimate the discounted         3 shows results: we vary the maximum number of agents
return. As agents receive only a stream of reward 1, this         at test time and find that agents trained in larger settings
is equal to a discounted estimate of the agent’s time until       consistently outperform agents trained in smaller settings.
death. We use a value function baselines policy gradient

## Page 6

Neural MMO

We observe more interesting policies once we introduce           developing robust policies. As demonstrated by the Tourna-
the combat module as an additional learnable mode of vari-       ment experiments, smaller populations learn brittle policies
ation on top of foraging. With combat, agent actions be-         that do not generalize to scenarios with more competitive
come strongly coupled with the states of other agents. As        pressure–even against a similar number of agents.
a sanity check, we also confirm that all of the populations
trained with combat handily outperform all of the popula-        5.5. Agent-Agent Dependencies
tions trained with only foraging, when these populations
compete in a tournament with combat enabled.                     We visualize agent-agent dependencies in Figure 7. We fix
                                                                 an agent at the center of a hypothetical map crop. For each
To better understand theses results, we decouple our anal-       position visible to that agent, we show what the value func-
ysis into two modes of variability: maximum number of            tion would be if there were a second agent at that position.
concurrent players (Nent ) and maximum number of pop-            We find that agents learn policies dependent on those of
ulations with unshared weights (Npop ). This allows us to        other agents, in both the foraging and combat environments.
examine the effects of each factor independently. In order
to isolate the effects of environment randomization, which
also encourages exploration, we perform these experiments
                                                                 6. Discussion
on a fixed map. Isolating the effects of these variables pro-    6.1. Multiagent competition is a curriculum magnifier
duces more immediately obvious results, discussed in the
following two subsections:                                       Not all games are created equal. Some produce more com-
                                                                 plex and engaging play than others. It is unreasonable to
5.2. Nent : Multiagent Magnifies Exploration                     expect pure multiagent competition to produce diverse and
                                                                 interesting behavior if the environment does not support it.
In the natural world, competition between animals can in-        This is because multiagent competition is a curriculum
centivize them to spread out in order to avoid conflict. We      magnifier, not a curriculum in and of itself. The initial
observe that overall exploration (map coverage) increases        conditions for formation of intelligent life are of paramount
as the number of concurrent agents increases (see Figure 4;      importance. Jungle climates produce more biodiversity than
the map used is shown in Figure 5). Agents learn to explore      deserts. Deserts produce more biodiversity than the tallest
only because the presence of other agents provides a natural     mountain peaks. To current knowledge, Earth is the only
incentive for doing so.                                          planet to produce life at all. The same holds true in sim-
                                                                 ulation: human MMOs mirror this phenomenon. Those
5.3. Npop : Multiagent Magnifies Niche Formation                 most successful garner large and dedicated player bases and
                                                                 develop into complex ecosystems. The multiagent setting is
We find that, given a sufficiently large and resource-rich en-   interesting because learning is responsive to the competitive
vironment, different populations of agents tend to separate      and collaborative pressures of other learning agents–but the
to avoid competing with other populations. Both MMOs             environment must support and facilitate such pressures in
and the real world often reward masters of a single craft        order for multiagent interaction to drive complexity.
more than jacks of all trades. From Figure 5, specialization
to particular regions of the map increases as number of pop-     There is room for debate as to the theoretical simplest pos-
ulations increases. This suggests that the presence of other     sible seed environment required to produce complexity on
populations force agents to discover a single advantageous       par with that of the real world. However, this is not our
skill or trick. That is, increasing the number of populations    objective. We have chosen to model our environment after
results in diversification to separable regions of the map.      MMOs, even though they may be more complicated than
As entities cannot out-compete other agents of their own         the minimum required environment class, because they are
population (i.e. agent’s with whom they share weights), they     known to support the types of interactions we are interested
tend to seek areas of the map that contain enough resources      in while maintaining engineering and implementation feasi-
to sustain their population.                                     bility. This is not true of any other class environments we are
                                                                 aware of: exact physical simulations are computationally in-
5.4. Environment Randomized Exploration                          feasible, and previously studied genres of human games lack
                                                                 crucial elements of complexity (see Background). While
The trend of increasing exploration with increasing entity       some may see our efforts as cherrypicking environment
number is clear when training on a single map as seen in         design, we believe this is precisely the objective: the pri-
Figure 4, 5, but it is more subtle with environment ran-         mary goal of game development is to create complex and
domization. From Figure 6, all population sizes explore          engaging play at the level of human intelligence. The player
adequately. It is likely that “exploration” as defined by map    base then uses these design decisions to create strategies far
coverage is not as difficult a problem, in our environment, as   beyond the imagination of the developers.

## Page 7

Neural MMO




Figure 6. Exploration maps in the environment randomized settings. From left to right: population size 8, 32, 128. All populations explore
well, but larger populations with more species develop robust and efficient policies that do better in tournaments.




Figure 7. Agents learn to depend on other agents. Each square map shows the response of an agent of a particular species, located at the
square’s center, to the presence of agents at any tile around it. Random: dependence map of random policies. Early: ”bulls eye” avoidance
maps learned after only a few minutes of training. Additional maps correspond to foraging and combat policies learned with automatic
targeting (as in tournament results) and learned targeting (experimental, discussed in Additional Insights). In the learned targeting setting,
agents begin to fixate on the presence of other agents within combat range, as denoted by the central square patterns.




Figure 8. Attack maps and niche formation quirks. Left: combat maps from automatic and learned targeting. The left two columns in each
figure are random. Agents with automatic targeting learn to make effective use of melee combat (denoted by higher red density). Right:
noisy niche formation maps learned in different combat settings with mixed incentives to engage in combat.

## Page 8

Neural MMO

6.2. Additional Insights                                          number of concurrent agents, inbuilt map randomization,
                                                                  and detailed foraging and combat systems. The included
We briefly detail several miscellaneous points of interest
                                                                  baseline experiments demonstrate our platform’s capacity
in Figure 8. First, we visualize learned attack patterns of
                                                                  for research purposes. We find that population size magni-
agents. Each time an agent attacks, we splat the attack
                                                                  fies exploration in our setting, and the number of distinct
type to the screen. There are a few valid strategies as per
                                                                  species magnifies niche formation. It is our hope that our
the environment. Melee is intentionally overpowered, as a
                                                                  environment provides an effective venue for multiagent ex-
sanity check. This cautions agents to keep their distance, as
                                                                  periments, including studies of niche formation, emergent
the first to strike wins. We find that this behavior is learned
                                                                  cooperation, and coevolution. The entire platform will be
from observation of the policies learned in Figure 8.
                                                                  open sourced, including a performant 3D client and research
Second, a note on tournaments. We equate number of tra-           visualization toolbox. Full technical details of the platform
jectories trained upon as a fairest possible metric of training   are available in the Supplement.
progress. We experimented with normalizing batch size
but found that larger batch size always leads to more stable      Acknowledgements
performance. Batch size is held constant, but experience is
split among species. This means that experiments with more        This research was undertaken in fulfillment of an intern-
species have smaller effective batch size: larger populations     ship at OpenAI. Thank you to Clare Zhu for substantial
outperform smaller populations even though the latter are         contributions to the 3D client code.
easier to train.
Finally, a quick note on niche formation. Obtaining clean         References
visuals is dependent on having an environment where inter-        Bahdanau, D., Cho, K., and Bengio, Y. Neural machine
action with other agents is unfavorable. While we ensure            translation by jointly learning to align and translate.
this is the case for our exploration metrics, niche formation       CoRR, abs/1409.0473, 2014. URL http://arxiv.
may also occur elsewhere, such as in the space of effective         org/abs/1409.0473.
combat policies. For this reason, we expect our environment
to be well suited to methods that encourage sample diversity      Bansal, T., Pachocki, J., Sidor, S., Sutskever, I., and Mor-
such as population-based training (Jaderberg et al., 2017).         datch, I. Emergent complexity via multi-agent competi-
                                                                    tion. arXiv preprint arXiv:1710.03748, 2017.
7. Future Work                                                    Bellemare, M. G., Naddaf, Y., Veness, J., and Bowling, M.
Our final set of experiments prescribes targeting to the agent      The arcade learning environment: An evaluation plat-
with lowest health. Learned targeting was not required to           form for general agents. Journal of Artificial Intelligence
produce compelling policies: agents instead learn effective         Research, 47:253–279, 2013.
attack style selection, strafing and engaging opportunisti-
                                                                  Brockman, G., Cheung, V., Pettersson, L., Schneider, J.,
cally at the edge of their attack radius. Another possible
                                                                    Schulman, J., Tang, J., and Zaremba, W. Openai gym.
experiment is to jointly learn attack style selection and tar-
                                                                    CoRR, abs/1606.01540, 2016. URL http://arxiv.
geting. This would require an attentional mechanism to
                                                                    org/abs/1606.01540.
handle the variable number of visible targets. We performed
only preliminary experiments with such an architecture, but       Cuccu, G., Togelius, J., and Cudre-Mauroux, P. Playing
we still mention them here because even noisy learned tar-          atari with six neurons. arXiv preprint arXiv:1806.01363,
geting policies significantly alter agent-agent dependence          2018.
maps. As shown in Figure 7, the small square shaped re-
gions of high value at the center of the dependency maps          Ficici, S. G. and Pollack, J. B. Challenges in coevolution-
correspond to the ranges of different attack styles. These          ary learning: Arms-race dynamics, open-endedness, and
appear responsive to the current combat policies of other           mediocre stable states. In Proceedings of the sixth inter-
learning agents. We believe that the learned targeting setting      national conference on Artificial life, pp. 238–247. MIT
is likely to useful for investigating the effects of concurrent     Press, 1998.
learning in large populations.
                                                                  Hernández-Orallo, J., Dowe, D. L., España-Cubillo, S.,
                                                                    Hernández-Lloreda, M. V., and Insa-Cabrera, J. On more
8. Conclusion                                                       realistic environment distributions for defining, evaluat-
We have presented a neural MMO as a research platform               ing and developing intelligence. In International Con-
for multiagent learning. Our environment supports a large           ference on Artificial General Intelligence, pp. 82–91.
                                                                    Springer, 2011.

## Page 9

Neural MMO

Jaderberg, M., Dalibard, V., Osindero, S., Czarnecki, W. M.,     Williams, R. J. Simple statistical gradient-following algo-
  Donahue, J., Razavi, A., Vinyals, O., Green, T., Dunning,       rithms for connectionist reinforcement learning. Machine
  I., Simonyan, K., et al. Population based training of           learning, 8(3-4):229–256, 1992.
  neural networks. arXiv preprint arXiv:1711.09846, 2017.
                                                                 Yaeger, L. Computational genetics, physiology, metabolism,
Jaderberg, M., Czarnecki, W. M., Dunning, I., Marris, L.,          neural systems, learning, vision, and behavior or poly
  Lever, G., Castaneda, A. G., Beattie, C., Rabinowitz,            world: Life in a new context. In SANTA FE INSTI-
  N. C., Morcos, A. S., Ruderman, A., et al. Human-                TUTE STUDIES IN THE SCIENCES OF COMPLEXITY-
  level performance in first-person multiplayer games with         PROCEEDINGS VOLUME-, volume 17, pp. 263–263.
  population-based deep reinforcement learning. arXiv              ADDISON-WESLEY PUBLISHING CO, 1994.
  preprint arXiv:1807.01281, 2018.
                                                                 Yang, Y., Luo, R., Li, M., Zhou, M., Zhang, W., and Wang,
Lanctot, M., Zambaldi, V., Gruslys, A., Lazaridou, A., Per-        J. Mean field multi-agent reinforcement learning. arXiv
  olat, J., Silver, D., Graepel, T., et al. A unified game-        preprint arXiv:1802.05438, 2018a.
  theoretic approach to multiagent reinforcement learning.
  In Advances in Neural Information Processing Systems,          Yang, Y., Yu, L., Bai, Y., Wen, Y., Zhang, W., and Wang,
  pp. 4190–4203, 2017.                                             J. A study of ai population dynamics with million-agent
                                                                   reinforcement learning. In Proceedings of the 17th Inter-
Langton, C. G. Artificial life: An overview. Mit Press, 1997.      national Conference on Autonomous Agents and MultiA-
Lowe, R., Wu, Y., Tamar, A., Harb, J., Abbeel, P., and Mor-        gent Systems, pp. 2133–2135. International Foundation
  datch, I. Multi-agent actor-critic for mixed cooperative-        for Autonomous Agents and Multiagent Systems, 2018b.
  competitive environments. Neural Information Process-
                                                                 Zheng, L., Yang, J., Cai, H., Zhang, W., Wang, J., and Yu,
  ing Systems (NIPS), 2017.
                                                                   Y. Magent: A many-agent reinforcement learning plat-
Mordatch, I. and Abbeel, P. Emergence of grounded com-             form for artificial collective intelligence. arXiv preprint
 positional language in multi-agent populations. arXiv             arXiv:1712.00600, 2017.
 preprint arXiv:1703.04908, 2017.
Nichol, A., Pfau, V., Hesse, C., Klimov, O., and Schulman,
  J. Gotta learn fast: A new benchmark for generalization
  in rl. arXiv preprint arXiv:1804.03720, 2018.
OpenAI. Openai five. https://blog.openai.com/
  openai-five/, 2018.
Perlin, K. An image synthesizer. SIGGRAPH Com-
  put. Graph., 19(3):287–296, July 1985. ISSN 0097-
  8930. doi: 10.1145/325165.325247. URL http:
  //doi.acm.org/10.1145/325165.325247.
Silver, D., Huang, A., Maddison, C. J., Guez, A., Sifre, L.,
  Van Den Driessche, G., Schrittwieser, J., Antonoglou, I.,
   Panneershelvam, V., Lanctot, M., et al. Mastering the
   game of go with deep neural networks and tree search.
   nature, 529(7587):484, 2016.
Sims, K. Evolving 3d morphology and behavior by compe-
  tition. Artificial life, 1(4):353–372, 1994.
Stanley, K. O., Lehman, J., and Soros, L.   Open-
  endedness: The last grand challenge youve never
  heard of. https://www.oreilly.com/ideas/
  open-endedness-the-last-grand-challenge-youve-never-heard-of,
  2017. Accessed: 2017-09-26.
Strannegrd, C., Svangrd, N., Lindstrm, D., Bach, J., and
  Steunebrink, B. Learning and decision-making in artifi-
  cial animals. Journal of Artificial General Intelligence, 9:
  55–82, 07 2018. doi: 10.2478/jagi-2018-0002.

## Page 10

Neural MMO Supplement




            Figure 9. Procedural 80X80 game maps                                      Figure 10. Example Agent

Environment                                                         Agents
The environment state is represented by a grid of tiles. We         Input: On each game tick, agents (Figure 10) observe a
generate the game map by thresholding a Perlin (Perlin,             15x15 square crop of surrounding game tiles and all occupy-
1985) ridge fractal, as shown in Figure 9. Each tile has            ing agents. We extract the following observable properties:
a particular assigned material with various properties, but         Per-tile properties:
it also maintains a set of references to all occupying enti-
ties. When agents observe their local environment, they are           • Material: an index corresponding to the tile type
handed a crop of all visible game tiles, including all visible
                                                                      • nEnts: The number of occupying entities. This is
properties of the tile material and all visible properties of oc-
                                                                        technically learnable from the list of agents, but this
cupying agents. All parameters in the following subsystems
                                                                        may not be true for all architectures. We include it for
are configurable; we provide only sane defaults obtained via
                                                                        convenience here, but may deprecate it in the future.
multiple iterations of balancing.
                                                                    Per-agent properties:
Tiles
We adopt a tile based game state, which is common among               • Lifetime: Number of game ticks alive thus far
MMOs. This design choice is computationally efficient for             • Health: Agents die at 0 health (hp)
neural agents and can be made natural for human players               • Food: Agents begin taking damage at 0 food or water
via animation smoothing. When there is no need to render
the game client, as in during training or test time statistical       • Water: Agents begin taking damage at 0 food or water
tests, the environment can be run with no limit on server             • Position: Row and column of the agent
tick rate. Game tiles are as follows:                                 • Position Deltas: Offsets from the agent to the observer
                                                                      • Damage: Most recent amount of damage taken
  • Grass: Passable tile with no special properties
                                                                      • Same Color: Whether the agent is the same color (and
  • Forest: Passable tile containing food. Upon moving                  thereby is in the same population) as the observer
    into a food tile, the agent gains 5 food and the tile             • Freeze: Whether the agent is frozen in place as a result
    decays into a scrub.                                                of having been hit by a mage attack
  • Scrub: Passable tile that has a 2.5 percent probability
    to regenerate into a forest tile on each subsequent tick        Output: Agents submit one movement and one attack ac-
                                                                    tion request per server tick. The server ignores any actions
  • Stone: Impassible tile with no special properties
                                                                    that are not possible or permissible to fulfil, such as attack-
  • Water: Passable tile containing water. Upon moving              ing an agent that is already dead or attempting to move into
    adjacent to a water tile, the agent gains 5 water.              stone. Pass corresponds to no movement.
  • Lava: Passable tile that kills the agent upon contact            Movement:       North     South      East     West     Pass
                                                                     Attack:         Melee     Range      Mage

## Page 11

Neural MMO




            Figure 11. Example foraging behavior                               Figure 12. Example combat behavior
Foraging                                                          aggressive agents can use mage combat to immobilize their
                                                                  target before closing in for the kill. In all cases, the best
Foraging (Figure 11) implements gathering based survival:         strategy is not obvious, again imposing an arms race.

  • Food: Agents begin with 32 food, decremented by 1             Technical details:
    per tick. Agents may regain food by occupying forest
    tiles or by making use of the combat system.                    • Attack range is defined by l1 distance: ”1 range” is a
                                                                      3X3 grid centered on the attacker.
  • Water: Agents begin with 32 water, decremented by 1
    per tick. Agents may regain water by occupying tiles            • Spawn Killing Agents are immune during their first
    adjacent to water or making use of the combat system.             15 game ticks alive. This prevents an exploit known
                                                                      as ”spawn killing” whereby players are repeatedly at-
  • Health: Agents begin with 10 health. If the agent hits            tacked immediately upon entering the game. Human
    0 food, they lose 1 health per tick. If the agent hits 0          games often contain similar mechanism to prevent this
    water, they lose 1 health per tick. These effects stack.          strategy, as it results in uninteresting play.

The limited availability of forest (food) tiles produces a
carrying capacity. This incurs an arms race of exploration        API
strategies: survival is trivial with a single agent, but it re-
quires intelligent exploration in the presence of competing       The initial release is bundled with two APIs for running
agents attempting to do the same.                                 experiments on our platform. All of our experiments are RL
                                                                  based, but the API implementation is intentionally generic.
                                                                  Evolutionary methods and algorithmic baselines should
Combat                                                            work without modification.
Combat (Figure 12) enables direct agent-agent confrontation       Gym Wrapper We provide a minimal extension of the
by implementing three different attack ”styles”:                  Gym VecEnv API (Brockman et al., 2016) that adds support
                                                                  for variable numbers of agents per world and at any given
  • Melee: Inflicts 10 damage at 1 range                          time. This API distributes environment computation of ob-
  • Ranged: Inflicts 2 damage at 1-2 range                        servations and centralizes training and inference. While this
  • Mage: Inflicts 1 damage at 1-3 range and freezes the          standardization is convenient, MMOs differ significantly
    target in place, preventing movement for two ticks            from arcade games, which are easier to standardize under a
                                                                  single wrapper. The Neural MMO setting requires support
                                                                  for a large, variable number of agents that run concurrently,
Each point of damage inflicted steals one point of food and
                                                                  with aggregation across many randomly generated environ-
water from the target and returns it to the attacker. This
                                                                  ments. The Gym API incurs additional communications
serves as an incentive to engage in combat. It is still fully
                                                                  overhead that the native API bypasses.
possible for agents to develop primarily foraging based
strategies, but they must at least be able to defend them-        Native This is the simplest and most efficient interface. It
selves. The combat styles defined impose clear but difficult      pins the environment and agents on it to the same CPU
to optimize trade offs. Melee combat fells the target in one      core. Full trajectories run locally on the same core as the
attack, but only if they are able to make their attack before     environment. Interprocess communication is only required
the opponent retaliates in kind. Ranged combat produces           infrequently to synchronize gradients across all environ-
less risky but more prolonged conflicts. Mage combat does         ments on a master core. We currently do the backwards pass
little damage but immobilizes the target, which allows the        on the same CPU cores because our networks are small, but
attacker to retreat in favor of a foraging based strategy. More   GPU is fully supported.

## Page 12

Neural MMO

                                                          Client
                                                          The environment visualizer comes bundled with research
                                                          tools for analyzing agent policies. In the initial release, we
                                                          provide both a 2D python client (Figure 13) and a 3D web
                                                          client (Figure 14, 16). The 3D client has the best support
                                                          for visualizing agent policies. The 2D client is already
                                                          deprecated; we include it only because it will likely take a
                                                          few weeks to fully finish porting all of the research tools.
                                                          We include visualization tools for producing the following
                                                          visualization maps; additional documentation is available
                                                          on the project Github:

                                                            • Value ghosting                 • Interagent dependence
                                                            • Exploration                    • Combat

                                                          Policy training and architecture
                                                          Parameters relevant to policy training are listed in Table 1.
                                                          The neural net architecture, shown in Figure 15, is a simplest
                                                          possible fully connected network. It consists of a preproces-
                                                          sor, main network, and output heads. The preprocessor is as
                                                          follows:
       Figure 13. Example map in the 2D client
                                                            • Embed indicies corresponding to each tile into a 7D
                                                              vector. Also concatenates with the number of occupy-
                                                              ing entities.
                                                            • Flatten the tile embeddings
                                                            • Project visible attributes of nearby entities to 32D
                                                            • Max pool over entity embeddings to handle variable
                                                              number of observations
                                                            • Concatenate the tile embeddings with the pooled entity
                                                              embeddings
                                                            • Return the resultant embedding

                                                          The main network is a single linear layer. The output heads
                                                          are also each linear layers; they map the output hidden
                                                          vector from the main network to the movement and combat
                                                          action spaces, respectively. Separate softmaxes are used to
                                                          sample movement and combat actions.
                                                          Technical details

                                                            • For foraging experiments, the attack network is still
                                                              present for convenience, but the chosen actions are
                                                              ignored.
                                                            • Note that 1D max pooling is used to handle the variable
                                                              number of visible entities. Attention (Bahdanau et al.,
                                                              2014) may appear the more conventional approach,
                                                              but recently (OpenAI, 2018) demonstrated that simpler
Figure 14. Example overhead map view in the 3D client         and more efficient max pooling may suffice. We are
                                                              unsure if this is true at our scale, but used max pooling
                                                              nonetheless for simplicity.

## Page 13

Neural MMO




Figure 15. Agents observe their local environment. The model embeds this observations and computes actions via corresponding value,
movement, and attack heads. These are all small fully connected networks with 50-100k parameters.




                                    Table 1. Training details and parameters for all experiments
      Parameter                       Value                                         Notes
 Training Algorithm      Policy Gradients(Williams, 1992)               + Value function baseline
  Adam Parameters                    lr=1e-3                                 Pytorch Defaults
   Weight Decay                        1e-5                        Training stability is sensitive to this
   Entropy Bonus                       1e-2                      To stabilize training; possibly redundant
  Discount Factor                      0.99                      No additional trajectory postprocessing




                                       Figure 16. Perspective screenshot of 3D environment
