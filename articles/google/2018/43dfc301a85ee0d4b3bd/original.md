# Learning by Playing – Solving Sparse Reward Tasks from Scratch

Source: https://arxiv.org/pdf/1802.10567

## Page 1

Learning by Playing – Solving Sparse Reward Tasks from Scratch


                                                    Martin Riedmiller * 1 Roland Hafner * 1 Thomas Lampe 1 Michael Neunert 1 Jonas Degrave 1
                                                           Tom Van de Wiele 1 Volodymyr Mnih 1 Nicolas Heess 1 Tobias Springenberg 1


                                                                   Abstract                                (2017); Tobin et al. (2017); Rusu et al. (2017) for recent
                                               We propose Scheduled Auxiliary Control (SAC-                examples), learning from demonstrations (Ross et al., 2011;




arXiv:1802.10567v1 [cs.LG] 28 Feb 2018
                                               X), a new learning paradigm in the context of               Vecerik et al., 2017; Kober & Peters, 2011; Sermanet et al.,
                                               Reinforcement Learning (RL). SAC-X enables                  2017; Nair et al., 2017), learning with model guidance, see
                                               learning of complex behaviors – from scratch – in           e.g. Montgomery & Levine (2016), or inverse RL (Ng &
                                               the presence of multiple sparse reward signals. To          Russell, 2000; Ziebart et al., 2008). All of these approaches
                                               this end, the agent is equipped with a set of gen-          rely on the availability of prior knowledge that is specific
                                               eral auxiliary tasks, that it attempts to learn simul-      to a task. Moreover, they often bias the control policy in
                                               taneously via off-policy RL. The key idea behind            a certain – potentially suboptimal – direction. For exam-
                                               our method is that active (learned) scheduling and          ple, using a shaped reward designed by the experimenter,
                                               execution of auxiliary policies allows the agent to         inevitably, biases the solutions that the agent can find. In
                                               efficiently explore its environment – enabling it           contrast to this, when a sparse task formulation is used, the
                                               to excel at sparse reward RL. Our experiments in            agent can discover novel and potentially preferable solutions.
                                               several challenging robotic manipulation settings           We would thus, arguably, prefer to develop methods that
                                               demonstrate the power of our approach. A video              support the agent during learning but preserve the ability
                                               of the rich set of learned behaviours can be found          of the agent to learn from sparse rewards. Ideally, our new
                                               at https://youtu.be/mPKyvocNe M.                            methods should reduce the specific prior task knowledge
                                                                                                           that is required to cope with sparse rewards.
                                                                                                           In this paper, we introduce a new method dubbed Scheduled
                                         1. Introduction                                                   Auxiliary Control (SAC-X), as a first step towards such an
                                         Consider the following scenario: a learning agent has to          approach. It is based on four main principles:
                                         control a robot arm to open a box and place a block inside.         1. Every state-action pair is paired with a vector of re-
                                         While defining the reward for this task is simple and straight-        wards, consisting of (typically sparse) externally pro-
                                         forward (e.g. using a simple mechanism inside the box such             vided rewards and (typically sparse) internal auxiliary
                                         as a force sensor to detect a placed block), the underlying            rewards.
                                         learning problem is hard. The agent has to discover a long          2. Each reward entry has an assigned policy, called inten-
                                         sequence of “correct” actions in order to find a configuration         tion in the following, which is trained to maximize its
                                         of the environment that yields the sparse reward – the block           corresponding cumulative reward.
                                         contained inside the box. Discovering this sparse reward            3. There is a high-level scheduler which selects and exe-
                                         signal is a hard exploration problem for which success via             cutes the individual intentions with the goal of improv-
                                         random exploration is highly unlikely.                                 ing performance of the agent on the external tasks.
                                         Over the last decades, a multitude of methods have been             4. Learning is performed off-policy (and asynchronously
                                         developed to help with the above mentioned exploration                 from policy execution) and the experience between
                                         problem. These include for example: shaping rewards (Ng                intentions is shared – to use information effectively.
                                         et al., 1999; Randløv & Alstrøm, 1998; Gu et al., 2017),
                                                                                                           Although the approach proposed in this paper is generally
                                         curriculum learning (Heess et al., 2017; Ghosh et al., 2018;
                                                                                                           applicable to a wider range of problems, we discuss our
                                         Forestier et al., 2017), transfer of learned policies from
                                                                                                           method in the light of a typical robotics manipulation ap-
                                         simulation to reality (see Duan et al. (2017); Sadeghi et al.
                                                                                                           plication with sparse rewards: stacking various objects and
                                           *
                                             Equal contribution 1 Google DeepMind, London, GB. Cor-        cleaning a table.
                                         respondence to: Martin Riedmiller <riedmiller@google.com>,
                                         Roland Hafner <rhafner@google.com>.                               Auxiliary rewards in these tasks are defined based on the
                                                                                                           mastery of the agent to control its own sensory observations
                                                                                                           (e.g. images, proprioception, haptic sensors). They are

## Page 2

Learning by Playing

designed to be easily implementable in a real robot setup.        tion (Mirowski et al., 2016) (discrete action control) as well
In particular, we define auxiliary rewards on a raw sensory       as the Intentional Unintentional Agent (Cabi et al., 2017)
level – e.g. whether a touch is detected or not. Or, alterna-     (considering continuous actions). While these approaches
tively, define them on a higher level that requires a small       mainly consider using auxiliary tasks to provide additional
amount of pre-computation of entities, e.g. whether any           learning signals – and additional exploration by following
object moved or whether two objects are close to each other       random sensory goals – we here make active use of the auxil-
in the image plane. Based on these basic auxiliary tasks, the     iary tasks by switching between them throughout individual
agent must effectively explore its environment until more in-     episodes (to achieve exploration for the main task).
teresting, external rewards are observed; an approach which
                                                                  Our work is also connected to the broader literature on multi-
is inspired by the playful phase of childhood in humans.
                                                                  task (reinforcement) learning (see e.g. Caruana (1997) for
We demonstrate the capabilities of SAC-X in simulation            a general overview and Lazaric et al. (2008); Mehta et al.
on challenging robot manipulation tasks such as stacking          (2008) for RL applications) and work on reinforcement
and tidying a table-top using a robot arm. All tasks are          learning via options (Dietterich, 1998; Bacon et al., 2017;
defined via sparse, easy to define, rewards and solved using      Daniel et al., 2012). In contrast to these approaches we
the same set of auxiliary reward functions. In addition, we       here learn skills that are semantically grounded via auxiliary
demonstrate that our method is sample efficient, allowing         rewards, instead of automatically discovering a decomposed
us to learn from scratch on a real robot.                         solution to a single task.
                                                                  The approach we take for scheduling the learning and exe-
2. Related Work                                                   cution of different auxiliary tasks can be understood from
                                                                  the perspective of “teaching” a set of increasingly more
The idea of using auxiliary tasks in the context of reinforce-
                                                                  complicated problems – see e.g. the literature on curriculum
ment learning has been explored several times in literature.
                                                                  learning (Bengio et al., 2009) – where we consider a fixed
Among the first papers to make use of this idea, is the
                                                                  number of problems and learn a teaching policy online. Re-
work by (Sutton et al., 2011) where general value func-
                                                                  search on this topic has a long history, both in the machine
tions are learned for a large collection of pseudo-rewards
                                                                  learning and psychology literature. Recent examples from
corresponding to different goals extracted from the sensori-
                                                                  the field of RL include the PowerPlay algorithm (Schmidhu-
motor stream. General value functions have recently been
                                                                  ber, 2013), that invents and teaches new problems on the fly,
extended to Deep RL in work on Universal Value Func-
                                                                  as well as research on learning complex tasks via curriculum
tion Aproximators (UVFA) (Schaul et al., 2015). These are
                                                                  learning for RL (Heess et al., 2017) and hierarchical learn-
in turn are inherently connected to learning to predict the
                                                                  ing of real robot tasks (Forestier et al., 2017). (Hierarchical)
future via “successor” representations (Dayan, 1993; Kulka-
                                                                  Reinforcement Learning with the help of so called “intrinsic
rni et al., 2016b; Barreto et al., 2017) or forecasts (Schaul
                                                                  motivation” rewards (Chentanez et al., 2005; Singh et al.,
& Ring, 2013; Lample & Chaplot, 2017; Dosovitskiy &
                                                                  2009) has, furthermore, been studied for controlling real
Koltun, 2017) and are trained to be predictive of features ex-
                                                                  robots by Ngo et al. (2012) and combined with Deep RL
tracted from future states. In contrast to the setting explored
                                                                  techniques by Kulkarni et al. (2016a); Dilokthanakul et al.
in this paper, all of the aforementioned approaches do not
                                                                  (2017). In contrast to our work these approaches typically
utilize the learned sub-policies to drive exploration for an
                                                                  consider internal measures such as learning progress to de-
external “common” goal. They also typically assume in-
                                                                  fine rewards, rather than auxiliary tasks that are grounded
dependence between different policies and value functions.
                                                                  in physical reality.
In a similar vein to the UVFA approach, recent work on
Hindsight Experience Replay (HER) (Andrychowicz et al.,
2017) proposed to generate many tasks for a reinforcement         3. Preliminaries
learning agent by randomly sampling goals along previously
                                                                  We consider the problem of Reinforcement Learning (RL)
experienced trajectories. Our approach can be understood as
                                                                  in a Markov Decision Process (MDP) . We make use of the
an extension of HER to semantically grounded, and sched-
                                                                  following basic definitions: Let s ∈ RS be the state of the
uled, goals.
                                                                  agent in the MDP M – we use the term state and observation
A related strand of research has considered learning a shared     of the state (e.g. proprioceptive features, object positions or
representation for multiple RL tasks.                             images) interchangeably to simplify notation. Denote with
                                                                  a ∈ RA the action vector and p(st+1 |st , at ) the probability
Closest to the ideas presented in this paper and serving as
                                                                  density of transitioning to state st+1 when executing action
the main inspiration for our approach, is the recent work
                                                                  at in st . All actions are assumed to be sampled from a policy
on Deep Reinforcement Learning with the UNREAL agent
                                                                  distribution πθ (a|s), with parameters θ. After executing an
(Jaderberg et al., 2017) and Actor Critic agents for naviga-
                                                                  action – and transitioning in the environment – the agent

## Page 3

Learning by Playing

receives a scalar reward rM (st , at ).                                  can be obtained from the activation of the agents sensors.
With these definitions in place, we can define the goal of               Given the set of reward functions we can define intention
Reinforcement Learning as maximizing         P∞the sum of dis-           policies and their return as πθ (a|s, T ) and
counted rewards Eπ [R(τ0:∞ )] = Eπ [ t=0 γ t r(st , at ) |
                                                                                                                  ∞
at ∼ π(·|st ), st+1 ∼ p(·|st , at ), s0 ∼ p(s)], where p(s)                           h          i               hX                  i
denotes the initial state distribution or, if assuming random             Eπθ (a|s,T ) RT (τt:∞ ) = Eπθ (a|s,T )    γ t rT (st , at ) ,
                                                                                                                       t=0
restarts, the state visitation distribution, and we use the short                                                                      (2)
notation τt:∞ = {(st , at ), . . . } to refer to the trajectory          where T ∈ T = A ∪ {M}, respectively.
starting in state t. For brevity of notation, we will, in the
following, omit the dependence of the expectation on sam-                To derive a learning objective based on these definitions
ples from the transition and initial state distribution where            it is useful to first remind ourselves what the aim of such
unambiguous.                                                             a procedure should be: Our goal for learning is to both,
                                                                         i) train all auxiliary intentions policies and the main task
                                                                         policy to achieve their respective goals, and ii) utilize all
4. Scheduled Auxiliary Control                                           intentions for fast exploration in the main sparse-reward
We will now introduce our method for RL in sparse reward                 MDP M. We accomplish this by defining a hierarchical
problems. For the purpose of this paper, we define a sparse              objective for policy training that decomposes into two parts.
reward problem as finding the optimal policy π ∗ in an MDP
M with a reward function that is characterized by an ’-                 Learning the intentions The first part is given by a joint
region’ in state space. That is we have                                  policy improvement objective for all intentions. We define
                        (                                                the action-value function QT (st , at ) for task T as
                          δsg (s) if d(s, sg ) ≤ 
           rM (s, a) =                                  (1)                                                     h            i
                          0        else,                                    QT (st , at ) = rT (st , at ) + γEπT RT (τt+1:∞ ) ,        (3)
where sg denotes a goal state, d(s, sg ) denotes the distance
between the goal state and the current state s – defined on a            where we have introduced the short-hand notation
subset of the variables comprising s and measured according              πT = πθ (a|x, T ). Using this definition we define the (joint)
to some metric, i.e. we could have d(s, sg ) = ks − sg k2 .              policy improvement objective as finding arg maxθ L(θ)
Further, δsg (s) defines the reward surface within the epsilon           where θ is the collection of all intention parameters and,
region; in this paper we will choose the most extreme case                                                   |A|
where  is small and we set δsg (s) = 1 (constant).1                                                         X
                                                                                   L(θ) = L(θ; M) +                L(θ; Ak ),          (4)
                                                                                                             k=1
4.1. A Hierarchical RL Approach for Learning from                                           X              h                            i
     Sparse Rewards                                                      with L(θ; T ) =            E       QT (s, a) | a ∼ πθ (·|s, T ) .
                                                                                                  p(s|B)
                                                                                            B∈T
To enable learning in the setting described above we derive                                                                            (5)
an algorithm that augments the sparse learning problem with
a set of low-level auxiliary tasks.                                      That is, we optimize each intention to select the optimal ac-
Formally, let A = {A1 , . . . , AK } denote the set of auxiliary         tion for its task starting from an initial state drawn from the
MDPs. In our construction, these MDPs share the state, ob-               state distribution p(s|B), obtained by following any other
servation and action space as well as the transition dynamics            policy π(a|s, B) with B ∈ T = A ∪ {M} (the task which
with the main task M,2 but have separate auxiliary reward                we aimed to solve before). We note that this change is a
functions rA1 (s, a), . . . , rAK (s, a). We assume full control         subtle, yet important, departure from a multi-task RL formu-
over the auxiliary rewards; i.e. we assume knowledge of                  lation. By training each policy on states sampled according
how to compute auxiliary rewards and assume we can eval-                 to the state visitation distribution of each possible task we
uate them at any state action pair. Although this assumption             obtain policies that are “compatible” – in the sense that they
might appear restrictive at first glance, we will – as men-              can solve their task irrespective of the state that the previous
tioned before – make use of simple auxiliary rewards that                intention-policy left the system in. This is crucial if we want
                                                                         to safely combine the learned intentions.
    1
      Instead, we could also define a small reward gradient within
the -region to enforce precise control by setting, for example,
                                                                         Learning the scheduler The second part of our hierar-
δsg (s) = exp(−d(s, sg )).
    2
      We note that in the experiments we later also allow for multiple   chical objective is concerned with learning a scheduler that
external (main) tasks, but omit this detail here for clarity of the      sequences intention-policies. We consider the following
presentation.                                                            setup: Let ξ denote the period at which the scheduler can

## Page 4

Learning by Playing

switch between tasks.3 Further denote by H the total num-              scheduling within an episode. It can also be understood as
ber of possible task switches within an episode4 and denote            a hierarchical extension of Hindsight Experience Replay
by T0:H−1 = {T0 , . . . , TH−1 } the H scheduling choices              (Andrychowicz et al., 2017), where the agent behaves ac-
made within an episode. We can define the return of the                cording to a fixed set of semantically grounded auxiliary
main task given these scheduling choices as                            tasks – instead of following random goals – and optimizes
                                                                       over the task selection.
                           H (h+1)ξ−1
                           X   X
        RM (T0:H−1 ) =                     γ t rM (st , at ),
                                                                (6)    4.2. Policy Improvement
                           h=0    t=hξ

             where at ∼ πθ (·|st , Th ).                               To optimize the objective from Equation (5) we take a gra-
                                                                       dient based approach. We first note that learning for each
Denoting the scheduling policy with PS (T |T0:h−1 ) we can             intention π(a|s, T ), as defined in Equation (5), necessi-
define the probability of an action at , when behaving ac-             tates an off-policy treatment – since we want each policy to
cording to the scheduler, as                                           learn from data generated by all other policies. To establish
                         X                                             such a setup we assume access to a parameterized predic-
 πS (at |st , T0:h−1 ) =   πθ (at |st , T )PS (T |T0:h−1 ), (7)        tor Q̂πT (s, a; φ) (with parameters φ) of state-action values;
                          T                                            i.e. Q̂πT (s, a; φ) ≈ QπT (s, a) – as described in Section 4.3.
from which we can sample in two steps (as in Eq. (6)) by               Using this estimator, and a replay buffer B containing tra-
first choosing a sub-task every ξ steps and then sampling an           jectories τ gathered from all policies, the policy parameters
action from the corresponding intention. Combining these               θ can be updated by following the gradient
two definitions, the objective L(S) for learning a scheduler                          X             h                                  i
S – by finding the solution arg maxS L(S) – reads:                     ∇θ L(θ) ≈            ∇θ E Q̂πT (st , a; φ)+α log πθ (a|st , T ) ,
                                                                                          πθ (·|st ,T )
                h                                     i                            T ∈T      st ∈τ
                                                                                   τ ∼B
  L(S) = EPS RM (T0:H−1 ) | Th ∼ PS (T |T0:h−1 ) . (8)                                                                             (9)
                                                                       where Eπθ (·|st ,T ) [log πθ (a|st , T )] corresponds to an ad-
Note that, for the purpose of optimizing the scheduler, we             ditional (per time-step) entropy regularization term (with
consider the individual intentions as fixed in Equation (8) –          weighting parameter α). This gradient can be computed via
i.e. we do not optimize it w.r.t. θ – since we would other-            the reparametrization trick (Rezende et al., 2014; Kingma &
wise be unable to guarantee preservation of the individual             Welling, 2014) for policies whose sampling process is differ-
intentions (which are needed to efficiently explore in the first       entiable (such as the Gaussian policies used in this work), as
place). We also note that the scheduling policy, as defined            described in the work on stochastic value gradients (Heess
above, ignores the dependency on the state shξ in which a              et al., 2015). We refer to the supplementary material for a
task is scheduled (i.e. PS uses a partially observed state). In        detailed derivation.
addition to this learned scheduler we also experiment with
a version that schedules intentions at random throughout               In contrast to the intention policies, the scheduler has to
an episode, which we denote with SAC-U in the following.               quickly adapt to changes in the incoming stream of expe-
Note that such a strategy is not as naive as it initially ap-          rience data – since the intentions change over time and
pears: due to the fact that we allow several intentions to             hence the probability that any intention triggers the main
be scheduled within an episode they will naturally provide             task reward is highly varying during the learning process.
curriculum training data for each other. A successful ’move            To account for this, we choose a simple parametric form for
object’ intention will, for example, leave the robot arm in a          the scheduler: Assuming a discrete set of tasks T we can
position close to the object, making it easy for a lift intention      first realize that the solution
to discover reward.
                                                                                            PS = arg max L(S),                   (10)
As mentioned in Section 2 the problem formulation de-                                                     PS

scribed above bears similarities to several other multi-task
                                                                       to Equation (8) can be approximated by the Boltzmann
RL formulations. In particular we want to highlight that it
                                                                       distribution
can be interpreted as a generalization of the IUA and UN-
REAL objectives (Cabi et al., 2017; Jaderberg et al., 2017)                                        exp(EPS [RM (Th:H )]/η)
to stochastic continuous controls – in combination with ac-              PS (Th |T1:h−1 ; η) = P                                 ,
                                                                                                 T̄h:H exp(EPS [RM (T̄h:H )]/η)
tive execution of auxiliary tasks and (potentially learned)                                                                    (11)
    3                                                                  where the temperature parameter η dictates the greediness
      We choose ξ = 150 in our experiments. In general h should
span multiple time-steps to enforce commitment to one task.            of the schedule; and hence limη→∞ PS (T |T1:h−1 ; η) corre-
    4
      We consider a finite horizon setting in the following to sim-    sponds to the optimal policy (the solution from (10)) at any
plify the presentation.                                                scheduling point. To be precise, the Boltzmann policy cor-

## Page 5

Learning by Playing

responds to maximizing L(S) together with an additional                        5.1. Experimental Setup
entropy regularizer on the scheduler.
                                                                               In all experiments the auxiliary tasks are chosen to provide
This distribution can be represented via an approx-                            the agent with information about how well it is exploring
imation of the schedule returns Q(T1:h−1 , Th ) ≈                              its own sensory space. They are easy to compute and are
EPS [RM (Th:H )|T1:h−1 ]. For a finite, small, number of                       general – in the sense that they transfer across tasks. They
tasks – as in this paper – Q(T1:h−1 , Th ) can be represented                  are defined over all available sensor modalities. For propri-
in tabular form. Specifically, we form a Monte Carlo esti-                     oception, for example, we choose to maximize / minimize
mate of the expectation, using the last M = 50 executed                        joint angles, for the haptic sensors we define tasks for acti-
trajectories, which yields                                                     vating / deactivating finger touch or force-torque sensors. In
                                             M                                 image space, we define auxiliary tasks on the object level
                                        1 X τ                                  (i.e. ’move red object’ or ’place red object close to green
             Q(T0:h−1 , Th ) =               R (Th:H ),                 (12)
                                        M i=1 M                                object in camera plane’). All these predicates can be easily
         τ
                                                                               computed and mapped to a sparse reward signal (as in Equa-
where RM   (Th:H ) is the cumulative discounted return along                   tion (1)). A full list of auxiliary rewards can be found in the
trajectory τ (computed as in Equation (6) but with fixed                       supplementary material.
states and action choices).
                                                                               We present learning results for SAC-X with the two sched-
Using the improved policy from Equation (9) and the sched-                     ulers described in Section 4.1: a sequentially uniform sched-
uler defined via Equation (11) we can then collect addi-                       uler SAC-U and SAC-X with a learned scheduler SAC-Q.
tion data by following the scheduled action distribution                       In ablation studies, we also investigate a non-scheduling
πS (a|s, Tq:h−1 ) given by Equation (7).                                       version of our setup, where we strictly followed the policy
                                                                               that optimizes the external reward. Since this procedure is
4.3. Policy Evaluation                                                         similar to the one used by the IU agent (Cabi et al., 2017) –
We use Retrace (Munos et al., 2016) for off-policy eval-                       but enhanced with retrace and stochastic policies to ensure
uation of all intentions. Concretely, we train parametric                      an even comparison –, we denote this variant with ’IUA’ in
Q-functions (neural networks) Q̂πT (s, a; φ) by minimizing                     the following. As a strong off-policy learning baseline we
the following loss, defined on data from the replay B:                         also include a comparison to DDPG (Lillicrap et al., 2016).
                          h                     2 i                           All simulation experiments use raw joint velocities (9 DOF)
  min L(φ) = E(τ,b,B)∼B Q̂πT (s, a; φ) − Qret , with                           as control signals at 50 ms time steps. Episodes lasted for
   φ
          ∞             j          h                             i           360 time-steps in total with scheduler choices every ξ = 180
                                                                               steps. Observations consist of proprioceptive information
          X              Y
 Qret =          γ j−i         ck     rT (sj , aj ) + δQ (si , sj ) ,
          j=i            k=i
                                                                               (joint angles, joint velocities) of the arm as well as sensor
                                                                               information coming from a virtual force-torque sensor in the
 δQ (si , sj ) = Eπθ0 (a|s,T ) [QπT (si , ·; φ0 )] − QπT (sj , aj ; φ0 ),
                                                                               wrist, virtual finger touch sensors and simulated camera im-
               π 0 (a |s , T ) 
 ck = min 1,
                   θ    k k
                                     ,                                         ages. We provide results for both learning from raw pixels
                  b(ak |sk , B)                                                and learning from extracted image features (i.e. information
                                                                    (13)       about pose and velocities of the objects contained in the
where τ denotes a trajectory (together with action choices                     scene) we refer to the supplementary material for details
and rewards) sampled from the replay buffer, b denotes a be-                   on the policy network architecture. All experiments are re-
haviour policy under which the data was generated, and B is                    peated with 5 different random seeds; learning curves report
the task the behaviour policy tried to accomplish. We again                    the median performance among the 5 runs (with shaded
highlight that b was not necessarily aiming to achieve task                    areas marking the 5% and 95% quantiles respectively).
T for which Q̂T should predict action-values. The impor-
tance weights ck then weight the actions selected under the                    To speed up experimentation, all simulation results are ob-
behavior policy with their probability under π. Here φ0 and                    tained in an off-policy learning setup where data is gathered
θ0 denote the parameters of target policy and Q-networks                       by multiple agents (36 actors) which send collected expe-
(Mnih et al., 2015), which are periodically exchanged with                     rience to a pool of learners (36 learners were used). This
the current parameters φ, θ. This is common practice in                        setup is explained in more detail in the Supplementary mate-
Deep-RL algorithms to improve learning stability.                              rial. While this is a compromise on data-efficiency – trading
                                                                               it off with wall-clock time – our real world experiments,
                                                                               in which a single robot is the only data source, reveal that
5. Experiments                                                                 SAC-X can be very data-efficient.
To benchmark our method we perform experiments based
on a Kinova Jaco robot arm in simulation and on hardware.

## Page 6

Learning by Playing
                                                                                                                 0    1000   2000   3000   4000   5000     6000    7000   8000
                   140     SAC-Q



cum. stacking reward
                                                                                               TOUCH
                   120     SAC-U                                                            NOTOUCH
                   100     SAC-Q (pixels)                                                    MOVE(1)
                    80     DDPG                                                              STACK(1)
                    60     IUA                                                                                                         episodes/actor
                    40
                    20
                     0                                                                      Figure 2. Learning times for a subset of the 13 auxiliary intentions
                     0.0      0.2           0.4           0.6      0.8    1.0               we used in the SAC-Q approach and for the external stacking task.
                                                  episodes/actor                1e4         Red color codes for reward. First the agent learns to interact with
                                                                                            the objects by touching them and moving them around, then more
      Figure 1. Cumulative reward for the extrinsic task of stacking block                  complex intentions can be learned until, finally, stacking is learned.
      one on block two. Both SAC-U and SAC-Q learn the task reliably.
      The reference experiment using DDPG fails completely (flat line).
      The IUA approach learns slower and less reliably. Note that all                                    140         SAC-Q



                                                                                      cum. stacking reward
      results were obtained via 36 actors and learners.                                                  120         SAC-U
                                                                                                         100
       5.2. Stacking Two Blocks                                                                           80
                                                                                                          60
                                                                                                          40
       For our initial set of algorithm comparisons we consider the                                       20
       task of stacking a block on top of another, slightly larger,                                        0
       object. This constitutes a challenging robotics task as it                                          0.0       0.2     0.4     0.6     0.8     1.0          1.2     1.4
                                                                                                                                      episodes/actor                        1e4
       requires the agent to acquire several core abilities: grasping
       the first block placed arbitrarily in the workspace, lifting                         Figure 3. Comparison, in terms of cumulative reward, between
       it up to a certain height, precisely placing it on top of the                        SAC-Q and SAC-U for the ’banana’ stacking experiment.
       second block. In addition, the agent has to find a stable
       configuration of the two blocks. The expected behavior is
       shown in the bottom image sequence in Figure 4. We use a                             quickly, once observed). But the variability in the learning
       sparse reward for a successful stack: the stack reward is one                        process is much higher and learning is significantly slower.
       if the smaller object is only in contact with other objects in                       Finally, DDPG fails on this task; the reason being that a
       the scene, but not with the robot or the ground. Otherwise                           stacking reward is extremely unlikely to be observed by pure
       the reward is zero. In addition to this main task reward the                         random exploration and therefore DDPG can not gather the
       agent has access to the standard set of auxiliary rewards, as                        data required for learning. Both results support the core
       defined in the supplementary material.                                               conjecture: scheduling and execution of auxiliary intentions
                                                                                            enables reliable and successful learning in sparse reward
       Figure 1 shows a comparison between SAC-X and several                                settings. Figure 2 gives some insight into the learning be-
       baselines in terms of of average stacking reward. As shown                           haviour, plotting a subset of the learned intentions (see the
       in the plot, both SAC-U (uniform scheduling) and SAC-Q                               supplementary for all results). The agent first learns to touch
       reliably learn the task for all seeds. SAC-U reaches a good                          (TOUCH) or stay away from the block (NOTOUCH) then it
       performance after around 5000 episodes per actor, while                              learns to move the block and finally stack it.
       SAC-Q is faster and achieves a slightly better final perfor-
       mance – thanks to its learned scheduler. To demonstrate
                                                                                             5.3. Stacking a ’Banana’ on Top of a Block
       that our method is powerful enough to learn policies and
       action-value functions from raw images, we performed the                             Using less uniform objects than simple blocks poses addi-
       same stacking experiment with information of the block                               tional challenges, both for grasping and for stacking: some
       positions replaced by two camera images of the scene – that                          object shapes only allow for specific grasps or are harder to
       are processed by a CNN and then concatenated to the pro-                             stack in a stable configuration. We thus perform a second
       prioceptive sensor information (see supplementary material                           experiment in which a banana shaped object must be placed
       for details). The results of this experiment reveal that while                       on top of a block. For an approach relying on shaping re-
       learning from pixels (SAC-Q (pixels)) is slower than from                            wards, this would require careful re-tuning of the shaping.
       features, the same overall behaviour can be learned.                                 With SAC-X, we can use the same set of auxiliary tasks.
       In the no scheduling case, i.e. when the agent follows its                            Figure 3 depicts the results of this experiment. Both SAC-U
       behaviour policy induced by the external reward (’IUA’),                              and SAC-Q can solve the task. In this case however, the
       the figure reveals occasional successes in the first half of                          advantages of a learning scheduler that focuses on solving
       the experiment, followed by late learning of the task. Pre-                           the external task become more apparent. One explanation
       sumably learning is still possible since the shared layers in                         for this is that stacking the banana does require a careful
       the policy network bias behaviour towards touching/lifting                            fine-tuning of the stacking policy – on which the learned
       the brick (and Retrace propagates rewards along trajectories                          scheduler naturally focuses.

## Page 7

Learning by Playing




                                                                                                                             Figure 6. The ’clean-up’ task. The images depict a trajectory (left-
                   Figure 4. Depiction of the agent stacking two blocks in either con-                                       to-right, top-to-bottom) of the final behaviour for the ’put all in
                   figuration, red above green or vice-versa.                                                                box’ intention.




cum. stacking reward (2 on 1) cum. stacking reward (1 on 2)
                                                          140                                                                              140     SAC-Q
                                                                  SAC-Q                                                                    120
                                                          120     SAC-U                                                                            SAC-U

                                                                                                                      cum. inbox(1)
                                                          100                                                                              100
                                                           80                                                                               80
                                                           60                                                                               60
                                                           40                                                                               40
                                                           20                                                                               20
                                                            0                                                                                0
                                                            0.0    0.2    0.4        0.6       0.8   1.0        1.2                          0.0           0.5        1.0         1.5        2.0
                                                                                episodes/actor                1e4                                                episodes/actor            1e4
                                                                                                                                           100
                                                                                                                                                   SAC-Q



                                                                                                                      cum. all in box reward
                                                          140     SAC-Q                                                                     80     SAC-U
                                                          120     SAC-U                                                                            DDPG
                                                          100                                                                               60
                                                           80                                                                                      IUA
                                                           60                                                                               40
                                                           40                                                                               20
                                                           20
                                                            0                                                                                0
                                                            0.0    0.2    0.4        0.6       0.8   1.0        1.2                          0.0           0.5        1.0         1.5        2.0
                                                                                episodes/actor                1e4                                                episodes/actor            1e4

                   Figure 5. Comparison, in terms of learning speed, between SAC-Q                                           Figure 7. Learning for the cleanup task, shown is the most difficult
                   and SAC-U for the two block stacking task.                                                                external task where two blocks are required to be in the box to get
                                                                                                                             a reward signal. SAC-Q is the only successful approach (bottom).
                                                                                                                             SAC-U here ’only’ learns to put a single block into the box (top).
                     5.4. Stacking Blocks Both Ways
                                                                                                                             in a situation where block one is already stacked on block
                    Next we extend the stacking task by requiring the agent to                                               two, it has learned to first put block one back on the table,
                    both: stack the small red block on the large green block (1 on                                           and then stack block two on top of the first block - all in one
                    2 in the Figure 4) as well as vice-versa (2 on 1 in the figure).                                         single policy (please also see the supplementary video at
                    This is an example of an agent learning multiple external                                                0:50 mins for a demonstration).
                    tasks at once. To cope with multiple external tasks, we learn
                    multiple schedulers (one per task) and pick between them
                                                                                                                             5.5. The ’clean-up’ Task
                    at random (assuming external tasks have equal importance).
                                                                                                                             The clean-up task (see Figure 6) is an example where a
                     Both SAC-U and SAC-Q are able to accomplish the ex-
                                                                                                                             sequence of specific movements have to be executed in
                     ternal tasks from pure rewards (see Figure 5). As is also
                                                                                                                             order to solve the task. In addition to the two different sized
                     apparent from the figure, the SAC-X agent makes efficient
                                                                                                                             blocks from the last experiments, we add a new object to
                     use of its replay buffer: Compared to the initial stacking
                                                                                                                             the scene: a static box with a lid that can be opened.
                     experiment (Section 5.2), which required 5000 episodes per
                     actor, SAC-X only requires 2500 additional episodes per                                                 We rely on the same auxiliary tasks as in the stack blocks
                     actor to learn the additional task. In addition to this quanti-                                         experiment, adding one additional sparse auxiliary intention
                     tative evaluation, we note that the observed behaviour of the                                           for each object in relation to the box: ’bring object above
                     learned agent also exhibits intuitive strategies to deal with                                           and close to the box’. In contrast to previous experiments,
                     complicated situations. For example, if the agent is started                                            we now have 4 sparse extrinsic tasks and corresponding

## Page 8

Learning by Playing
             0   2000   4000   6000   8000    10000    12000   14000   16000   18000                         0   200    400          600       800      1000
 OPENBOX                                                                                         OPENED
                                                                                                  CLOSED
  INBOX(1)                                                                                    AT(hand,1)
                                                                                                LIFTED(1)
  INBOX(2)                                                                             ABOVE_AT(1, target)
INBOX_ALL                                                                                    AT(1, target)
                                      episodes/actor
                                                                                                                              episodes/actor
                                                                                                             0   200   400         600       800     1000
                                                                                                 OPENED
Figure 8. Expected reward in the ’clean-up’ experiment, SAC-Q                                     CLOSED
                                                                                               AT(hand,1)
learns alll four extrinsic tasks reliably. In addition it reliably learns                       LIFTED(1)
to also solve the 15 auxiliary tasks (not depicted here).                                                                     episodes/actor
                                                                                       Figure 9. Learning statistics for a real robot experiment for the
intention policies: i) open the box (OPENBOX in the Fig-                               bring (top) and lift (bottom) task. As before, red indicates reward
ure), ii) put object 1 in box (INBOX(1)), iii) put object 2                            within an episode (averaged over the last 10), and we plot successes
                                                                                       for all used auxiliary tasks (see the supplementary for a detailed
in box (INBOX(2)), and iv) put all objects in the box (IN-
                                                                                       listing).
BOX ALL). With a total of 15 auxiliary and 4 extrinsic
tasks, this is the most complex scenario presented in this
paper. Figure 7 shows a comparison between SAC-X and
baselines for this task. Remarkably, even though the reward
for placing the objects into the box can only be observed
once they are correctly placed, SAC-Q learns all extrinsic
tasks (see also Figure 8 and the supplementary for a detailed
comparison to SAC-U), and the auxiliary tasks, reliably and
can interpolate between intention policies (see supplemen-
tary video). All baselines fail in this setting, indicating that
SAC-X is a significant step forward for sparse reward RL.

5.6. Learning from Scratch on the Real Robot
For learning on the real robot, we consider two tasks: lifting
a block and a bring task. We first checked the feasibility of                          Figure 10. Image sequence depicting a trained SAC-Q agent on
both tasks in simulation by learning using a single actor run                          the real robot solving the bring (top) and lift (bottom) task.
in real-time. Using SAC-X, both tasks can be successfully
learned from pure rewards with full 9 DOF raw joint ve-
                                                                                       for achieving the task including dragging and pushing the
locity control. The learning time on the real robot however
                                                                                       block with one finger as well as lifting and carrying the
would have been the equivalent of several days of non-stop
                                                                                       block to the goal location. Furthermore, the agent learned to
experimentation on the real robot. For practical feasibility
                                                                                       correct the block position of imprecisely placed objects and
we therefore made the following adaptations: we used a
                                                                                       learned to move the gripper away once the task is completed.
cartesian controller for velocity based control of the hand
                                                                                       This reactive and rich control behaviour is due to the closed-
plus one control action for actuation of two fingers, resulting
                                                                                       loop formulation of our approach.
in a 4 dimensional continuous control vector. Note that the
proprioceptive information provided to the controller still
consist of the joint positions and velocities.                                         6. Conclusion
In the lift experiment three auxiliary rewards were defined                            This paper introduces SAC-X, a method that simultaneously
(rewarding the robot for closing fingers, opening fingers and                          learns intention policies on a set of auxiliary tasks, and ac-
proximity to the brick). The learning curves, depicted in                              tively schedules and executes these to explore its observation
Figure 9 (top), reveal that using a single robot arm SAC-Q                             space - in search for sparse rewards of externally defined
successfully learns to lift after about 1200 episodes, requir-                         target tasks. Utilizing simple auxiliary tasks enables SAC-X
ing about 10 hours of learning time on the real robot. When                            to learn complicated target tasks from rewards defined in a
tested on about 50 trials on the real robot, the agent is 100%                         ’pure’, sparse, manner: only the end goal is specified, but
successful in achieving the lifting task.                                              not the solution path.
In an even more challenging setup, we trained SAC-Q to also                            We demonstrated the power of SAC-X on several challeng-
place the block at in a given set of locations in its workspace;                       ing robotics tasks in simulation, using a common set of
adding additional tasks that reward the agent for reaching                             simple and sparse auxiliary tasks and on a real robot. The
said location. Again, learning was successful (see Figure 9,                           learned intentions are highly reactive, reliable, and exhibit a
bottom), and the agent showed robust, non-trivial control                              rich and robust behaviour. We consider this as an important
behavior: The resulting policy developed various techniques                            step towards the goal of applying RL to real world domains.

## Page 9

Learning by Playing

7. Acknowledgements                                                   Dosovitskiy, Alexey and Koltun, Vladlen. Learning to act by
                                                                        predicting the future. In International Conference on Learning
The authors would like to thank Yuval Tassa, Tom Erez,                  Representations (ICLR), 2017.
Jonas Buchli, Dan Belov and many others of the DeepMind
                                                                      Duan, Yan, Andrychowicz, Marcin, Stadie, Bradly C., Ho,
team for their help and numerous useful discussions and
                                                                        Jonathan, Schneider, Jonas, Sutskever, Ilya, Abbeel, Pieter,
feedback throughout the preparation of this manuscript.                 and Zaremba, Wojciech. One-shot imitation learning. In Ad-
                                                                        vances in Neural Information Processing Systems (NIPS), pp.
                                                                        1087–1098, 2017.
References
Andrychowicz, Marcin, Crow, Dwight, Ray, Alex, Schneider,             Forestier, Sébastien, Mollard, Yoan, and Oudeyer, Pierre-Yves. In-
  Jonas, Fong, Rachel, Welinder, Peter, McGrew, Bob, Tobin,             trinsically motivated goal exploration processes with automatic
  Josh, Abbeel, Pieter, and Zaremba, Wojciech. Hindsight expe-          curriculum learning. arXiv preprint arXiv:1708.02190, 2017.
  rience replay. In Advances in Neural Information Processing
  Systems, pp. 5055–5065, 2017.                                       Ghosh, Dibya, Singh, Avi, Rajeswaran, Aravind, Kumar, Vikash,
                                                                        and Levine, Sergey. Divide-and-conquer reinforcement learning.
Ba, Lei Jimmy, Kiros, Ryan, and Hinton, Geoffrey E. Layer               International Conference on Learning Representations (ICLR),
  normalization. CoRR, arXiv:abs/1607.06450, 2016.                      2018.

                                                                      Gu, Shixiang, Holly, Ethan, Lillicrap, Timothy, and Levine, Sergey.
Bacon, Pierre-Luc, Harb, Jean, and Precup, Doina. The option-           Deep reinforcement learning for robotic manipulation with asyn-
  critic architecture. In Proceedings of the Thirty-First AAAI          chronous off-policy updates. In IEEE International Conference
  Conference on Artificial Intelligence, 2017.                          on Robotics and Automation (ICRA), 2017.
Barreto, Andre, Dabney, Will, Munos, Remi, Hunt, Jonathan J,          Heess, Nicolas, Wayne, Gregory, Silver, David, Lillicrap, Tim,
  Schaul, Tom, Silver, David, and van Hasselt, Hado P. Successor        Erez, Tom, and Tassa, Yuval. Learning continuous control
  Features for transfer in reinforcement learning. In Advances in       policies by stochastic value gradients. In Advances in Neural
  Neural Information Processing Systems 30 (NIPS). 2017.                Information Processing Systems, pp. 2944–2952, 2015.
Bengio, Y., Louradour, J., Collobert, R., and Weston, J. Curriculum   Heess, Nicolas, TB, Dhruva, Sriram, Srinivasan, Lemmon, Jay,
  learning. In International Conference on Machine Learning,            Merel, Josh, Wayne, Greg, Tassa, Yuval, Erez, Tom, Wang,
  ICML, 2009.                                                           Ziyu, Eslami, S. M. Ali, Riedmiller, Martin A., and Silver,
                                                                        David. Emergence of locomotion behaviours in rich environ-
Cabi, Serkan, Colmenarejo, Sergio Gomez, Hoffman, Matthew W.,           ments. arXiv:abs/1707.02286, 2017.
  Denil, Misha, Wang, Ziyu, and de Freitas, Nando. The Inten-
  tional Unintentional Agent: Learning to solve many continuous       Horgan, Dan, Quan, John, Budden, David, Barth-Maron, Gabriel,
  control tasks simultaneously. In 1st Annual Conference on             Hessel, Matteo, van Hasselt, Hado, and Silver, David. Dis-
  Robot Learning, CoRL 2017, Mountain View, California, USA,            tributed prioritized experience replay. 2018.
  November 13-15, Proceedings, pp. 207–216, 2017.
                                                                      Jaderberg, Max, Mnih, V, Czarnecki, W M, Schaul, T, Leibo, J Z,
Caruana, Rich. Multitask learning. Machine Learning, 1997.               Silver, D, and Kavukcuoglu, K. Unreal: Reinforcement learning
                                                                        with unsupervised auxiliary tasks. In ICLR 2017, 2017.
Chentanez, Nuttapong, Barto, Andrew G., and Singh, Satinder P.
  Intrinsically Motivated reinforcement learning. In Advances in      Kingma, Diederik P and Ba, Jimmy. Adam: A method for stochas-
  Neural Information Processing Systems 17 (NIPS). 2005.                tic optimization. In International Conference on Learning Rep-
                                                                        resentations (ICLR), 2015.
Clevert, Djork-Arné, Unterthiner, Thomas, and Hochreiter, Sepp.
  Fast and accurate deep network learning by exponential linear       Kingma, Diederik P and Welling, Max. Auto-encoding variational
  units (elus). CoRR, arXiv:abs/1511.07289, 2015.                       bayes. In The International Conference on Learning Represen-
                                                                        tations (ICLR), 2014.
Daniel, C., Neumann, G., and Peters, J. Hierarchical relative         Kober, J. and Peters, J. Policy search for motor primitives in
  entropy policy search. In Fifteenth International Conference on       robotics. Machine Learning, 2011.
  Artificial Intelligence and Statistics, JMLR Proceedings, 2012.
                                                                      Kulkarni, Tejas D., Narasimhan, Karthik, Saeedi, Ardavan, and
Dayan, Peter. Improving generalization for temporal difference          Tenenbaum, Josh. Hierarchical Deep reinforcement learning:
  learning: The successor representation. Neural Computation,           Integrating temporal abstraction and intrinsic motivation. In
  1993.                                                                 Advances in Neural Information Processing Systems (NIPS),
                                                                        2016a.
Dietterich, Thomas G. The maxq method for hierarchical reinforce-
  ment learning. In In Proceedings of the Fifteenth International     Kulkarni, Tejas D., Saeedi, Ardavan, Gautam, Simanta, and Gersh-
  Conference on Machine Learning (ICML), 1998.                          man, Samuel J. Deep Successor reinforcement learning. arXiv
                                                                        preprint arXiv:1606.02396, 2016b.
Dilokthanakul, Nat, Kaplanis, Christos, Pawlowski, Nick,
  and Shanahan, Murray. Feature control as intrinsic mo-              Lample, Guillaume and Chaplot, Devendra Singh. Playing FPS
  tivation for hierarchical reinforcement learning. CoRR,               games with deep reinforcement learning. In Proceedings of the
  arXiv:abs/1705.06769, 2017.                                           Thirty-First AAAI Conference on Artificial Intelligence, 2017.

## Page 10

Learning by Playing

Lazaric, Alessandro, Restelli, Marcello, and Bonarini, Andrea.         Rusu, Andrei A., Vecerik, Matej, Rothörl, Thomas, Heess, Nicolas,
  Transfer of samples in batch reinforcement learning. In Proceed-       Pascanu, Razvan, and Hadsell, Raia. Sim-to-real robot learning
  ings of the 25th International Conference on Machine Learning          from pixels with progressive nets. In 1st Annual Conference on
  (ICML), 2008.                                                          Robot Learning (CoRL), 2017.
Lillicrap, Timothy P., Hunt, Jonathan J., Pritzel, Alexander, Heess,   Sadeghi, Fereshteh, Toshev, Alexander, Jang, Eric, and Levine,
   Nicolas, Erez, Tom, Tassa, Yuval, Silver, David, and Wierstra,        Sergey. Sim2real view invariant visual servoing by recurrent
   Daan. Continuous control with deep reinforcement learning.            control. arXiv preprint arXiv:1712.07642, 2017.
   In International Conference on Learning Repepresentations
   (ICLR), 2016.                                                       Schaul, Tom and Ring, Mark B. Better Generalization with Fore-
                                                                         casts. In Proceedings of the International Joint Conference on
Mehta, Neville, Natarajan, Sriraam, Tadepalli, Prasad, and Fern,         Artificial Intelligence (IJCAI), Beijing, China, 2013.
 Alan. Transfer in variable-reward hierarchical reinforcement
 learning. Machine Learning, 2008.                                     Schaul, Tom, Horgan, Daniel, Gregor, Karol, and Silver, David.
                                                                         Universal Value function approximators. In Proceedings of the
Mirowski, Piotr, Pascanu, Razvan, Viola, Fabio, Soyer, Hubert,           32nd International Conference on Machine Learning (ICML),
  Ballard, Andrew J., Banino, Andrea, Denil, Misha, Goroshin,            2015.
  Ross, Sifre, Laurent, Kavukcuoglu, Koray, Kumaran, Dharshan,
  and Hadsell, Raia. Learning to Navigate in complex environ-          Schmidhuber, Jürgen. PowerPlay: Training an increasingly general
  ments. arXiv preprint arXiv:1611.03673, 2016.                          problem solver by continually searching for the simplest still
                                                                         unsolvable problem. In Front. Psychol., 2013.
Mnih, Volodymyr, Kavukcuoglu, Koray, Silver, David, Rusu, An-
 drei A., Veness, Joel, Bellemare, Marc G., Graves, Alex, Ried-        Sermanet, Pierre, Xu, Kelvin, and Levine, Sergey. Unsupervised
 miller, Martin, Fidjeland, Andreas K., Ostrovski, Georg, Pe-            perceptual rewards for imitation learning. In Robotics: Science
 tersen, Stig, Beattie, Charles, Sadik, Amir, Antonoglou, Ioannis,       and Systems XIII (RSS), 2017.
 King, Helen, Kumaran, Dharshan, Wierstra, Daan, Legg, Shane,
 and Hassabis, Demis. Human-level control through deep rein-           Singh, S., Lewis, R. L., and Barto, A. G. Where do rewards come
 forcement learning. Nature, 518, 2015.                                   from? In Taatgen, N.A. and van Rijn, H. (eds.), Proceedings
                                                                          of the 31st Annual Conference of the Cognitive Science Society.
Montgomery, W. and Levine, S. Guided policy search as approxi-           Austin, TX, 2009.
 mate mirror descent. 2016.
                                                                       Sutton, Richard S., Modayil, Joseph, Delp, Michael, Degris,
Munos, Rémi, Stepleton, Tom, Harutyunyan, Anna, and Bellemare,          Thomas, Pilarski, Patrick M., White, Adam, and Precup, Doina.
 Marc G. Safe and efficient off-policy reinforcement learning.           Horde: A scalable real-time architecture for learning knowl-
 In Neural Information Processing Systems (NIPS), 2016.                  edge from unsupervised sensorimotor interaction. In The 10th
Nair, Ashvin, McGrew, Bob, Andrychowicz, Marcin, Zaremba,                International Conference on Autonomous Agents and Multia-
  Wojciech, and Abbeel, Pieter. Overcoming exploration                   gent Systems - Volume 2, AAMAS ’11, pp. 761–768, Richland,
  in reinforcement learning with demonstrations.   CoRR,                 SC, 2011. International Foundation for Autonomous Agents and
  arXiv:abs/1709.10089, 2017.                                            Multiagent Systems. ISBN 0-9826571-6-1, 978-0-9826571-6-4.

Ng, Andrew Y. and Russell, Stuart. Algorithms for inverse rein-        Tobin, Joshua, Fong, Rachel, Ray, Alex, Schneider, Jonas,
  forcement learning. In Proceedings of the 17th International           Zaremba, Wojciech, and Abbeel, Pieter. Domain randomization
  Conference on Machine Learning (ICML), 2000.                           for transferring deep neural networks from simulation to the real
                                                                         world. 2017 IEEE/RSJ International Conference on Intelligent
Ng, Andrew Y., Harada, Daishi, and Russell, Stuart J. Policy in-         Robots and Systems (IROS), pp. 23–30, 2017.
  variance under reward transformations: Theory and application
  to reward shaping. In Proceedings of the Sixteenth International     Vecerik, Matej, Hester, Todd, Scholz, Jonathan, Wang, Fumin,
  Conference on Machine Learning (ICML), 1999.                           Pietquin, Olivier, Piot, Bilal, Heess, Nicolas, Rothörl, Thomas,
                                                                         Lampe, Thomas, and Riedmiller, Martin A. Leveraging demon-
Ngo, Hung Quoc, Luciw, Matthew D., Förster, Alexander, and              strations for deep reinforcement learning on robotics problems
  Schmidhuber, Jürgen. Learning skills from play: Artificial            with sparse rewards. arXiv:abs/1707.08817, 2017.
  curiosity on a katana robot arm. In The 2012 International Joint
  Conference on Neural Networks (IJCNN), 2012.                         Ziebart, Brian D., Maas, Andrew L., Bagnell, J. Andrew, and Dey,
                                                                         Anind K. Maximum entropy inverse reinforcement learning. In
Randløv, Jette and Alstrøm, Preben. Learning to drive a bicycle          AAAI, 2008.
  using reinforcement learning and shaping. In Proceedings of
  the Fifteenth International Conference on Machine Learning
  (ICML), 1998.
Rezende, Danilo Jimenez, Mohamed, Shakir, and Wierstra, Daan.
  Stochastic backpropagation and approximate inference in deep
  generative models. In Proceedings of the 31st International
  Conference on Machine Learning (ICML), 2014.
Ross, Stéphane, Gordon, Geoffrey J., and Bagnell, Drew. A reduc-
  tion of imitation learning and structured prediction to no-regret
  online learning. In AISTATS, volume 15 of JMLR Proceedings,
  pp. 627–635. JMLR.org, 2011.

## Page 11

Learning by Playing


Table 1. Proprioceptive observations used in all simulation experi-   Table 2. Object feature observations, used in the default simulation
ments.                                                                experiments. For the pixel experiments these observations are not
                                                                      used. The pose of the objects is represented as world coordinate
              Entry              dimensions     unit                  position and quaternions. In the table m denotes meters, q refers
                                                                      to a quaternion which is in arbitrary units (au).
              arm joint pos          6           rad
              arm joint vel          6         rad / s
              finger joint pos       3           rad                            Entry                     dimensions          unit
              finger joint vel       3         rad / s
                                                                                object i pose                  7           m au
              finger touch           3            N
                                                                                object i velocity              6         m/s, dq/dt
              TCP pos                3            m
                                                                                object i relative pos          3             m


A. Details on the Experimental Setup                                  Table 3. Pixel observations that replace the object observations of
                                                                      table 2 for the pixel experiments.
A.1. Simulation
For the simulation of the Jaco robot arm the numerical                                  Entry           dimensions     unit
simulator MuJoCo 5 was used – using a model we identified                               camera 1        48 x 48 x 3    rgb
from our real robot setup.                                                              camera 2        48 x 48 x 3    rgb

The simulation was run with a numerical time step of 10
milliseconds, integrating 5 steps, to get a control interval of       For the pixel experiments, we use two RGB cameras with
50 milliseconds for the agent. In this way we can resolve             an resolution of 48 x 48 (see table 3) in combination with
all important properties of the robot arm and the object              the proprioceptive features (table 1).
interactions in simulation.
The objects that are used are based on wooden toy blocks.             A.1.1. AUXILIARY R EWARD OVERVIEW
We use a cubic block with side lengths of 5 cm (red object)           We use a basic set of general auxiliary tasks for our experi-
and a cuboid with side lengths of 5cm x 5cm x 8cm (green              ments. Dependent on the type and number of objects in the
block). For the banana stacking experiment a combination              scene the number of available auxiliary tasks can vary.
of 3 different geometric (capsule shaped) primitives with
radius 2.5 cm are used, resulting in a banana shaped object              • TOUCH, NOTOUCH: Maximizing or minimizing the
of 12 cm in length (replacing the red object).                             sum of touch sensor readings on the three fingers of
All experiments made use of an experiment table with sides                 the Jaco hand. (see Eq. 25 and Eq. 26)
of 60 cm x 30 cm in length, which is assumed to be the full              • MOVE(i): Maximizing the translation velocity sensor
working space for all experiments. The objects are spawned                 reading of an object. (see Eq. 24)
at random on the table surface. The robot hand is initialized
randomly above the table-top with a height offset of up to 20            • CLOSE(i,j): distance between two objects is smaller
cm above the table (minimum 10 cm) and the fingers in an                   than 10cm (see Eq. 14)
open configuration. The simulated Jaco is controlled by raw
joint velocity commands (up to 0.8 radians per second) in all            • ABOVE(i,j): all points of object i are above all points
9 joints (6 arm joints and 3 finger joints). All experiments               of object j in an axis normal to the table plane (see Eq.
run on episodes with 360 steps length (which gives a total                 15)
simulated real time of 18 seconds per episode). For the                  • BELOW(i,j): all points of object i are below all points
SAC-X experiments we schedule 2 intentions each episode,                   of object j in an axis normal to the table plane (see Eq.
holding the executed intention fixed for 180 steps.                        19)
For the feature based experiments in simulation we make                  • LEFT(i,j): all points of object i are bigger than all
use of the proprioceptive features that the Jaco robot can                 points of object j in an axis parallel to the x axes of the
deliver (see Table 1). In addition, for the default simulation             table plane (see Eq. 17)
experiments, we use features from the objects in the scene,
that are computed directly in simulation (see table 2). This             • RIGHT(i,j): all points of object i are smaller than all
gives a total of 56 observation entries. For the cleanup                   points of object j in an axis parallel to the x axes of the
experiment, we add the lid angle and lid angle velocity,                   table plane (see Eq. 20)
which gives a total of 58 observations for this experiment.
                                                                         • ABOVECLOSE(i,j), BELOWCLOSE(i,j), LEFT-
   5
       MuJoCo: see www.mujoco.org                                          CLOSE(i,j), RIGHTCLOSE(i,j): combination of

## Page 12

Learning by Playing

     relational reward structures and CLOSE(i,j) (see Eq.
     16, 21, 18, 22)                                                                   ( P                   P
                                                                                        | i∈1,2,3 fi | iff | i∈1,2,3 fi | ≤ 1N
                                                                       rT (i) (s, a) =
  • ABOVECLOSEBOX(i): ABOVECLOSE(i,box object)                                          1              else,
                                                                                                                             (25)
We define the auxiliary reward structures, so that we can - in                                (
principle - compute all the required information from one or                                   1            iff rT (i) (s, a) ≤ 0.1
                                                                          rN T (i,j) (s, a) =                                          (26)
two image planes (two cameras looking at the workspace).                                       0            else,
Replacing the world coordinates referenced above with pixel
coordinates.                                                         Two objects were used in the experiments, yielding a set of
                                                                     13 general auxiliary rewards that are used in all simulation
In the following equations a definition of all rewards is
                                                                     experiments.
given. Let d(oi , oj ) be the distance between the center of
mass of the two objects, maxa (oi ) and mina (oi ) denote the
                                                                     A.1.2. E XTERNAL TASK R EWARDS
maximal (or minimal) pixel locations covered by object i in
axis a ∈ {x, y, z}.                                                  For the extrinsic or task rewards we use the notion of
                                                                     STACK(i), for a sparse reward signal that describes the
                         (                                           property of an object to be stacked. As a proxy in simula-
                             1   iff d(oi , oj ) ≤ 10cm
      rC(i,j) (s, a) =                                       (14)    tion we use the collision points of different objects in the
                             0   else,                               scene to determine this reward. where col(oi , oj ) = 1 if
                                                                     object i and j in simulation do have a collision – 0 otherwise.
                                                                     We can derive a simple sparse reward from these signals as
                    (
                     1       iff maxz (oj ) − minz (oi ) ≤ 0
   rA(i,j) (s, a) =
                     0       else,                                                          
                                                                                              1         iff (1 − col(GROU N D, oi ))
                                                                                            
                                                           (15)                             
                                                                                            
                                                                                                       ∗(1 − col(ROBOT, oi ))
                                                                      rST ACK(i) (s, a) =
                                                                                            
                                                                                                       ∗col(oj , oi ) = 0
     rAC(i,j) (s, a) = rA(i,j) (s, a) ∗ rC(i,j) (s, a)
                                                                                            
                                                             (16)                           
                                                                                                0       else.
                                                                                                                                (27)
                                                                     For the cleanup experiments we use an additional auxiliary
                    (
                     1       iff maxx (oj ) − minx (oi ) ≤ 0         reward for each object, ABOVE CLOSE BOX (ACB), that
   rL(i,j) (s, a) =                                                  accounts for the relation between the object and the box:
                     0       else,
                                                           (17)
                                                                                rACB(i) (s, a) = rAC(i,BOX) (s, a).                    (28)
     rLC(i,j) (s, a) = rL(i,j) (s, a) ∗ rC(i,j) (s, a)       (18)
                                                                     As additional extrinsic reward, we use a sparse INBOX(i)
                                                                     reward signal, that gives a reward of one if the object i is
                                                                     in the box; INBOXALL, that gives a signal of 1 only if all
               rB(i,j) (s, a) = rA(j,i) (s, a)               (19)    objects are in the box; and a OPENBOX, which yields a
                                                                     sparse reward signal when the lid of the box is lifted higher
               rR(i,j) (s, a) = rL(j,i) (s, a)               (20)
                                                                     then a certain threshold,
            rBC(i,j) (s, a) = rAC(j,i) (s, a)                (21)
            rRC(i,j) (s, a) = rLC(j,i) (s, a)                (22)
                                                                                                            (
                                                                                                                1   iff oi is in box
                                                             (23)               rIN BOX(i) (s, a) =                                    (29)
                                                                                                                0   else,

In addition to these ’object centric’ rewards, we define                                            (
MOVE, TOUCH and NOTOUCH as:                                                                             1     iff all objects in box
                                                                        rIN BOXALL (s, a) =                                            (30)
                                                                                                        0     else,
                      (                                                                             (
                       |v(oi )| iff |v(oi )| ≥ 3 mm
                                                  s                                                  1               iff θlid ≥ 1.5
  rM OV E(i) (s, a) =                                        (24)               rOP EN BOX (s, a) =                                    (31)
                       0        else,                                                                0               else,

## Page 13

Learning by Playing

This gives 15 auxiliary reward signals and 4 extrinsic reward           above it. For this, we added several more rewards based on
signals for the cleanup experiment.                                     a fixed target site.

A.2. Real Robot                                                            • CLOSE(i, j), AT(i, j): maximal if the center of object
                                                                             i is within 10cm respectively 1.5cm of the target j.
On the real robot we use a slightly altered set of auxiliary                 (equivalent to CLOSE10cm (i,j) and CLOSE1.5cm (i,j)
rewards to account for the fact that the robot does not pos-                 in Eq. 35)
sess touch sensors (so TOUCH and NOTOUCH cannot be
used), and to reduce the amount of training time needed (a                 • ABOVE CLOSE(i, j), ABOVE AT(i, j): maximal if
distance based reward for reaching is added for this reason).                the center of object i is within 10cm respectively
For the pick up experiment we used the following rewards:                    2cm of a site 6cm above the target j. (equivalent to
OPENED, CLOSED, LIFTED(block) and AT(hand,block),                            CLOSE10cm (i,j+6cm) and CLOSE2cm (i,j+6cm) in Eq.
defined as:                                                                  35)

  • OPENED, CLOSED: maximal if the angle of the finger                  B. Additional model details
    motors, θf ingers ∈ [0.0, 0.8], is close to its minimum
                                                                        For the SAC-X experiments we use a shared network archi-
    respectively maximum value. (see Eq. 32 and 33)
                                                                        tecture to instantiate the policy for the different intentions.
  • LIFTED(i): maximal if the lowest point of object i is at            The same basic architecture is also used for the critic Q value
    a height of 7.5cm above the table, with a linear shaping            function. Formally, θ and φ in the main paper thus consist of
    term below this height. (see Eq. 34)                                the parameters of these two neural networks (and gradients
                                                                        for individual intentions wrt. these model parameters are
  • AT(i, j): similar to CLOSE(i,j) in simulation but requir-           averaged).
    ing objects to be closer; maximal if the centers of i and
    j are within 2cm of each other; additionally uses a non-            In detail: the stochastic policy consists of a layer of 200
    linear shaping term when further apart. (equivalent to              hidden units with ELU units (Clevert et al., 2015), that is
    CLOSE1cm (i,j) in Eq. 35)                                           shared across all intentions. After this first layer a Layer-
                                                                        Norm (Ba et al., 2016) is placed to normalize activations
The rewards are defined as followed:                                    (we found this to generally be beneficial when switching
                                                                        between different environments that have differently scaled
                        (                                               observations). The LayerNorm output is fed to a second
                         1             iff θf ingers ≤ 0.1              shared layer with 200 ELU units. The output of this shared
     rOP EN ED (s, a) =                                         (32)
                         0             else,                            stack is routed to blocks of 100 and 18 ELU units followed
                                                                        by a final tanh activation. This output determines the param-
                                                                        eters for a normal distributed policy with 9 outputs (whose
                             (
                                 1     iff θf ingers ≥ 0.7
      rCLOSED (s, a) =                                          (33)    variance we allow to vary between 0.3 and 1 by transform-
                                 0     else,
                                                                        ing the corresponding tanh output accordingly). For the
                                                                        critic we use the same architecture, but with 400 units per
                                                                       layer in the shared part and a 200-1 head for each inten-
                      1.5
                                          iff minz (i) > 7.5cm         tion. Figure 11 shows a depiction of this model architecture.
 rLIF T ED(i) (s, a) = 0.                  iff minz (i) < 0.5cm         For the pixel based experiments a CNN stack consisting
                       minz (i)
                      
                                                                        of two convolutional layers (16 feature maps each, with a
                                 7.5       else,
                                                              (34)      kernel size of 3 and stride 2) processes two, stacked, input
                                                                        images of 48 x 48 pixels. The output of this stack is fed
For all other rewards based on the relation between two
                                                                        to a 200 dimensional linear layer (again with ELU activa-
entities i and j, we use a shaped variant of CLOSE that
                                                                        tions) and concatenated to the output of the first layer in
is parametrized by a desired distance . Let d(i, j) be the
                                                                        the above described architecture (which now only processes
distance between the center i and some target site j.
                                                                        proprioceptive information).

                         (                                              The intentions are 1 hot encoded and select which head of
                             1.5              iff d(i, j) <            the network is active for the policy and the value function.
rCLOSEx (i,j) (s, a) =               2 d(i,j)                           Other network structures (such as feeding the selected in-
                             1 − tanh ( 10 ) else,
                                                                        tention into the network directly) worked in general, but
                                                          (35)
                                                                        the gating architecture described here gave the best results
In an extended experiment, the agent is trained to bring the            – with respect to final task performance – in preliminary
object to a specified target position, as well as to hover it           experiments.

## Page 14

Learning by Playing

Training of both policy and Q-functions was performed                                  With this definition in place we can re-write the gradient as
via ADAM (Kingma & Ba, 2015) using a learning rate of
2 · 10−4 (and default parameters otherwise). See also the                               ∇θ L(θ)
                                                                                                     h                                      i
next section for details on the algorithm.                                               ≈
                                                                                           X
                                                                                                ∇θ E Q̂πT (st , a; φ) + α log πθ (a|st , T ) ,
                                                                                                    πθ (·|st ,T )
                                                                                             T ∈T      st ∈τ
                                                                                             τ ∼B
                                                                                             X                      h
    taskID                     observation                                               =               E           ∇g Q̂πT (st , gθ (st , a ); φ)∇θ gθ (st , a )
                                                                                                    a ∼N (0,I)
                                                                                             T ∈T      st ∈τ
                                                                                             τ ∼B
                                           200
                                                                                                                                               i
                                                                                             + α∇g log πθ (g(st , a )|st , T )∇θ gθ (st , a ) .
                                 layer norm
                                                                                                                                                               (36)
                                         200

                                                                                       C. SAC-Q algorithm
                                     intention n                         intention 0
                       100                                   100
                        18                         ...        18                       To allow for fast experimentation we implement our algo-
                 tanh + scale                            tanh + scale                  rithm in a distributed manner, similar to recent distributed
                                                                                       off-policy implementations from the literature (Gu et al.,
                                 selection                                             2017; Horgan et al., 2018). In particular, we perform asyn-
                                 norm distr
                                                                                       chronous learning and data acquisition in the following way:
                                                                                       Except for the real world experiment, in which only a single
                                        policy                                         robot – one actor connected to 10 learners – is used, we
                                                                                       launch 36 actor processes that gather experience. These
   taskID            action                        observation                         actors are connected to 36 learners (we used a simple 1-
                                                                                       to-1 mapping) and send experience over at the end of each
                                                                                       episode. To allow for fast learning of the scheduling choices
                                         400
                                                                                       each actor also performs Monte Carlo estimation of the
                                 layer norm
                                                                                       Scheduling rollouts (i.e. it keeps its own up-to-date sched-
                                        400                                            uler). The complete procedure executed by each actor is
                                                                                       given in Algorithm 3.

                                    intention n                         intention 0
                       200                                   200
                                                   ...                                 The learners then aggregate all collected experience inside
                                                                                       a replay buffer and calculate gradients for the policy and
                         1                                    1
                                                                                       Q-function networks, as described in Algorithm 2.

                                 selection                                             Each learner then finally sends gradients to a central pa-
                                                                                       rameter server, that collects G = 36 gradients, updates the
                               Q-function                                              parameters and makes them available for both learners and
                                                                                       actors; see the algorithm listing in Algorithm 1.
Figure 11. Schematics of the fully connected networks used to
parameterize policy distribution and Q-functions for each intention.                   Note that this setup also makes experimentation on a real
                                                                                       robot easy, as learning and acting (the part of the procedure
                                                                                       that needs to be executed on the real robot) are cleanly
B.1. Stochastic Value Gradient for Learned Intentions                                  separated.
The following presents a detailed derivation of the stochas-
tic value gradient – Equation (9) in the main paper – for
learning the individual intention policies. Without loss of
generality, we assume Gaussian policies for all intentions
(as used in all our experiments). We can then first reparaeme-
terize the sampling process for policy at ∼ πθ (a|st , T ) as
gθ (st , a ), where a is a random variable drawn from an ap-
propriately chosen base distribution. That is, for a Gaussian
policy we can use a normal distribution (Kingma & Welling,
2014; Rezende et al., 2014) a ∼ N (0, I), with I denoting
the identity matrix. More precisely, let ∼ πθ (a|st , T ) =
N (µθ (st ), σθ2 (st )), then gθ (st , a ) = µθ (st ) + σθ (st ) ∗ a .

## Page 15

Learning by Playing




Algorithm 1 SAC-Q (parameter server)
  Input: G number of gradients to average
  Initialize parameters θ, φ
  while True do
     initialize N = 0
     initialize gradient storage dθ = {}, dφ = {}
     while N < G do
        receive next gradients from learner i
        dTφ = dTφ ∪ {δφi }
                                                             Algorithm 3 SAC-Q (actor)
        dθ = dθ ∪ {δθi }
     end while                                                 Input: Ntrajectories number of total trajectories requested,
     update parameters with averages                           T steps per episode, ξ scheduler period
                                   P from gradient store:      // Initialize Q-table
     φ = ADAM update(φ, |d1φ | δφ ∈dφ δφ )
                                                               ∀Th , T0:h−1 : Q(T0:h−1 , Th ) = 0, MTh = 0
     θ = ADAM update(θ, |d1θ | δθ ∈dθ δθ )
                                  P
                                                               while N < Ntrajectories do
     send new parameters to workers                                fetch parameters θ
  end while                                                        // collect new trajectory from environment
                                                                   τ = {}, h = 0
                                                                   for t=0,T do
                                                                      if t (mod ξ) ≡ 0 then
                                                                         Th ∼ PS (T |T0:h−1 )
                                                                         h=h+1
                                                                      end if
                                                                      at ∼ πθ (a0 |st , Th )
                                                                      // execute action and collect all rewards
                                                                      r̄ = [rA1 (st , at ), . . . , r|A| (st , at ), rM (st , at )]
                                                                      τ ← τ ∪ {(st , at , r̄, πθ (a0 |st , Th ))}
Algorithm 2 SAC-Q (learner)                                        end for
  Input: Nlearn number of learning iterations, α entropy           send τ and schedule decisions T0:H to learner
  regularization parameter Fetch initial parameters θ, φ           // update Monte Carlo Q for schedulerPS
  while N < Nlearn do                                              for h=0:H do
    update replay buffer B with received trajectories                 MT h = MT h + 1
    for k=0,1000 do                                                                             Rτ (T       )−Q(T        ,T )
                                                                      Q(T0:h−1 , Th ) += M h:H M 0:h−1 h
       sample a trajectory τ from B                                end for
       // computePgradients for policy and Q                       N =N +1
              1
       δφ = |T|      T ∈T ∇φ L(φ)                              end while
       δθ = ∇θ L(θ)
       send (δθ , δφ ) to parameter server
       wait for parameter updates
       fetch new parameters φ, θ
    end for
    // update target networks
    φ0 = φ, θ0 = θ
    N =N +1
  end while

## Page 16

Learning by Playing

D. Additional Experiment Results                                     The learned distribution of Q values at the end of training
                                                                     can also be seen in Figure 13 (plotted for pairs of executed
D.0.1. A DETAILED LOOK AT THE SAC-Q LEARNING                         intentions). We can observe that executing the sequence
        PROCESS
                                                                     (STACK(1), STACK(1)), gives the highest value, as expected.
In Figure 12 we show the reward statistics over the full set         But SAC-Q also found other sequences of intentions that
of auxiliary and extrinsic tasks for both SAC-U (left) and           will help to collect reward signals for STACK(1).
SAC-Q (right) when learning the stacking task. While our
main goal is to learn the extrinsic stacking task, we can
observe that the SAC-X agents are able to learn all auxiliary                   TOUCH
intentions in parallel. In this example we use a set of 13                   NOTOUCH
auxiliary intentions which are defined on the state of the                     MOVE(1)
robot and the two blocks in the scene as in Section A.1.1.                     MOVE(2)
These are TOUCH, NOTOUCH, MOVE(1), MOVE(2),                                CLOSE(1, 2)
CLOSE(1,2), ABOVE(1,2), BELOW(1,2), LEFT(1,2),                             ABOVE(1, 2)
RIGHT(1,2), ABOVECLOSE(1,2), BELOWCLOSE(1,2),                             BELOW(1, 2)
LEFTCLOSE(1,2), RIGHTCLOSE(1,2). In addition we have                         LEFT(1, 2)
the extrinsic reward, which is defined as STACK(1) in this                  RIGHT(1, 2)
                                                                     ABOVECLOSE(1, 2)
case. SAC-U (shown in the top part of the figure) will exe-
                                                                     BELOWCLOSE(1, 2)
cute all intentions in a uniform order. Some of the intention
                                                                       LEFTCLOSE(1, 2)
goals (such as for NOTOUCH, WEST, EAST) can be valid
                                                                      RIGHTCLOSE(1, 2)
starting states of an episode and will see their reward signals               STACK(1)
very early in the learning process. Other reward signals,                                            TOUCH
                                                                                                  NOTOUCH
such as MOVE and TOUCH, are more difficult to learn and                                             MOVE(1)
                                                                                                    MOVE(2)
will lead to rich interaction with the environment which are,                                   CLOSE(1, 2)
                                                                                                ABOVE(1, 2)
in turn, a requirement for learning even more difficult inten-                                 BELOW(1, 2)
                                                                                                  LEFT(1, 2)
                                                                                                 RIGHT(1, 2)
tions. In this example, after NORTH and NORTHCLOSE                                        ABOVECLOSE(1, 2)
                                                                                          BELOWCLOSE(1, 2)
are learned, PILE(1) can be learned reliably as well.                                       LEFTCLOSE(1, 2)
                                                                                           RIGHTCLOSE(1, 2)
                                                                                                   STACK(1)

                                                                     Figure 13. SAC-Q learned Q value distribution for the scheduler.
                 0   1000 2000 3000 4000 5000 6000 7000 8000         We plot the Q-values after training for pairs of executed intentions.
           TOUCH
        NOTOUCH                                                      That is, the Q value after first executing the intention denoted
         MOVE(1)
         MOVE(2)
      CLOSE(1,2)                                                     by the row names and then executing the intention denoted by
      ABOVE(1,2)
     BELOW(1,2)                                                      the column name. Lighter colors here indicate a higher extrinsic
        LEFT(1,2)
       RIGHT(1,2)                                                    stacking reward.
ABOVECLOSE(1,2)
BELOWCLOSE(1,2)
  LEFTCLOSE(1,2)
 RIGHTCLOSE(1,2)
         STACK(1)                                                    A full set of plots for the clean-up tasks is also shown in
                 0   1000 2000 3000 4000 5000 6000 7000 8000         Figures 14 to 17, comparing the SAC-U and SAC-Q results
           TOUCH
        NOTOUCH                                                      over all auxiliaries and extrinsic tasks. While SAC-Q and
         MOVE(1)
         MOVE(2)                                                     SAC-U both learn all tasks, only SAC-Q manages to learn
      CLOSE(1,2)
      ABOVE(1,2)
     BELOW(1,2)                                                      the most difficult sparse clean-up task. As shown in the
        LEFT(1,2)
       RIGHT(1,2)                                                    plots, the learned scheduler is more efficient in learning
ABOVECLOSE(1,2)
BELOWCLOSE(1,2)                                                      the auxiliaries, as well as the extrinsic tasks, at least in the
  LEFTCLOSE(1,2)
 RIGHTCLOSE(1,2)
         STACK(1)                                                    beginning of the learning process. In later stages, SAC-Q
                                                                     will try to concentrate on intentions that will help it solve
Figure 12. Comparison of full auxiliary and extrinsic set of in-     the extrinsic tasks, and therefore may disregard some of the
tentions learned of SAC-U (top) and SAC-Q (bottom) over the          less important auxiliaries (e.g. CLOSE(1,2)).
training process. The x axis is episodes per actor and the color
intensity encodes the obtained reward for each depicted intention.

The SAC-Q agent in contrast tries to select only auxiliary
tasks that will help to collect reward signals for the extrinsic
intentions. In the bottom plot in Figure 12, we can see that
by ignoring the auxiliaries MOVE(2), SOUTH and SOUTH-
CLOSE, SAC-Q manages to learn the extrinsic task faster.

## Page 17

Learning by Playing



              120          SAC-Q                                                                       140         SAC-Q
              100          SAC-U                                                                       120         SAC-U

cum. touch                                                                         cum. below(1,2)
               80                                                                                      100
               60                                                                                       80
               40                                                                                       60
                                                                                                        40
               20                                                                                       20
                0                                                                                        0
                0.0       0.2     0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                         0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                              episodes/actor               1e4                                                      episodes/actor               1e4


              150                                                                                      150


cum. no touch                                                                      cum. left(1,2)
              100                                                                                      100
                  50       SAC-Q                                                                           50                                               SAC-Q
                           SAC-U                                                                                                                            SAC-U
                   0                                                                                        0
                   0.0    0.2 0.4       0.6     0.8 1.0 1.2    1.4   1.6     1.8                            0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6 1.8
                                              episodes/actor               1e4                                                      episodes/actor             1e4

              80          SAC-Q
                          SAC-U                                                                        150


cum. no move 1                                                                     cum. right(1,2)
              60
              40                                                                                       100

              20                                                                                           50                                               SAC-Q
                                                                                                                                                            SAC-U
                  0                                                                                         0
                  0.0    0.2      0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                            0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6 1.8
                                              episodes/actor               1e4                                                      episodes/actor             1e4

              70          SAC-Q                                                                        140         SAC-Q



                                                                                   cum. above close(1,2)
              60          SAC-U                                                                        120         SAC-U

cum. no move 2
              50                                                                                       100
              40                                                                                        80
              30                                                                                        60
              20                                                                                        40
              10                                                                                        20
               0                                                                                         0
               0.0       0.2      0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                         0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                              episodes/actor               1e4                                                      episodes/actor               1e4

              150          SAC-Q                                                                       140         SAC-Q



                                                                                   cum. below close(1,2)
                           SAC-U                                                                       120         SAC-U

cum. close(1,2)
              100                                                                                      100
                                                                                                        80
                                                                                                        60
                  50                                                                                    40
                                                                                                        20
                   0                                                                                     0
                   0.0    0.2     0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                         0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                              episodes/actor               1e4                                                      episodes/actor               1e4

              150          SAC-Q                                                                       140         SAC-Q



                                                                                   cum. left close(1,2)
                           SAC-U                                                                       120         SAC-U

cum. above(1,2)
              100                                                                                      100
                                                                                                        80
                                                                                                        60
                  50                                                                                    40
                                                                                                        20
                   0                                                                                     0
                   0.0    0.2     0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                         0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                              episodes/actor               1e4                                                      episodes/actor               1e4


Figure 14. Cleanup experiment, SAC-Q learns all six extrinsic                      Figure 15. Cleanup experiment, SAC-Q learns all six extrinsic
tasks reliably. In addition it reliably learns also to solve the 15                tasks reliably. In addition it reliably learns also to solve the 15
auxiliary tasks in parallel. Part 1: auxiliaries 1-6.                              auxiliary tasks in parallel. Part 2: auxiliaries 7-12.

## Page 18

Learning by Playing



                                                                                                150



                                                                                   cum. open box
                                                                                                100

                                                                                                    50
                                                                                                                                                     SAC-Q
                                                                                                                                                     SAC-U
                                                                                                     0
                                                                                                     0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6 1.8
                                                                                                                             episodes/actor             1e4

                                                                                                140         SAC-Q
                                                                                                120         SAC-U

                                                                                   cum. inbox(1)
                                                                                                100
                                                                                                 80
                                                                                                 60
                    140                                                                          40
                             SAC-Q                                                               20



cum. right close(1,2)
                    120      SAC-U
                    100                                                                           0
                     80                                                                           0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                                                                                                             episodes/actor               1e4
                     60
                     40                                                                         140
                     20                                                                         120         SAC-Q
                      0                                                                         100         SAC-U

                                                                                   cum. inbox(2)
                      0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                 80
                                              episodes/actor               1e4
                                                                                                 60
                                                                                                 40
                    140      SAC-Q                                                               20



cum. above box c(1)
                    120      SAC-U                                                                0
                    100                                                                           0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                     80                                                                                                      episodes/actor               1e4
                     60
                     40
                     20                                                                         140         SAC-Q
                      0                                                                         120         SAC-U

                                                                                   cum. stack(1)
                      0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                100
                                              episodes/actor               1e4                   80
                                                                                                 60
                    140                                                                          40
                             SAC-Q                                                               20



cum. above box c(2)
                    120      SAC-U                                                                0
                    100                                                                           0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                     80                                                                                                      episodes/actor               1e4
                     60
                     40                                                                         140
                     20                                                                                     SAC-Q
                      0                                                                         120         SAC-U
                                                                                                100

                                                                                   cum. stack(2)
                      0.0   0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8                 80
                                              episodes/actor               1e4
                                                                                                 60
                                                                                                 40
Figure 16. Cleanup experiment, SAC-Q learns all six extrinsic                                    20
                                                                                                  0
tasks reliably. In addition it reliably learns also to solve the 15                               0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
auxiliary tasks in parallel. Part 3: auxiliaries 13-15.                                                                      episodes/actor               1e4

                                                                                                100
                                                                                                            SAC-Q
                                                                                                 80         SAC-U

                                                                                   cum. inbox all
                                                                                                 60
                                                                                                 40
                                                                                                 20
                                                                                                  0
                                                                                                  0.0      0.2   0.4   0.6     0.8 1.0 1.2    1.4   1.6     1.8
                                                                                                                             episodes/actor               1e4


                                                                                   Figure 17. Cleanup experiment, SAC-Q learns all six extrinsic
                                                                                   tasks reliably. In addition it reliably learns also to solve the 15
                                                                                   auxiliary tasks in parallel. Part 4: extrinsic tasks.
