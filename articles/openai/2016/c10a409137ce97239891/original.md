# Transfer from Simulation to Real World through Learning Deep Inverse Dynamics Model

Source: https://arxiv.org/pdf/1610.03518

## Page 1

Transfer from Simulation to Real World through
                                                                  Learning Deep Inverse Dynamics Model
                                                                     Paul Christiano, Zain Shah, Igor Mordatch, Jonas Schneider,
                                                                 Trevor Blackwell, Joshua Tobin, Pieter Abbeel, and Wojciech Zaremba
                                                                                   OpenAI, San Francisco, CA, USA


                                            Abstract— Developing control policies in simulation is often      possible real worlds, but unfortunately tends to come at the
                                         more practical and safer than directly running experiments in        expense of performance in the one specific real world the




arXiv:1610.03518v1 [cs.RO] 11 Oct 2016
                                         the real world. This applies to policies obtained from planning      system is faced with.
                                         and optimization, and even more so to policies obtained from
                                         reinforcement learning, which is often very data demanding.             Adaptive methods, which is the topic of this paper, do
                                         However, a policy that succeeds in simulation often doesnt           not use the same policy for the entire family of possible
                                         work when deployed on a real robot. Nevertheless, often the          environments, but rather try to learn about the specific real
                                         overall gist of what the policy does in simulation remains valid     world the system is faced with. In principle, such methods
                                         in the real world. In this paper we investigate such settings,       can exploit the physics of the real world and behave in the
                                         where the sequence of states traversed in simulation remains
                                         reasonable for the real world, even if the details of the controls   optimal way.
                                         are not, as could be the case when the key differences lie in           Concretely, our work considers the following problem
                                         detailed friction, contact, mass and geometry properties. During     setting: We assume to be given a simulator and a method
                                         execution, at each time step our approach computes what the          for generating policies that perform well in simulation. The
                                         simulation-based control policy would do, but then, rather           goal is to leverage this to perform well in new real-world
                                         than executing these controls on the real robot, our approach
                                         computes what the simulation expects the resulting next state(s)     situations. To achieve this, a training period exists during
                                         will be, and then relies on a learned deep inverse dynamics          which an adaptation mechanism can be trained to learn to
                                         model to decide which real-world action is most suitable to          adapt from simulation to real world by collecting experience
                                         achieve those next states. Deep models are only as good as their     on the real system, but without having access to the new
                                         training data, and we also propose an approach for data collec-      real-world situations that the system will be evaluated on
                                         tion to (incrementally) learn the deep inverse dynamics model.
                                         Our experiments shows our approach compares favorably with           later.
                                         various baselines that have been developed for dealing with             We leverage the following intuition: Often policies found
                                         simulation to real world model discrepancy, including output         from simulation capture the high-level gist well (e.g., overall
                                         error control and Gaussian dynamics adaptation.                      trajectory), but fail to accurately capture some of the lower-
                                                                                                              level details, such as friction, stiction, backlash, hysteresis,
                                                               I. I NTRODUCTION
                                                                                                              precise measurements, precise deformation, etc. Indeed, this
                                            Many methods exist for generating control policies in             is the type of situation that motivates the work in this paper
                                         simulated environments, including methods based on motion            and in which we will be evaluating our approach (as well as
                                         planning, optimization, control, and learning. However, an           baselines).
                                         important practical challenge is that often there are discrep-          Note that while we assume that a method exists for
                                         ancies between simulation and the real world, which results          generating policies in simulation, our approach is agnostic
                                         in policies that work well in simulation yet perform poorly          to the details of this method, which could be based on
                                         in the real world.                                                   any techniques from motion planning, optimization, control,
                                            Significant bodies of work exist that strive to address           learning, and others, which return a policy, which could be a
                                         this challenge. One important line of work studies how to            model-predictive policy which uses the simulator in its inner
                                         improve simulators to better match reality, which involves           loop.
                                         improving simulation of contact, non-rigidity, friction, as             Our approach proceeds as follows: During execution on
                                         well as improving identification of physical quantities needed       a test trajectory, at each time step it computes what the
                                         for accurate simulation such as mass, geometry, friction             simulation-based control policy would do, but then, rather
                                         coefficients, elasticity. However, despite significant progress,     than executing these controls on the real robot, our approach
                                         discrepancies continue to exist, and more accurate simulation        computes what the simulation expects the next state(s) will
                                         can have the downside of being slower.                               be, and then relies on a learned deep inverse dynamics
                                            Another important line of work studies robustness of con-         model to decide which real-world action is most suitable
                                         trol policies, which could be measured through, for example,         to achieve those next states. As our experiments show, when
                                         gain and phase margins, and robust control methods exist             these inverse dynamics models are trained on sufficient data,
                                         that can optimize for these. Optimizing for robustness means         this results in compelling transfer from simulation to real
                                         finding control policies that apply across a wide range of           world, in particular with challenging dynamics involving

## Page 2

contact and collision. To collect the training data, there is      or fixed-wing UAVs [18]. Furthermore, individual physical
a training phase which proceeds the same way, but only has         effects also require specialized expert-designed models and
access to a poor inverse dynamics model, and then uses the         parameter identification methods, such as motor backlash
collected data to improve the model. Our experiments show          [17], hydraulic actuation [6], series elastic actuation [30], or
that having the training data collection be similar to the test    pneumatic actuation [36]. Our learned deep inverse dynamics
time conditions improves results significantly compared to         models are based on past histories of observed states and
data collection based on just applying random controls. To         in principle have the ability to model the above effects and
maximize data collection efficiency, target trajectories for       platforms in one simple unified method without requiring any
training are initially short (or cut short once significantly      domain-specific manual model design and identification.
deviating from the target).                                           To remove the need for explicit dynamics, learning of
   Our experiments validate the applicability of our approach      dynamics models has received much attention in recent years.
through two families of experiments: (i) Sim1 to Sim2 Trans-       A number of approaches learn forward dynamics models -
fer: To better understand the transfer capabilities, we first      functions mapping current state and action to a next state [24]
study transfer from one simulation (Sim1) to another simu-         [32]. Such functions can then be used to solve for actions
lation (Sim2). We consider several standard tasks: Reacher,        that lead to desired next state. Alternatively, inverse dynamics
Hopper, Cheetah, Humanoid from MuJoCo / OpenAI Gym                 models learn a mapping from current and next state to an
[38] [3]. For each experiment Sim2 has the same type               action that achieves the transition between the two [29], [4],
of robot as Sim1, but the physical properties are different        [25]. Such models are appealing because their output can be
(change in mass, link lengths, friction coefficients, torque       directly used for control, and is the model type we use in
scale and limits). (ii) Sim to Real Transfer with Fetch: In        this work. The data for model learning is typically gathered
this family of experiments we study transfer of policies that      in a batch fashion, either from random trajectories, or from
work well for a simulated Fetch robot onto a real Fetch robot.     representative demonstrations. This can be problematic if the
To calibrate performance, we consider as a baseline a PD           robot state trajectories resulting from policy execution do
controller tuned for our Fetch robot.                              not match the model training trajectories. An alternative is
   We compare our approach with output error control [24]          to learn dynamics models in an on-line fashion, constantly
and Gaussian Dynamics Adaptation [11], two established             adapting the model based on an incoming stream of observed
approaches to handle mismatch between simulation and real          states and actions [11] [28] [43] [22]. These approaches
world.                                                             however are slow to adapt to rapidly-changing dynamics
                     II. R ELATED WORK                             modes (such as those arising when making or breaking
                                                                   contact) and may be problematic when applied on robots
   Simulation has been an invaluable tool in advancing the         performing rapid motions. Another alternative is to iteratively
development of robotics and many simulation techniques             intertwine data collection and dynamics model learning [7]
have been developed over the years. Reduced coordinate             [10]. Such approaches concentrate training data in the regions
rigid multibody dynamics are especially suited for simulat-        of the state space that are relevant for task completion and
ing articulated robots [9]. Unfortunately, many significant        inspire the data collection procedure in our work.
physical effects may not be possible to model with such
simulation approaches. Flexible or inflatable bodies [35]             A number of options are available for representation of
[13], area contact [12], interaction with fluids [34] [31] are     learned dynamics functions, from linear functions [28] [43],
just a few of such examples. More accurate simulators, such        to Gaussian processes [2] [19] [7], to deep neural networks
as those based on Finite Element Method [14] can be used           [32] [11]. Linear functions are very efficient to evaluate
to more closely match such real world effects, but they can        and solve controls for, but have limited expressive power.
be extremely computationally intensive (requiring days to          Gaussian Processes are able to provide model uncertainty
compute seconds of simulation) and furthermore can be nu-          estimates, but are problematic to scale to large dataset sizes.
merically ill-conditioned, which makes them difficult to use       Deep neural networks are an expressive class of functions
within numerical trajectory or policy optimization methods.        independent of dataset size and are what we use in this work.
Our method allows the use of simple, high-performance, and            Our approach to transfer between simulator and the real
numerically smooth rigid body simulators (we use MuJoCo            world is based on adapting actions. There is a rich body of
[38]) for policy or trajectory optimization, while still being     work focusing on adapting policies, rather than actions in
able to adapt to complex effects present in the real world.        the context of reinforcement learning [37] [1] [5]. Another
   Even if a simulator were capable of modeling all the            alternative is to consider robust control methods in simulation
physical effects of interest, it would still require detailed      that produce policies that are robust to mismatch between
and accurate model parameters (such as mass distributions,         simulator and the real world [44] [27]. In addition to actions,
material properties, etc.). A significant body of research has     adaptation of states and observations between simulation
focused on identifying these parameters from observations of       and the real world is another challenging problem [41] [16]
robots’ behavior in the real world, but tend to require separate   [40] [8]. In the current work, we choose to focus solely on
specialized identification approaches and models for different     adaptation of actions and leave other types of adaptation for
robot platforms, such as legged robots [23], helicopters [26],     future work.

## Page 3

Target:
                                                                              target

                                                                                       Inverse Dynamics



  Source:
                                                                              source

                                                Policy                                 Forward Dynamics


Fig. 1. Overview of our method applied to Fetch robot in source simulator (bottom) and target physical world (top). Given an existing source domain
policy π and forward dynamics T , we learn inverse dynamics neural network φ and use it to generate actions atarget for the physical Fetch robot at any
given time instant.



                            III. M ETHOD                                     target environment.
                                                                                Rather than learning a policy for the target environment
A. Setting
                                                                             from scratch, we assume that we have access to a competent
   We study transfer from a source environment to a target                   policy πsource in the source environment. Such policy could
environment. Typically the source environment would be a                     be obtained through any of a variety of methods, includ-
simulator, and the target environment would be a physical                    ing motion planning, model-predictive or optimization-based
robot. However, in order to validate our method we start                     control, reinforcement learning, etc. Our approach is agnostic
by having simulator both in the source and in the target                     to how the policy πsource was obtained.
domain. This setup has merit in developing an experimental
understanding of our approach, as we can control the degree                  B. Transfer to the target environment
of variation between source and target environments. Our                        Rather than directly executing πsource in the target environ-
final experiments are in transfer from a simulator to the                    ment, we seek to transfer the high-level properties of πsource
physical robot.                                                              to be re-used in the target environment, but not its lower-level
   For each environment we denote the state space by S,                      specifics. Our approach is illustrated in Figure 1. During
the action space by A and the observation space by O.                        execution, we repeat the following at every time instant:
Points s ∈ S, a ∈ A, o ∈ O are states, actions, and                          consider the recent history of observations τ−k: , compute
observations. The state is not assumed observed. Overloading                 the action asource = πsource (τ−k: ) which our source policy
notation slightly, the agent makes noisy and incomplete                      prescribes for the source environment. Simulate what obser-
observations of the underlying system, o = o(s) ∈ O, which                   vation ônext = o(Tsource (τ−k: , asource )) would be attained
typically don’t expose some latent factors (e.g., fluctuating                at the next time step in the source environment, and then
temperature or motor backlash). The special situation where                  compute atarget = φ(τ−k: , ônext ). φ is a learned inverse
the state is observed is readily captured by having the                      dynamics model for the target environment, which takes in
observation function o(s) = s. The system forward dynamics                   the recent history of actions and observations, as well as
are given by a function from state-action pair to a new state:               the desired next observations, and produces the action in the
T (s, a) = s0 .                                                              target domain that leads as close as possible to the desired
   We use subscripts to explicitly distinguish between the                   observation ônext .
source environment and the target environment. For example,                     Putting this all together, we have:
Asource denotes the action space in the source environment,
                                                                                πtarget (τ−k: ) = φ(τ−k: , o(Tsource (τ−k: , πsource (τ−k: )))).
and Atarget denotes the action space in the target environ-
ment.                                                                           To be able to execute this approach, we assume that the
   A trajectory τ is a sequence of observations and actions:                 simulator provides a forward dynamics model Tsource that
(o1 , a1 , o2 , a2 , . . . ). We write τH:H+k to refer to the sub-           allows us to compute a reasonable estimate of the next state
sequence (oH , aH , . . . , oH+k−1 , aH+k−1 , oH+k ). We write               s0 and observation o(s0 ).
τ−k: to refer to the most recent k observations and k − 1                       If the learned inverse dynamics model is sufficiently
actions in a trajectory, and τ−1 to refer to the most recent                 accurate, then the next observation otarget after taking action
observation.                                                                 πtarget (τ−k: ) will be similar to ônext .
   A policy π is a mapping from observations to actions, that                   For this approach to be meaningful, it is assumed that
depends on the last k observations, prescribing a = π(τ−k: ).                source and target environments have the same actuated
Our goal is to find a policy πtarget that performs well in the               degrees of freedom. However, the actions taken by policies

## Page 4

πsource and πtarget may be very different from each other.
For example, the actuators may be calibrated differently, or
realistic actuators may have complex dynamics like fluctu-
ating temperature or gear backlash, which are not modeled
in simulation. The dimensionality of the action space may
even be different, for example when the target domain actions
                                                                    Fig. 2. Images of environments in our simulation experiments: Reacher,
may be over biarticular pairs of antagonistic cables or muscle      Hopper, Half Cheetah and Humanoid.
tendons, as in [21]. We have such flexibility in our method
because the actions generated by the policy πsource are never
directly used in the target space, but only through mediation       the neural network inputs are normalized to have mean 0
of the simulator and the anticipated next observation.              and variance 1 [20]. We then apply a sequence of two fully-
C. Training of the inverse dynamics model                           connected hidden layers with ReLU activations and 256 units
                                                                    each, followed by a fully-connected output layer, which gives
   We propose to collect trajectories in the physical environ-      the action a = φ(τ−k: , o).
ment, and to train a neural network that represents the inverse
dynamics model, i.e., that can (approximately) predict the
                                                                                             IV. E XPERIMENTS
action that will lead to the next observation. For a snippet of
a trajectory: τH:H+k and next observation oH+k+1 , we train            The purpose of our method is to adapt a policy from
a neural network φ to predict the preceding action aH+k :           a source environment to a target environment, with the
φ : (oH , aH , oH+1 , . . . , ak+H−1 , ok+H , ok+H+1 ) 7→ ak+H      key application being adaptation from simulation to real
                                                                    world. First, we measure adaptation capability between two
We incorporate history in our model and pick the history win-       simulators IV-A as this allows us to quantify most directly
dow parameter H to be large enough that φ can (implicitly)          the differences between source environment and target en-
infer any important latent factors or temporal dependencies         vironment. Then, we present results for adaptation from a
present in the dynamics.                                            simulation to a physical environment.
D. Data collection / Exploration
                                                                    A. Simulated Environments – Sim1 to Sim2 transfer
   At each point during training we have a preliminary
inverse dynamics model φ, which we can use to implement                We test our method on several simulated models in the
a preliminary policy πtarget . In order to collect training data    robotics simulator MuJoCo [38] using OpenAI Gym envi-
for our model, we execute this preliminary policy πtarget . We      ronment [3]. Therefore, both source and target environments
add noise to the prescribed actions for exploration, i.e., in       are in simulation. We perform experiments on the following
order to ensure that we have sufficiently diverse training data.    standard OpenAI Gym environments (Figure 2). In each case,
Adding too much noise will result in data collected too far         observation space consists of positions and velocities of all
from the target trajectories, adding too little noise will result   degrees of freedom.
in insufficient exploration and the inverse dynamics model             • Reacher. Two-link arm aiming toward a target location,
will improve very slowly. In our experiments we describe                 with a 11-dimensional observation space and 2 actua-
our noise settings. We found it helpful to not add noise                 tors. Arm end effector and target are included in the
at every time step. Adding noise too frequently steers the               observation.1
data collection too far away from the relevant parts of the            • Hopper. Two-dimensional model of a robot with a single
space for the task at hand. In simulation we can collect                 “foot” that moves by hopping, with a 12-dimensional
training samples very efficiently by setting the simulator to            observation space and 3 actuators.
the states that occur along a trajectory; in a physical system,        • Half-Cheetah. Two-dimensional model of a bipedal
the efficiency of collecting training data depends on the                robot with a 17-dimensional observation space and 6
amount of noise that can be injected into the controls before            actuators.
the robot moves far enough from the target trajectories that           • Humanoid. Three-dimensional model of a humanoid
its behavior is no longer useful for training. We also found             robot with a 376-dimensional observation space and 17
it more efficient to reset once the target execution starts              actuators.
deviating very far from what would have happened in the
                                                                    In each environment, we train our models to imitate an
source environment.
                                                                    “expert policy”. The expert policies are obtained from Trust
E. Inverse dynamics neural network architecture                     Region Policy Optimization [33] (source code by Ho et.
   All of our inverse dynamics models φ take as input               al [15]). We measure the performance of policies using
a sequence of k previous observations, k − 1 previous
                                                                      1 We modify the Gym environment by increasing the mass of the arm to
actions, and a target observation. Observations and actions
                                                                    be 34 kilograms, roughly in line with the physical Fetch robot. This has a
are concatenated into one large input vector for the neural         minimal effect on the original task, but it becomes relevant when we try to
net. As is common in current neural net learning practice,          adapt to a modified version of the task with different gravity.

## Page 5

Varying gravity




                                                                    Motor noise
                               Reacher                                                                         Hopper




                            Half-Cheetah                                                                     Humanoid




Fig. 3. Plots present robustness of expert policies and our adaptation method to differences between source environment and target environment. x-axis
measures how much target environment differs from the source environment. y-axis is the normalized cumulative amount of reward averaged over ten
random seeds. We observe that the expert policy performs well in small changes to environment, but is not robust to large changes. Baseline adaptation
methods achieve near-zero reward on contact-rich environments. By constrast, our adaptation method performs well in both small and large environment
changes - in part due to outputting action correction terms when enviornments are similar. We further gain minor improvement when the adaptation network
that is trained with a history windows.



a reward given by OpenAI gym [3].2 We normalize the                            be used for further training. We interrupt trajectories at a
performance measurement so that the performance of the                         random point in order to take a random action, and train the
expert policy is 1.                                                            model to predict the random action from the resulting state
   Note that our algorithm never observes the performance                      (as well as the history of recent states and actions). We report
of the adapted policy. This is important for our intended                      all of our training times in terms of the number of training
application; evaluating the performance of adapted policies                    samples that we collect. In the case when inverse dynamics
operating in the real world is typically more expensive than                   model includes history (as described in III-C), we use a
executing those policies, as it might, for example, require                    window size H = 2 for all the experiments.
instrumentation of the physical world with ground truth                           We compare our approach to several popular methods that
sensors. We only use the performance measures to determine                     have been developed to deal with simulation to real world
whether our method has successfully adapted the critical                       model discrepancy. The baselines we use are:
features of the expert policy.                                                    • Expert Policy. We perform no adaptation and directly
   To produce training data, we interleave learning with exe-                       use the actions of the policy obtained from source
cution in the target domain, executing the previous estimate                        domain in the new target domain. atarget = πsource .
of the inverse dynamics model φ to generate trajectories to                       • Output Error Control. We perform Model Predictive
                                                                                    Control in the target domain using an adapted version of
   2 These reward functions feature penalties for applying large torques; we
                                                                                    a dynamics model Tsource transferred from the source do-
remove these penalties, because they make it more difficult to interpret
results which require gravity compensation or for which there is motor              main. At each timestep, we use the current observation
noise.                                                                              and previous action to update the dynamics model, and

## Page 6

use the updated dynamics model to compute a policy us-          As expected, simply applying actions from an expert
     ing iterative LQR [39]. Output Error Control dynamics        policy from a source domain results in poor performance
     adaptation scheme adjusts the source dynamics model          on the target domain. Baselines that perform planning using
                          t                                       a locally Gaussian forward dynamics model that is adapted
                        Ttarget = Tsource + et
                                                                  online performed well with no additional training on the
     by an error term                                             target domain in environments with simple dynamics (e.g.,
                                                                  no contacts) such as Reacher and relatively slowly changing
         et = (1 − γ)et−1 + γ(ot − Tsource (ot−1 , at−1 ))        variation between the source and target domain. However,
    representing a decayed version of the error in Tsource in     we found these methods to be ineffective in contact-rich
    the target domain.                                            environments such as Hopper, Cheetah, and Humanoid, even
  • Gaussian Dynamics Adaptation. As the previous base-           in the source domain. Contacts induce discontinuities that
    line, we perform Model Predictive Control using it-           cause methods using locally linear dynamics approximations
    erative LQR on an adjusted dynamics model. The                to perform poorly. Unstable tasks like Hopper and Humanoid
    adjustment scheme in this case uses the source dynamics       are particularly poorly suited for these methods because
    model to form a local Gaussian prior p(ot , at , ot+1 ). We   small errors propogate over long trajectories, leading to
    update this prior according to the empirical mean and         episode termination.
    covariance of the data observed in target domain, and            Our method is also able to correct for slowly-varying
    condition it to form                                          noise and small changes to system dynamics. Moreover, it is
                                                                  able to adapt even in the presence of contact discontinuities
                       t
                     Ttarget = p(ot+1 | ot , at ).                that are extermeley challenging for approaches based Model
      This is the approach proposed and described in more         Predictive Control. Such approaches require solving an opti-
      detail in [11].                                             mization problem (iterative LQG) that can exploit the learned
                                                                  forward dynamics model and take it outside the regime it
   To test the capability of our method compared to the
                                                                  was trained on. By learning an inverse dynamics model, we
baseline methods, we consider two following challenging
                                                                  simply take the output of such models and avoid performing
differences between domains:
                                                                  potentially unstable numerical optimization.
   • Variation in Gravity. Target environment has a differ-
      ence in gravity from the source environment. Gravity                 Noise std.           none            0.2                   1.0
      differs in magnitude by 20% for locomotion tasks. The             Noise correlation       none     0.0    0.9      1.0    0.0   0.9   1.0
      Reacher task occurs in a plane; the expert policy is                 Number of training samples in thousands (smaller is better)
      trained in a horizontal plane and essentially unaffected                                         Hopper

      by gravity, and we test on planes that are rotated from      Adaptation without history   31       58     48       77    150    157   137
                                                                     Adaptation with history    24       31     29       28     70    121   47
      0◦ to 90◦ . On the Reacher task, our method is able to
                                                                     Learning from scratch                            about 1000
      adapt successfully to this significant dynamics change.                                        Humanoid
   • Motor Noise. Before an action a is sent to the robot,
                                                                   Adaptation without history   13       15     20       16    N/A    N/A   155
      it is perturbed by adding a noise term to obtain a0 =          Adaptation with history    16       17     19       16    N/A    N/A   54
      a + t . We experiment with two variants, where this           Learning from scratch                            about 70000
      noise is independent on each time step, as well as          Fig. 4. Table presents the number of samples required to converge to 3/4
      where this noise varies slowly and is correlated over       of the expert policy’s performance, running on our simulated environments
      time. Such noise is more representative of fluctuating      with additive noise. The method requires more samples in the presence
                                                                  of noise. Including history typically reduces the complexity of the learning
      environmental conditions, or latent physical effects like   problem. As a comparison, the fastest RL algorithms posted to OpenAI Gym
      temperature changes.                                        as of submission require 70 million samples to converge to 75% performance
   In many cases, only small corrections to the source domain     on Humanoid, and about a million samples to converge to 75% performance
                                                                  on Hopper, so these running times are about two orders of magnitude faster
actions are necessary to adapt to target domain. In such a        than those required to learn policies directly.
setting, it may be beneficial for φ to output a correction
term rather than an action directly:
                                                                  B. Physical interaction – Sim to Real transfer
             atarget = asource + φ(τ−k: , ônext ).
                                                                     We test our method on transferring trajectories from a
This has the downside of directly requiring actions from the      simulated source domain to the target domain, which is
source domain, but tends to result in better performance          physical Fetch robot [42]. We control the robot using position
when the domains are similar. We use such a correction            control and stock firmware based on ROS in 10Hz frequency.
formulation for motor noise standard deviations below 0.3            The tasks consider control of the arm, and our metric
and for all locomotion experiments with varying gravity. In       measures normalized distance between observations achieved
such cases, we also found it most helpful to pre-train the        in the simulator by the trajectory and observations achieved
model on trajectories produced by the expert policy.              on the physical robot. The task is an agile back-and-forth
   Figure 3 summarizes our results, and Table 5 presents          swing of an arm where middle of the arm is pulled by a
sample complexity of our method.                                  bungee cord. Our action adaptation method is able to adjust

## Page 7

to this condition by adapting and exerting the necessary about                    [7] Marc Peter Deisenroth and Carl Edward Rasmussen. Pilco: A model-
of torque. As a baseline we use PD controller with targets                            based and data-efficient approach to policy search. In In Proceedings
                                                                                      of the International Conference on Machine Learning, 2011.
being states experienced in the simulator. Table 5 summarizes                     [8] Jeff Donahue, Yangqing Jia, Oriol Vinyals, Judy Hoffman, Ning
our results.                                                                          Zhang, Eric Tzeng, and Trevor Darrell. Decaf: A deep convolutional
                                                                                      activation feature for generic visual recognition. In ICML, pages 647–
                         Task                                                         655, 2014.
                                  Swings limited with a bungee cord               [9] Roy Featherstone. Rigid Body Dynamics Algorithms. Springer-Verlag
           Method
                                                                                      New York, Inc., Secaucus, NJ, USA, 2007.
               Our method                3.72% ± 0.020%                          [10] Chelsea Finn, Sergey Levine, and Pieter Abbeel. Guided cost learn-
              PD controller              4.49% ± 0.050%                               ing: Deep inverse optimal control via policy optimization. CoRR,
                                                                                      abs/1603.00448, 2016.
Fig. 5. Table presents average distance and varaince to the desired trajectory   [11] Justin Fu, Sergey Levine, and Pieter Abbeel. One-shot learning
for our method and PD baseline, averaged over 10 trials.                              of manipulation skills with online dynamics adaptation and neural
                                                                                      network priors. CoRR, abs/1509.06841, 2015.
                                                                                 [12] G. Gilardi and I. Sharf. Literature survey of contact dynamics
              V. D ISCUSSION AND F UTURE W ORK                                        modelling. Mechanism and Machine Theory, 37(10):1213 – 1239,
                                                                                      2002.
   We have presented a general method to adapt actions of                        [13] Abhishek Gupta, Clemens Eppner, Sergey Levine, and Pieter Abbeel.
policies developed in one domain such as simulation to a                              Learning dexterous manipulation for a soft robotic hand from human
                                                                                      demonstration. CoRR, abs/1603.06348, 2016.
different domain such as the physical world. We achieve                          [14] Karlsson Hibbitt and Sorensen. ABAQUS/CAE User’s Manual. Hibbitt,
this by learning a deep inverse dynamics model that is                                Karlsson & Sorensen, Incorporated, 2002.
trained on the behavior of the physical robot. Our method                        [15] Jonathan Ho and Stefano Ermon. Generative adversarial imitation
                                                                                      learning. arXiv preprint arXiv:1606.03476, 2016.
is successfully able to adapt complex control policies for                       [16] Judy Hoffman, Erik Rodner, Jeff Donahue, Trevor Darrell, and Kate
aggressive reaching and locomotion on scenarios involving                             Saenko. Efficient learning of domain-invariant image representations.
contact, hysteresis effects in the form of time-correlated                            arXiv preprint arXiv:1301.3224, 2013.
                                                                                 [17] GE Hovland, S Hanssen, E Gallestey, S Moberg, T Brogardh, S Gun-
noise, and significant differences between environments.                              narsson, and M Isaksson. Nonlinear identification of backlash in
However to bring about robots that truly generalize in the                            robot transmissions. In Proceedings of the 33rd ISR (International
physical world, in addition to action adaptation it is necessary                      Symposium on Robotics), 2002.
                                                                                 [18] Thomas Ingebretsen. System identification of unmanned aerial vehi-
to also adapt states and observations between simulation and                          cles. 2012.
physical world. We currently assume observations generated                       [19] Jonathan Ko and Dieter Fox. Gp-bayesfilters: Bayesian filtering using
by our simulator match closely to physical observations,                              gaussian process prediction and observation models. Auton. Robots,
                                                                                      27(1):75–90, 2009.
which is reasonable when considering sensors such as joint                       [20] Alex Krizhevsky, Ilya Sutskever, and Geoffrey E. Hinton. Imagenet
positions, but is it not reasonable to expect simulated visual                        classification with deep convolutional neural networks. In F. Pereira,
or depth sensors to match the high fidelity of the real world.                        C. J. C. Burges, L. Bottou, and K. Q. Weinberger, editors, Advances in
                                                                                      Neural Information Processing Systems 25, pages 1097–1105. Curran
This work only focused on action adaptation. In the future                            Associates, Inc., 2012.
we plan to experiment with observation adaptation methods,                       [21] Yoonsang Lee, Moon Seok Park, Taesoo Kwon, and Jehee Lee.
such as [41] for instance. Additionally, our approach can be                          Locomotion control for many-muscle humanoids. ACM Trans. Graph.,
                                                                                      33(6):218:1–218:11, November 2014.
applied to a setting where we do not even observe the actions                    [22] Ian Lenz, Ross Knepper, and Ashutosh Saxena. Deepmpc: Learning
taken in the source domain. This presents exciting future                             deep latent features for model predictive control. In RSS, 2015.
opportunities to apply our method to use solely observations                     [23] Michael Yurievich Levashov. Modeling, System Identification, and
                                                                                      Control for Dynamic Locomotion of the LittleDog Robot on Rough
in the source domain (such as driving dashboard camera                                Terrain. PhD thesis, Citeseer, 2012.
recording, for example) to recover and adapt actions for a                       [24] L. Ljung. System Identification: Theory for the User. Prentice Hall
corresponding driving policy.                                                         information and system sciences series. Prentice Hall PTR, 1999.
                                                                                 [25] Franziska Meier, Daniel Kappler, Nathan Ratliff, and Stefan Schaal.
                                R EFERENCES                                           Towards robust online inverse dynamics learning. In Proceedings of
                                                                                      the IEEE/RSJ Conference on Intelligent Robots and Systems. IEEE,
 [1] Samuel Barrett, Matt E. Taylor, and Peter Stone. Transfer learning               2016.
     for reinforcement learning on a physical robot. In Ninth International      [26] Bernard Mettler, Mark B. Tischler, and Takeo Kanade. System iden-
     Conference on Autonomous Agents and Multiagent Systems - Adaptive                tification of small-size unmanned helicopter dynamics. In Presented
     Learning Agents Workshop (ALA), May 2010.                                        at the American Helicopter Society 55th Forum, May 1999.
 [2] Joschka Boedecker, Jost Tobias Springenberg, Jan Wlfing, and Martin         [27] Igor Mordatch, Kendall Lowrey, and Emanuel Todorov. Ensemble-
     Riedmiller. Approximate real-time optimal control based on sparse                cio: Full-body dynamic motion planning that transfers to physical
     gaussian process models. In Adaptive Dynamic Programming and                     humanoids. In Intelligent Robots and Systems (IROS), 2015 IEEE/RSJ
     Reinforcement Learning (ADPRL), 2014.                                            International Conference on, pages 5307–5314. IEEE, 2015.
 [3] Greg Brockman, Vicki Cheung, Ludwig Pettersson, Jonas Schneider,            [28] Igor Mordatch, Nikhil Mishra, Clemens Eppner, and Pieter Abbeel.
     John Schulman, Jie Tang, and Wojciech Zaremba. Openai gym. arXiv                 Combining model-based policy search with online model learning
     preprint arXiv:1606.01540, 2016.                                                 for control of physical humanoids. In Proceedings of the IEEE
 [4] R. Calandra, S. Ivaldi, M. Deisenroth, E. Rückert, and J. Peters. Learn-        International Conference on Robotics and Automation, 2016.
     ing inverse dynamics models with contacts. In IEEE International            [29] D. Nguyen-Tuong and J. Peters. Using model knowledge for learning
     Conference on Robotics and Automation, pages 3186–3191, 2015.                    inverse dynamics. pages 2677–2682, Piscataway, NJ, USA, May 2010.
 [5] Mark Cutler, Thomas J Walsh, and Jonathan P How. Real-world                      Max-Planck-Gesellschaft, IEEE.
     reinforcement learning via multifidelity simulators. IEEE Transactions      [30] Nicholas Paine, Joshua S. Mehling, James Holley, Nicolaus A. Rad-
     on Robotics, 31(3):655–671, 2015.                                                ford, Gwendolyn Johnson, Chien-Liang Fok, and Luis Sentis. Actu-
 [6] Benoit Boulet Laeeque Daneshmend. System identification and                      ator control for the nasa-jsc valkyrie humanoid robot: A decoupled
     modelling of a high performance hydraulic actuator. In Eds.), Lecture            dynamics approach for torque control of series elastic robots. Journal
     Notes in Control and Information Sciences. Springer Verlag, 1992.                of Field Robotics, 32(3):378–396, 2015.

## Page 8

[31] Zherong Pan, Chonhyon Park, and Dinesh Manocha. Robot motion
     planning for pouring liquids. In Proceedings of the Twenty-Sixth
     International Conference on Automated Planning and Scheduling,
     ICAPS 2016, London, UK, June 12-17, 2016., pages 518–526, 2016.
[32] Ali Punjani and Pieter Abbeel. Deep learning helicopter dynamics
     models. In 2015 IEEE International Conference on Robotics and
     Automation (ICRA), pages 3223–3230. IEEE, 2015.
[33] John Schulman, Sergey Levine, Philipp Moritz, Michael I Jordan,
     and Pieter Abbeel.      Trust region policy optimization.       CoRR,
     abs/1502.05477, 2015.
[34] Jie Tan, Yuting Gu, Greg Turk, and C. Karen Liu. Articulated
     swimming creatures. In ACM SIGGRAPH 2011 papers, SIGGRAPH
     ’11, pages 58:1–58:12. ACM, 2011.
[35] Jie Tan, Greg Turk, and C. Karen Liu. Soft body locomotion. ACM
     Trans. Graph., 31(4):26:1–26:11, 2012.
[36] Yuval Tassa, Tingfan Wu, Javier Movellan, and Emanuel Todorov.
     Modeling and identification of pneumatic actuators. In 2013 IEEE
     International Conference on Mechatronics and Automation, pages
     437–443. IEEE, 2013.
[37] Matthew E Taylor and Peter Stone. Transfer learning for reinforcement
     learning domains: A survey. Journal of Machine Learning Research,
     10(Jul):1633–1685, 2009.
[38] Emanuel Todorov, Tom Erez, and Yuval Tassa. Mujoco: A physics
     engine for model-based control. In 2012 IEEE/RSJ International
     Conference on Intelligent Robots and Systems, pages 5026–5033.
     IEEE, 2012.
[39] Emmanuel Todorov and Weiwei Li. A generalized iterative LQG
     method for locally-optimal feedback control of constrained nonlinear
     stochastic systems. In American Control Conference, 2005. Proceed-
     ings of the 2005, pages 300–306 vol. 1. IEEE, June 2005.
[40] Eric Tzeng, Coline Devin, Judy Hoffman, Chelsea Finn, Xingchao
     Peng, Sergey Levine, Kate Saenko, and Trevor Darrell. Towards
     adapting deep visuomotor representations from simulated to real
     environments. CoRR, abs/1511.07111, 2015.
[41] Eric Tzeng, Judy Hoffman, Trevor Darrell, and Kate Saenko. Simulta-
     neous deep transfer across domains and tasks. CoRR, abs/1510.02192,
     2015.
[42] Melonee Wise, Michael Ferguson, Derek King, Eric Diehr, and David
     Dymesich. Fetch and freight: Standard platforms for service robot
     applications. Workshop on Autonomous Mobile Service Robots, 2016.
[43] Michael C. Yip and David B. Camarillo. Model-Less Feedback
     Control of Continuum Manipulators in Constrained Environments.
     IEEE Transactions on Robotics, 30(4):880–889, August 2014. 00005.
[44] Kemin Zhou and John Comstock Doyle. Essentials of robust control,
     volume 104. Prentice hall Upper Saddle River, NJ, 1998.
