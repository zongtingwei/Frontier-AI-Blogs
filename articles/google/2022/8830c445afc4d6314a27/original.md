# Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors

Source: https://arxiv.org/pdf/2203.17138

## Page 1

Imitate and Repurpose:
                                         Learning Reusable Robot Movement Skills
                                         From Human and Animal Behaviors
                                         Steven Bohez*, Saran Tunyasuvunakool, Philemon Brakel, Fereshteh Sadeghi, Leonard Hasenclever,
                                         Yuval Tassa, Emilio Parisotto, Jan Humplik, Tuomas Haarnoja, Roland Hafner, Markus Wulfmeier,
                                         Michael Neunert, Ben Moran, Noah Siegel, Andrea Huber, Francesco Romano, Nathan Batchelor,
                                         Federico Casarini, Josh Merel†, Raia Hadsell and Nicolas Heess
                                         DeepMind, London, UK


                                         We investigate the use of prior knowledge of human and animal movement to learn reusable locomotion




arXiv:2203.17138v1 [cs.RO] 31 Mar 2022
                                         skills for real legged robots. Our approach builds upon previous work on imitating human or dog
                                         Motion Capture (MoCap) data to learn a movement skill module. Once learned, this skill module can
                                         be reused for complex downstream tasks. Importantly, due to the prior imposed by the MoCap data,
                                         our approach does not require extensive reward engineering to produce sensible and natural looking
                                         behavior at the time of reuse. This makes it easy to create well-regularized, task-oriented controllers
                                         that are suitable for deployment on real robots. We demonstrate how our skill module can be used for
                                         imitation, and train controllable walking and ball dribbling policies for both the ANYmal quadruped
                                         and OP3 humanoid. These policies are then deployed on hardware via zero-shot simulation-to-reality
                                         transfer. Accompanying videos are available at https://bit.ly/robot-npmp.


                                         Introduction                                                     used for gait discovery with less manual engineer-
                                                                                                          ing than modular approaches [3, 4, 5]. However,
                                         Animals and humans are masters at using their                    planning dynamic gaits with discrete contacts is a
                                         legs to reach even the most remote places on                     hard optimization problem, and more advanced
                                         earth, escape predators, chase prey, play sports,                formulations quickly become too slow for real-
                                         or dance. Inspired by the versatility and efficiency             time applications. Performance is also limited by
                                         of animal and human locomotion, research into                    the capabilities of the tracking controller.
                                         legged robots dates back multiple decades. Never-
                                         theless, legged robots continue to fall short of the                Partially in response to these limitations, there
                                         agile and flexible motions displayed by animals                  has been growing interest in learning-based meth-
                                         and humans. And while this can, in part, be ex-                  ods. These methods can amortize the cost of
                                         plained by hardware limitations, current control                 complex optimization strategies at training time
                                         systems are also limited in their ability to produce             into neural-network (and other) controllers that
                                         a wide range of useful and agile behaviors.                      are cheap to evaluate during deployment, and
                                                                                                          they can find flexible solutions that generalize
                                            Many existing locomotion controllers employ                   to novel situations. A number of studies in sim-
                                         modular designs in which multiple hand-tuned                     ulation have demonstrated how Reinforcement
                                         control modules interact [1, 2]. Such approaches                 Learning (RL) techniques can be deployed to
                                         are typically task specific and require significant              generate complex movement strategies includ-
                                         engineering effort. Their reliance on models of                  ing perception-action coupling and object inter-
                                         limited accuracy or simplifying assumptions can                  action [6, 7, 8, 9]. Since learning directly on
                                         restrict the modules to regions of the state space               the hardware raises concerns related to data ef-
                                         where these approximations are valid, thus con-                  ficiency and safety (e.g. [10, 11, 12]), the ma-
                                         straining the pose or movement of the robot.                     jority of works with real robots have focused
                                            Trajectory optimization, e.g. combining a mo-                 on approaches that learn locomotion skills in
                                         tion planner and a tracking controller, can be                   simulation, and then transfer the resulting con-


                                         ∗ Corresponding author: sbohez@deepmind.com
                                         † Currently at Meta Reality Labs, work done while at DeepMind.

## Page 2

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



trollers to the hardware [13, 14, 15, 16]. Exam-             larization strategies when training task-oriented
ples include the traversal of rough terrain with a           controllers and constitutes a general strategy for
quadruped [17, 18] and robust walking and stair              learning useful and functional robot skills.
climbing with a biped [19, 20, 21]. With a suffi-
                                                                Our work is inspired by ideas developed in
ciently accurate simulation model (for instance
                                                             the literature on character animation where hu-
via learned actuator models [13]) and policies
                                                             man and animal Motion Capture (MoCap) data
that are robust to or can adapt to distribution
                                                             has been used extensively to enable controllable
shift (e.g. due to the use of randomized simula-
                                                             behaviors with smooth transitions between dif-
tion models [22, 23, 24, 25]) successful transfer
                                                             ferent movements, both via kinematic anima-
can be achieved even without further optimiza-
                                                             tion [31, 32] and via controllers used in phys-
tion during deployment (but see, for instance,
                                                             ical simulation models [7, 33, 34, 35]. Go-
[26, 27]).
                                                             ing a step further, previous works such as [36]
   However, generating movements that are both               or [37, 38, 39] have investigated strategies to
functional and safe for hardware deployment re-              use MoCap data as a general purpose prior to
mains a major challenge. Locomotion strategies               constrain movements of downstream RL tasks, in-
obtained with RL are often idiosyncratic and un-             cluding complex whole body control and object
natural looking, and may exhibit, for instance,              interaction [8, 9].
high torques and jerk (see e.g. [6, 28]), thus
                                                                We extend previous work on Neural Probabilis-
leading to rapid wear and tear or catastrophic
                                                             tic Motor Primitives (NPMP) [37, 39] to develop
hardware failures. Moreover, they are not energy
                                                             a general purpose movement skill module for
efficient, and may thus rapidly drain a robot’s
                                                             legged robots. Like [40] and [26], we use Mo-
battery and reduce its autonomy.
                                                             Cap to create controllers for real robots. However,
   Previous studies have therefore devoted signifi-          whereas previous work focused on reproducing
cant effort to developing suitable objective func-           individual movement trajectories from the data
tions and regularization strategies, often through           on a robot, we train multi-purpose skill modules
cost terms that encourage or discourage particu-             which capture general properties of the MoCap
lar behavioral features [13, 19, 14]. While such             data. These modules can help to learn or ex-
strategies can be effective, they often require ex-          ecute new tasks more efficiently, and they can
tensive manual tuning. Constrained [28] or multi-            also be used to impose constraints on the final
objective [29] optimization techniques make it               solution. Concurrent work [41] has similarly con-
easier to trade-off different objectives, but they           sidered MoCap data to regularize behavior in
still require a good understanding of the relevant           downstream tasks, but learns the task directly
objectives. A partial remedy is to take inspiration          with an additional adverserial objective instead
from central pattern generators and restrict the             of explicitly training a skill module via imitation
action space of the controller to well-behaved pe-           first.
riodic foot trajectories [17, 30]. However, such
                                                                To show the generality of our approach we
approaches restrict the flexibility and diversity of
                                                             create movement skill modules for two very dif-
the learned motions.
                                                             ferent legged robots: ANYmal B300 [42], a large
  In this work, we introduce a novel approach                quadruped, and OP3 [43], a small humanoid. We
to learn a diverse set of reusable motor skills for          apply the skill modules to several different down-
legged robots based on natural human and ani-                stream tasks and demonstrate how the same mod-
mal movements. The learned skills are versatile so           ule can serve as an inductive bias that encourages
that they can be used for a variety of different lo-         functional and natural looking behavior in differ-
comotion tasks, and they are robust such that they           ent contexts. We train the skill modules entirely
can be transferred to the real robot while main-             in simulation but demonstrate that they can be
taining the desired smooth and natural looking               transferred successfully to the real robots.
motion styles. Our approach alleviates the need
for carefully designed learning objectives or regu-


                                                                                                              2

## Page 3

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




Figure 1 | Our approach consists of four stages: 1) First, we retarget human or dog MoCap data to the
ANYmal or OP3 robots. 2) Next, we train a policy to imitate the reference trajectories in simulation.
This policy has a hierarchical structure in which a tracking policy encodes the desired reference
trajectory into a latent action that subsequentially instructs a proprioception-conditioned low-level
controller. 3) We can now reuse the low-level controller by training a new task policy to output
latent actions to instruct the low-level controller whose parameters are kept fixed. This enables us to
solve challenging tasks such as ball dribbling. 4) Finally, we transfer our resulting controllers from
simulation to real hardware in zero-shot fashion. This is realized by the use of accurate simulation
models as well as dynamics and domain randomization in simulation.


Method Overview                                             ing the current proprioceptive state of the robot
                                                            into account. Both components are trained to-
An overview of our approach is shown in Figure 1.           gether end-to-end, and the low-level controller
First, we retarget the MoCap clips to the respec-           can subsequently be used as a skill module for
tive robot body. For ANYmal we rely on a dataset            downstream tasks by training a task-specific pol-
of dog MoCap of mostly walking and turning be-              icy to select actions directly in the latent skill
haviors [33]; for the OP3 we use a subset of the            space. To ensure that the latent skill space is well-
clips from the CMU dataset [44]. In the second              formed and thus facilitates re-use of the skills, we
step, we train a universal goal-conditioned policy          train the imitation policy as an information bot-
to imitate different MoCap clips. This policy con-          tleneck architecture and regularize the induced
sists of an encoder and a decoder network. The              distribution over latent action sequences by pe-
encoder learns to map a sequence of future refer-           nalizing the divergence to a Gaussian Order 1
ence trajectory frames onto a skill embedding in            Autoregressive (AR(1)) prior [37, 45].
a latent skill space that represents desired future
movements relative to the current pose. The de-               The result is a general imitation policy that
coder, or low-level controller, learns to map this          can reproduce a large number of different motion
skill embedding to joint actuator commands that             capture trajectories. Using the decoder as a skill
achieve the desired future reference poses tak-             module then restricts the search space of all pos-


                                                                                                               3

## Page 4

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



sible behaviors to a smaller but diverse subset of            3. We provide an extensive experimental eval-
mostly natural looking and functional ones. This                 uation, including both a humanoid and a
allows more focused exploration for compatible                   quadruped platform and multiple movement
downstream tasks and prevents undesirable solu-                  tasks. The experiments confirm the effec-
tions. Finally, the decoder network together with                tiveness of our approach and highlight that
the prior can be seen as a policy that randomly                  the skill modules produce naturalistic and
generates human-like (or dog-like) movements,                    functional movements in interesting down-
i.e. a generative model of diverse human- or dog-                stream tasks and can effectively transfer to
like behaviors [46, 45].                                         real robots.
   We train both the skill module and the task spe-
cific policy entirely in simulation but enable the          Results
controller to rapidly adapt to the robot hardware
during deployment. Similar to [17, 18, 47] we               We train two separate movement skill modules
train a history-conditional controller (parameter-          following the approach explained in Figure 1 for
ized with a recurrent network) and randomize                two different robot platforms: (1) the ANYmal
various simulation properties during both the im-           quadruped, based on dog MoCap data, (2) the
itation and reuse phases. To increase robustness,           OP3 humanoid, using human MoCap data. We
we apply additional perturbations and add other             then use these skill modules to solve several differ-
task-relevant variations to the environment, such           ent tasks in simulation and transfer the resulting
as procedurally generated terrain. We evaluate              controllers to real robots. Figure 2 shows some
the skill modules on zero-shot trajectory imitation         of the highlights of our results. Video A1 shows a
and two types of downstream tasks: controllable             summary of the approach and results. Below we
walking and ball dribbling. We evaluate our con-            discuss individual results in more detail. We fo-
trollers both in simulation and on hardware. Over-          cus our real-world analyses on the ANYmal robot,
all, our results suggest that the skill modules de-         which suffers less from the simulation-to-reality
rived from MoCap data of humans or animals are              transfer gap due to its well-engineered design and
a practical component of a general purpose solu-            which therefore allows for more reliable zero-shot
tion strategy for locomotion and whole-body con-            evaluation [13]. The OP3 humanoid is a much
trol problems for high-dimensional robots. They             more low-cost robot which results in a number of
can provide an alternative to conventional regu-            properties that complicate simulation-to-reality
larization and shaping strategies, and as reusable          transfer such as backlash and increased sensitiv-
components with learned interfaces that can be              ity to battery charge and health [27]. For OP3 we
adapted to a broad range of different, naturalistic         therefore focus our analysis on results from a re-
target motions, they can be employed as compo-              alistic simulation to demonstrate that our method
nents of non-standard control hierarchies.                  produces functional movements for robots with
                                                            very different morphologies and other proper-
                                                            ties. We also show that the resulting behavior can
Contributions
                                                            transfer to the real robot but do not provide a
The contributions of our work can be summarized             complete analysis.
as follows:
                                                            Motion Imitation
 1. We showcase human and animal locomotion
    as a suitable prior to control legged robots.           First, we examine how well the skill modules imi-
 2. We develop an approach for training skill               tate specific trajectories. To this end, we use the
    modules in simulation which can subse-                  full goal-conditioned imitation policy including
    quently be transferred to real robots. The              encoder and decoder (skill module). We sequen-
    skill modules enable learning of downstream             tially encode snippets of MoCap trajectories into
    tasks with minimal additional task specific                 1 Accompanying videos are available at https://bit.
    regularization during training.                         ly/robot-npmp.


                                                                                                                 4

## Page 5

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




Figure 2 | Result highlights. (A) Imitation of dog MoCap by ANYmal. The top row shows a visualization
of the original reference, the middle row imitation in simulation and the bottom row imitation in
reality. (B) Top-down view of ANYmal following a slalom trajectory using a trajectory-following
controller on top of a controllable-walking policy. The color gradient (light to dark) indicates position
over time. Arrows indicate the target velocity of the blended keyframes. The figure highlights the
accuracy and consistency with which the policy follows the instructions. An obstacle (right-hand
side of the figure) is introduced during the trial. This forces the controller to locally deviate from
the instructed trajectory but it recovers within a half-turn. (C) Reusing the low-level controllers for
controllable walking on hilly terrain with ANYmal as well as dribbling with OP3 (D) and ANYmal (E)
in simulation and real, respectively.

                                                                                                             5

## Page 6

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



A                                                                          B
                                                                                                 0.25
              0.0                                                                                                                                 real
                                                                                                 0.20                                             reference
                                                                                                                                                  sim
             − 0.5                                                                               0.15




                                                                             Feet height (m )
                                                                                                 0.10


    Y (m )
             − 1.0
                                                                                                 0.05

                                                                                                 0.00
             − 1.5
                                                                                                − 0.05
                     real
                     reference                                                                  − 0.10
             − 2.0
                     sim
                                                                                                − 0.15
                      −1           0            1        2          3                                    0   5     10        15       20     25               30
                                           X (m )                                                                         Tim e (s)



Figure 3 | Zero-shot imitation on ANYmal. (A) Top-down view of the path traversed by the base of the
robot while following a MoCap reference clip, in simulation and reality. Color darkness is proportional
to time. (B) Comparison of the height of the left-front foot over time for the MoCap reference, the
simulated robot and the real robot.


latent commands for the skill modules. As ex-                              feasible approximation to a purely kinematic ref-
plained above, each of these latent commands                               erence trajectory (e.g. slight difference in actual
effectively describes the desired change in the                            vs. expected contact point). Overall, our results
robot pose. The latent commands are then exe-                              bear similarity to [48] but with the important dif-
cuted by the skill module which acts as a feedback                         ference that we do not train separate controllers
controller and generates the corresponding joint-                          for each individual MoCap clip but a single con-
level commands that produce the desired change                             troller that can imitate a wide range of different
in pose as closely as possible.                                            movements2 .
   We first test zero-shot imitation in simulation.
Videos B and C show results for ANYmal and                                 Skill Reuse
OP3 respectively. The skill modules allow the
simulated robots to faithfully track the occasion-                         We verify whether the skill module can produce
ally rather rapid and agile dog and human move-                            naturalistic and functional robot behavior in a
ments. We then test whether zero-shot imitation                            sufficiently general fashion to solve different loco-
of dog MoCap trajectories is also feasible with                            motion tasks. We consider a controllable walking
the real ANYmal robot. As Video D demonstrates,                            task for both robots, as well as a ball dribbling
the dog movements are faithfully imitated by the                           task. While the former requires general locomo-
robot. Figure 2A shows a number of correspond-                             tion behavior including agile and rapid turns, the
ing keyframes from the reference trajectory, imi-                          latter tests specific goal directed leg movements
tation in simulation and imitation on hardware                             and object interaction.
respectively, indicating the close correspondence
with the reference and between simulation and
                                                                           Controllable Walking The controllable walk-
reality.
                                                                           ing task requires the robot to turn and walk in
   A quantitative analysis of the imitation per-                           different directions following directional velocity
formance on ANYmal both in simulation and on                               commands (forward, lateral and yaw rate) pro-
hardware is provided in Figure 3. The robot’s                              vided in egocentric coordinates. The single-term
spatial base movement and the height of the feet                           task reward penalizes the difference between the
relative to the ground, closely follow the tracked                         commanded and achieved velocity but provides
trajectory. We observe a maximum base position                             no further regularization for the gait or other
deviation of 0.23m over a trajectory of 30m both                           properties of the movement itself. To provide
in simulation and on hardware. There is an ap-
                                                                                                2 In contrast to [48] we also did not find it necessary
preciable gap in the foot height compared to the
                                                                           to perform additional adaptation on ANYmal beyond the
reference, which we attribute to the dynamically-                          implicit adaptation provided by a history-conditioned policy.



                                                                                                                                                              6

## Page 7

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




A




B




C




Figure 4 | Analysis of the controllable walking results. (A) Accuracy at which the ANYmal (left) and
OP3 (right) controllers follow commanded forward velocities in simulation and reality. For OP3, the
real-world success rate is also plotted. Commanded velocities are held fixed throughout each trial and
values shown are mean and standard error across all trials. (B) Contact patterns of the feet for both
the learned and the baseline walking controller on ANYmal as estimated on the real robot during
walking at fixed velocity. (C) Corresponding pitch, roll and height measures of the base. See main
text for discussion.




                                                                                                             7

## Page 8

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



some robustness to small obstacles for ANYmal               ties guided by the high-level controller, including
specifically, we use a procedurally generated ter-          tight turns and high reference velocities. Finally,
rain during training, as seen in Figure 2C.                 we also probe the policies’ robustness by plac-
                                                            ing an obstacle in the robot’s path. The policy is
   We evaluate the resulting policies in simula-
                                                            able to overcome small bumps and perturbations.
tion and on hardware. We test the policies for a
                                                            However, since the simulated training environ-
range of forward commands that are kept fixed
                                                            ment only contains smooth terrain variations, the
during each trial. In the hardware experiments,
                                                            controller does not learn a foot-trapping reflex,
a single trial ends when the robot reaches the
                                                            and it therefore fails to move when the obstacles
border of the available space (as detected via a
                                                            cause one of the feet to get stuck, though it does
MoCap system) or when it falls over. See Video E
                                                            maintain its balance. In Figure 4B we visualize
for an example on OP3. Figure 4A shows the ve-
                                                            the gait pattern that is produced by our policy
locity tracking accuracy for ANYMal and OP3 in
                                                            deployed on ANYmal and compare it to a baseline
response to different commanded forward veloci-
                                                            classical controller [1] based on Model Predictive
ties both in simulation and on hardware. Overall
                                                            Control (MPC) that is configured to produce a
the policies track reasonably accurately over a
                                                            similar dynamic walking gait. Figure 4C also vi-
large range of velocity commands for both OP3
                                                            sualizes the roll, pitch and height of the base for
and ANYmal. Deviations at very slow speeds are
                                                            the respective controllers. While they both realize
expected as maintaining balance is more challeng-
                                                            a walking gait, the base tends to sway significantly
ing. Deviations at high speeds can partially be
                                                            more with the learned policy than with the clas-
explained by limitations of the MoCap datasets,
                                                            sical controller, which has an explicit objective to
which have comparatively few high-speed run-
                                                            keep the base steady. This illustrates that there is
ning clips. We also observe that the policies are
                                                            no strict need for the base of a quadruped robot
slightly slower on hardware than in simulation
                                                            to be kept steady to generate stable locomotion,
due to the simulation-to-reality gap, which is
                                                            and this also reflects some of the characteristics
larger for OP3. For the latter we also show the
                                                            of quadruped locomotion in animals.
success rate of the trials in real, indicating how
many trials the robot finished succesfully without
prematurely falling over. For OP3 in simulation             Ball Dribbling To assess whether the same skill
and ANYmal overall the success rate is 100% over            module that generates good locomotion behav-
the tested velocities.                                      ior can also produce precise, goal directed move-
                                                            ments with individual limbs and object interac-
   We further test the policies’ ability to follow          tion, we train policies to dribble a ball to a shifting
velocity commands from a human user with a                  target position. Details of the task are provided
joystick. Results can be seen in Videos F and G.            in Materials and Methods. In short, the robot
Overall ANYmal is very responsive to user com-              perceives both the ball and target positions in
mands and can rapidly accelerate, decelerate and            egocentric coordinates. During training we ran-
turn. Although the movement quality on the real             domly change the target position. The policy is
OP3 is generally good, it shows occasional insta-           trained with a simple reward based on the dis-
bilities and is less responsive and more sensitive          tance between the ball and the target, without
to rapid changes in the user’s control input, pre-          any task-specific regularization.
sumably due to unmodelled system properties or
other limitations of the underlying control stack.            We evaluate the learned dribble policy for both
For ANYmal we also implemented a simple feed-               robots in simulation and on the real ANYmal
back controller that provides velocity commands             robot. Results for ANYmal are shown in Figure 5
to our trained policy to keep the robot on a desig-         and in Videos I and J. As Figure 5 demonstrates,
nated trajectory around several cones. The results          the learned policy for ANYmal moves the ball to
are shown in Figure 2B and Video H. Using our               the shifting target with a high accuracy not just in
approach, ANYmal can reliably and accurately                simulation but also on the real robot. The robot
follow the trajectory and at the requested veloci-          has learned to use its legs to interact with the
                                                            ball in a goal-directed precise fashion, and this


                                                                                                                 8

## Page 9

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




Figure 5 | ANYmal dribbling a ball. (A) A series of keyframes that illustrate the dribbling controller
using all of its legs to interact with the ball. (B) Two views of a 3D plot of the top-down trajectory
followed by the dribbling controller both in simulation (green) and on the real robot (orange). Blue
markers show the position of the target over time. The vertical axis represents time. Both the orange
and the green trace closely follow the target positions. Note that the targets are moved after fixed
time intervals and the robot sometimes has to wait for the next target to appear.


behavior transfers well to the hardware. Inter-                 Overall, these results demonstrate that the
estingly, the agent has learned to control the ball          same skill module that produces agile and dy-
with both its front and hind legs. This result is            namic locomotion can also be used to produce
especially remarkable since minimal effort was               precise goal directed movements with individual
made to identify and randomize ball and ground               limbs, for tasks that are semantically quite differ-
properties for accurate sim-to-real transfer. We             ent from the set of behaviors seen in the MoCap
observe a small number of situations where the               dataset which consist mostly of walking and turn-
real robot seemingly loses control of the ball. An           ing.
analysis of the corresponding data reveals that
these are not necessarily failures of the controller
but can be explained by a failure of the MoCap               Analysis of Skill Space
system to track the ball, presumably due to oc-
clusion. Video K shows OP3 dribbling in simu-                The nature of the skill space determines the ef-
lation. The policy successfully navigates to the             fectiveness of the skill module both in terms of
ball and has even learned to carefully positions             the quality of the movements it produces and the
itself relative to the ball before kicking it in the         ease with which it can be applied to downstream
appropriate direction. A challenge in testing this           tasks. As explained in Materials and Methods
policy on hardware is the difficulty in tracking an          (Equation (5) and (6)) regularization towards
appropriately-sized ball with MoCap, which re-               an AR(1) prior on the latent actions is applied
sulted in very noisy position estimates and erratic          both during training and reuse, controlled by a
behavior from the policy.                                    coefficient 𝛽 . This prior encourages the latent
                                                             commands to change more slowly over time.


                                                                                                               9

## Page 10

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



      A                                                                         B
                               Im it at ion regularisat ion coefficient                  Reuse regularisat ion coefficient
                    400                                                                                                                 10 1



                    350
                                                                                                                                        10 0

                    300


                                                                                                                                        10 − 1



       Energy use
                    250



                    200
                                                                                                                                        10 − 2


                    150

                                                                                                                                        10 − 3
                    100



                     50                                                                                                                 10 − 4
                      0.0      0.5    1.0    1.5      2.0     2.5   3.0   3.5   0.0     0.5   1.0    1.5      2.0     2.5   3.0   3.5
                                            Velocit y error                                         Velocit y error


Figure 6 | Multi-objective plots showing the effect of the KL regularization strength on velocity error
and energy use (estimated by the sum of squared currents) for the controllable walking task for
ANYmal, evaluated on procedural terrain in simulation. The color signifies the strength of the KL
regularization, in (A) while learning the skill module via imitation, in (B) while learning the reuse
controllable walking itself. Black corresponds to 𝛽 = 0. Note that both plots show the same data
points, but indicate regularization strength in different phases.


   We vary 𝛽 for both phases of training and mea-                                   policy has learned to imitate the MoCap trajecto-
sure both task performance (velocity error) and                                     ries. A schedule on 𝛽 proves to be very effective
efficiency (energy use) during the controllable                                     in maximizing regularization while retaining suc-
walking task for ANYmal in simulation. Figure 6                                     cessful imitation. Learning then occurs in two
shows the trade-off between these two objec-                                        stages: first the policy learns to effectively imitate
tives for different values of 𝛽 as applied during                                   the reference trajectories, and subsequently the
skill module training (6A), and during reuse it-                                    regularization encourages the latent commands
self (6B). In both cases we plot the mean sum of                                    to follow the prior and change more slowly over
squared currents to approximate energy use, and                                     time. Figure 7 shows the learning curves for vari-
mean squared velocity error to indicate task per-                                   ous combinations of domain randomization, reg-
formance on the controllable walking task. Note                                     ularization strength and schedule. For very high
that we use different values for 𝛽 during the imita-                                regularization strengths ( 𝛽 = 0.3) we see a small
tion and reuse phases, and that the regularization                                  performance drop during imitation compared to
strength in either has a different effect on energy-                                minimal regularization, but still significantly in-
error trade-off.                                                                    creased performance during reuse, as shown in
                                                                                    Figure 6A. Without a schedule, learning with such
   We find that the regularization strength 𝛽 dur-
                                                                                    a high regularization strength fails, even without
ing the imitation training phase is crucial for pre-
                                                                                    domain randomization. Finally, we only pay a
serving the style and smoothness of locomotion
                                                                                    small penalty for training with domain random-
in the reuse phase. Little to no regularization
                                                                                    ization compared to without.
generally leads to poor reuse and the higher 𝛽 ,
the closer one gets to the Pareto front of solu-                                       To retain the stylistic qualities of the MoCap
tions. There is a cut-off point after which increas-                                motions, we employ the same Kullback–Leibler
ing 𝛽 will prevent successful imitation and sub-                                    (KL) regularization towards the prior during
sequent reuse. In this case information cannot                                      reuse. Figure 6B shows that the regularization
flow from the encoder to the decoder before the                                     strength during reuse now directly controls the



                                                                                                                                                 10

## Page 11

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



                                                             The same methodology achieved good results for
                                                             both a biped and a quadruped, suggesting that it
                                                             should be easily adaptable to other platforms.
                                                                The skill module simplifies task design in two
                                                             ways: firstly it constrains robot’s movements for
                                                             a given task to the manifold of naturalistic move-
                                                             ments for the respective body, thus alleviating the
                                                             need for the often complex reward shaping strate-
                                                             gies required by most prior works. This avoids
                                                             the potentially complex interplay between behav-
                                                             ior shaping reward terms and task reward; we
Figure 7 | Training curves for the ANYmal robot
                                                             only need to tune the strength of the regulariza-
on the imitation task showing the effect on con-
                                                             tion towards the prior. During imitation, regular-
vergence of domain randomization and various
                                                             ization should be maximized without significant
regularization settings.
                                                             impact on the imitation performance, while dur-
                                                             ing reuse the regularization strength controls the
trade-off between energy use and velocity error.             trade-off between optimizing the downstream
A stronger regularization forces the high-level              task and preserving naturalness. Empirically we
policy’s latent actions to change more slowly over           find this easy to tune and we used the same coef-
time, meaning that it cannot respond as quickly              ficients across robot platforms and downstream
to changes in commanded velocity or match the                tasks. Secondly, the skill module simplifies the
instantaneous target velocity exactly. On the up-            design of high-level tasks. The default behavior
side, higher regularization results in behaviors             of the low-level controller induces more natural
that stay closer to the MoCap motions, are hence             and effective exploration (Video L). This reduces
smoother and draw less current. If the regular-              the need for task-specific shaping, for instance in
ization is too high however, the robot will stop             the dribbling task.
responding to the commands altogether. In the                  All in all, the skill module demonstrates how
results reported we use 𝛽 = 0.3 during MoCap im-             learned low-level controllers provide interfaces
itation and 𝛽 = 0.01 when training downstream                that can be more flexible than, for instance, more
tasks.                                                       conventional MPC controllers which have been
                                                             used as the starting point in successful simulation-
                                                             to-real locomotion approaches [49, 50, 51]. Our
Discussion                                                   skill module provides access both to regular gaits,
                                                             but also to more non-standard, asymmetric, and
Our approach for learning and transferring skill             goal directed whole-body movements.
modules allowed both a quadruped and a biped
to perform various tasks with dynamic, natu-
ral looking motion styles derived from MoCap                 Limitations
data. These tasks included controllable locomo-
tion, motion imitation and ball dribbling. The               While we believe that our controllers generate
skill modules could be deployed to solve several             more natural looking behavior than existing ones,
quite different tasks (including object interac-             the concept of “natural looking behavior” is, of
tion), while also being able to imitate motion clips         course, subjective; we encourage readers to judge
accurately. This demonstrates that they capture              for themselves and watch the accompanying
the data effectively while still enabling generaliza-        videos. Furthermore, there is also no guarantee
tion towards new tasks. Similar controllers, e.g.            that movements derived from a biological body
for walking, have been learned before [13] but               would be optimal for a particular robot platform
with qualitatively different looking motion styles           according to criteria such as energy efficiency or
and a need for more task specific reward tuning.             minimization of wear and tear. Nevertheless, ex-


                                                                                                              11

## Page 12

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



perimentally we found that our approach led to               Future Work
smooth movements, that qualitatively were well-
regularized and functional, and performed well               In future work, we want to extend our datasets
on the hardware.                                             with a larger variety of behaviors and further
                                                             explore the range of downstream tasks that the
  MoCap recordings can of course only aid con-               skill module enables. It should be possible to
troller learning for platforms for which suitable            merge and grow datasets over time with record-
data is available, taking both morphology and                ings that target behaviors that the skill modules
dynamic feasibility into account. Still, many plat-          struggle with. Datasets could also be enriched
forms are modeled after animals and can thus                 with other sources than MoCap such as trajectory
benefit from our approach. Furthermore, our re-              optimization over procedural terrains [52, 53].
sults on two different robots demonstrate that               In particular it will be interesting to explore tasks
even a loose similarity allows for flexible data             that include more dynamic movements and ob-
usage without excessive effort during retarget-              stacle traversal, or advanced object interaction
ing. There are limits to how much the desired                [8, 9]. Hierarchical controllers like in this work
downstream behaviors can differ from the data                could also be particularly suitable for enabling
and collecting additional MoCap data to fill in the          more efficient learning of perceptive policies as
gaps can be time consuming and costly. However,              has already been shown in simulation [8].
our skill modules were constructed using datasets
that were relatively small in size and diversity, but           More broadly we expect that easy-to-use but
nevertheless enabled a diverse set of movements              flexible representations of movement related prior
and reuse scenarios.                                         knowledge (including from demonstrations) will
                                                             play an important role in future training pipelines
  We argue that our method does not require                  for legged robots, especially as the field moves its
extensive effort in designing reward and regular-            focus from core movement skills towards more
ization strategies in the reuse phase, as we can use         complex, higher-level and goal-oriented whole-
simple rewards and only need to tune the strength            body control.
of the regularization towards the prior. During
the imitation phase we do have to take care when
tuning the reward (involving several terms and               Materials and Methods
coefficients, see Supplementary Materials) and
regularization (KL schedule) strategies. The ef-             Preliminaries
fort of this additional phase is, however, easily
                                                             We use RL to train our controllers. Each
amortized when targeting multiple downstream
                                                             task is defined as a discrete time Partially Ob-
tasks, which would otherwise require dedicated
                                                             served MDP (POMDP) represented by the tuple
tuning.
                                                             (𝑆, 𝑂, 𝐴, 𝑃, 𝑃𝑂 , 𝑟, 𝑝0 , 𝛾 ). Here 𝑆, 𝑂, and 𝐴 denote
   Our results on hardware differ in quality be-             the state, action and observation spaces; 𝑝0 , 𝑃
tween ANYmal and OP3. This is primarily due                  and 𝑃𝑂 denote the initial state, state transition
to a difference in the quality of simulation-to-             and observation probability distributions; 𝑟 is the
real transfer which is significantly easier for the          reward function; and 𝛾 a discount parameter. Our
well-engineered and more faithfully-simulated                goal is to learn a policy conditioned on a history
ANYmal robot. Several approaches, e.g. for fine              of observations 𝜋 ( 𝑎𝑡 | 𝑜 ≤𝑡 ) that maximizes the ex-
tuning or adaptation during deployment [27, 26],             pected discounted reward
could naturally be combined with the proposed                                                              !
                                                                                                   ∞
skill module to achieve even better results for                                                   ∑︁
more challenging platforms like OP3. The ques-                           𝜋∗ = arg max 𝔼𝜏 ( 𝜋)        𝛾 𝑡 𝑟𝑡 ,   (1)
                                                                                    𝜋
                                                                                                   𝑡 =0
tion of improving simulation-to-real transfer is,
however, outside the scope of this work.                     where 𝜏 ( 𝜋) denotes the distribution over trajec-
                                                             tories induced by policy 𝜋. The imitation stage
                                                             constitutes a multi-objective problem and we use


                                                                                                                12

## Page 13

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



the approach of [29] to optimize a finite set of 𝐾           added perturbations to the robots using random
reward functions 𝑟𝑘 simultaneously.                          forces applied to the torso, and we added noise
                                                             and delays to the simulated sensor readings. A
                                                             full list of randomization and noise settings for
Simulation                                                   both platforms is provided in the Supplementary
We use MuJoCo [54] for rigid body simulation                 Materials.
of both robot platforms and dm_control [55]
to provide the RL environment logic. We create
accurate MuJoCo models of the robots building                Motion Capture Imitation
on existing URDF models of ANYmal and OP3.
                                                             Motion Capture Data For ANYmal, we use the
   A key element of successful simulation-to-                dog MoCap dataset from [33] and a similar point-
reality transfer for locomotion is accurate mod-             cloud retargeting procedure as [48, 58]. The data
eling of the actuator dynamics [14, 13]. Similar             consists of unstructured behavior and contains
to [13, 56], we train an actuator network that               walking, running, turning and jumping among
models the complexities of the Series Elastic Ac-            others. Due to the symmetries of the robot, we
tuators (SEAs) used in ANYmal, but we split the              can augment the data by mirroring the refer-
model into an analytical part that models the top-           ence motions left-to-right and / or front-to-back,
level PID control and a learned low-level part that          which allows e.g. ANYmal to walk backwards as
models the torque transfer function. The former              no backwards walking is otherwise present in
allows us to change PID gains or even control                the dataset. In total we train on roughly 2.5
mode without retraining the actuator model. Be-              hours of reference motion. For OP3, we start
sides joint torque, the model also predicts current          from roughly 1.5 hours of walking and running
draw, which allows us to estimate and optimize               trajectories from [37] that have already been re-
the efficiency of our controllers in simulation. See         targeted to the CMUHumanoid model from the
Supplementary Materials for more details. OP3                dm_control [55] environment and adapt it to
has arguably simpler, high-gear servo actuators              the model of the robot. This involved accounting
which can be modeled sufficiently accurately by              for the lack of degrees of freedom in OP3’s torso.
MuJoCo’s built-in actuators after system identifi-
                                                                See Supplementary Materials for more details.
cation.
   We control the ANYmal and OP3 at 50 and
33Hz, respectively. For both platforms the control
                                                             Task Definition In the imitation task, the goal
inputs are joint target positions that are tracked
                                                             is to train a universal goal-conditioned policy that
by a PD controller. We center the actions around
                                                             can imitate the complete dataset of reference mo-
the stable standing pose but use no additional
                                                             tions. We largely follow the procedure in [39]:
action filtering, clipping or scaling. For ANYmal
                                                             at the start of each episode, a random reference
specifically, we use delayed first-order hold inter-
                                                             MoCap clip is sampled such that there is an ap-
polation at 400Hz (in accordance with the main
                                                             proximately uniform distribution over velocities,
control stack) for the setpoint [57]. While this in-
                                                             to prevent overfitting to either extreme of the
troduces an additional delay between sensing and
                                                             velocity range. Subsequently, the initial state is
acting, it avoids exciting internal drive dynamics
                                                             sampled uniformly from the clip frames exclud-
and increases the efficiency of the controller.
                                                             ing the last 15. At every time step, reward terms
   To further bridge the simulation-to-reality gap,          are computed that compare the current state 𝑠𝑡
we employed dynamics/domain randomization                    with the corresponding state in the reference tra-
techniques [22, 23, 24, 25]. We varied both kine-            jectory 𝑠𝑡ref . For ANYmal we add an additional re-
matic and dynamic properties of the model: the               ward term that minimizes the actuators’ current
friction at the foot contacts; body masses and               draw, which we found helpful to further suppress
center-of-mass locations; and the joint positions,           higher-frequency excitations. See Supplementary
offsets, damping and friction losses. We also                Materials for more details.


                                                                                                              13

## Page 14

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



   The episode terminates either when all refer-                     As the decoder will be reused and deployed on
ence frames have been exhausted or when the                       hardware, it only observes noisy, raw sensor read-
robot’s pose deviates too much from the reference                 ings: the joint positions and position setpoints,
frame according to the following metric:                          angular velocity, linear acceleration and roll &
        1 ∑︁             1    1 ∑︁                 1              pitch estimates from the IMU. It also receives
  𝛿=           p𝑖 − pref   +            𝑞 𝑗 − 𝑞ref
                                                     ,            a latent command 𝑧𝑡 from the encoder which
     3|B| 𝑖 ∈B        𝑖
                         1   |J | 𝑗 ∈ J         𝑗
                                                   1
                                                                  instructs the movement to execute. Given just
                                                (2)
                                                                  instantaneous observations, however, the envi-
where p𝑖 are the position vectors of all the bodies
                                                                  ronment state would be partially observed. We
with indices B ⊂ ℕ and 𝑞 𝑗 are the joint positions
                                                                  enable the low-level decoder to infer more of the
with indices J ⊂ ℕ. Episodes terminate when
                                                                  state by adding memory in the form of an Long
𝛿 > 𝜂, with 𝜂 = 0.3.
                                                                  Short-Term Memory (LSTM) [59] layer. This has
                                                                  the additional benefit that the decoder can learn
Architecture Our skill modules are based on                       to identify and implicitly adapt to the different dy-
the NPMP framework [37, 39] and transfer skills                   namics variations mentioned in Simulation. Pro-
by learning a two-level encoder-decoder architec-                 viding memory to the low-level could cause it
ture of which only the encoder is replaced when                   to overfit to the latent command sequences seen
learning new tasks. Figure 8 shows an overview.                   during training, thus becoming overly or insuffi-
The high-level encoder policy 𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑥𝑡 ), is          ciently sensitive to the latent commands during
conditioned on context information 𝑥𝑡 and pro-                    reuse. To mitigate this, the decoder is split in
duces a stochastic latent command 𝑧𝑡 . The low-                   two branches after an initial input normalization
level latent command conditioned decoder policy                   layer that only receives the proprioception, as
𝜋LL ( 𝑎𝑡 | 𝑜 ≤𝑡 , 𝑧𝑡 ), subsequently produces the action          seen in Figure 8. The first branch contains two
𝑎𝑡 to be executed by the robot.                                   fully connected and one LSTM layer. The second
                                                                  branch takes the output of the first, concatenates
  The complete learning architecture consists                     it with the normalized proprioception and the
therefore of multiple networks: the encoder, the                  latent command and feeds it through two more
decoder, and a value function network. These net-                 fully-connected layers. Finally a linear combina-
works have access to different, potentially over-                 tion of the outputs of both branches is used to
lapping, sources of information, some of which                    produce the primitive action distribution as
are privileged and/or specific to the MoCap imi-
tation task.                                                        𝜋LL ( 𝑎𝑡 | 𝑜𝑡 , 𝑧𝑡 , ℎ𝑡−1 ) =
   The context information 𝑥𝑡 provided to the high-                       N ( 𝜇 LL ( 𝑜𝑡 , 𝑧𝑡 , ℎ𝑡−1 ) , ΣLL ( 𝑜𝑡 , 𝑧𝑡 , ℎ𝑡−1 )) . (4)
level encoder 𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑥𝑡 ) describes the refer-
ence motion clip to imitate, specifically the body                  Since the value function network is only used
positions and orientations at the subsequent 5                    for training in simulation, it can observe the full
future time steps, encoded relative to the current                simulation state, including true joint positions
pose of the robot3 .                                              and velocities, base orientation and twist, and
                                                                  egocentric feet positions. It also receives the
  The output of the encoder is parameterized as
                                                                  future reference frames, clip identity, and val-
  𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑥𝑡 ) =                                        ues of randomized simulation parameters. These
   N ( 𝜇 HL ( 𝑧𝑡−1 , 𝑥𝑡 ) + 𝛼 · 𝑧𝑡−1 , ΣHL ( 𝑧𝑡−1 , 𝑥𝑡 )) , (3)   features are concatenated and passed through a
                                                                  three-layer MLP to produce value estimates.
with 𝜇 HL and ΣHL the output of a two-layer Multi-
layer Perceptron (MLP) and 𝛼 the time constant of
the AR(1) prior. In this work we choose 𝛼 = 0.95.                 Training To train the MoCap imitation policy,
   3 For experiments with the real robots we use a MoCap
                                                                  we used MO-VMPO [29], a multi-objective variant
system to obtain the input to the reference encoder by track-
                                                                  of the VMPO algorithm [60]. MO-VMPO has been
ing the robot’s global pose and computing its difference to       shown to be effective at learning MoCap imitation
the reference trajectory.                                         for simulated humanoids [29]. The algorithm


                                                                                                                                  14

## Page 15

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




Figure 8 | Architecture of the different controller components. During imitation, we train the imitation
and low-level controller end-to-end. The imitation controller is a feed-forward network, while the
low-level controller consist of two branches: one with memory and one conditioned on the latent
command. During reuse we only train the reuse controller while keeping the low-level fixed. The
reuse controller takes in proprioceptive and task-specific observations and also contains memory. The
latent commands 𝑧 are regularized towards the AR(1) prior in both phases.


optimizes for 𝐾 rewards 𝑟𝑘 and balances their                the correlation with the previous time step. The
relative importance via corresponding constraint             KL divergence takes the following form:
parameters 𝑐𝑘 > 0. The value function network                            ∑︁
                                                                            KL 𝜋HL 𝑧𝑡 | 𝑧𝑡∗−1 , 𝑥𝑡 k 𝑝 𝑧𝑡 | 𝑧𝑡∗−1 ,
                                                                                                               
outputs separate value predictions 𝑉 ( 𝑠𝑡 ) 𝑘 for each        𝛽 𝔼𝑧∗ ∼𝜋HL
                                                                           𝑡
reward and is trained with the conventional 𝑛-                                                                (6)
step temporal difference loss. Since the full MO-            where 𝛽 > 0 is a scaling parameter. This regular-
VMPO objective is implicit, we report the sum of             ization can also be interpreted as an information
                      Í
the reward functions 𝑘𝐾=1 𝑟𝑘 in our results.                 bottleneck [62, 63] in which the prior 𝑝 ( 𝑧) func-
   We train the policy end-to-end, using the                 tions as the (unoptimized) variational distribution
re-parameterization trick to train the latent                [64, 65, 45]. Recall that this regularization to the
space and encoder, similar to a Variational Auto-            prior happens both during skill module learning
Encoder (VAE) [61]. The latent space Z ⊂ ℝ𝑑                  and during reuse.
should not only represent skills effectively, but
also have a structure that allows a new high-level           Downstream Tasks
policy to efficiently explore this space and learn to
transition between skills smoothly. Therefore, we            General Setup To reuse the low-level controller
minimize the KL divergence between the encoder               for downstream tasks, we replace the encoder
and some prior 𝑝 ( 𝑧) by adding it to the losses             trained during imitation with a new task-specific
of the policy optimization problem. To promote               high-level controller 𝜋  ˆHL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 ) that
temporally consistent behaviors, we use an AR(1)             acts and is trained directly in the latent command
prior                                                        space. The low-level policy’s parameters 𝜋LL are
                                                         kept fixed, effectively making it part of the high-
    𝑝 ( 𝑧𝑡 | 𝑧𝑡−1 ) = N 𝛼 · 𝑧𝑡−1 , 1 − 𝛼2 · I ,  (5)         level policy’s environment. As we will evaluate
                                                             these downstream tasks on hardware, the new
in which 𝛼 ∈ [0, 1) (which we set to 0.95) scales            high-level controllers can, like the low-level, only


                                                                                                                     15

## Page 16

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



observe raw, noisy sensor data 𝑜 ≤𝑡 , besides task-                   value of the prior parameter 𝛼 = 0.95. This for-
specific input 𝑦𝑡 . As shown in Figure 8, we use an                   mulation initializes 𝜋HL to match the prior but
input normalization layer followed by two fully                       still allows it to invert the filtering operation.
connected and an LSTM layer. The memory in the
high-level allows it to perform state estimation
and system identification, similar to the low-level.                  Controllable Walking The aim of this RL task
In each reuse task, we only have a single task-                       is to produce controllers that allow the robot to be
specific reward term and no longer any shaping                        steered with a joystick. Like previous work [13],
terms that influence the locomotion style. We use                     we achieve this by conditioning the controller
(single-objective) VMPO [60] to train the new                         on commands that specify the desired yaw rate,
high-level controllers.                                               forward and lateral velocities of the base of the
   During reuse the latent AR(1) prior is used                        robot. We sample target velocities in a range that
in two ways: initialization and regularization.                       roughly covers 99% of the velocities seen during
The regularization is the same as applied to the                      imitation and do not expect the low-level policy
encoder during skill module training (cf. Equa-                       to generalize beyond that. Samples follow a mem-
tion (6)) above). In addition, we found it ben-                       oryless random process such that the high-level
eficial for early exploration to match the initial                    does not learn to anticipate command changes.
temporal statistics of the latent actions to the                      This makes it feasible to use joystick commands
AR(1) prior. When using the skill module genera-                      during deployment. See Supplementary Materials
tively by sampling latent actions from the prior,                     for details.
we observe more “structured” behavior, where the                         The task-specific observations 𝑦𝑡 consist of the
robots tend to maintain balance and walk around                       three target velocities. Otherwise the observa-
randomly, in stark contrast to a Gaussian prior                       tions and general simulation setup are the same as
directly on the primitive actions. Video L shows                      during MoCap imitation, including the dynamics
an example on the ANYmal robot in simulation4 .                       variations (except we apply larger perturbations
We anticipate that this kind of behavior provides                     during reuse). We terminate episodes when there
better exploration. Therefore, we parameterize                        are self-collisions, any part of the robot touches
the latent action policy as                                           the floor besides the feet, or the tilt of the robot
  𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 ) =                                     base exceeds 45 degrees. Finally, for ANYmal
                                                                      specifically, we change the ground surface from
       N ( 𝜃 ( 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 ) · 𝜇 HL ( 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 )
                                                                      a plane to a procedurally-generated hilly terrain
             + (1 − 𝜃 ( 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 )) · 𝑧𝑡−1 ,                  based on Perlin noise [66] as shown in Figure 2C.
                                    ΣHL ( 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 )) , (7)   This encourages robustness to changes in inclina-
                                                                      tion and small obstacles, as shown in Video M.
where 𝜇 HL and ΣHL are functions of the previous
                                                                      We find that the low-level controller reliably gen-
latent command 𝑧𝑡−1 (we stop gradients flowing
                                                                      eralizes to moderate terrain variations despite no
through 𝑧𝑡−1 during optimization), observation
                                                                      exposure to them during training.
history 𝑜 ≤𝑡 and task-specific observations 𝑦𝑡 and
are the standard Gaussian mean and variance                              The
                                                                            single-term task
                                                                                             reward is defined as 𝑟𝑡 =
policy output, with 𝜇 HL clipped to the range of                                        2
                                                                      exp − kv𝑡 − v̂𝑡 k 2 /𝜙 , where v̂𝑡 is the target veloc-
latents during MoCap imitation using the tanh
                                                                      ity at step 𝑡 and 𝜙 scales the resolution. There are
function. The value 𝜃 ∈ [0, 1] is another (state-
                                                                      no shaping rewards. We find that training with-
conditional) high-level policy output that repre-
                                                                      out reusing the low-level controller or other forms
sents a filtering constant and is initialized to the
                                                                      of regularization results in very erratic, unsafe
   4 Note that ANYmal will eventually encounter a “sitting”
                                                                      behavior (see for example Video N) Moreover, we
pose from which it cannot recover. We observe that during             find for ANYmal specifically that we can no longer
imitation ANYmal is unable to get back up using the current
MoCap retargeting procedure and that the skill module has
                                                                      solve the task on the procedurally-generated ter-
converged to using this sitting pose as a graceful failure            rain with the same hyperparameters and need to
mode.                                                                 resort to a flat surface.


                                                                                                                          16

## Page 17

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



   We train policies for ANYmal and OP3 exclu-                References
sively in simulation. These policies can then be
deployed on the robots zero-shot, without fur-                  [1] C. D. Bellicoso, F. Jenelten, C. Gehring, and
ther adaptation. They can be controlled by a                        M. Hutter, “Dynamic locomotion through
human operator via joystick relying only on on-                     online nonlinear motion optimization for
board sensors, see Videos F and G5 . For a more                     quadrupedal robots,” IEEE Robotics and Au-
hands-off deployment, we implement a trajectory                     tomation Letters, vol. 3, no. 3, pp. 2261–
tracking controller on top which generates veloc-                   2268, 2018.
ity commands according to v̂𝑡 = v̄𝑡 + 𝑃 · (p̄𝑡 − p𝑡 ),
where v̄𝑡 and x̄𝑡 are the velocity and position (in-            [2] M. Kalakrishnan, J. Buchli, P. Pastor, M. Mis-
cluding heading) of the trajectory to follow. The                   try, and S. Schaal, “Fast, robust quadruped
current position and orientation of the robot x𝑡                    locomotion over challenging terrain,” in
are measured via a MoCap system in our experi-                      2010 IEEE International Conference on
ments, but could also come from a state estimator.                  Robotics and Automation, pp. 2665–2670,
The proportional feedback term is useful for com-                   IEEE, 2010.
pensating for drift due to accumulating errors in
                                                                [3] M. Neunert, F. Farshidian, A. W. Win-
velocity tracking accuracy.
                                                                    kler, and J. Buchli, “Trajectory optimization
                                                                    through contacts and automatic gait dis-
                                                                    covery for quadrupeds,” IEEE Robotics and
Ball Dribbling In this task, the robot needs to                     Automation Letters, vol. 2, no. 3, pp. 1502–
dribble a ball to a target position. The setup is                   1509, 2017.
very similar to the one for controllable walking.
Besides the robot, we now also simulate a ball,                 [4] J. Carius, R. Ranftl, V. Koltun, and M. Hut-
which is always initialized in front of the robot.                  ter, “Trajectory optimization with implicit
Its size and weight depend on the robot and are                     hard contacts,” IEEE Robotics and Automa-
also randomized, though no significant effort was                   tion Letters, vol. 3, no. 4, pp. 3316–3323,
put into system identification otherwise. The task-                 2018.
specific observations 𝑦𝑡 consist of the current 3D
                                                                [5] T. Apgar, P. Clary, K. Green, A. Fern, and
position of the ball and target, both in egocentric
                                                                    J. W. Hurst, “Fast online trajectory opti-
coordinates of the robot6 . The reward is defined
                                                                    mization for the bipedal robot cassie.,” in
similar to the one used forvelocity tracking, with
                         2                                          Robotics: Science and Systems, vol. 101,
𝑟𝑡 = exp − pball   − p̂𝑡 2 /𝜙 , where pball is the cur-
                𝑡                       𝑡                           p. 14, 2018.
rent position of the ball and p̂𝑡 the target position.
This reward is independent of the state of the                  [6] N. Heess, D. TB, S. Sriram, J. Lemmon,
robot, making it fairly sparse and posing an over-                  J. Merel, G. Wayne, Y. Tassa, T. Erez,
all harder exploration problem. Similar to the                      Z. Wang, S. M. A. Eslami, M. Riedmiller,
velocity tracking task, the target position follows                 and D. Silver, “Emergence of locomotion
a random process. Episodes now also terminate                       behaviours in rich environments,” arXiv
when the distance between the robot and ball                        preprint arXiv:1707.02286, 2017.
or ball and target becomes too large, to prevent
unnecessarily long episodes without reward.                     [7] X. B. Peng, P. Abbeel, S. Levine, and
                                                                    M. van de Panne, “DeepMimic: Example-
                                                                    guided deep reinforcement learning of
                                                                    physics-based character skills,” ACM Trans.
   5 Note that for ANYmal we still use a network tether but
                                                                    Graph., vol. 37, July 2018.
only for remote monitoring.
   6 We track the real ball with the MoCap system alongside     [8] J. Merel, S. Tunyasuvunakool, A. Ahuja,
the robot to provide the required egocentric observations           Y. Tassa, L. Hasenclever, V. Pham, T. Erez,
during transfer.                                                    G. Wayne, and N. Heess, “Catch & carry:


                                                                                                               17

## Page 18

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



     reusable neural controllers for vision-                       visited: A case study for quadrupedal loco-
     guided whole-body tasks,” ACM Transac-                        motion,” in 2021 IEEE International Con-
     tions on Graphics (TOG), vol. 39, no. 4,                      ference on Robotics and Automation (ICRA),
     pp. 39–1, 2020.                                               IEEE, 2021.

 [9] S. Liu, G. Lever, Z. Wang, J. Merel, S. Es-            [17] J. Lee, J. Hwangbo, L. Wellhausen,
     lami, D. Hennes, W. M. Czarnecki, Y. Tassa,                 V. Koltun, and M. Hutter, “Learning
     S. Omidshafiei, A. Abdolmaleki, et al.,                     quadrupedal locomotion over challenging
     “From motor control to team play in sim-                    terrain,” Science Robotics, vol. 5, no. 47,
     ulated humanoid football,” arXiv preprint                   2020.
     arXiv:2105.12196, 2021.
                                                            [18] T. Miki, J. Lee, J. Hwangbo, L. Wellhausen,
[10] T. Haarnoja, S. Ha, A. Zhou, J. Tan,                        V. Koltun, and M. Hutter, “Learning ro-
     G. Tucker, and S. Levine, “Learning to walk                 bust perceptive locomotion for quadrupedal
     via deep reinforcement learning,” arXiv                     robots in the wild,” Science Robotics, vol. 7,
     preprint arXiv:1812.11103, 2018.                            no. 62, p. eabk2822, 2022.

[11] R. Hafner, T. Hertweck, P. Klöppner,                   [19] J. Siekmann, K. Green, J. Warila, A. Fern,
     M. Bloesch, M. Neunert, M. Wulfmeier,                       and J. Hurst, “Blind bipedal stair traver-
     S. Tunyasuvunakool, N. Heess, and M. Ried-                  sal via sim-to-real reinforcement learning,”
     miller, “Towards general and autonomous                     arXiv preprint arXiv:2105.08328, 2021.
     learning of core skills: A case study in loco-
     motion,” arXiv preprint arXiv:2008.12228,              [20] Z. Xie, P. Clary, J. Dao, P. Morais, J. Hurst,
     2020.                                                       and M. Panne, “Learning locomotion skills
                                                                 for cassie: Iterative design and sim-to-real,”
[12] M. Bloesch, J. Humplik, V. Patraucean,                      in Conference on Robot Learning, PMLR,
     R. Hafner, T. Haarnoja, A. Byravan, N. Y.                   2020.
     Siegel, S. Tunyasuvunakool, F. Casarini,
     N. Batchelor, et al., “Towards real robot              [21] Z. Li, X. Cheng, X. B. Peng, P. Abbeel,
     learning in the wild: A case study in bipedal               S. Levine, G. Berseth, and K. Sreenath, “Re-
     locomotion,” in 5th Annual Conference on                    inforcement learning for robust parameter-
     Robot Learning, 2021.                                       ized locomotion control of bipedal robots,”
                                                                 arXiv preprint arXiv:2103.14295, 2021.
[13] J. Hwangbo, J. Lee, A. Dosovitskiy, D. Belli-
     coso, V. Tsounis, V. Koltun, and M. Hutter,            [22] F. Sadeghi and S. Levine, “CAD2RL: Real
     “Learning agile and dynamic motor skills                    single-image flight without a single real im-
     for legged robots,” Science Robotics, vol. 4,               age,” in Robotics: Science and Systems, 2017.
     no. 26, 2019.
                                                            [23] J. Tobin, R. Fong, A. Ray, J. Schneider,
[14] J. Tan, T. Zhang, E. Coumans, A. Iscen,                     W. Zaremba, and P. Abbeel, “Domain ran-
     Y. Bai, D. Hafner, S. Bohez, and V. Van-                    domization for transferring deep neural net-
     houcke, “Sim-to-real: Learning agile loco-                  works from simulation to the real world,” in
     motion for quadruped robots,” in Proceed-                   2017 IEEE/RSJ international conference on
     ings of Robotics: Science and Systems, 2018.                intelligent robots and systems (IROS), pp. 23–
                                                                 30, IEEE, 2017.
[15] C. Yang, K. Yuan, Q. Zhu, W. Yu, and Z. Li,
     “Multi-expert learning of adaptive legged              [24] X. B. Peng, M. Andrychowicz, W. Zaremba,
     locomotion,” Science Robotics, vol. 5, no. 49,              and P. Abbeel, “Sim-to-real transfer of
     2020.                                                       robotic control with dynamics randomiza-
                                                                 tion,” in 2018 IEEE international confer-
[16] Z. Xie, X. Da, M. van de Panne, B. Babich,                  ence on robotics and automation (ICRA),
     and A. Garg, “Dynamics randomization re-                    pp. 3803–3810, IEEE, 2018.


                                                                                                             18

## Page 19

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



[25] O. M. Andrychowicz, B. Baker, M. Chociej,              [34] N. Chentanez, M. Müller, M. Macklin,
     R. Jozefowicz, B. McGrew, J. Pachocki,                      V. Makoviychuk, and S. Jeschke, “Physics-
     A. Petron, M. Plappert, G. Powell, A. Ray,                  based motion capture imitation with deep
     et al., “Learning dexterous in-hand manipu-                 reinforcement learning,” in Proceedings of
     lation,” The International Journal of Robotics              the 11th annual international conference on
     Research, vol. 39, no. 1, pp. 3–20, 2020.                   motion, interaction, and games, pp. 1–10,
                                                                 2018.
[26] X. B. Peng, E. Coumans, T. Zhang, T.-W.
     Lee, J. Tan, and S. Levine, “Learning ag-              [35] J. Merel, Y. Tassa, D. TB, S. Srinivasan,
     ile robotic locomotion skills by imitating                  J. Lemmon, Z. Wang, G. Wayne, and
     animals,” arXiv preprint arXiv:2004.00784,                  N. Heess, “Learning human behaviors from
     2020.                                                       motion capture by adversarial imitation,”
                                                                 arXiv preprint arXiv:1707.02201, 2017.
[27] W. Yu, V. C. Kumar, G. Turk, and C. K. Liu,
     “Sim-to-real transfer for biped locomotion,”           [36] X. B. Peng, Z. Ma, P. Abbeel, S. Levine, and
     in 2019 IEEE/RSJ International Conference                   A. Kanazawa, “AMP: Adversarial motion
     on Intelligent Robots and Systems (IROS),                   priors for stylized physics-based character
     pp. 3503–3510, IEEE, 2019.                                  control,” arXiv preprint arXiv:2104.02180,
                                                                 2021.
[28] S. Bohez, A. Abdolmaleki, M. Neunert,
     J. Buchli, N. Heess, and R. Hadsell, “Value            [37] J. Merel, L. Hasenclever, A. Galashov,
     constrained model-free continuous control,”                 A. Ahuja, V. Pham, G. Wayne, Y. W. Teh,
     arXiv preprint arXiv:1902.04623, 2019.                      and N. Heess, “Neural probabilistic motor
                                                                 primitives for humanoid control,” in Inter-
[29] A. Abdolmaleki, S. H. Huang, L. Hasen-                      national Conference on Learning Representa-
     clever, M. Neunert, F. Song, M. Zambelli,                   tions, 2019.
     M. F. Martins, N. Heess, R. Hadsell, and
     M. Reidmiller, “A distributional view on               [38] X. B. Peng, M. Chang, G. Zhang, P. Abbeel,
     multi-objective policy optimization,” in Pro-               and S. Levine, “MCP: Learning compos-
     ceedings of the 37th International Conference               able hierarchical control with multiplica-
     on Machine Learning (ICML), 2020.                           tive compositional policies,” arXiv preprint
                                                                 arXiv:1905.09808, 2019.
[30] A. Iscen, K. Caluwaerts, J. Tan, T. Zhang,
     E. Coumans, V. Sindhwani, and V. Van-                  [39] L. Hasenclever, F. Pardo, R. Hadsell,
     houcke, “Policies modulating trajectory gen-                N. Heess, and J. Merel, “CoMic: Com-
     erators,” in Conference on Robot Learning,                  plementary task learning & mimicry for
     pp. 916–926, PMLR, 2018.                                    reusable skills,” in International Conference
                                                                 on Machine Learning, PMLR, 2020.
[31] A. Safonova and J. K. Hodgins, “Construc-
     tion and optimal search of interpolated mo-            [40] N. S. Pollard, J. K. Hodgins, M. J. Riley, and
     tion graphs,” in ACM SIGGRAPH 2007 pa-                      C. G. Atkeson, “Adapting human motion
     pers, pp. 106–es, 2007.                                     for the control of a humanoid robot,” in
                                                                 Proceedings 2002 IEEE international confer-
[32] D. Holden, T. Komura, and J. Saito, “Phase-                 ence on robotics and automation (Cat. No.
     functioned neural networks for character                    02CH37292), vol. 2, pp. 1390–1397, IEEE,
     control,” ACM Transactions on Graphics                      2002.
     (TOG), vol. 36, no. 4, pp. 1–13, 2017.
                                                            [41] A. Escontrela, X. B. Peng, W. Yu, T. Zhang,
[33] H. Zhang, S. Starke, T. Komura, and                         A. Iscen, K. Goldberg, and P. Abbeel, “Ad-
     J. Saito, “Mode-adaptive neural networks                    versarial motion priors make good substi-
     for quadruped motion control,” ACM Trans.                   tutes for complex reward functions,” arXiv
     Graph., vol. 37, July 2018.                                 preprint arXiv:2203.15103, 2022.


                                                                                                             19

## Page 20

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



[42] M. Hutter, C. Gehring, D. Jud, A. Lauber,              [51] S. Gangapurwala, A. Mitchell, and
     C. D. Bellicoso, V. Tsounis, J. Hwangbo,                    I. Havoutis, “Guided constrained policy op-
     K. Bodie, P. Fankhauser, M. Bloesch, et al.,                timization for dynamic quadrupedal robot
     “ANYmal - a highly mobile and dynamic                       locomotion,” IEEE Robotics and Automation
     quadrupedal robot,” in 2016 IEEE/RSJ in-                    Letters, vol. 5, no. 2, pp. 3642–3649, 2020.
     ternational conference on intelligent robots
                                          [52] S. Gangapurwala, M. Geisert, R. Orsolino,
     and systems (IROS), pp. 38–44, IEEE, 2016.
                                               M. Fallon, and I. Havoutis, “Real-time trajec-
[43] Robotis,   “OP3.” https://emanual.        tory adaptation for quadrupedal locomotion
     robotis.com/docs/en/platform/             using deep reinforcement learning,” in Pro-
     op3/introduction/, 2017.                  ceedings of the International Conference on
                                               Robotics and Automation (ICRA), Institute of
[44] CMU Graphics Lab, “Carnegie Mellon
                                               Electrical and Electronics Engineers, 2021.
     University Graphics Lab Motion Cap-
     ture Database.” http://mocap.cs.cmu. [53] P. Brakel, S. Bohez, L. Hasenclever, N. Heess,
     edu/, 2003.                               and K. Bousmalis, “Learning coordinated
[45] D. Tirumala, A. Galashov, H. Noh, L. Hasen-                    terrain-adaptive locomotion by imitating a
     clever, R. Pascanu, J. Schwarz, G. Des-                        centroidal dynamics planner,” arXiv preprint
     jardins, W. M. Czarnecki, A. Ahuja, Y. W.                      arXiv:2111.00262, 2021.
     Teh, and N. Heess, “Behavior priors for                [54] E. Todorov, T. Erez, and Y. Tassa, “MuJoCo:
     efficient reinforcement learning,” arXiv                    A physics engine for model-based control,”
     preprint arXiv:2010.14274, 2020.                            in 2012 IEEE/RSJ International Conference
[46] Z. Wang, J. Merel, S. Reed, G. Wayne,                       on Intelligent Robots and Systems, pp. 5026–
     N. de Freitas, and N. Heess, “Robust imi-                   5033, IEEE, 2012.
     tation of diverse behaviors,” arXiv preprint
                                                            [55] Y. Tassa, S. Tunyasuvunakool, A. Muldal,
     arXiv:1707.02747, 2017.
                                                                 Y. Doron, S. Liu, S. Bohez, J. Merel, T. Erez,
[47] OpenAI, M. Andrychowicz, B. Baker,                          T. Lillicrap, and N. Heess, “dm_control:
     M. Chociej, R. Jozefowicz, B. McGrew, J. Pa-                Software and tasks for continuous control,”
     chocki, A. Petron, M. Plappert, G. Pow-                     arXiv preprint arXiv:2006.12983, 2020.
     ell, A. Ray, J. Schneider, S. Sidor, J. To-
     bin, P. Welinder, L. Weng, and W. Zaremba,             [56] S. Gangapurwala, M. Geisert, R. Orsolino,
     “Learning dexterous in-hand manipulation,”                  M. Fallon, and I. Havoutis, “RLOC: Terrain-
     arXiv preprint arXiv:1808.00177, 2018.                      aware legged locomotion using reinforce-
                                                                 ment learning and optimal control,” arXiv
[48] X. B. Peng, E. Coumans, T. Zhang, T.-W. E.                  preprint arXiv:2012.03094, 2020.
     Lee, J. Tan, and S. Levine, “Learning agile
     robotic locomotion skills by imitating ani-            [57] J. Proakis, Digital Signal Processing: Prin-
     mals,” in Robotics: Science and Systems, 07                 ciples, Algorithms, And Applications, 4/E.
     2020.                                                       Pearson Education, 2007.

[49] J. Carius, F. Farshidian, and M. Hutter,               [58] M. Gleicher, “Retargetting motion to new
     “MPC-net: A first principles guided policy                  characters,” in Proceedings of the 25th An-
     search,” IEEE Robotics and Automation Let-                  nual Conference on Computer Graphics and
     ters, vol. 5, no. 2, pp. 2897–2904, 2020.                   Interactive Techniques, SIGGRAPH ’98, (New
                                                                 York, NY, USA), p. 33–42, Association for
[50] X. Da, Z. Xie, D. Hoeller, B. Boots, A. Anand-              Computing Machinery, 1998.
     kumar, Y. Zhu, B. Babich, and A. Garg,
     “Learning a contact-adaptive controller for            [59] S. Hochreiter and J. Schmidhuber, “Long
     robust, efficient legged locomotion,” arXiv                 Short-Term Memory,” Neural Computation,
     preprint arXiv:2009.10019, 2020.                            vol. 9, pp. 1735–1780, 11 1997.


                                                                                                              20

## Page 21

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



[60] H. F. Song, A. Abdolmaleki, J. T. Springen-
     berg, A. Clark, H. Soyer, J. W. Rae, S. Noury,
     A. Ahuja, S. Liu, D. Tirumala, et al., “V-
     MPO: On-policy maximum a posteriori pol-
     icy optimization for discrete and continuous
     control,” arXiv preprint arXiv:1909.12238,
     2019.

[61] D. P. Kingma and M. Welling, “Auto-
     encoding variational bayes,” arXiv preprint
     arXiv:1312.6114, 2013.

[62] N. Tishby, F. C. Pereira, and W. Bialek,
     “The information bottleneck method,” arXiv
     preprint arXiv:physics/0004057, 2000.

[63] A. A. Alemi, I. Fischer, J. V. Dillon,
     and K. Murphy, “Deep variational in-
     formation bottleneck,” arXiv preprint
     arXiv:1612.00410, 2019.

[64] A. Galashov, S. Jayakumar, L. Hasenclever,
     D. Tirumala, J. Schwarz, G. Desjardins,
     W. M. Czarnecki, Y. W. Teh, R. Pascanu, and
     N. Heess, “Information asymmetry in KL-
     regularized RL,” in International Conference
     on Learning Representations, 2019.

[65] A. Goyal, R. Islam, D. Strouse, Z. Ahmed,
     H. Larochelle, M. Botvinick, S. Levine, and
     Y. Bengio, “Transfer and exploration via
     the information bottleneck,” in Interna-
     tional Conference on Learning Representa-
     tions, 2019.

[66] K. Perlin, “An image synthesizer,” in Pro-
     ceedings of the 12th Annual Conference on
     Computer Graphics and Interactive Tech-
     niques, SIGGRAPH ’85, (New York, NY,
     USA), p. 287–296, Association for Comput-
     ing Machinery, 1985.


Acknowledgments
Some of data used in this project was obtained
from mocap.cs.cmu.edu. The database was cre-
ated with funding from NSF EIA-0196217.




                                                                                                             21

## Page 22

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Supplementary Materials                                       𝑝0 Initial state distribution of the MDP.

Nomenclature                                                 𝑟𝑡 Reward at time 𝑡 .

Symbols                                                       𝑠𝑡 State at time 𝑡 .

𝐴 Action space of the MDP.                                    𝑥𝑡 Context at time 𝑡 used to generate latent com-
                                                                   mands.
𝑂 Observation space of the MDP.

𝑃𝑂 Probability of observations given states of the            𝑦𝑡 Task-specific observations at time 𝑡 during
    MDP.                                                           downstream tasks.

𝑃 State transition probability of the MDP.                    𝑧𝑡 Latent action at time 𝑡 sent to the low-level
                                                                   controller.
𝑆 State space of the MDP.

𝑉 (·) Value function.

𝛼 Time constant of the AR prior.                             Acronyms

𝛽 Regularization coefficient.
                                                             AR(1) Order 1 Autoregressive.
𝛿 Termination metric for the imitation task.

𝜂 Threshold on the termination metric for the                DoF Degree of Freedom.
    imitation task.

p A position.                                                KL Kullback–Leibler.

v A velocity.
                                                             LSTM Long Short-Term Memory.
B Set of bodies, ⊂ ℕ.

E Set of end effectors, ⊂ ℕ.                                 MLP Multilayer Perceptron.

J Set of joints, ⊂ ℕ.                                        MoCap Motion Capture.
N ( 𝜇, Σ) Normal distribution with mean 𝜇 and
                                                             MPC Model Predictive Control.
     covariance Σ2 .

Z Latent space.                                              MSE Mean Squared Error.

𝜙 Temperature coefficient to scale rewards.
                                                             NPMP Neural Probabilistic Motor Primitives.
𝜋 ( 𝑎 | 𝑠) A policy mapping observations to action
    distributions.
                                                             POMDP Partially Observed MDP.
𝜃𝑡 Filtering constant at time 𝑡 .

𝑎𝑡 Low-level action at time 𝑡 sent to the actuators.         RL Reinforcement Learning.

ℎ𝑡 Hidden memory state at time 𝑡 .
                                                             SEA Series Elastic Actuator.
𝑜𝑡 Observation at time 𝑡 .

𝑝 (·) Latent prior distribution.                             VAE Variational Auto-Encoder.


                                                                                                              22

## Page 23

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Table 1 | Parameters of the observation noise and delays during imitation and reuse. Exp ( 𝛽 ) is the
exponential distribution with scale 𝛽 , N (0, 𝜎) is the normal distribution with variance 𝜎2 .

                                                Distribution               ANYmal                   OP3
                                                                         𝑎 = 0.0025,             𝑎 = 0.015,
                             Delay (s)      𝑑𝑡 + 𝑏, 𝑑𝑡 ∼ Exp ( 𝑎)
                                                                         𝑏 = 0.0025              𝑏 = 0.015
               Joint position (rad)             𝑑𝑡 ∼ N (0, 𝑎)              𝑎 = 5𝑒−4               𝑎 = 5𝑒−3
          Angular velocity (rad/s)              𝑑𝑡 ∼ N (0, 𝑎)         𝑎 = [0.1, 0.2, 0.8]        𝑎 = 0.002
        Linear acceleration (m/s2 )             𝑑𝑡 ∼ N (0, 𝑎)              𝑎 = 0.01               𝑎 = 0.02
            Base orientation (rad)              𝑑𝑡 ∼ N (0, 𝑎)              𝑎 = 0.01              𝑎 = 0.035


Hardware Details                                             Simulation Details

ANYmal The quadruped considered in this                      Observation Noise Models To increase the re-
work is the ANYmal B300 [42]. It stands 70cm                 alism of the simulations, we emulate (additive)
high at rest, weighing about 33kg. It has 12 De-             noisy and delayed observations for our controllers.
grees of Freedom (DoF) controlled by AnyDrive                Noise magnitudes are upper bounds to what we
SEAs. The control stack in our work has 3 asyn-              typically measure on hardware to provide addi-
chronous control loops: the agent loop at 50Hz,              tional robustness. Delays incorporate any effects
the main control loop at 400Hz and finally the               from asynchronous control loops, inference time
per-drive loop at 2.5KHz. Control inputs from                and communication delay, and are for simplicity
the agent are communicated to the main control               shared between observations (i.e. we sample a
loop via ROS over TCP, and then to each indi-                single delay per control step). We use the same
vidual drive via EtherCat. The control inputs in             noise and delay distribution in the imitation and
this work are position setpoints for each joint,             reuse phases of our approach. Note that we don’t
tracked by a PD controller in each drive. We use             use delays for any privileged observations (e.g.
P = 100Nm/rad and D = 0.25Nm/rpm. The                        ground truth state) as observed by e.g. the critic.
main control loop is furthermore responsible for             Table 1 lists the different distributions used for
switching controllers, running state estimation,             ANYmal and OP3.
processing joystick input, etc.. In our case it also
performs the delayed first-order hold [57] inter-
polation of the position setpoints (followed by              Domain Randomization During both imita-
zero-order hold at 400Hz).                                   tion and reuse stages of our approach we apply
                                                             a set of domain randomizations to improve ro-
                                                             bustness and invariance of our controllers. Ta-
                                                             ble 2 list the model randomizations we use for
OP3 The OP3 [43] is the small humanoid robot                 both ANYmal and OP3. Besides these model ran-
used in this work, standing 51cm tall and weigh-             domization, we also apply perturbations on the
ing 3.5kg. It’s 20 DoF are actuated with Dy-                 robots in the form of random lateral forces on
namixel servos. Like with ANYmal, the control                the robot’s base. The magnitude of the forces
stack consist of 3 asynchronous loops: the agent             is sampled from Exp ( 𝑎) and are held with a du-
loop at 33Hz, a separate main control loop at                ration sampled from Exp ( 𝑏), with Exp ( 𝛽 ) being
200Hz and then individual control loops in the               the exponential distribution with scale 𝛽 . The
Dynamixels. Similarly communication between                  time between impulses is sampled from Exp ( 𝑐).
the agent and main control loops is via ROS, while           Table 3 lists the parameters used. Note that we
communications to the individual servos is via the           use smaller and shorter but more frequent per-
Dynamixel protocol. Control inputs are again po-             turbations during imitation, to balance out ro-
sition setpoints tracked by a P controller, with P           bustness with early terminations as described in
= 15Nm/rad. We do not use any interpolation in               Task Definition. For the dribbling task we also
this case.                                                   slightly randomize the ball size and weight, see


                                                                                                              23

## Page 24

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Table 2 | Robot model randomization settings during imitation and reuse. We randomize various
attributes of different types of model elements. Variations can either be directly setting shared
global values, scales that are applied multiplicatively to separate elements, or offsets that are applied
additively. B ⊂ ℕ represents the set of body indices, J ⊂ ℕ those of the joints. Subscript 𝑔 indicates
a single, global value applied across all elements.

  Element        Attribute          Type                 Distribution                     ANYmal                OP3
                                                         
                   Mass                            1 + 𝑠𝑔 · (1 + 𝑠𝑖 ) , ∀𝑖 ∈ B,           𝑎 = 0.3,            𝑎 = 0.3,
     Body                           Scale
                   (kg)                         𝑠𝑔 ∼ U (−𝑎, 𝑎) , 𝑠𝑖 ∼ U (−𝑏, 𝑏)            𝑏 = 0.1             𝑏 = 0.1

             Centre of mass
                                   Offset           𝑑 𝑖 ∼ U (−𝑎, 𝑎) , ∀𝑖 ∈ B              𝑎 = 0.02            𝑎 = 0.02
                  (m)
                  Position
     Joint                         Offset           𝑑 𝑖 ∼ U (−𝑎, 𝑎) , ∀𝑖 ∈ J              𝑎 = 0.02        𝑎 = 0.005
                    (m)
                Reference
                                   Offset           𝑑 𝑖 ∼ U (−𝑎, 𝑎) , ∀𝑖 ∈ J              𝑎 = 0.1             𝑎 = 0.1
                  (rad)
                                                                                          𝑎 = 0.1,         𝑎 = 0.1,
                Damping                               𝑑 𝑔 + 𝑑 𝑖 + 𝑐 , ∀𝑖 ∈ J ,
                                   Global                                                 𝑏 = 0.02         𝑏 = 0.02
               (Nm/rad/s)                        𝑑 𝑔 ∼ U (0, 𝑎) , 𝑑 𝑖 ∼ U (0, 𝑏)
                                                                                           𝑐 = 0.         𝑐 = 1.084
                                                                                         𝑎 = 0.5,            𝑎 = 0.5,
               Friction loss                      1 + 𝑠𝑔 · (1 + 𝑠𝑖 ) · 𝑐, ∀𝑖 ∈ J ,
                                   Global                                                 𝑏 = 0.1,            𝑏 = 0.1,
                  (Nm)                          𝑠𝑔 ∼ U (−𝑎, 𝑎) , 𝑠𝑖 ∼ U (−𝑏, 𝑏)
                                                                                           𝑐 = 0.1            𝑐 = 0.03

                  Friction                                                                𝑎 = 0.2,            𝑎 = 0.2,
    Geom                           Global            𝑑 𝑔 + 𝑏, 𝑑 𝑔 ∼ U (−𝑎, 𝑎)
                    (—)                                                                    𝑏 = 0.6             𝑏 = 0.6

                  P gain                                                                                      𝑎 = 2.,
 Actuator                          Global            𝑑 𝑔 + 𝑏, 𝑑 𝑔 ∼ U (−𝑎, 𝑎)                —
                (Nm/rad)                                                                                      𝑏 = 15.

               Torque limit                                                                                   𝑎 = 0.1,
                                   Global            𝑑 𝑔 + 𝑏, 𝑑 𝑔 ∼ U (−𝑎, 𝑎)                —
                  (Nm)                                                                                         𝑏 = 4.1


Table 4. Finally, for the controllable walking task          fer function of the actuator, translating (a history
with ANYmal specifically, we also sample procedu-            of) reference torque 𝜏ˆ, joint velocity 𝜃¤ , temper-
ral terrains for a fixed list of 128 pre-calculated          ature 𝑇 and battery voltage 𝑉 to actual instan-
terrains with a maximum height difference of                 taneous joint torque 𝜏 and current 𝐼 . This split
0.3m.                                                        allows us to change the control mode and gains
                                                             on the fly without having to recollect data or re-
                                                             train the actuator model. The learned part of the
ANYmal Actuator Model To decrease the
                                                             model is similar to an auto-regressive Wavenet-
simulation-to-reality gap on the ANYmal platform
                                                             style [72] stack of 4 layers of 1D strided & dilated
specifically, we use learned actuator networks to
                                                             convolutions, creating a total receptive field of
model the SEAs in simulation, following previ-
                                                             8 timesteps. Each convolution is followed by a
ous work [13, 56]. We however use a different,
                                                             tanh non-linearity. The output of the model is the
more flexible architecture, as shown in Figure 9.
                                                             residual with respect to the previous timestep’s
The model is split in two parts. First is a clas-
                                                             output. We collect a dataset of half an hour of
sic PID controller, generating reference torque
                                                             robot data in total, containing various different
ˆ based on open-loop torque 𝜏¯, joint velocity 𝜃¤
𝜏
                                                             controllers and control modes. We use a 10:1:1
and joint position error 𝜖. The learned part of
                                                             split of the actuators for train, validation and test
the actuator model then models the torque trans-


                                                                                                                         24

## Page 25

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



                                                            cally, we optimize the following objective:
                                                                                        𝑇
                                                                                       ∑︁                                   2
                                                            𝜃∗ , q∗𝑡=0..𝑇 = arg min           arg min 𝑓 ( 𝜃, q𝑡 ) − p𝑟𝑒 𝑓
                                                                                                                     𝑡           ,
                                                                               𝜃                 qt                         2
                                                                                       𝑡 =0
                                                                                                            (8)
                                                            where q𝑡 is the per-timestep vector of joint posi-
                                                            tions, 𝜃 are the coordinates of the markers, in the
                                                            frame of the body they are attached to, that cor-
                                                            respond to (fixed) markers on the reference dog,
                                                            p𝑟𝑒
                                                              𝑡
                                                                𝑓
                                                                  are the per-timestep global positions of the
                                                            markers on the dog and 𝑓 (·) is the forward kine-
                                                            matics function. We place corresponding markers
                                                            on the feet, hips, shoulders and the center of the
                                                            base. We alternate optimizing joint positions per
Figure 9 | Architecture of the actuator model used          frame in the dataset with optimizing the posi-
to simulate the SEA of ANYmal, consisting of an             tion of the markers on the robot jointly over all
exact PID controller followed by a learned stack            frames. Optimizing the joint positions is a stan-
of 1D convolutions predicting both instantaneous            dard least-squares problem with known Jacobian
torque and current autoregressively. Numbers on             so converges fast. We furthermore initialize the
the right indicate the size of the feature vector.          inner optimization problem at 𝑡 with the solution
                                                            at 𝑡 − 1.
                                                               Since the ANYmal robot is proportionally wider
sets, giving us a total of 5 hours of training data         than the reference dog, the robot’s legs tend to
at 400Hz. We train the model by minimizing the              fold inwards, leading to less stable poses due to
Mean Squared Error (MSE) over a mini-batch of               the smaller support polygon. This is resolved by
16 and an unroll length of 1600 steps (4 seconds)           adding a small regularization penalty to Equa-
for backpropagation-through-time. ADAM with                 tion (8) towards a stable standing pose for ANY-
a learning rate of 1𝑒−3 is used as the optimizer.                                  2
The resulting model has a train/test root MSE of            mal, 𝛽 · q𝑡 − q𝑟𝑒
                                                                           𝑡
                                                                              𝑓
                                                                                       with 𝛽 = 0.01, which causes
                                                                                   2
0.50/0.54Nm and 1.48/1.64A.                                 the markers on the feet to move inwards with
                                                            respect to the feet themselves. Furthermore, we
                                                            enforce left-right and front-back symmetry of the
Motion Capture Retargeting Details                          markers, which allows us to trivially mirror the
                                                            reference motions as a form of data augmentation
ANYmal We point-cloud retargeting procedure                 and allows e.g. the ANYmal to walk backwards
similar to [48, 58] to retarget the dog MoCap               (as no backwards walking is otherwise present in
dataset from [33] to the ANYmal robot. Specifi-             the dataset).
                                                               After retargeting, we filter out parts of refer-
Table 3 | Parameters of the perturbation applied            ence trajectories that have joint positions or ve-
to the robot’s base during imitation and reuse.             locities which exceed the actuator specifications,
                                                            where the height of all the feet deviates too much
                    ANYmal            OP3                   from the ground plane or where the dog is not
                     𝑎 = 5,          𝑎 = 1,                 significantly moving for an extended period. We
      Imitation     𝑏 = 0.5,        𝑏 = 0.5,                further chunk the clips into segments of a length
                      𝑐=2             𝑐=2                   of maximum 10 seconds. In total this gives us
                                                            2.5 hours of reference trajectories. Finally we in-
                     𝑎 = 40,          𝑎 = 4,                terpolate the trajectories using cubic and SQUAD
          Reuse       𝑏 = 1,          𝑏 = 1,                interpolation. This allows us to train imitation
                       𝑐=5             𝑐=5                  policies at control rates different from the MoCap


                                                                                                                            25

## Page 26

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Table 4 | Parameters of the model randomizations applied to the ball.

                            Distribution                     ANYmal                            OP3
           Radius      𝑑 𝑔 + 𝑏, 𝑑 𝑔 ∼ U (−𝑎, 𝑎)     𝑎 = 0.0025, 𝑏 = 0.1075          𝑎 = 0.005, 𝑏 = 0.065
            Mass       𝑑 𝑔 + 𝑏, 𝑑 𝑔 ∼ U (−𝑎, 𝑎)        𝑎 = 0.02, 𝑏 = 0.43            𝑎 = 0.02, 𝑏 = 0.182


frame rate.                                                   end effector positions and body quaternions re-
                                                              spectively:
                                                                                                     
OP3 For the OP3, we start from roughly                                                             2
                                                                                             𝑟𝑒 𝑓
                                                                 𝑟𝑐𝑜𝑚 = exp −𝑑 · 𝑝𝑐𝑜𝑚 − 𝑝𝑐𝑜𝑚                (10)
1.5 hours of walking and running trajecto-                                                         2
ries from [37] that have already been retar-
                                                                                                          !
                                                                                  ∑︁                    2
                                                                                                  𝑟𝑒 𝑓
geted to the CMUHumanoid model from the                           𝑟𝑣𝑒𝑙 = exp −𝑒 ·     𝑞𝑣𝑒𝑙,𝑖 − 𝑞𝑣𝑒𝑙,𝑖       (11)
                                                                                                                  2
dm_control [55] RL environment package.                                               𝑖∈ J
                                                                                                                          !
These trajectories originally came from the                                           ∑︁
                                                                                                       𝑟𝑒 𝑓
                                                                                                                      2
CMU motion capture dataset [44]. This al-                          𝑟𝑎𝑝𝑝 = exp − 𝑓 ·          𝑝𝑎𝑝𝑝,𝑖 − 𝑝𝑎𝑝𝑝,𝑖                      (12)
                                                                                                             2
                                                                                       𝑖∈E
lows us to transfer most joint positions from the                                                                         !
CMUHumanoid model directly to the OP3 model.                                          ∑︁                              2
                                                                                                           𝑟𝑒 𝑓
                                                                  𝑟𝑞𝑢𝑎𝑡 = exp −𝑔 ·           𝑞𝑞𝑢𝑎𝑡,𝑖      𝑞𝑞𝑢𝑎𝑡,𝑖             ,   (13)
However, since the OP3 has no degrees of freedom                                                                      2
                                                                                      𝑖 ∈B
in the torso, we have to combine all upper body
movements into the hip joints. Specifically, we               where B ⊂ ℕ is the set of bodies, E ⊂ ℕ is the set
treat the entire upper body as a single rigid body            of end effectors, J ⊂ ℕ is the set of joints and
and rotate the OP3 model so that its torso orien-             is the quaternion difference. Values for ANYmal
tation agrees with the uppermost spine frame of               and OP3 are listed in Table 5.
the CMU humanoid, and use the three hip joints                   For ANYmal specifically we add an additional
to match the orientation of the upper leg rela-               term to the overall imiation reward that penalizes
tive to the torso. We also scale translations along           the current draw of the actuators:
each trajectory by the ratio between leg lengths                                            ∑︁
of the two walker models, which works well for                              𝑟𝑎𝑚𝑝 = −5𝑒−4 ·     𝐼 𝑖2 .      (14)
trajectories where there are regular contacts be-                                                  𝑖∈ J

tween a foot and the ground. The advantages
of this approach compared to full point-cloud re-
targeting are that we do not need to determine                Controllable Walking For the controllable
marker placements, and that we leverage known-                walking task we generate target velocities accord-
good trajectories that were successfully used in a            ing to a memoryless random process. Specifically,
number of other projects in the past.                         we change velocities every 𝜏 ∼ Exp (5) seconds,
                                                              with every component being updated according
                                                              to
Task Details

Motion Capture Imitation The reward for Mo-                   Table 5 | List of coefficients used in the MoCap
Cap imitation consists of several terms, follow-              imitation task.
ing [39]:
                                                                          Coefficient        ANYmal          OP3
   1          1                                                                      𝑎        0.1            0.1
𝑟 = · 𝑟𝑡𝑟𝑢𝑛𝑐 + · 𝑎 · 𝑟𝑐𝑜𝑚 + 𝑟𝑣𝑒𝑙 + 𝑏 · 𝑟𝑎𝑝𝑝 + 𝑐 · 𝑟𝑞𝑢𝑎𝑡 ,
   2          2                                                                       𝑏       0.15           0.15
                                                   (9)                                𝑐       0.65           0.65
where 𝑟𝑡𝑟𝑢𝑛𝑐 = 1 − 𝛿/𝑑 with 𝛿 as defined in Equa-                                     𝑑        20.            40.
tion (2). In this work 𝑑 is 0.3. The remaining                                        𝑒        0.1            0.1
terms penalize the difference between the cur-                                        𝑓        80.           160.
rent and reference center of mass, joint velocities,                                  𝑔         2.            2.


                                                                                                                                    26

## Page 27

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Table 6 | Parameters of the random process gener-            updated every 𝜏 ∼ Exp (10) seconds, by trans-
ating target velocities for the controllable walking         lating the previous target position in a random
task, consisting of a platform-specific range 𝑎 as           direction by a distance 𝛿 ∼ U ( 𝑎, 𝑏). We use val-
well as a probability 𝑏 that each component is               ues ( 𝑎, 𝑏) of (0.5, 2.) and (0.3, 1.5) for ANYmal
≠ 0.                                                         and OP3 respectively.

              ANYmal         OP3      Probability ≠ 0          The reward is based on the error between the
  Forward       1.5          0.4           0.9               current velocity v𝑡 and target velocity v̂𝑡 :
   Lateral      0.4          0.2           0.25                                  
                                                                                                2
                                                                                                     
  Yaw rate      1.2           1            0.5                          𝑟𝑡 = exp − xball
                                                                                      𝑡  − x̂ 𝑡   /𝜂       (17)
                                                                                                      2

                                                             where we use a value for 𝜂 of 1. and 0.5 for ANY-
                                                             mal and OP3 respectively.
          𝑥 𝑘+1 = 𝑥 𝑘 − 𝑤𝑘 · ( 𝑥 𝑘 − 𝑦𝑘 · 𝑧 𝑘 ) ,   (15)       Besides the terminations listed in Downstream
                                                             Tasks in the main text, we terminate the episode
   where 𝑥 𝑘 is the previous target velocity, 𝑦𝑘 ∼           when the distance between the walker and the
U (−𝑎, 𝑎) a uniformly sampled velocity, 𝑤𝑘 ∼                 ball or the ball and the target exceeds 5 meters,
Bern ( 𝑏) the probability the velocity is ≠ 0 and            to avoid long stretches of episode without any
𝑤𝑘 ∼ Bern (0.5) a binary random variable indi-               interaction with the ball.
cating whether we retain the previous target or
not. 𝑧 𝑘 makes sure that we put enough empha-
                                                             Training Details
sis on the target velocity = 0, which we find to
be required for the agent to learn to stand still.           We train our imitation controllers using MO-
𝑤𝑘 on the other hand ensures not every compo-                VMPO [29] and reuse controllers using standard
nent of the target vector switches every time, to            VMPO [60]. We use a training setup similar to IM-
decorrelate changes in one dimension from the                PALA [82] where we have a large number of paral-
others. Note that 𝑎 and 𝑏 are different for each             lel, asynchronous actors collecting environments
of the target velocity components, see Table 6 for           which are added to a shared queue. A single
the values used. We use the same ranges for 𝑎 to             learner process running on a 1x1 TPUv2 [83] then
scale joystick inputs in [−1, 1] to target velocities        samples batches from this queue to optimize the
when giving control of the real robot to a user.             controllers’ parameters. Each sample in the batch
  The reward is based on the error between the               is a fixed-length sequence of environment steps,
current velocity v𝑡 and target velocity v̂𝑡 :                used for backpropagation-through-time and n-
                                                           steps returns to train the value function. Table 7
                                  2                          lists the hyperparameters used for (MO-)VMPO
           𝑟𝑡 = exp − kv𝑡 − v̂𝑡 k 2 /𝜂 ,      (16)
                                                             used during both phases of our approach. We use
where we use a value for 𝜂 of 0.5 and 0.05 for               identical parameters for both ANYmal and OP3,
ANYmal and OP3 respectively, to account for the              and for all reuse tasks. Experiments terminate
difference in expected velocities. For OP3 we                after a maximum number of environment steps
also found it useful to replace the instantaneous            and take 1.5 to 2 days to complete.
velocity v𝑡 with an exponentially filtered velocity
ṽ𝑡 , where we use a filter constant of 0.95. This
averages out the velocity over approximately a               Network Architecture We refer back to Fig-
gait cycle and allows the controller to “sway” the           ure 8 for an overview of the controller architec-
robot’s base more without affecting the reward.              tures. Furthermore Table 8 lists the various in-
                                                             puts for the separate neural network components
                                                             in our approach and their dimensionality. Un-
Ball Dribbling Similar to the controllable walk-             less otherwise mentioned we use tanh activations.
ing task, we generate ball target positions accord-          The imitation controller takes as input the MoCap
ing to a random process. The target position gets            reference frames 𝑥𝑡 as well as the previous latent


                                                                                                              27

## Page 28

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



Table 7 | Hyperparameter settings for (MO-)VMPO. Parameters are identical for ANYmal & OP3, and
for all reuse tasks. 𝑘 is the current number of environment steps processed.

                         Hyperparameter                         Imitation                          Reuse
                Number of parallel actors                         8192                             8192
             Number of environment steps                           3𝑒10                             3𝑒10
                               Optimizer                         ADAM                              ADAM
                            Learning rate                        1𝑒−4                              1𝑒−4
                                                                                 0.2 
              KL regularization coefficient          0.3 · 1 − 1 − min 1, 1.5𝑒10
                                                                            𝑘
                                                                                                    0.01
                               Batch size                            512                           512
                            Unroll length                             20                            20
            Target network update period                             100                           100
                       E-step advantages                          Top 50%                        Top 50%
                                                          1𝑒−2 for all terms except
                                        E-step 𝜖                                                    1𝑒−1
                                                           1𝑒−4 for current term
                                     M-step 𝜖𝜇                       1𝑒−1                           1𝑒−1
                                     M-step 𝜖Σ                       1𝑒−5                           1𝑒−5
                                    Discount 𝛾                       0.98                           0.99


command 𝑧𝑡 and encodes it using a two-layer MLP               𝑉 gets as input the ground truth state of the simu-
to output 𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑥𝑡 ) per Equation (3). Each       lation 𝑠𝑡 , the MoCap reference 𝑥𝑡 as well as embed-
layer has 1024 units and we also LayerNorm [84].              dings of the specific MoCap clip being imitated
In the reuse phase we replace the encoder with                and the randomized physics parameters. This
a new high-level policy 𝜋HL ( 𝑧𝑡 | 𝑧𝑡−1 , 𝑜 ≤𝑡 , 𝑦𝑡 ). We     then gets passed through a three-layer MLP with
concatenate 𝑧𝑡−1 , 𝑜𝑡 and 𝑦𝑡 and first pas them               1024 units per layer and LayerNorm, with a final
through an input normalisation layer. This is a               linear layer on top to predict the value(s). The
single linear layer with 256 outputs followed by              clip embedding is a lookup table that maps the
LayerNorm and activation, the output of which is              identified of the clip to a fixed-length real-valued
passed through a two-layer MLP with 256 units                 embedded that is learned together with the value
per layer and finally an LSTM [59] layer with                 function. The physics parameters are embedded
256 cells. We parameterize the output according               by first passing them through an input normalisa-
to Equation (7), with Σ 𝐻 𝐿 initialized to 0.5.               tion layer of 512 units and then a two-layer MLP
                                                              with 128 and 32 units. In the reuse phase we train
    The low-level controller is slightly more in-
                                                              a new value function, omit the clip embedding
volved. After an initial input normalisation layer
                                                              and replace 𝑥𝑡 by the task-specific observations
applied to the (noisy and delayed) proprioception
                                                              𝑦𝑡 .
𝑜𝑡 , it splits of in two branches. The first branch
is similar to 𝜋HL with a two-layer MLP with 256
units per layer and LSTM with 256 cells. The out-             Supplementary References
put of this branch is concatenated with the output
of the input normalisation layer and the latent               [67] M. Hutter, C. Gehring, D. Jud, A. Lauber,
command 𝑧𝑡 and passed to the second branch.                        C. D. Bellicoso, V. Tsounis, J. Hwangbo,
This is another two-layer MLP with 256 units                       K. Bodie, P. Fankhauser, M. Bloesch, et al.,
per layer. Finally the output of the two branches                  “ANYmal - a highly mobile and dynamic
is concatenated and followed by a single linear                    quadrupedal robot,” in 2016 IEEE/RSJ in-
layer to output 𝜋LL as in Equation (4), with Σ𝐿𝐿                   ternational conference on intelligent robots
initialized to 0.2.                                                and systems (IROS), pp. 38–44, IEEE, 2016.
  During the imitation phase, the value function
                                                              [68] J. Proakis, Digital Signal Processing: Prin-


                                                                                                               28

## Page 29

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors




Table 8 | The inputs for the neural networks in our approach and their dimensionality. Notation [ 𝑎, 𝑏]
indicates a dimensionality of 𝑎 for ANYmal and 𝑏 for OP3. See Table 2 for the list of parameters
included in the model randomizations. Note that 𝑜𝑡 are noisy and delayed, whereas 𝑠𝑡 are ground
truth values.

                                 Input                 Component                     Dimensionality
                     MoCap reference 𝑥𝑡          Relative body positions             [13, 20] × 3 × 5
                                                Relative body orientations           [13, 20] × 4 × 5
                     Latent command 𝑧𝑡                         —                         [12, 20]
                        Proprioception 𝑜𝑡              Joint positions                   [12, 20]
                                                      Position setpoints                 [12, 20]
                                                      Angular velocity                      3
                                                     Linear acceleration                    3
                                                       Gravity vector                       3
                          Walking obs. 𝑦𝑡               Target velocity                      3
                        Dribbling obs. 𝑦𝑡               Ball position                        3
                                                       Target position                       3
                   Ground truth state 𝑠𝑡               Joint positions                   [12, 20]
                                                     Position setpoints                  [12, 20]
                                                       Joint velocities                  [12, 20]
                                                       Linear velocity                      3
                                                      Angular velocity                      3
                                                    End-effector position                 4×3
                                                       Gravity vector                       3
             MoCap clip ID embedding                           —                           30
               Model randomizations                            —                        [238, 807]




                                                                                                             29

## Page 30

Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors



     ciples, Algorithms, And Applications, 4/E.                    T. Lillicrap, and N. Heess, “dm_control:
     Pearson Education, 2007.                                      Software and tasks for continuous control,”
                                                                   arXiv preprint arXiv:2006.12983, 2020.
[69] Robotis,      “OP3.”  https://emanual.
     robotis.com/docs/en/platform/                 [78] CMU Graphics Lab, “Carnegie Mellon
     op3/introduction/, 2017.                           University Graphics Lab Motion Cap-
                                                        ture Database.” http://mocap.cs.cmu.
[70] J. Hwangbo, J. Lee, A. Dosovitskiy, D. Belli-      edu/, 2003.
     coso, V. Tsounis, V. Koltun, and M. Hutter,
     “Learning agile and dynamic motor skills               [79] L. Hasenclever, F. Pardo, R. Hadsell,
     for legged robots,” Science Robotics, vol. 4,               N. Heess, and J. Merel, “CoMic: Com-
     no. 26, 2019.                                               plementary task learning & mimicry for
                                                                 reusable skills,” in International Conference
[71] S. Gangapurwala, M. Geisert, R. Orsolino,                   on Machine Learning, PMLR, 2020.
     M. Fallon, and I. Havoutis, “RLOC: Terrain-
     aware legged locomotion using reinforce-               [80] A. Abdolmaleki, S. H. Huang, L. Hasen-
     ment learning and optimal control,” arXiv                   clever, M. Neunert, F. Song, M. Zambelli,
     preprint arXiv:2012.03094, 2020.                            M. F. Martins, N. Heess, R. Hadsell, and
                                                                 M. Reidmiller, “A distributional view on
[72] A. v. d. Oord, S. Dieleman, H. Zen, K. Si-
                                                                 multi-objective policy optimization,” in Pro-
     monyan, O. Vinyals, A. Graves, N. Kalch-
                                                                 ceedings of the 37th International Conference
     brenner, A. Senior, and K. Kavukcuoglu,
                                                                 on Machine Learning (ICML), 2020.
     “Wavenet: A generative model for raw
     audio,” arXiv preprint arXiv:1609.03499,               [81] H. F. Song, A. Abdolmaleki, J. T. Springen-
     2016.                                                       berg, A. Clark, H. Soyer, J. W. Rae, S. Noury,
                                                                 A. Ahuja, S. Liu, D. Tirumala, et al., “V-
[73] X. B. Peng, E. Coumans, T. Zhang, T.-W. E.
                                                                 MPO: On-policy maximum a posteriori pol-
     Lee, J. Tan, and S. Levine, “Learning agile
                                                                 icy optimization for discrete and continuous
     robotic locomotion skills by imitating ani-
                                                                 control,” arXiv preprint arXiv:1909.12238,
     mals,” in Robotics: Science and Systems, 07
                                                                 2019.
     2020.
                                                            [82] L. Espeholt, H. Soyer, R. Munos, K. Si-
[74] M. Gleicher, “Retargetting motion to new
                                                                 monyan, V. Mnih, T. Ward, Y. Doron,
     characters,” in Proceedings of the 25th An-
                                                                 V. Firoiu, T. Harley, I. Dunning, S. Legg,
     nual Conference on Computer Graphics and
                                                                 and K. Kavukcuoglu, “IMPALA: Scalable dis-
     Interactive Techniques, SIGGRAPH ’98, (New
                                                                 tributed deep-rl with importance weighted
     York, NY, USA), p. 33–42, Association for
                                                                 actor-learner architectures,” arXiv preprint
     Computing Machinery, 1998.
                                                                 arXiv:1802.01561, 2018.
[75] H. Zhang, S. Starke, T. Komura, and
                                                            [83] Google, “Cloud tpu.” https://cloud.
     J. Saito, “Mode-adaptive neural networks
                                                                 google.com/tpu/, 2018.
     for quadruped motion control,” ACM Trans.
     Graph., vol. 37, July 2018.                            [84] J. L. Ba, J. R. Kiros, and G. E. Hin-
                                                                 ton, “Layer normalization,” arXiv preprint
[76] J. Merel, L. Hasenclever, A. Galashov,
                                                                 arXiv:1607.06450, 2016.
     A. Ahuja, V. Pham, G. Wayne, Y. W. Teh,
     and N. Heess, “Neural probabilistic motor              [85] S. Hochreiter and J. Schmidhuber, “Long
     primitives for humanoid control,” in Inter-                 Short-Term Memory,” Neural Computation,
     national Conference on Learning Representa-                 vol. 9, pp. 1735–1780, 11 1997.
     tions, 2019.

[77] Y. Tassa, S. Tunyasuvunakool, A. Muldal,
     Y. Doron, S. Liu, S. Bohez, J. Merel, T. Erez,


                                                                                                             30
