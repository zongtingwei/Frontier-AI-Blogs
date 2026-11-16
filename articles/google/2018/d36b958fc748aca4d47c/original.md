# A Generalised Method for Empirical Game Theoretic Analysis

Source: https://arxiv.org/pdf/1803.06376

## Page 1

A Generalised Method for Empirical Game Theoretic Analysis
                                                                Karl Tuyls                                                 Julien Perolat                               Marc Lanctot
                                                               DeepMind                                                     DeepMind                                       DeepMind
                                                              London, UK                                                   London, UK                                  Edmonton, Canada
                                                         karltuyls@google.com                                          perolat@google.com                             lanctot@google.com

                                                                                             Joel Z Leibo                                       Thore Graepel
                                                                                               DeepMind                                            DeepMind
                                                                                              London, UK                                          London, UK




arXiv:1803.06376v1 [cs.GT] 16 Mar 2018
                                                                                            jzl@google.com                                     thore@google.com

                                         ABSTRACT                                                                                     A major limitation of this empirical game theoretic approach is that
                                         This paper provides theoretical bounds for empirical game theo-                              it comes without theoretical guarantees on the approximation of
                                         retical analysis of complex multi-agent interactions. We provide                             the true underlying game by an estimated game based on sampled
                                         insights in the empirical meta game showing that a Nash equilib-                             data, and that it is unclear how many data samples are required to
                                         rium of the meta-game is an approximate Nash equilibrium of the                              achieve a good approximation. Additionally, the method remains
                                         true underlying game. We investigate and show how many data                                  limited to symmetric situations, in which the agents or players have
                                         samples are required to obtain a close enough approximation of the                           access to the same set of strategies, and are interchangeable. One
                                         underlying game. Additionally, we extend the meta-game analysis                              approach is to ignore asymmetry (types of players), and average
                                         methodology to asymmetric games. The state-of-the-art has only                               over many samples of types resulting in a single expected payoff
                                         considered empirical games in which agents have access to the                                to each player in each entry of the meta-game payoff table. Many
                                         same strategy sets and the payoff structure is symmetric, implying                           real-world situations though are asymmetric in nature and involve
                                         that agents are interchangeable. Finally, we carry out an empirical                          various roles for the agents that participate in the interactions. For
                                         illustration of the generalised method in several domains, illustrat-                        instance, buyers and sellers in auctions, or games such as Scotland
                                         ing the theory and evolutionary dynamics of several versions of the                          Yard, but also different roles in e.g. robotic soccer (defender vs
                                         AlphaGo algorithm (symmetric), the dynamics of the Colonel Blotto                            striker) and even natural language (hearer vs speaker).
                                         game played by human players on Facebook (symmetric), and an                                 In this paper we tackle these problems. We prove that a Nash equi-
                                         example of a meta-game in Leduc Poker (asymmetric), generated                                librium of the estimated game is a 2ϵ-Nash equilibrium of the real
                                         by the PSRO multi-agent learning algorithm.                                                  underlying game, showing that we can closely approximate the
                                                                                                                                      real Nash equilibrium as long as we have enough data samples
                                         KEYWORDS                                                                                     from which to build the meta-game payoff table. Furthermore, we
                                                                                                                                      also examine how much data samples are required to confidently
                                         Empirical Games; Asymmetric Games; Replicator Dynamics
                                                                                                                                      approximate the underlying game. We also show how to generalise
                                         1     INTRODUCTION                                                                           the heuristic payoff or meta-game method introduced by Walsh et
                                         Using game theory to examine multi-agent interactions in complex                             al. to two-population asymmetric games.
                                         systems is a non-trivial task. Works by Walsh et al. [14, 15] and                            Finally, we illustrate the generalised method in several domains. We
                                         Wellman et al. [16], have shown the great potential of using heuristic                       carry out an experimental illustration on the AlphaGo algorithm
                                         strategies and empirical game theory to examine such interactions                            [10], Colonel Blotto [5] and an asymmetric Leduc poker game. In
                                         at a higher meta-level, instead of trying to capture the decision-                           the AlphaGo experiments we show how a symmetric meta-game
                                         making processes at the level of the atomic actions involved. Doing                          analysis can provide insights into the evolutionary dynamics and
                                         this turns the interaction in a smaller normal form game, or meta-                           strengths of various versions of the AlphaGo algorithm while it
                                         game, with the higher-level strategies now being the primitive                               was being developed, and how intransitive behaviour can occur by
                                         actions of the game, making the complex multi-agent interaction                              introducing a non-related strategy. In the Colonel Blotto game we
                                         amenable to game theoretic analysis.                                                         illustrate how the methodology can provide insights into how hu-
                                         Others have built on this empirical game theoretic methodology                               mans play this game, constructing several symmetric meta-games
                                         and applied these ideas to no limit Texas hold’em Poker and various                          from data collected on Facebook. Finally, we illustrate the method
                                         types of double auctions for example, see [4, 7–9, 12], showing that                         in Leduc poker, by examining an asymmetric meta-game, generated
                                         a game theoretic analysis at the level of meta-strategies yields novel                       by a recently introduced multiagent reinforcement learning algo-
                                         insights into the type and form of interactions in complex systems.                          rithm, policy-space response oracles (PSRO) [6]. For this analysis
                                                                                                                                      we rely on some theoretical results that connect an asymmetric
                                         Proc. of the 17th International Conference on Autonomous Agents and Multiagent Systems       normal form game to its symmetric counterparts [13].
                                         (AAMAS 2018), M. Dastani, G. Sukthankar, E. Andre, S. Koenig (eds.), July 2018, Stockholm,
                                         Sweden
                                         © 2018 International Foundation for Autonomous Agents and Multiagent Systems
                                         (www.ifaamas.org). All rights reserved.
                                         https://doi.org/doi

## Page 2

AAMAS’18, July 2018, Stockholm, Sweden                                           Karl Tuyls, Julien Perolat, Marc Lanctot, Joel Z Leibo, and Thore Graepel


2     PRELIMINARIES                                                                        In the case of a symmetric two-player game (A = B ⊤ ), the repli-
In this section, we introduce the necessary background to describe                      cator equations assume that both players play the same strategy
our game theoretic meta-game analysis of the repeated interaction                       profile (i.e. player one and two play according to x) and the dynam-
between p players.                                                                      ics is defined as follows:
                                                                                                                xÛl = xl (Ax)l − x ⊤Ax
                                                                                                                                       
                                                                                                                                                          (2)
2.1     Normal Form Games:
                                                                                        2.4    Meta Games
In a p-player Normal Form Game (NFG), players are involved in
a single round strategic interaction. Each player i chooses a strat-                    A meta game is a simplified model of a complex interaction. In
egy π i from a set of k strategy S i = {π1i , . . . , πki } and receives a              order to analyze complex games like e.g. poker, we do not need to
                                                                                        consider all possible strategies but a set of relevant meta-strategies
payoff r i (π 1 , . . . , π p ) : S 1 × · · · × S p → R. For the sake of sim-
                                                                                        that are often played [9]. These meta strategies (or styles of play),
plicity, we will write π the joint strategy (π 1 , . . . , π p ) and r (π )
                                                                                        over atomic actions, are commonly played by players such as for
the joint reward (r 1 (π ), . . . , r p (π )). Then a p-player NFG is a tuple
                                                                                        instance "passive/aggressive" or "tight/loose" in poker. A p-type
G = (S 1 , . . . , S p , r 1 , . . . , r p ). Each player interacts in this game by
                                                                                        meta game is now a p-player repeated NFG where players play a
following a strategy profile x i which is a probability distribution
                                                                                        limited number of meta strategies. Following our poker example,
over S i .
                                                                                        the strategy set of the meta game will now be defined as the set
     A symmetric NFG captures interactions where players can be
                                                                                        S = {"aggressive", "tight", "passive"} and the reward function as
interchanged. The first condition is therefore that the strategy sets
                                                                                        the outcome of a game between p-players using different profiles.
are the same for all players, (i.e. ∀i, j Si = S j and will be written
S). In a symmetric NFG, if a permutation is applied to the joint                        3     METHOD
strategy π , the joint payoff is permuted accordingly. Formally, a                      There are now two possibilities, either the meta-game is symmetric,
game G is symmetric if for all permutations of p elements σ we                          or it is asymmetric. We will start with the simpler symmetric case,
have r (π σ ) = r σ (π ) (where πσ = (π σ (1) , . . . , π σ (p) ) and r σ (π ) =        which has been studied in empirical game theory, then we continue
(r σ (1) (π ), . . . , r σ (p) (π ))). So for a game to be symmetric there are          with asymmetric games, in which we consider two populations, or
two conditions, the players need to have access to the same strategy                    roles.
set and the payoff structure needs to be symmetric, such that players                   3.1    Symmetric Meta Games
are interchangeable. If one of these two conditions is violated the                    We consider a set of agents or players A with |A| = n that can choose
game is asymmetric.                                                                    a strategy from a set S with |S | = k and can participate in one or
     In the asymmetric case our analysis will focus on the two-player                  more p-type meta-games with p ≤ n. If the game is symmetric then
case (two roles) and thus we introduce specific notations for the                      the formulation of meta strategies has the advantage that the payoff
sake of simplicity. In a two-player normal-form game, each player’s                    for a strategy does not depend on which player has chosen that
payoff can be seen as a k ×k matrix. We will write A = (al,l ′ )1≤l,l ′ ≤k             strategy and consequently the payoff for that strategy only depends
for the payoff matrix of player one (i.e. al,l ′ = r 1 (πl1 , πl2′ )) and              on the composition of strategies it is facing in the game and not
B = (bl,l ′ )1≤l,l ′ ≤k for the payoff matrix of player two (i.e. bl,l ′ =             on who is playing the strategy. This symmetry has been the main
r 2 (πl1 , πl2′ )). In this two-player game, the column vector x is the                focus of the use of empirical game theory analysis [7, 9, 14, 16].
strategy of player one and y the one of player two. In the end, a                      If we were to construct a classical payoff table for r we would
two player NFG is defined by the following tuple G = (S 1 , S 2 , A, B).               require k p entries in the table (which becomes large very quickly).
2.2     Nash Equilibrium                                                               Since all players can choose from the same strategy set and all
                                                                                       players receive the same payoff for being in the same situation, we
In a two-player game, a pair of strategies (x, y) is a Nash equilibrium                can simplify our payoff table.
of the game (A, B) if no player has an incentive to switch from their                  Let N be a matrix, where each row Ni contains a discrete distri-
current strategy. In other words, (x, y) is a Nash equilibrium if
                                                                                       bution of p players over k strategies. The matrix yields p+kp −1
                                                                                                                                                                     
x ⊤Ay = max Ay and x ⊤ By = max x ⊤ B.
                                                                                       rows. Each distribution over strategies can be simulated (or derived
   Evolutionary game theory often consider a single strategy x that
                                                                                       from data), returning a vector of expected rewards u(Ni ). Let U be
plays against itself. In this situation, the game is said to have a single
                                                                                       a matrix which captures the rewards corresponding to the rows in
population. In a single population game, x is a Nash equilibrium if
                                                                                       N , i.e., Ui = u(Ni ). We refer to a meta payoff table as M = (N , U ).
x ⊤Ax = max Ax.
                                                                                       So each row yields a discrete profile (n π1 , . . . , n πk ) indicating exactly
2.3     Replicator Dynamics                                                            how many players play each strategy, with j n π j = p. A strategy
                                                                                                                                             Í
                                                                                                                 nπ         nπ
The replicator dynamics equation describes how a strategy profile                       profile x then equals ( p 1 , . . . , pk ).
evolves in the midst of others. This evolution is described according                   Suppose we have a meta-game with 3 meta-strategies (|S | = 3) and
to a first order dynamical system. In a two-player NFG (A, B, S 1 , S 2 ),              6 players (|A| = 6) that interact in a 6-type, this leads to a meta
the replicator equations are defined as:                                                game payoff table of 28 entries (which is a good reduction from
       xÛl = xl (Ay)l − x ⊤Ay       yÛl ′ = yl ′ (x ⊤ B)l ′ − x ⊤ By                    36cells. An important advantage of this type of table is that it easily
                                                                    
                                                                       (1)
                                                                                        extends to many agents, as opposed to the classical payoff matrix.
   The dynamics defined by these two coupled differential equa-                         Table 1 provides an example for three strategies π1 , π2 and π3 . The
tions changes the strategy profile to increase the probability of the                   left-hand side expresses the discrete profiles and corresponds to
strategies that have the best return or are the fittest.                                matrix N , while the right-hand side gives the payoffs for playing

## Page 3

A Generalised Method for Empirical Game Theoretic Analysis                                                          AAMAS’18, July 2018, Stockholm, Sweden
                                                                                     N i 1, j1          N i 2, j2        N i 3, j3             Ui 1, j1       Ui 2, j2      Ui 3, j3
any of the strategies given the discrete profile and corresponds to                © (1, 1)                0                0                (r 11, c 11 )       0             0        ª
                                                                                                         ...                                                    ...
                                                                                   ­                                                                                                    ®
                                                                                   ­                                                                                                    ®
matrix U .                                                                     P = ­ (1, 0)
                                                                                   ­
                                                                                                        (0, 1)              0                 (r 12, 0)      (0, c 12 )        0
                                                                                                                                                                                        ®
                                                                                                                                                                                        ®
                                                                                   ­ (0, 1)
                                                                                   ­                    (1, 0)              0                 (0, c 21 )     (r 21, 0)         0        ®
                                                                                                                                                                                        ®
                      Ni 1   Ni 2   Ni 3   Ui 1   Ui 2   Ui 3
                                                                                   ­                     ...                                                    ...                     ®
                  ©    6      0      0      0      0      0 ª®                     «    0                  0             (1, 1)                   0              0        (r 33, c 33 ) ¬
                  ­
                             ...                  ...                          Table 4: An example of an asymmetric meta game payoff table
             P = ­­
                  ­                                           ®
                                                              ®
                       4      0      2     −0.5    0      1 ®®
                  ­
                  ­          ...                  ...         ®             meta-table for both players by means of an example shown in Table
                  «    0      0      6      0      0      0 ¬               4, which corresponds to the general NFG shown in Table 3.
          Table 1: An example of a meta game payoff table                   Let’s have a look at the first entry in Table 4, i.e., [(1, 1), 0, 0].
   In order to analyse the evolutionary dynamics of high-level meta-        This entry means that both agents (i and j) are playing their first
strategies, we also need to estimate the expected payoff of such            strategy, expressed by Ni1, j1 , meaning the number of agents Ni1
strategies relative to each other. In evolutionary game theoretic           playing strategy πi1 in the first population equals 1 and that the
terms, this is the relative fitness of the various strategies, dependent    number of agents N j1 playing strategy π j2 in the second popula-
on the current frequencies of those strategies in the population.           tion equals 1 as well. The corresponding payoff for each player
   In order to approximate the payoff for an arbitrary mix of strate-       Ui1, j1 equals (r 11 , c 11 ). Now lets have a look at the discrete pro-
gies in an infinite population of replicators distributed over the          files: [(1, 0), (0, 1), 0] and [(0, 1), (1, 0), 0]. The first one means that
species according to x, p individuals are drawn randomly from the           the first player is playing its first strategy while the second player
infinite distribution. The probability for selecting a specific row Ni      is playing their second strategy. The corresponding payoffs are
can be computed from x and Ni as                                            r 12 for the first player and c 12 for the second player. The profile
                                                    Ök                    [(0, 1), (1, 0), 0] shows the reverted situation in which the second
                                       p                  N
                P(Ni |x) =                               x ij .             player plays his first strategy and the first player plays his second
                              Ni1 , Ni2 , . . . , Nik j=1 j                 strategy, yielding payoffs r 21 and c 21 for the first player and second
                                                                            player respectively. In order to turn the table into a similar format
The expected payoff of strategy π i , r i (x), is then computed as the
                                                                            as for the symmetric case, we can now introduce p meta-tables, one
weighted combination of the payoffs given in all rows:
                             Í                                              for each player. More precisely, we get Tables 5 and 6 for players 1
                      i        j P(N j |x)U ji                              and 2 respectively.
                    r (x) =                       .                                         N i 1, j1        N i 2, j2        N i 3, j3          Ui 1, j1    Ui 2, j2     Ui 3, j3
                              1 − (1 − x i )p                                           ©
                                                                                        ­      2                0                0                r 11          0            0     ª
                                                                                                                                                                                   ®
This expected payoff function can be used in Equation 2 to compute                                            ...                                             ...
                                                                                   P = ­­
                                                                                        ­                                                                                          ®
                                                                                                                                                    r 12      r 21
                                                                                                                                                                                   ®
                                                                                               1                1                 0                                          0
the evolutionary population change according to the replicator
                                                                                                                                                                                   ®
                                                                                                              ...                                             ...
                                                                                        ­                                                                                          ®
dynamics by replacing (Ax)i by r i (x). Note that we need to re-
                                                                                        ­                                                                                          ®
                                                                                        «      0                0                 2                    0        0          r 33 ¬
normalize (denominator) by ignoring rows that do not contribute             Table 5: A decomposed asymmetric meta payoff table for Player 1.
to the payoff of a strategy because it is not present in the distribution
N j in the HPT.                                                                             N i 1, j1        N i 2, j2        N i 3, j3           Ui 1, j1   Ui 2, j2     Ui 3, j3
                                                                                        ©      2                0                0                 c 11         0            0     ª
3.2    Asymmetric Meta Games                                                            ­
                                                                                                              ...                                             ...
                                                                                                                                                                                   ®
                                                                                   Q = ­­
                                                                                        ­                                                                                          ®
                                                                                                                                                      c 12    c 21
                                                                                                                                                                                   ®
                                                                                                 1              1                    0                                       0
One can now wonder how the previously introduced method ex-
                                                                                                                                                                                   ®
                                                                                                              ...                                             ...
                                                                                        ­                                                                                          ®
                                                                                        ­                                                                                          ®
tends to asymmetric games, which has not been considered in the                         «        0              0                    2                 0        0          c 33 ¬
literature. An example of an asymmetric game is the famous battle           Table 6: A decomposed asymmetric meta payoff table for Player 2.
of the sexes game illustrated in Table 2. In this game both players
                                                                            One needs to take care in correctly interpreting these tables. Let’s
do have the same strategy sets, i.e., go to the opera or go to the
                                                                            have a look at row [1, 1, 0] for instance. This should now be inter-
movies, however, the corresponding payoffs for each are different,
                                                                            preted in two ways: one, the first player plays his first strategy
expressing the differences in preferences that both players have.
                                                                            while the other player plays his second strategy and he receives a
       O      M                                                             payoff of r 12 , two, the first player plays his second strategy while
 O    3, 2   0, 0                        C1         C2         C3
 M    0, 0   2, 3                 R 1 r 11, c 11 r 12, c 12 r 13, c 13
                                                                            the other player plays his first strategy and receives a payoff of
Table 2: Battle of the Sexes R 2 r 21, c 21 r 22, c 22 r 23, c 23           r 21 . The expected payoff r i (x) can now be estimated in the same
game: strategies O and M corre- R 3 r 31, c 31 r 32, c 32 r 33, c 33        way as explained for the symmetric case as we will be relying on
spond to going to the Opera and Table 3: General 3x3 normal form game.
going to the Movies respectively.
                                                                            symmetric replicator dynamics by decoupling asymmetric games
                                                                            in their symmetric counterparts (explained in the next section).
If we aim to carry out a similar evolutionary analysis as in the
                                                                            3.3     Linking symmetric and asymmetric games
symmetric case, restricting ourselves to two populations or roles,
we will need two meta game payoff tables, one for each player over          Here we summarize the most important results on the link between
its own strategy set. We will also need to use the asymmetric version       an asymmetric game and its symmetric counterpart games. For a
of the replicator dynamics as shown in Equation ??. Additionally,           full treatment and discussion of these results see [13]. In a nutshell,
in order to compute the right payoffs for every situation we will           this work proves that if x, y is a Nash equilibrium of the bimatrix
have to interpret a discrete strategy profile in the meta-table slightly    game (A, B) (where x and y have the same support1 ), then y is a
different. Suppose we have a 2-type meta game, with three strategies        1 x and y have the same support if I
                                                                                                                                  x      = Iy where I x = {i | x i > 0} and Iy =
in each player’s strategy set. We introduce a generalisation of our         {i | yi > 0}

## Page 4

AAMAS’18, July 2018, Stockholm, Sweden                                        Karl Tuyls, Julien Perolat, Marc Lanctot, Joel Z Leibo, and Thore Graepel


Nash equilibrium of the single population, or symmetric, game A                      Then:
and x is a Nash equilibrium of the single population, or symmetric,                       E π −i ∼x −i r i (π i , π −i ) = E π −i ∼x −i r̂ i (π i , π −i )
                                                                                                                                                        

game B ⊤ . Both symmetric games are called the counterpart games                                                           + E π −i ∼x −i r (π , π ) − r̂ i (π i , π −i )
                                                                                                                                            i i −i                           

of the asymmetric game (A, B). The reverse is also true: If y is a                                      i i −i                                i i −i 
                                                                                      max E π −i ∼x −i r (π , π ) ≤ max E π −i ∼x −i r̂ (π , π )
Nash equilibrium of the single population game A and x is a Nash                      πi                                    πi
                                                                                                                           + max E π −i ∼x −i r i (π i , π −i ) − r̂ i (π i , π −i )
                                                                                                                                                                                    
equilibrium of the single population game B ⊤ (and if x and y have                                                                  πi
the same support), then x, y is a Nash equilibrium of the game
                                                                                     Finally,
(A, B). In our empirical analysis, we use this property to analyze
                                                                                              max E π −i ∼x −i r i (π i , π −i ) − E π ∼x r i (π )
                                                                                                                                                
an asymmetric games (A, B) by looking at the counterpart single                               πi
population games A and B ⊤ .                                                                                  ≤ max E π −i ∼x −i r̂ i (π i , π −i ) − E π ∼x r̂ i (π )
                                                                                                                                                                    
                                                                                                                    πi
4     THEORETICAL INSIGHTS                                                                                         |                               {z
                                                                                                                                =0 since x is a Nash equilibrium for r̂ i
                                                                                                                                                                                       }

As illustrated in the previous section the procedure for empirical                                                     + max E π −i ∼x −i r i (π i , π −i ) − r̂ i (π i , π −i )
                                                                                                                                                                                
meta-game analysis consists of two parts. Firstly, one needs to con-                                                       πi
                                                                                                                       |                              {z                                    }
struct an empirical meta-game utility function for each player. This                                                                                  ≤ϵ
step can be performed using logs of interactions between players,                                                      −E π ∼x r i (π ) − r̂ i (π )
                                                                                                                                                   

or by playing the game sufficiently enough. Secondly, one expects                                                      |          {z              }
                                                                                                                                      ≤ϵ
that analyzing the empirical game will give insights in the true
                                                                                                                                                                 □
underlying game itself (i.e. the game from which we sample).This
                                                                                          This lemma shows that if one can control the difference between
section provides insights in the following: how much data is enough
                                                                                     |r i (π ) − rˆi (π )| uniformly over players and actions, then an equilib-
to generate a good approximation of the true underlying game? Is
                                                                                     rium for the empirical game rˆi (π 1 , . . . , π p ) is almost an equilibrium
uniform sampling over actions or strategies the right method?
                                                                                     for the game defined by the average reward function r i (π 1 , . . . , π p ).
4.1     Main Lemma
Sometimes players receive a stochastic reward R i (π 1 , . . . , π p ) for a         4.2      Finite Samples Analysis
given
   i joint action π . The underlying game we study is r i (π 1 , . . . , π p ) =   This section details some concentration results. In practice, we
E R (π , . . . , π p ) and for the sake of simplicity the joint action
        1                                                                            often have access to a batch of observations of the underlying game.
of every player but player i will be written π −i . In the two follow-               We will run our analysis on an empirical estimate of the game
ing definitions, we introduce the concept of Nash equilibrium and                    denoted by rˆi (π ). The question then will be either with which
ϵ-Nash equilibrium in p-player games (as we only introduced it in                    confidence can we say that a Nash equilibrium for r̂ is a 2ϵ-Nash
the 2-player case):                                                                  equilibrium, or for a fixed confidence, for which ϵ can we say that
   Definition : A joint strategy x = (x 1 , . . . , x p ) = (x −i , x −i ) is a      a Nash equilibrium for r̂ is a 2ϵ-Nash equilibrium for r . In the case
Nash equilibrium if for all i:                                                       we have access to game play, the question is how many samples
                                                                                     n do we need to assess that a Nash equilibrium for r̂ is a 2ϵ-Nash
                                                                                     equilibrium for r for a fixed confidence and a fixed ϵ. For the sake
             E π ∼x r i (π ) = max E π −i ∼x −i r i (π i , π −i )
                                                               
                                  πi                                                 of simplicity, we will assume that all payoff are bounded in [0, 1].
                                                                                        4.2.1 The batch scenario. Here we assume that we are given
  Definition : A joint strategy x = (x 1 , . . . , x p ) = (x −i , x −i ) is an      n(i, π ) independent samples to compute the empirical average rˆi (π ).
ϵ-Nash equilibrium if for all i:                                                     Then, by applying HoeffdingâĂŹs inequality we can prove the
                                                                                     following result:
          max E π −i ∼x −i r i (π i , π −i ) − E π ∼x r i (π ) ≤ ϵ
                                                                                                                                                                                         
                                                                                                                                                   Ö                  −2ϵ 2 n(i, π )
                                                                                             P sup |r i (π ) − r̂ i (π )| < ϵ ≥
                                                                                                                                             Ö
                                                                                                                                                              1 − 2e
           πi                                                                                     π,i                                    i ∈{1, . . .,p } π


     When running an analysis on a meta game, we do not have access                     4.2.2 uniform sampling. In this section we assume that we have
                                                                                     a budget of n samples per joint actions π and per player i. In that
to the average reward function r i (π 1 , . . . , π p ) but to an empirical          case we have the following bound:
estimate rˆi (π 1 , . . . , π p ). The following lemma shows that a Nash                                                                              |S 1 |×···×|S p |×p
equilibrium for the empirical game rˆi (π 1 , . . . , π p ) is an 2ϵ-Nash
                                                                                                                                       
                                                                                                                                            −2ϵ 2 n
                                                                                                P sup |r i (π ) − r̂ i (π )| < ϵ ≥ 1 − 2e
equilibrium for the game r i (π 1 , . . . , π p ) where ϵ = supπ,i |rˆi (π ) −                      π ,i

r i (π )|.                                                                           Then, If we want supπ,i |r i (π ) − rˆi (π )| < ϵ with a probability of
     Lemma: If x is a Nash equilibrium for rˆi (π 1 , . . . , π p ), then it                                                                                        1
                                                                                                                                                                           
                                                                                                                                                              1        p
                                                                                                                                                ln 1−(1−δ ) |S |×···×|S |×p
is an 2ϵ-Nash equilibrium for the game r i (π 1 , . . . , π p ) where ϵ =            at least 1 − δ we need at least n = −
supπ,i |r i (π ) − rˆi (π )|.                                                                                                                                   2ϵ 2
     Proof:                                                                          5     EXPERIMENTS
First we have the following relation:                                                This section presents experiments that illustrate the meta-game ap-
                                                                                     proach and its feasibility for examining strengths and weaknesses
                                                                                     of higher-level strategies in various domains, including AlphaGo,
      E π ∼x r i (π ) = E π ∼x rˆi (π ) + E π ∼x r i (π ) − rˆi (π )
                                                                
                                                                                     Colonel Blotto, and the meta-game generated by PSRO. Note that

## Page 5

A Generalised Method for Empirical Game Theoretic Analysis                                                     AAMAS’18, July 2018, Stockholm, Sweden


we restrict the meta-games to three strategies, as we can nicely visu-      presence of an even stronger attractor than α r p . This means that
alise this in a phase plot, and these still provide useful information      α rvp is now pulling much stronger on both α rv and αvp and con-
about the dynamics in the full strategy spaces.                             sequently the flow goes more directly to α rvp . So even when a
5.1      AlphaGo                                                            strategy space is dominated by one strategy, the curvature (or curl)
The data set under study consists of 7 AlphaGo variations and a             is a promising measure for the strength of a meta-strategy.
a number of different Go strategies such as Crazystone and Zen                  What is worthwhile to observe from the AlphaGo dataset, and
(previously the state-of-the-art). α stands for the algorithm and the       illustrated as a series in Figures 3 and 4, is that there is clearly an
indexes r, v, p for the use of respectively rollouts, value nets and        incremental increase in the strength of the AlphaGo algorithm going
policy nets (e.g. α rvp uses all 3). For a detailed description of these    from version α r to α rvp , building on previous strengths, without
strategies see [10]. The meta-game under study here concerns a 2-           any intransitive behaviour occurring, when only considering a
type NFG with |S | = 9. We will look at various 2-faces of the larger       strategy space formed by the AlphaGo versions.
simplex. Table 9 in [10] summarises all wins and losses between                 Finally, as discussed in Section 4, we can now examine how good
these various strategies (meeting several times), from which we             of an approximation an estimated game is. In the AlphaGo domain
can compute meta-game payoff tables.                                        we only do this analysis for the games displayed in Figures 4a and
                                                                            4b, as it is similar for the other experiments. We know that α r p is a
    5.1.1 Experiment 1: strong strategies. This first experiment ex-        Nash equilibrium of the estimated game analyzed in Figure 4a (meta
amines three of the strongest AlphaGo strategies in the data-set,           Table not shown). The outcome of α r p against α rv was estimated
i.e., α rvp , αvp , α r p . As a first step we created a meta-game payoff   with n α r p ,α r v = 63 games (for the other pair of strategies we have
table involving these three strategies, by looking at their pairwise        n αv p ,α r p = 65 and n αv p ,α r v = 133). Because of the symmetry of
interactions in the data set (summarised in Table 9 of [10]). This          the problem, the bound in section 4.2.1 is reduced to:
set contains data for all strategies on how they interacted with                                                   
                                                                                                                        −2ϵ 2 n α r p , α r v
                                                                                                                                                       
                                                                                                                                                            −2ϵ 2 n αv p , α r p
                                                                                                                                                                                 

the other 8 strategies, listing the win rates that strategies achieved      P sup |r i (π ) − r̂ i (π )| < ϵ ≥ 1 − 2e                            × 1 − 2e
                                                                                π ,i
against one another (playing either as white or black) over sev-                                                                                          
                                                                                                                                                             −2ϵ 2 n αv p , α r v
                                                                                                                                                                                  
                                                                                                                                                  × 1 − 2e
eral games. The meta-game payoff table derived for these three
strategies is described in Table 7.                                            Therefore, we can conclude that the strategy α r p is an 2ϵ-Nash
                 αr v p     αv p    αr p   Ui 1   Ui 2   Ui 3               equilibrium (with ϵ = 0.15) for the real game with probability at
                   2         0       0     0.5     0      0 ª®
                                                                            least 0.78. The same calculation would also give a confidence of
               ©
               ­
                   1         0       1     0.95    0     0.05 ®
                                                                            0.85 for the RD studied in Figure 4b for an ϵ = 0.15 (as the number
               ­
                   0         2       0      0     0.5     0 ®
               ­                                              ®
               ­
                   1         1       0     0.99   0.01    0 ®®              of samples are (n α r v ,αv p , n αv p ,α r v p , n α r v p ,α r v ) = (65, 106, 91)).
               ­
               ­
               ­   0         0       2      0      0     0.5 ®
               «   0         1       1      0     0.39   0.61 ¬                5.1.3 Experiment 3: cyclic behaviour. A final experiment inves-
Table 7: Meta-game payoff table generated from Table 9 in [10] for          tigates what happens if we add a pre-AlphaGo state-of-the-art al-
strategies α r v p , αv p , α r p                                           gorithm to the strategy space. We have observed that even though
In Figure 1 we have plotted the directional field of the meta-game          α rvp remains the strongest strategy, dominating all other AlphaGo
payoff table using the replicator dynamics for a number of strategy         versions and previous state-of-the-art algorithms, cyclic behaviour
profiles x in the simplex strategy space. From each of these points         can occur, something that cannot be measured or seen from Elo
in strategy space an arrow indicates the direction of flow, or change,      ratings.2 More precisely, we constructed a meta-game payoff table
of the population composition over the three strategies. Figure 2           for strategies αv , αp and Zen (one of the previous commercial state-
shows a corresponding trajectory plot. From these plots one can             of-the-art algorithms). In Figure 5 we have plotted the evolutionary
easily observe that strategy α rvp is a strong attractor and consumes       dynamics for this meta-game, and as can be observed there is a
the entire strategy space over the three strategies. This restpoint         mixed equilibrium in strategy space, around which the dynamics
is also a Nash equilibrium. This result is in line with what we             cycle, indicating that Zen is capable of introducing in-transitivity,
would expect from the knowledge we have of the strengths of these           as αv dominates αp , αp dominates Zen and Zen dominates αv .
various learned policies. Still, the arrows indicate how the strategy       5.2        Colonel Blotto
landscape flows into this attractor and therefore provides useful
                                                                            Colonel Blotto is a resource allocation game originally introduced
information as we will discuss later.
                                                                            by Borel [2]. Two players interact, each allocating m troops over
   5.1.2 Experiment 2: evolution and transitivity of strengths. We          n locations. They do this separately without communication, after
start by investigating the 2-face simplex involving strategies α r p ,      which both distributions are compared to determine the winner.
αvp and α rv , for which we created a meta-game payoff table simi-          When a player has more troops in a specific location, it wins that
larly as in the previous experiment (not shown). The evolutionary           location. The player winning the most locations wins the game.
dynamics of this 2-face can be observed in Figure 4a. Clearly strat-        This game has many game theoretic intricacies, for an analysis
egy α r p is a strong attractor and dominates the two other strategies.     see [5]. Kohli et al. have run Colonel Blotto on Facebook (project
We now replace this attractor by strategy α rvp and plot its evolu-         Waterloo), collecting data describing how humans play this game,
tionary dynamics in Figure 4b. What can be observed from both               with each player having m = 100 troops and considering n = 5
trajectory plots in Figure 4 is that the curvature is less pronounced       2 An Elo rating or score is a measure to express the relative strength of a player, or
in plot 4b than it is in plot 4a. The reason for this is that the dif-      strategy. It was named after Arpad Elo and originally introduced to rate chess players.
ference in strength between α rv and αvp is less obvious in the             For an introduction see e.g. [3]

## Page 6

AAMAS’18, July 2018, Stockholm, Sweden                                             Karl Tuyls, Julien Perolat, Marc Lanctot, Joel Z Leibo, and Thore Graepel




                          Figure 1: Directional field plot for the 2-face                   Figure 2: Trajectory plot for the 2-face consist-
                          consisting of strategies α r v p , αv p , α r p                   ing of strategies α r v p , αv p , α r p




       (a) Trajectory plot for αv , α p , and α r               (a) Trajectory plot for α r p , αv p , and α r v




                                                                                                                                                          (a)
                                                                                                                             Figure 5: Intransitive behaviour for αv , αp , and
                                                                                                                             Z en .




       (b) Trajectory plot for α r v , αv , and α p            (b) Trajectory plot for α r v p , αv p , and α r v
                       Figure 3                                                   Figure 4                                         Strongest strategies
                                                                                                                    Strategy                 Frequency     Win rate
                                                                                                                    [36, 35, 24, 3, 2]      1              .74
                                                                                                                    [37, 37, 21, 3, 2]      17             .73
battlefields. The number of strategies in the game is vast: a game                                                  [35, 35, 26, 2, 2]      1              .73
with m troops and n locations has m+n−1
                                                        
                                                          strategies.                                               [35, 34, 25, 3, 3]       3             .70
                                                    n−1                                                             [35, 35, 24, 3, 3]      13             .70
   Based on Kohli et al. we carry out a meta game analysis of
the strongest strategies and themost frequently played strategies on                               Table 8: 5 of the strongest strategies played on Facebook.
Facebook. We have a look at several 3-strategy simplexes, which
                                                                                             three best scoring strategies from the study of [5]: [36, 35, 24, 3, 2],
can be considered as 2-faces of the entire strategy space.
                                                                                             [37, 37, 21, 3, 2], and [35, 35, 26, 2, 2], see Table 8. In a first step we
An instance of a strategy in the game of Blotto will be denoted
                                                                                             compute a meta-game payoff table for these three strategies. The
as follows: [t 1 , t 2 , t 3 , t 4 , t 5 ] with i ti = 100. All permutations σi
                                               Í
                                                                                             interactions are pairwise, and the expected payoff can be easily com-
in this division of troops belong to the same strategy. We assume
                                                                                             puted, assuming a uniform distribution for different permutations
that permutations are chosen uniformly by a player. Note that in
                                                                                             of a strategy. This normalised payoff is shown in Table 9.
this game there is no need to carry out the theoretical analysis of
the approximation of the meta-game, as we are are not examining
heuristics or strategies over Blotto strategies, but rather these strate-                                               s1    s2      s3    Ui 1    Ui 2        Ui 3
                                                                                                                    ©   2     0       0     0.5      0           0 ª®
gies themselves, for which the payoff against any other strategy                                                    ­
                                                                                                                    ­   1     0       1     0.66     0          0.34 ®
will always be the same (by computation). Nevertheless, carrying                                                    ­
                                                                                                                    ­   0     2       0      0      0.5          0 ®
                                                                                                                                                                     ®

out a meta-game analysis reveals interesting information.
                                                                                                                    ­
                                                                                                                    ­   1     1       0     0.33    0.67         0 ®®
                                                                                                                    ­   0     0       2      0       0          0.5 ®
                                                                                                                    «   0     1       1      0      0.75        0.25 ¬
  5.2.1 Experiment 1: Top performing strategies. In this first ex-                           Table 9: Meta-game payoff table generated for strategies s 1 =
periment we examine the dynamics of the simplex consisting of the                            [36, 35, 24, 3, 2], s 2 = [37, 37, 21, 3, 2], and s 3 = [35, 35, 26, 2, 2].

## Page 7

A Generalised Method for Empirical Game Theoretic Analysis                                                  AAMAS’18, July 2018, Stockholm, Sweden

                                Most played strategies                            trajectory plot but added a red marker to indicate the strategy
                    Strategy                Frequency
                    [34, 33, 33, 0, 0]      271
                                                                                  profile based on the frequencies of these 3 strategies played by
                    [20, 20, 20, 20, 20]    235                                   human players. This is derived from Table 10 and the profile vector
                    [33, 1, 33, 0, 33]      127                                   is (0.6, 0.25, 0.15). If we assume that the human agents optimise
                    [1, 32, 33, 1, 33]      97
                    [35, 30, 35, 0, 0]      68                                    their behaviour in a survival of the fittest style they will cycle along
                    [0, 100, 0, 0, 0]       67                                    the red trajectory. In Figure 7c we illustrate similar intransitive
                    [10, 10, 35, 35, 10]    58                                    behaviour for three other frequently played strategies.
                    [25, 25, 25, 25, 0]     50
  Table 10: The 8 most frequently played strategies on Facebook.
                                                                                  5.3    PSRO-generated Meta-Game
Using table 9 we can compute evolutionary dynamics using the                      We now turn our attention to an asymmetric game. Policy Space
standard replicator equation. The resulting trajectory plot can be ob-            Response Oracles (PSRO) is a multiagent reinforcement learning
served in Figure 6a. The first thing we see is that we have one strong            process that reduces the strategy space of large extensive-form
attractor, i.e, strategy s 2 = [37, 37, 21, 3, 2] and there is transitive         games via iterative best response computation. PSRO can be seen as
behaviour, meaning that [36, 35, 24, 3, 2] dominates [35, 35, 26, 2, 2],          a generalized form of fictitious play that produces approximate best
[37, 37, 21, 3, 2] dominates [36, 35, 24, 3, 2], and [37, 37, 21, 3, 2] dom-      responses, with arbitrary distributions over generated responses
inates [35, 35, 26, 2, 2]. Although [37, 37, 21, 3, 2] is the strongest           computed by meta-strategy solvers. One application of PSRO was
strategy in this 3-strategy meta-game, the win rates (computed                    applied to a commonly-used benchmark problem known as Leduc
over all played strategies in project Waterloo) indicate that strategy            poker [11], except with a fixed action space and penalties for taking
[36, 35, 24, 3, 2] was more successful on Facebook. The differences               illegal moves. Therefore PSRO learned to play from scratch, without
are minimal, and on average it is better to choose [37, 37, 21, 3, 2],            knowing which moves were legal. Leduc poker has a deck of 6
which was also the most frequently chosen strategy from the set of                cards (jack, queen, king in two suits). Each player receives an initial
strong strategies, see Table 8. We show a similar plot for the evolu-             private card, can bet a fixed amount of 2 chips in the first round, 4
tionary dynamics of strategies [35, 34, 25, 3, 3], [37, 37, 21, 3, 2], and        chips in the second round, with a maximum of two raises in each
[35, 35, 24, 3, 3] in Figure 6b, which are three of the most frequently           round. A public card is revealed before the second round starts.
played strong strategies from Table 8.                                                In Table 12 we present such an asymmetric 3 × 3 2-player game
                                                                                  generated by the first few epochs of PSRO learning to play Leduc
   5.2.2 Experiment 2: most frequently played strategies. We com-                 Poker. In the game illustrated here, each player has three strategies
pared the evolutionary dynamics of the eight most frequently                      that, for ease of the exposition, we call {A, B, C} for player 1, and
played strategies and present here a selection of some of the re-                 {D, E, F } for player 2. Each one of these strategies represents an
sults. The meta-game under study in this domain concerns a 2-type                 approximate best response to a distribution over previous opponent
repeated NFG G with |S | = 8. We will look at various 2-faces of the 8-           strategies. In Table 13 we show the two symmetric counterpart
simplex. The top eight most frequently played strategies are shown                games (see section 3.3) of the empirical game produced by PSRO.
in Table 10. First we investigate the strategies [20, 20, 20, 20, 20],                                   D              E              F
[1, 32, 33, 1, 33], and [10, 10, 35, 35, 10] from our strategy set. In Table                    A    −2.26, 0.02   −2.06, −1.72   −1.65, −1.43
                                                                                                B   −4.77, −0.13   −4.02, −3.54   −5.96, −2.30
11 we show the resulting meta-game payoff table of this 2-face sim-                             C   −2.71, −1.77   −2.52, −2.94   −6.10, 1.06
plex. Using this table we can again compute the replicator dynamics                Table 12: Asymmetric PSRO meta game applied to Leduc poker.
and investigate the trajectory plots in Figure 7a. We observe that the                   A        B       C                    D         E         F
dynamics cycle around a mixed Nash equilibrium (every interior                     A    −2.26   −2.06   −1.65             D   0.02     −1.72     −1.43
rest point is a Nash equilibrium). This intransitive behaviour makes               B    −4.77   −4.02   −5.96             E   −0.13    −3.54     −2.30
                                                                                   C    −2.71   −2.52   −6.10             F   −1.77    −2.94      1.06
sense by looking at the pairwise interactions between strategies and              Table 13: Left - first counterpart game of the PSRO empirical game.
the corresponding payoffs they receive from Table 9. The expected                 Right - second counterpart game of the PSRO empirical game.
payoff for [20, 20, 20, 20, 20], when playing against [1, 32, 33, 1, 33]
will be lower than the expected payoff for [1, 32, 33, 1, 33]. Simi-                  Again we can now analyse the equilbrium landscape of this game,
larly, [1, 32, 33, 1, 33] will be dominated by [10, 10, 35, 35, 10] when          but now using the asymmetric meta-game payoff table and the de-
they meet, and to make the cycle complete, [10, 10, 35, 35, 10] will              composition result introduced in section 3.3. Since the PSRO meta
receive a lower expected payoff against [20, 20, 20, 20, 20]. As such,            game is asymmetric we need two populations for the asymmetric
the behaviour will cycle around a the Nash equilibrium.                           replicator equations. Analysing and plotting the evolutionary asym-
                                                                                  metric replicator dynamics now quickly becomes very tedious as we
                        s1   s2   s3       Ui 1   Ui 2    Ui 3                    deal with two simplices, one for each player. More precisely, if we
                    ©
                    ­   2    0    0        0.5     0       0     ª
                                                                 ®                consider a strategy profile for one player in its corresponding sim-
                    ­   1    0    1         1      0       0     ®
                    ­
                    ­   0    2    0         0     0.5      0
                                                                 ®
                                                                 ®                plex, and that player is adjusting its strategy, this will immediately
                    ­
                    ­   1    1    0         0      1       0     ®
                                                                 ®                cause the second simplex to change, and vice versa. Consequently,
                    ­   0    0    2         0      0      0.5    ®
                    «   0    1    1         0     0.1     0.9    ¬
                                                                                  it is not straightforward anymore to analyse the dynamics.
                                                                                      In order to facilitate the process of analysing the dynamics we
Table 11: Meta-game payoff table generated for strategies s 1 =
                                                                                  can apply the counterpart theorems to remedy the problem. In Fig-
[20, 20, 20, 20, 20], s 2 = [1, 32, 33, 1, 33], and s 3 = [10, 10, 35, 35, 10].
                                                                                  ures 8 and 9 we show the evolutionary dynamics of the counterpart
An interesting question is where human players are situated in                    games. As can be observed in Figure 8 the first counterpart game has
this cyclic behaviour landscape. In Figure 7b we show the same                    only one equilibrium, i.e., a pure Nash equilibrium in which both

## Page 8

AAMAS’18, July 2018, Stockholm, Sweden                                            Karl Tuyls, Julien Perolat, Marc Lanctot, Joel Z Leibo, and Thore Graepel




                                                           (a)                                                (b)
Figure 6: (a) dynamics of [36, 35, 24, 3, 2], [37, 37, 21, 3, 2], and [35, 35, 26, 2, 2]. (b) dynamics of [35, 34, 25, 3, 3], [37, 37, 21, 3, 2], and [35, 35, 24, 3, 3].




                            (a)                                                     (b)                                                    (c)
          Figure 7: Dynamics of 3 2-faces of the 8-simplex: (a) Nash eq. (b) Human play (c) Another example of intransitive behaviour

players play strategy A, which absorbs the entire strategy space.
Looking at Figure 9 we see the situation is a bit more complex in the
second counterpart game, here we observe three equilibiria: one
pure at strategy D, one pure at strategy F , and one unstable mixed
equilibrium at the 1-face formed by strategies D and F . All these
equilibria are Nash in the respective counterpart games3 . By apply-
ing the theory of section 3.3 we now know that we only maintain
the combination ((1, 0, 0), (1, 0, 0)) as a pure Nash equilibrium of the
asymmetric PSRO empirical game, since these strategies have the
same support as a Nash equilibrium in the counterpart games. The                                    Figure 9: Trajectory plot of the 2nd CP game.
other equilibria in the second counterpart game can be discarded
as candidates for Nash equilibria in the PSRO empirical game since                        6   CONCLUSION
they do not appear as equilibria for player 1.                                            In this paper we have generalised the heuristic payoff table method
                                                                                          introduced by Walsh et al. [14] to two-population asymmetric
                                                                                          games. We call such games meta-games as they consider complex
                                                                                          strategies instead of atomic actions as found in normal-form games.
                                                                                          As such they are well suited to investigate real-world multi-agent
                                                                                          interactions, as they summarize behaviour in terms of high-level
                                                                                          strategies rather than primitive actions. We have shown that a Nash
                                                                                          equilibrium of the meta-game is a 2ϵ Nash equilibrium of the true
                                                                                          underlying game, providing theoretical bounds on how much data
                                                                                          samples are required to build a reliable meta payoff table. As such
                                                                                          our method allows for an equilibrium analysis with a certain confi-
             Figure 8: Trajectory plot of the first CP game.                              dence that this game is a good approximation of the underlying real
   Finally, each joint action of the game was estimated with 100                          game. Finally, we have carried out an empirical illustration of this
samples. As the outcome of the game is bounded in the interval                            method in three complex domains, i.e., AlphaGo, Colonel Blotto
[−13, 13] we can only guarantee that the Nash equilibrium of the                          and PSRO, showing the feasibility and strengths of the approach.
meta game we studied is a 2ϵ-Nash equilibrium of the unknown
underlying game. It turns out that with n = 100 and ϵ = 0.05, the                         ACKNOWLEDGMENTS
confidence can only be guaranteed to be above 10−8 . To guarantee                         We wish to thank Angeliki Lazaridou and Guy Lever for insightful
a confidence of at least 0.95 for the same value of ϵ = 0.05, we                          comments, the DeepMind AlphaGo team for support with the anal-
would need at least n = 886 × 103 samples.                                                ysis of the AlphaGo dataset, and Pushmeet Kohli for supporting us
3 Banach solver (http://banach.lse.ac.uk/) is used to check Nash equilibria [1]
                                                                                          with the Colonel Blotto dataset.

## Page 9

A Generalised Method for Empirical Game Theoretic Analysis                                 AAMAS’18, July 2018, Stockholm, Sweden


REFERENCES
 [1] D. Avis, G. Rosenberg, R. Savani, and B. von Stengel. 2010. Enumeration of Nash
     Equilibria for Two-Player Games. Economic Theory 42 (2010), 9–37.
 [2] E. Borel. 1953. La thÃľorie du jeu les Ãľquations intÃľgrales Ãă noyau
     symÃľtrique. Comptes Rendus de lâĂŹAcadÃľmie 173, 1304âĂŞ1308 (1921);
     English translation by Savage, L.: The theory of play and integral equations with
     skew symmetric kernels. Econometrica 21 (1953), 97–100.
 [3] Rémi Coulom. 2008. Whole-History Rating: A Bayesian Rating System for Players
     of Time-Varying Strength. In Computers and Games, 6th International Conference,
     CG 2008, Beijing, China, September 29 - October 1, 2008. Proceedings. 113–124.
 [4] Michael Kaisers, Karl Tuyls, Frank Thuijsman, and Simon Parsons. 2008. Auc-
     tion Analysis by Normal Form Game Approximation. In Proceedings of the 2008
     IEEE/WIC/ACM International Conference on Intelligent Agent Technology, Sydney,
     NSW, Australia, December 9-12, 2008. 447–450.
 [5] Pushmeet Kohli, Michael Kearns, Yoram Bachrach, Ralf Herbrich, David Stillwell,
     and Thore Graepel. 2012. Colonel Blotto on Facebook: the effect of social relations
     on strategic interaction. In Web Science 2012, WebSci ’12, Evanston, IL, USA - June
     22 - 24, 2012. 141–150.
 [6] Marc Lanctot, Vinicius Zambaldi, Audrunas Gruslys, Angeliki Lazaridou, Karl
     Tuyls, Julien Perolat, David Silver, and Thore Graepel. 2017. A Unified Game-
     Theoretic Approach to Multiagent Reinforcement Learning. In Advances in Neural
     Information Processing Systems 30, I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach,
     R. Fergus, S. Vishwanathan, and R. Garnett (Eds.). 4190–4203.
 [7] Steve Phelps, Kai Cai, Peter McBurney, Jinzhong Niu, Simon Parsons, and Eliz-
     abeth Sklar. 2007. Auctions, Evolution, and Multi-agent Learning. In Adaptive
     Agents and Multi-Agent Systems III. Adaptation and Multi-Agent Learning, 5th,
     6th, and 7th European Symposium, ALAMAS 2005-2007 on Adaptive and Learning
     Agents and Multi-Agent Systems, Revised Selected Papers. 188–210.
 [8] Steve Phelps, Simon Parsons, and Peter McBurney. 2004. An Evolutionary Game-
     Theoretic Comparison of Two Double-Auction Market Designs. In Agent-Mediated
     Electronic Commerce VI, Theories for and Engineering of Distributed Mechanisms
     and Systems, AAMAS 2004 Workshop, AMEC 2004, New York, NY, USA, July 19,
     2004, Revised Selected Papers. 101–114.
 [9] Marc Ponsen, Karl Tuyls, Michael Kaisers, and Jan Ramon. 2009. An evolutionary
     game-theoretic analysis of poker strategies. Entertainment Computing 1, 1 (2009),
     39–45.
[10] David Silver, Aja Huang, Chris J. Maddison, Arthur Guez, Laurent Sifre, George
     van den Driessche, Julian Schrittwieser, Ioannis Antonoglou, Vedavyas Pan-
     neershelvam, Marc Lanctot, Sander Dieleman, Dominik Grewe, John Nham,
     Nal Kalchbrenner, Ilya Sutskever, Timothy P. Lillicrap, Madeleine Leach, Koray
     Kavukcuoglu, Thore Graepel, and Demis Hassabis. 2016. Mastering the game of
     Go with deep neural networks and tree search. Nature 529, 7587 (2016), 484–489.
[11] Finnegan Southey, Michael Bowling, Bryce Larson, Carmelo Piccione, Neil Burch,
     Darse Billings, and Chris Rayner. 2005. BayesâĂŹ bluff: Opponent modelling in
     poker. In Proceedings of the Twenty-First Conference on Uncertainty in Artificial
     Intelligence (UAI-05).
[12] Karl Tuyls and Simon Parsons. 2007. What evolutionary game theory tells us
     about multiagent learning. Artif. Intell. 171, 7 (2007), 406–416.
[13] Karl Tuyls, Julien Perolat, Marc Lanctot, Rahul Savani, Joel Leibo, Toby Ord,
     Thore Graepel, and Shane Legg. 2018. Symmetric Decomposition of Asymmetric
     Games. Scientific Reports 8, 1 (2018), 1015.
[14] W. E. Walsh, R. Das, G. Tesauro, and J.O. Kephart. 2002. Analyzing complex
     strategic interactions in multi-agent games. In AAAI-02 Workshop on Game
     Theoretic and Decision Theoretic Agents, 2002.
[15] W. E. Walsh, D. C. Parkes, and R. Das. 2003. Choosing samples to compute
     heuristic-strategy Nash equilibrium. In Proceedings of the Fifth Workshop on
     Agent-Mediated Electronic Commerce.
[16] Michael P. Wellman. 2006. Methods for Empirical Game-Theoretic Analysis. In
     Proceedings, The Twenty-First National Conference on Artificial Intelligence and
     the Eighteenth Innovative Applications of Artificial Intelligence Conference, July
     16-20, 2006, Boston, Massachusetts, USA. 1552–1556.
