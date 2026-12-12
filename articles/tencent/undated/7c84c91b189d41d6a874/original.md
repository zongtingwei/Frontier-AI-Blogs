# Hy-Embodied-VLM-1.0: Efficient Physical-World Agents

Source: https://raw.githubusercontent.com/Tencent-Hunyuan/HY-Embodied/master/hy_embodied_vlm_1_0_tech_report.pdf

## Page 1

Hy-Embodied-VLM-1.0: Efficient Physical-World Agents

Tencent Robotics X                       Hy Vision Team                      Futian Laboratory



     Building capable embodied agents requires not only multimodal perception and
     understanding, but also agentic capabilities for reasoning about actions, adapt-
     ing to evolving situations, and interacting with the physical world. In this re-
     port, we introduce Hy-Embodied-VLM-1.0, an efficient and powerful embodied
     foundation model specifically designed for embodied agents operating in the
     physical world. To cultivate such capabilities from the pre-training stage onward,
     we define an action-centric capability taxonomy comprising three progressive
     dimensions: Action-Relevant State Understanding, Action–Transition Reasoning,
     and Sequential and Adaptive Reasoning. Guided by this taxonomy, we develop
     a systematic data pipeline and curate data mixtures spanning both pre-training
     and post-training. To deliver strong physical-world understanding and interaction
     capabilities while supporting latency-sensitive deployment, we build our model
     on the Hy3-A3B language backbone and the Hy-ViT2 vision encoder. Its efficient
     Mixture-of-Experts architecture combines strong model capacity with high infer-
     ence efficiency. We evaluate Hy-Embodied-VLM-1.0 on a comprehensive suite of
     38 benchmarks covering embodied perception, physical-world understanding,
     and embodied reasoning. The model achieves the best performance among sim-
     ilarly sized models on 19 of the 38 benchmarks and substantially outperforms
     strong competitors, including Qwen3.6-A3B and Cosmos 3. Compared with the
     previous-generation Hy-Embodied-0.5 MoT-2B, Hy-Embodied-VLM-1.0 improves
     average performance by 8.4%. Despite activating only 3B parameters, it achieves
     performance close to that of the previous-generation model with 32B activated
     parameters. Beyond static benchmark evaluation, Hy-Embodied-VLM-1.0 also
     demonstrates strong performance on embodied agentic tasks requiring multi-turn
     interaction and long-horizon reasoning.

     Github: github.com/Tencent-Hunyuan/HY-Embodied
     Model: huggingface.co/tencent/Hy-Embodied-VLM-1.0



      From understanding the world                     to acting and predicting transitions                  to long-horizon adaptation and recovery



          Action-Relevant State                      Action-Transition                Sequential and Adaptive                               Average
             Understanding                              Reasoning                           Reasoning                                 (All 38 Benchmarks)


                                                                                                                       
                                                                                    
                                                                                                                
                                                                                                                                                  
                                                                                            
                                                                                                                                           
                      
                                                                                                
                                                                                                                                
             
                                            




          Hy-Embodied-VLM-1.0 (A3B) / Hy-Embodied-0.5 R
            R                                        (MoT-2B)U   V   R                 T (8B)
                                                                            Cosmos3-Nano                 G     G S             (
                                                                                                               Embodied-R1.5 (8B)      (                  U V
                                                                                                                                                Qwen3.6 (A3B)
              G UV      G                                VR                                        VR


Fig. 1: Performance Comparison. Hy-Embodied-VLM-1.0 consistently outperforms strong
VLM baselines of comparable scale across the three capability levels of our embodied
intelligence taxonomy, achieving the best overall performance across all 38 benchmarks.


                                                                               1

## Page 2

Contents



1   Introduction                                                                                    3
2   Data and Taxonomy                                                                               4
    2.1 Taxonomy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        4
    2.2 Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    6
         2.2.1 Pre-training Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        6
         2.2.2 Supervised Fine-tuning Data . . . . . . . . . . . . . . . . . . . . . . .            7
         2.2.3 Reinforcement Learning Data . . . . . . . . . . . . . . . . . . . . . . .            9
3   Model Architecture                                                                             10
4 Training                                                                                         11
  4.1 Pre-Training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       11
  4.2 Mid-Training & SFT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         12
  4.3 Reinforcement Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           12
       4.3.1 Policy Optimization with GRPO . . . . . . . . . . . . . . . . . . . . .               12
       4.3.2 Task-Aware Embodied Rewards . . . . . . . . . . . . . . . . . . . . .                 13
       4.3.3 Stage I: Reasoning-Elicitation RL . . . . . . . . . . . . . . . . . . . . .           14
       4.3.4 Stage II: Reward-Specialized RL . . . . . . . . . . . . . . . . . . . . .             15
  4.4 Rejection-Sampling Fine-Tuning . . . . . . . . . . . . . . . . . . . . . . . . .             15
       4.4.1 Reasoning Data Synthesis via Rejection Sampling . . . . . . . . . . .                 15
       4.4.2 Reasoning Internalization . . . . . . . . . . . . . . . . . . . . . . . . .           16
5   Evaluation                                                                                     16
    5.1 Action-Relevant State Understanding . . . . . . . . . . . . . . . . . . . . . .            17
    5.2 Action-Transition Reasoning . . . . . . . . . . . . . . . . . . . . . . . . . . . .        19
    5.3 Sequential and Adaptive Reasoning . . . . . . . . . . . . . . . . . . . . . . .            20
    5.4 Vision-Language Navigation . . . . . . . . . . . . . . . . . . . . . . . . . . .           23
        5.4.1 Instruction-Following Navigation on R2R-CE . . . . . . . . . . . . .                 23
        5.4.2 Zero-Shot Object-Goal Navigation on MP3D . . . . . . . . . . . . . .                 24
6   Conclusion                                                                                     24
A Contributors                                                                                     31
B Visualizations                                                                                   32




                                                  2

## Page 3

1   Introduction

Agents operating in the digital world have made remarkable progress in recent
years (Google, 2025; OpenAI, 2025; Anthropic, 2025; DeepSeek-AI et al., 2024; Park et al.,
2023; Yang et al., 2024a; Xie et al., 2024), exhibiting increasingly strong capabilities for multi-
step interaction, tool use, and long-horizon reasoning. These advances have enabled agents
to autonomously pursue complex goals through iterative perception, reasoning, and action.
Extending such agentic capabilities to the physical world, however, requires more than fun-
damental multimodal perception, understanding, and reasoning (Liu et al., 2023; Bai et al.,
2023). Models need to reason about and execute actions, understand how the environment
evolves in response to their actions, and continuously adapt their behavior to changing phys-
ical conditions. Developing these capabilities remains a significant challenge. To address
these challenges and build generalizable, high-performing agents for the physical world,
we develop an action-centric capability taxonomy consisting of three progressive levels.
Action-Relevant State Understanding focuses on accurately and robustly understanding
the states of the agent and its environment, including fundamental physical properties,
three-dimensional spatial structures, and embodiment-related attributes. Action–Transition
Reasoning focuses on understanding actions and agent–environment interactions, planning
basic actions, and reasoning about their consequences and the underlying physical princi-
ples. Sequential and Adaptive Reasoning further extends these capabilities to complex,
long-horizon action sequences, requiring models to reason over past actions and future
goals and to perform reflection, repair, and recovery during complex interactions.
In this report, we introduce Hy-Embodied-VLM-1.0, an efficient and powerful embodied
foundation model specifically designed for embodied agents operating in the physical world.
Hy-Embodied-VLM-1.0 continues the central vision of the Hy-Embodied series: transferring
the broad intelligence developed in the digital world to agents that perceive, reason, and act
in the physical world. Following the Vision-Language Model paradigm (Liu et al., 2023),
we leverage the extensive knowledge and reasoning capabilities of language models, retain
strong multimodal perception and understanding, and extend these capabilities toward
action-centric reasoning and interaction in physical environments. As a substantial upgrade
over Hy-Embodied-0.5, Hy-Embodied-VLM-1.0 introduces major improvements in both
data and model design. On the data side, our action-centric capability taxonomy guides
the construction of a systematic data pipeline and carefully designed mixtures across pre-
training and post-training. On the model side, we integrate the Hy3-A3B language backbone
with the Hy-ViT2 vision encoder (Hunyuan Vision Team et al., 2025; Yu et al., 2026) and
adopt an efficient Mixture-of-Experts (Shazeer et al., 2017) architecture, enabling strong
physical-world understanding and interaction capabilities while maintaining high inference
efficiency for latency-sensitive deployment.
Evaluation continues to play a central role in the development of Hy-Embodied-VLM-1.0.
To more comprehensively assess the capabilities required by physical-world agents, we
substantially expand our evaluation suite to 38 benchmarks. These benchmarks span three
progressive capability levels, ranging from fine-grained multimodal and environmental per-
ception, through action and interaction understanding, to complex agentic tasks requiring
sequential decision-making and long-horizon reasoning. We compare Hy-Embodied-VLM-
1.0 with three recent state-of-the-art models of comparable scale: Qwen3.6-A3B (Qwen
Team, 2026b), NVIDIA Cosmos 3-8B (Agarwal et al., 2026), and Embodied-R1.5-8B (Yuan
et al., 2026). Among the compared models, Hy-Embodied-VLM-1.0 ranks first on 19 of
the 38 benchmarks and second on another 11. It also achieves the highest average perfor-
mance across all three capability categories, outperforming the strongest competing model,
Qwen3.6-A3B, by 4.4% on average. Compared with the previous-generation Hy-Embodied-
0.5 MoT-2B, our model improves average performance by 8.4%. Moreover, with only 3B
activated parameters—approximately one-tenth of those used by the previous-generation
A32B model—it achieves nearly comparable overall performance. These results demonstrate
that Hy-Embodied-VLM-1.0 delivers substantial gains in both capability and computational
efficiency. We further assess the model on vision-and-language navigation tasks that place

                                                3

## Page 4

1 Action-Relevant State Understanding                                              2 Action-Transition Reasoning                                              3 Sequential and Adaptive Reasoning
              Understand what is present, how it is                                           Select a valid action and reason                                          Compose and revise decisions over long
               organized, and what is actionable.                                              about the transition it induces.                                        horizons using history, goals and feedback.

    Physical & Semantic Perception                                             Interaction Understanding                                                     Long-Horizon Composition & Planning
                                                                                                               Participants     Interaction Semantics
    • Counting & Pointing       Counting     Attribute          Depth          • Human-Robot Interaction                                                     • Causal Action Ordering
    • Attributes & States                                                      • Participants & Targets                                                      • Progress-aware Continuation
    • Depth & Metric                                                           • Interaction Semantics                                                       • Multi-step Skill Composition
    • Object Recognition                                                       • Temporal Localization                                                       • Goal Decomposition

    Spatial Reasoning                      3D Relation      Multi-view         Action Decision & Grounding            Trajectory / Visual Trace              Vision-Language Navigation (VLN)
    • Multi-view Correspondence                                                • Next-action / Skill Selection                                               • Language Goal Following
    • Distance & Orientation Placement                                         • Target Object / Part                                                        • Egomotion & History
                                                 Distance      Orientation
    • 3D Relations                                                             • Action Point Prediction
                                                                                                            Target Object      Task-based Grounding          • Map Reasoning
    • Perspective & Pose                                                       • Trajectory / Visual Trace                                                   • Multi-Step Navigation
    • Placement                                                                • Task-based Grounding                                                        • Wrong-turn Recovery


                                           Task Objects Functional Parts                                                            Action Mechanism
    Robotics-Centric Understanding                                             Physical Feasibility & Local Effects                                          Reflection, Repair and Recovery
    • Robot Embodiment & Viewpoint                                             • Spatial Preconditions                                                       • Failure Detection
    • Task-relevant Objects  Manipulation Regions             Placement        • Physical Executability                       Postconditions                 • Causal Analysis
    • Functional Parts                                                         • Action Mechanism                                                            • Counterfactual Reasoning
    • Manipulation Regions                                                     • Postconditions                                                              • Plan Repair & Recovery
    • Placement for Robot                                                      • Immediate Stage Change                                                      • Replanning & Continuation

                Output: Action-relevant State 𝜔!                                   Output: Action 𝑎! , Target / Trajectory, Transition Δ!                    Output: Next Action / Plan, Diagnosis Recovery Instruction
        (Objects, Geometry, Robot State, Affordance, …)                         (Preconditions Satisfied, Observed or Expected Change)                            (Conditioned on History, Goal and Feedback)
                                                                                           Capability Progression
                Understand the World (State)                                  Act and Observe Change (Local Causal Transition)                                     Plan Ahead, Adapt, and Recover Over Time

                                                                  First, the agent builds an action-                  Then, it selects a valid action and                         Finally, it composes actions over long
    Embodied intelligence arises from                             relevant understanding of the                       understands the interaction and                             horizons, tracks progress and adapts
    a hierarchy of causal reasoning                               current physical state.                             change it causes in the world.                              when execution deviates from goals.
    from state to long-horizon behavior.
                                                         Perception          Spatial     Robotics                Interaction          Action        Feasibility               Planning     Navigation      Reflection



Fig. 2: Capability Taxonomy of Hy-Embodied-VLM-1.0. We organize embodied intelligence
into a three-level hierarchy that progresses from action-relevant state understanding, to
action-transition reasoning, and finally to sequential and adaptive reasoning. The first level
builds an actionable representation of the current physical scene; the second level grounds
immediate actions and reasons about the local transitions they induce; and the third level
composes and revises decisions over time through planning, navigation, reflection, and
recovery. This taxonomy guides our data construction and benchmark evaluation, linking
perception, action, and feedback into a unified capability progression.


greater demands on systematic interaction and long-horizon decision-making. On the R2R-
CE benchmark (Anderson et al., 2018; Krantz et al., 2020), our model achieves state-of-the-art
performance among methods in the RGB-only setting. It also exhibits strong zero-shot navi-
gation capabilities on the Matterport3D Object Goal Navigation task (Chang et al., 2017),
demonstrating its ability to transfer physical-world understanding and agentic reasoning to
challenging interactive environments.


2        Data and Taxonomy

2.1        Taxonomy

Embodied foundation models are expected to operate in physical environments where per-
ception, reasoning, and decision-making are tightly coupled. Unlike general-purpose VLMs,
which primarily answer visual questions or describe image content, embodied models must
understand the physical world in an action-relevant manner. This requires recognizing
entities and their properties, reasoning about spatial and robotic constraints, understanding
interactions and potential state changes, and supporting temporally extended decision-
making under goals and feedback. To systematically characterize these requirements, we
introduce a capability taxonomy for Hy-Embodied-VLM-1.0.
As illustrated in Figure 2, the taxonomy organizes embodied capabilities into three concep-
tual levels: Action-Relevant State Understanding, Action-Transition Reasoning, and Sequential
and Adaptive Reasoning. These levels describe a broad progression of capabilities, from un-
derstanding the current physical state, through reasoning about actions and local state

                                                                                                             4

## Page 5

transitions, to planning, navigation, and recovery over extended horizons. Rather than
prescribing a fixed inference procedure, the taxonomy serves as a unified framework that
connects capability formulation with targeted data construction and benchmark evaluation,
ensuring consistency across model development and empirical assessment.

Action-Relevant State Understanding. The first level focuses on understanding the current
physical scene in an action-relevant manner. For embodied agents, perception is not limited
to object recognition or image captioning; it should provide useful information for down-
stream interaction, such as objects, parts, attributes, states, geometry, robot-centric cues,
affordances, and task-relevant conditions. We decompose this level into three complemen-
tary capabilities: physical and semantic perception, spatial reasoning, and robotics-centric
understanding.
Physical and Semantic Perception provides the basic visual grounding needed for embodied
reasoning. It includes object and part recognition, counting and pointing, attribute and state
understanding, as well as depth and metric estimation. These capabilities allow the model
to identify what is present in the scene and describe the physical or semantic properties that
may affect later decisions.
Spatial Reasoning extends visual perception to the geometric structure of the environment. It
covers 3D geometry and relations, metric distance and orientation, perspective taking, pose
reasoning, multi-view correspondence, spatial memory, free-space and placement reasoning,
and scene reconstruction. These abilities help the model understand where entities are
located, how they are organized, and how spatial structure changes or remains consistent
across viewpoints and observations.
Robotics-Centric Understanding further connects scene understanding to robot operation.
It emphasizes the robot’s embodiment and viewpoint, task-relevant objects, functional
parts, affordances, manipulation regions, and feasible placement regions. This capability is
important because an embodied model must not only understand the scene as an observer,
but also identify which objects, regions, and constraints are relevant for a robot to act.
Together, these capabilities characterize the model’s ability to form action-relevant scene
understanding. They provide the foundation for downstream embodied reasoning by
grounding objects, geometry, robotic context, affordances, and physical constraints in the
current environment.

Action-Transition Reasoning. The second level focuses on reasoning about actions, interac-
tions, and the local changes associated with them. While state understanding describes what
is currently true in the environment, embodied decision-making also requires the model to
understand what can be done, where an action should be applied, and how the scene may
change after an action or interaction. We organize this level into interaction understanding,
action decision and grounding, and physical feasibility with local effects.
Interaction Understanding captures the ability to recognize and interpret interactions among
humans, robots, and objects. It includes identifying participants and targets, understanding
interaction semantics, and localizing interactions over time. This capability is especially
important for embodied scenarios where the model must reason about ongoing human-
object, robot-object, or human-robot activities rather than isolated static objects.
Action Decision and Grounding concerns immediate action-oriented reasoning. Given a scene
and a task context, the model should be able to identify plausible next actions or skills,
ground them to target objects or functional parts, predict action points, generate trajectories
or visual traces, and support task-conditioned grounding for manipulation or navigation.
This capability connects scene understanding with concrete embodied decisions.
Physical Feasibility and Local Effects emphasizes whether an action is physically meaningful
under the current conditions and what local consequences it may induce. It includes reason-
ing about spatial preconditions, physical executability, action mechanisms, postconditions,
and immediate state changes. For example, an embodied model should be able to reason


                                              5

## Page 6

about whether an object can be grasped, where the action should be applied, and what
visible or functional change may follow.
Overall, Action-Transition Reasoning captures the model’s ability to connect the current
scene with possible actions and their local consequences. It bridges static understanding
and temporally extended behavior by emphasizing interaction, grounding, feasibility, and
short-range physical change.

Sequential and Adaptive Reasoning. The third level focuses on embodied reasoning over
time. Many real-world tasks cannot be solved through a single observation or a single local
action: they require maintaining history, following language goals, composing multiple
steps, monitoring progress, and adapting when execution deviates from expectation. We
therefore define Sequential and Adaptive Reasoning to cover long-horizon composition and
planning, vision-language navigation, and reflection-based repair and recovery.
Long-Horizon Composition and Planning requires the model to organize multiple actions or
subgoals into a coherent temporal structure. It includes goal decomposition, causal action
ordering, progress-aware continuation, and multi-step skill composition. Rather than only
selecting a locally plausible next action, this capability emphasizes whether the model can
reason about how a sequence of decisions contributes to a longer-term objective.
Vision-Language Navigation represents a class of temporally extended embodied tasks where
the model must follow language goals through continuous visual observations. It involves
language goal following, spatial memory, egomotion and history, viewpoint and map
reasoning, multi-step navigation, and wrong-turn recovery. This capability highlights the
need to combine instruction grounding, spatial reasoning, and sequential decision-making
under partial and changing observations.
Reflection, Repair, and Recovery focuses on adaptation when execution or planning does not
proceed as intended. It includes failure detection and diagnosis, causal analysis, counter-
factual reasoning, plan repair, recovery, replanning, and continuation. Such capabilities are
essential for robust embodied behavior, since real-world environments are uncertain and
physical execution often introduces unexpected outcomes.
Together, these capabilities characterize the model’s ability to reason over history, goals, and
feedback in temporally extended tasks. They move beyond local action reasoning toward
planning, navigation, progress tracking, and recovery, enabling a broader form of embodied
intelligence that can adapt over time.
In summary, the proposed taxonomy frames embodied intelligence as a hierarchy of capa-
bilities from action-relevant state understanding, to action-transition reasoning, and finally
to sequential and adaptive reasoning. This capability hierarchy provides a top-down design
principle for Hy-Embodied-VLM-1.0: it guides how we organize training data, how we
select and group evaluation benchmarks, and how we analyze the strengths and limitations
of the resulting model across different forms of physical-world reasoning.


2.2     Data

2.2.1    Pre-training Data

Hy-Embodied-VLM-1.0 inherits the pre-training data mixture from Hy-Embodied-0.5 (Team
et al., 2026) without additional modification. This pre-training corpus provides a broad
foundation for physical-world understanding, covering visual perception, spatial reasoning,
embodied-centric supervision, and general vision-language understanding. Specifically, it
includes large-scale data for object grounding, detection, depth estimation, segmentation,
pointing and counting, spatial correspondence, geometry, affordance, trajectory understand-
ing, and planning-oriented reasoning. We keep this stage unchanged because it already
establishes the low-level visual grounding and general embodied understanding required
by our capability taxonomy. Therefore, the main data evolution of Hy-Embodied-VLM-1.0

                                               6

## Page 7

is introduced in the subsequent supervised fine-tuning and reinforcement learning stages,
where we further specialize the model toward action-transition reasoning and sequential
adaptive reasoning.

2.2.2   Supervised Fine-tuning Data

The supervised fine-tuning stage further specializes Hy-Embodied-VLM-1.0 toward the ca-
pability hierarchy introduced above. We inherit the high-quality SFT data mixture from Hy-
Embodied-0.5, which already covers embodied perception, spatial understanding, ground-
ing, affordance, trajectory, and planning-oriented reasoning (Team et al., 2026). On top of
this foundation, we introduce additional capability-oriented data to better cover the three
levels of our taxonomy: action-relevant state understanding, action-transition reasoning, and
sequential and adaptive reasoning. As illustrated in Figure 3, the SFT mixture expands state-
level supervision with depth reasoning and task-conditioned grounding, transition-level
supervision with social interaction, trajectory reasoning, and physical-causal reasoning, and
sequential-level supervision with failure-aware reasoning and vision-language navigation.
We also adapt selected embodied manipulation data from Embodied-R1.5 (Yuan et al., 2026),
while reorganizing them according to our capability taxonomy rather than treating them
as a separate data source. All added data are constructed to strengthen general embodied
capabilities, rather than to target any individual benchmark.

Depth Reasoning. To improve metric depth understanding and geometry-aware reasoning
across indoor and outdoor scenes, we construct supervision from Argoverse 2 (Wilson et al.,
2023), Matterport3D (Chang et al., 2017), nuScenes (Caesar et al., 2020), ScanNet++ (Yesh-
wanth et al., 2023), and Taskonomy (Zamir et al., 2018). For aligned RGB–D data, we obtain
metric depth directly from valid depth pixels. For driving data, we transform calibrated
LiDAR points into the camera frame, project them onto the image plane, filter invalid pro-
jections, and randomly retain up to 100 candidates per image. We normalize the reference
focal length to 1,000 pixels through isotropic resizing, updating the intrinsics and point
coordinates accordingly, and rectify images when required by their calibration. Each target
is sampled at least 60 pixels from the image boundary and indicated by a red arrow ending
at a solid green anchor, providing localized metric-depth supervision. Based on these geo-
metrically grounded annotations, we further synthesize chain-of-thought (CoT) examples
that require combining multiple depth cues through intermediate reasoning steps. For eval-
uation, we curate Depth-InHouse benchmark, an in-house 4,677-question multiple-choice
benchmark for depth-dependent real-world spatial understanding, including counterintu-
itive cases designed to distinguish genuine depth reasoning from shortcuts based on 2D
appearance.

Task-conditioned Grounding and Affordance Localization. To strengthen action-relevant
state understanding and action grounding in manipulation scenarios, we incorporate data
that requires the model to localize task-relevant objects, functional parts, feasible interaction
regions, and target placement regions under natural-language instructions. Unlike generic
referring expression grounding, these samples emphasize whether the grounded region
is meaningful for a potential robot action. For example, the model may need to identify a
graspable part, a pullable surface, a suction point, or a placement region that satisfies the
task context and physical constraints. This type of data supports both robotics-centric state
understanding and action-transition reasoning, since the model must connect visual entities
with their functional roles in embodied tasks.

Social Interaction. To enhance interaction understanding, we introduce data that requires
the model to recognize participants, targets, interaction semantics, and temporally localized
social or human-object activities. The corpus integrates three complementary data sources.
The primary source comprises egocentric videos of human-human social interactions, col-
lected from public web videos and our in-house recordings. For these videos, we manually
annotate the social cues of the person currently interacting with the ego wearer, covering
interactant identification, gaze and head-direction estimation, pointing gesture and target

                                               7

## Page 8

Fig. 3: Data Distribution for Supervised Fine-tuning and Reinforcement Learning. We
organize the post-training data of Hy-Embodied-VLM-1.0 according to the proposed ca-
pability taxonomy, covering state understanding, transition reasoning, and sequential rea-
soning. The SFT data expands the inherited Hy-Embodied-0.5 mixture with additional
capability-oriented supervision for depth reasoning, task-conditioned grounding, social
interaction, trajectory reasoning, physical-causal reasoning, failure-aware reasoning, and
vision-language navigation. The RL mixture focuses on verifiable embodied reasoning
tasks, providing reward-driven supervision across state reasoning, grounding, interaction,
planning, reflection, and navigation-related capabilities.



recognition, body pose and orientation understanding, and emotion recognition. These
annotations are provided in two complementary supervision formats: structured JSON
predictions and targeted question-answering pairs, which together form the core of the
dataset. To broaden the coverage of social interactions, we further incorporate publicly
available data sampled from AVA v2.2 (Gu et al., 2018) and HICO-DET (Chao et al., 2018),
constructing question-answering pairs that cover human-centric motion, social behaviors,
object manipulation, and human-object interactions. These samples require the model to
reason over temporal context, localize relevant humans and objects when necessary, and
identify the corresponding interaction patterns. In our implementation, all coordinates are
normalized to integers ranging from 0 to 1000 and represented in a fixed output format.

Object-centric and Robot-centric Trajectory Supervision. To enhance action-transition
reasoning, we introduce trajectory-oriented supervision that teaches the model how objects,
robot end-effectors, or human-operated objects move during manipulation. These data
present a visual observation together with a task or motion description, and supervise the
model with ordered point sequences representing object motion, end-effector motion, or
human-demonstrated manipulation traces. Compared with static point grounding, trajec-
tory supervision exposes the model to the spatial structure of action execution, helping it
reason about direction, continuity, intermediate waypoints, and local state changes caused
by manipulation. These data mainly strengthen action decision and grounding, physical
transition understanding, and the connection between local actions and their expected
visual evolution.

Causal Reasoning. To strengthen physically grounded causal reasoning, we construct su-
pervision from egocentric and robotic manipulation videos (Grauman et al., 2022; Lin et al.,
2022; Sermanet et al., 2024; Bu et al., 2025), building on prior work on causal task under-
standing and procedure planning (Jia et al., 2022; Qiu et al., 2024; Azzolini et al., 2025; Lu
et al., 2026; Zhao et al., 2026). For each video, we first identify the overall task goal and de-
compose the procedure into ordered steps with explicit preconditions, effects, and inter-step
dependencies. Each step is then temporally grounded to a visually supported interval, while

                                               8

## Page 9

ambiguous or unsupported steps are removed. Within each retained interval, we track the
agent, objects, and state change, using keyframes to anchor the transition. Complex actions
are decomposed into timestamped atomic interactions. These structured annotations are
paired with task-appropriate visual evidence and converted into question-answering sam-
ples covering action executability, effect prediction, step composition, and causal robustness.
Reasoning traces are generated under physical constraints, and all samples are filtered for
visual grounding and logical consistency.

Failure-aware Robotic Reasoning. To strengthen reflection, repair, and recovery, we include
failure-aware robotic reasoning data from robot execution videos, perturbed task plans,
and failure cases. These samples ask the model to judge execution status, verify whether
a subtask plan is reasonable, identify erroneous actions or stages, and provide recovery-
oriented suggestions when appropriate. Such supervision encourages the model to reason
about execution progress, causal failure patterns, and corrective behavior from visual and
textual context. This data is especially relevant to sequential and adaptive reasoning, where
the model must go beyond recognizing the current scene and instead reason about whether
the task is proceeding as intended and how it may be repaired after deviation.

Vision-Language Navigation. We construct a two-stage vision-language navigation (VLN)
dataset to enhance instruction following, spatial memory, and closed-loop decision-making
in indoor environments. Trajectories are collected in Habitat (Savva et al., 2019) on the
R2R-CE train split (Anderson et al., 2018; Krantz et al., 2020) using only egocentric RGB
observations. In the first stage, a shortest-path oracle policy generates expert demonstra-
tions by executing low-level actions along geodesic shortest paths. At each visited state,
the language instruction and a temporally sampled observation history are paired with
a target action chunk containing four future oracle actions from the discrete action space
{forward, left, right, stop}. As expert demonstrations provide limited coverage of the
state distribution induced by the learned policy, the second stage applies Dataset Aggrega-
tion (DAgger) (Ross et al., 2011) using the first-stage policy. Following Efficient-VLN (Zheng
et al., 2025), the behavior policy selects the oracle policy with probability β t = 1 − αt/T and
the learned policy otherwise, where t denotes the current step, T denotes the ground-truth
path length in steps, and α = 0.5. This schedule progressively shifts execution from learned-
policy exploration to oracle guidance, exposing the model to error-induced states while
constraining rollout length. For every visited state, the corresponding oracle action chunk is
retained as the supervision target irrespective of the policy used for execution, providing
correction signals for direction-selection errors, premature or missed termination, and accu-
mulated trajectory deviations. After collection, we remove malformed and post-termination
samples, truncate repetitive action sequences, and rebalance turning and stopping examples
to improve goal-state recognition and termination prediction.

2.2.3   Reinforcement Learning Data

The reinforcement learning stage further improves Hy-Embodied-VLM-1.0 on verifiable
embodied reasoning tasks. Compared with supervised fine-tuning, which provides broad
capability coverage through high-quality demonstrations, the RL stage emphasizes tasks
whose outputs can be automatically parsed and evaluated with reliable rule-based rewards.
As illustrated in Figure 3, our RL data follows the same capability-oriented organization as
the SFT mixture, covering state reasoning, transition reasoning, pointing and grounding,
planning, reflection, and navigation-related capabilities. The training mixture contains
both our existing embodied RL data and selected additional data adapted from Embodied-
R1.5 (Yuan et al., 2026), which are reorganized according to our taxonomy to strengthen
spatial reasoning, object-centric motion understanding, point localization, and 3D trajectory
reasoning. All RL samples are constructed around general embodied capabilities rather than
individual benchmarks.

Spatial and Metric State Reasoning. To strengthen action-relevant state understanding,
we include multi-frame spatial reasoning data that requires the model to estimate physical

                                               9

## Page 10

quantities and reason about spatial relations in indoor environments. These tasks cover ob-
ject size estimation, object counting, absolute distance estimation between objects, room size
estimation, and navigation-oriented spatial relation reasoning. The inputs are represented
as multiple visual observations from the same environment, encouraging the model to
integrate information across views and build a more stable understanding of scale, distance,
layout, and orientation. Such data provides reward-driven supervision for metric physical
reasoning and spatially grounded scene understanding.

Pointing, Grounding, and Affordance Prediction. To improve robotics-centric grounding
and action-oriented localization, we include tasks that require the model to output struc-
tured coordinates or regions, such as points, bounding boxes, and missing-object locations.
These samples train the model to identify robot-relevant regions, affordance areas, contact
points, placement positions, and geometrically implied target locations under task or scene
constraints. Compared with open-ended language supervision, these tasks provide more
direct learning signals for embodied grounding because the predicted spatial outputs can
be evaluated against ground-truth coordinates or regions. They mainly strengthen the
connection between visual-language understanding and actionable spatial representations.

Object-centric and Robot-centric Trajectory Reasoning. To enhance action-transition rea-
soning, we include trajectory prediction data that requires the model to output ordered
point sequences describing object motion, robot end-effector motion, or articulated-part
movement. The 2D trajectory data encourages the model to reason about how manipulated
objects or robot embodiments move in the image plane, while the 3D trace data further
requires depth-aware trajectory prediction for articulated objects such as doors and handles.
These samples expose the model to the spatial continuity of action execution and the local
changes induced by manipulation. They provide structured supervision for reasoning about
action direction, motion topology, intermediate waypoints, and visual consequences of
embodied actions.

Sequential Process and Navigation Reasoning. To improve sequential and adaptive rea-
soning, we include tasks involving process ordering, navigation direction prediction, and
history-conditioned spatial decisions. These samples require the model to reason beyond
a single static observation by comparing multiple frames, identifying plausible temporal
order, or deciding how an embodied agent should move relative to a target. Although
these tasks do not define a complete closed-loop system, they provide verifiable signals
for temporal organization, navigation-oriented reasoning, and progress-aware embodied
understanding.

3   Model Architecture
We build our vision-language model upon the Hy-series by adopting the A3B large lan-
guage model as the language backbone. The backbone follows a Mixture-of-Experts (MoE)
architecture (Shazeer et al., 2017) with approximately 30B total parameters, while only
around 3B parameters are activated for each token during inference. Following the standard
vision-language architecture (Liu et al., 2023), a dedicated vision encoder is coupled with
the language model through a lightweight connector. This modular design allows the vision
encoder to specialize in visual perception while the language model focuses on reasoning
and text generation. Instead of introducing complex architectural modifications, we adopt
well-established components to ensure stable training and practical deployment.
A key objective of our design is to achieve a favorable balance between model capability and
inference efficiency. Previous studies and empirical experience consistently demonstrate
that scaling language models leads to stronger reasoning ability, richer expression, and
better instruction following. However, many existing large language models employ dense
architectures in which all model parameters participate in every forward pass, resulting
in substantial computational cost during inference. To address this issue, A3B adopts
a MoE architecture that dynamically routes each token to a small subset of specialized

                                             10

## Page 11

Mid-Training                                RL (specialize)
                                     !)*+,
                         RFT

                     Mid-Training                  RL (elicit)
         !"#                         !$%&                              !'(         !-.+/0
                         SFT


                                    rollout

Fig. 4: Training pipeline of Hy-Embodied-VLM-1.0. Supervised fine-tuning and RL turn
θpt into a reasoner θrl , whose rollouts are used to re-train a fresh model θcons from θpt by
rejection-sampling fine-tuning; a final reward-specialized RL stage yields the deployed
model θfinal .


experts. Consequently, only 3B parameters are activated during inference, enabling the
model to retain the representational capacity of a much larger model while maintaining
computational cost comparable to that of a significantly smaller one. This property makes
the model particularly suitable for large-scale deployment.
On the vision side, we employ a native-resolution Vision Transformer (ViT) (Dosovitskiy
et al., 2020; Dehghani et al., 2023; Tschannen et al., 2025) as the visual encoder, following
the design philosophy of the Hy-ViT series (Hunyuan Vision Team et al., 2025; Yu et al.,
2026). Unlike conventional vision encoders that require every image to be resized to a fixed
resolution, the deployed Hy-ViT2 encoder accepts images with arbitrary resolutions and
aspect ratios. This capability preserves fine-grained visual information and reduces the
distortion caused by image resizing. The extracted visual features are projected into the
representation space of the language model through the connector and are processed jointly
with the textual context within a unified sequence. We further introduce several multimodal
adaptations to improve the modeling of visual inputs while preserving the overall simplicity
and effectiveness of the architecture.


4     Training

The training of Hy-Embodied-VLM-1.0 is organized around a single goal: to cultivate
embodied agentic reasoning, so that the model does not merely produce embodied answers
but reasons about states, actions, transitions, and long-horizon decisions in the sense of the
capability taxonomy. Building on a pre-trained VLM, we inject physical-world competence
through embodied pre-training and supervised fine-tuning, and then develop reasoning
through a self-evolving post-training loop that couples reinforcement learning with rejection-
sampling fine-tuning. All stages share the Hy3-A3B Mixture-of-Experts backbone and the
Hy-ViT2 vision encoder, activating roughly 3B parameters per token. Figure 4 illustrates
the overall training path: reinforcement learning first elicits a strong reasoner θrl from the
supervised checkpoint θsft , whose rollouts are rejection-sampled and folded back to re-train
a fresh model θcons from the pre-trained checkpoint θpt , which a final reward-specialized RL
stage then turns into the deployed agent θfinal .

4.1   Pre-Training

Hy-Embodied-VLM-1.0 is initialized from a pre-trained VLM with robust general vision-
language alignment, which lets us reuse broad multimodal knowledge and devote the
pre-training budget to the physical-world competencies that general VLMs typically lack.
On this initialization we perform embodied continued pre-training over a large multimodal
corpus that couples low-level visual perception (2D/3D grounding, detection, depth es-
timation, segmentation, pointing, and counting) with spatial correspondence, geometry,

                                              11

## Page 12

affordance, and trajectory and planning-oriented supervision. Optimized with the standard
autoregressive objective, this stage establishes the fine-grained visual grounding and gen-
eral embodied understanding required by the lowest level of our taxonomy, and yields the
foundational checkpoint θpt that anchors all subsequent post-training.

4.2     Mid-Training & SFT

Between pre-training and the post-training loop, we run a mid-training and supervised
fine-tuning stage that turns the perceptually grounded backbone into a broadly capable
instruction follower covering the full capability taxonomy, while lightly introducing an
explicit reasoning mode. We treat this as a single continuous process over a curated mixture
rather than two sharply delimited phases, gradually shifting from broad capability coverage
toward more targeted, higher-quality supervision as training proceeds.
Concretely, the mixture combines a large amount of general embodied supervision with a
small, carefully curated set of high-quality thinking traces. The general supervision is spread
across all three taxonomy levels of Section 2 so that no capability is starved, ranging from
physical and semantic perception, depth and metric estimation, and spatial and robotics-
centric grounding at the state level, through interaction understanding, action grounding,
and physical feasibility at the transition level, to long-horizon planning, failure-aware
reflection, and vision-language navigation at the sequential level. This breadth gives the
model near-complete coverage of the embodied skills we target and teaches it the output
interfaces required for downstream reward-driven training. On top of it we mix in the
thinking traces, i.e., long chain-of-thought demonstrations that externalize intermediate
reasoning before committing to an answer. These traces are produced by a human–model
collaborative pipeline and individually verified for reasoning quality, logical correctness,
and answer consistency. This thinking set is kept intentionally small, on the order of a few
tens of thousands of examples: its purpose is not to teach reasoning content but to activate
a reliable thinking format and provide a cold start for RL, while the depth and breadth
of embodied reasoning are cultivated by the self-evolving RL/RFT loop that follows. The
resulting checkpoint θsft is thus a broadly competent policy carrying a lightly seeded
reasoning behavior.

4.3     Reinforcement Learning

Reinforcement learning is the engine of embodied agentic reasoning in our pipeline, and we
apply it at two points: an elicitation stage that turns the shallowly seeded SFT policy into
a genuine reasoner (Section 4.3.3), and a specialization stage that, after reasoning has been
consolidated by RFT, sharpens precision by training reward-specialized policies that are then
fused into the deployed model (Section 4.3.4). Both stages share the same optimizer, reward
family, and normalization scheme, which we describe first. Embodied targets are highly
heterogeneous. They span geometric grounding, trajectory prediction, discrete decisions,
continuous metric estimation, and open-ended reasoning, so the central technical challenge
is to provide a low-noise and comparable learning signal across all of them.

4.3.1    Policy Optimization with GRPO

We optimize the policy with GRPO(Shao et al., 2024), which avoids a separately learned
value network by estimating advantages from a group of sampled responses. For each
multimodal input x = ( I, Q), we draw a group of G responses {y1 , . . . , yG } from the
behavior policy πθold and score each with the task-aware reward described below, yielding
r = {r1 , . . . , rG }. The policy is updated with a token-level clipped surrogate objective:


             \label {eq:grpo} \mathcal {L}_{\mathrm {RL}}(x) = -\frac {1}{\sum _{i=1}^{G}|y_i|} \sum _{i=1}^{G}\sum _{t=1}^{|y_i|} \min \!\Big ( \rho _{i,t}\,\hat {A}_i,\; \mathrm {clip}\big (\rho _{i,t},\,1-\epsilon _{\mathrm {low}},\,1+\epsilon _{\mathrm {high}}\big )\hat {A}_i \Big ),    (1)


                                                                                                                                                 12

## Page 13

where the per-token importance ratio is

                                                                                                           \label {eq:ratio} \rho _{i,t} = \frac {\pi _{\theta }(y_{i,t}\mid x, y_{i,<t})} {\pi _{\theta _{\mathrm {old}}}(y_{i,t}\mid x, y_{i,<t})} .                                                          (2)


The advantage Âi is shared across all tokens of rollout yi . In its standard form, GRPO
computes a group-relative advantage by normalizing rewards within the sampled group,

              \label {eq:group-adv} \hat {A}_i^{\mathrm {group}} = \frac {r_i - \mu (\mathbf {r})}{\sigma (\mathbf {r}) + \epsilon }, \qquad \mu (\mathbf {r})=\tfrac {1}{G}\textstyle \sum _{j} r_j,\;\; \sigma (\mathbf {r})=\sqrt {\tfrac {1}{G}\textstyle \sum _{j}\big (r_j-\mu (\mathbf {r})\big )^2}.    (3)

We use a group size of G = 16 and an essentially on-policy update scheme in which the
PPO mini-batch size matches the rollout batch size (Schulman et al., 2017). We further adopt
asymmetric clipping with an effective importance-ratio range of [0.8, 1.35], which we find
more stable than symmetric clipping for long-chain multimodal RL, and we mask groups
with zero reward variance (σ (r) = 0) since they carry no relative learning signal.
Because our task mixture is highly heterogeneous, the per-group standard deviation in
Eq. (3) leaves reward scales incomparable across tasks. Building on prior work on stabilizing
GRPO (Yuan et al., 2026; Li et al., 2026), we therefore keep the within-group mean but
normalize by the reward standard deviation over the whole batch B ,

                                                                                                                                     \label {eq:global-adv} \hat {A}_i = \frac {r_i - \mu _{\mathrm {group}}}{\sigma _{\mathcal {B}} + \epsilon },                                                              (4)

which unifies gradient magnitudes across capabilities. Both RL stages below use Âi of Eq. (4)
in the objective of Eq. (1).



4.3.2   Task-Aware Embodied Rewards

A single uniform reward is inadequate for embodied outputs. We therefore assign each
sample a reward function according to the structure of its target, so that partial spatial or
temporal correctness is distinguished from complete failure whenever this is meaningful:

                                                                                                                     \label {eq:reward-general} r = R_{\tau }(y, y^{\star }) \in [0,1],                                                                                                                         (5)

where τ is the task type, y the model response, and y⋆ the reference. Our principle is to use
deterministic, structure-aware rewards whenever the target admits reliable parsing, and to
fall back to an LLM judge only when necessary.



Geometric grounding. For tasks with explicit geometric structure we use dense overlap-
or distance-based rewards rather than exact match. A single bounding box is scored by
Intersection-over-Union, R = IoU(b, b⋆ ). For multi-object detection we first solve a Hungar-
ian assignment between predicted and reference boxes on their center distances, yielding a
matched set M, and then penalize count mismatch,


                                                  \label {eq:multibox} R = \Bigg (\frac {1}{|\mathcal {M}|}\sum _{(i,j)\in \mathcal {M}}\mathrm {IoU}(b_i,b_j^{\star })\Bigg ) \cdot \frac {\min (n_{\mathrm {pred}}, n_{\mathrm {ref}})}{\max (n_{\mathrm {pred}}, n_{\mathrm {ref}})} .                       (6)


For pointing, a single predicted point p is scored by a sharpened normalized distance,

                                                                  \label {eq:point} R = \max \!\Big (0,\; 1 - \frac {\lVert p - p^{\star }\rVert _2}{\delta }\Big ), \qquad \delta = 200,                                                                                                                       (7)


                                                                                                                                                                               13

## Page 14

while multi-point localization (e.g., segmentation-style contact regions) uses a Chamfer-
based reward on image coordinates normalized to [0, 1],

  \label {eq:chamfer} R = \exp \!\Big (-\frac {d_{\mathrm {CD}}(P, P^{\star })}{\tau _c}\Big ), \qquad d_{\mathrm {CD}}(P,P^{\star }) = \frac {1}{|P|}\sum _{p\in P}\min _{q\in P^{\star }}\lVert p - q\rVert _2 + \frac {1}{|P^{\star }|}\sum _{q\in P^{\star }}\min _{p\in P}\lVert q - p\rVert _2, 

                                                                                                                                                                                                                                                                                               (8)
with temperature τc = 0.05.

Trajectories and 3D traces. For 2D trajectory and path prediction we use a similarity
reward based on the (length-normalized) discrete Fréchet distance d F ,

                                                                                        \label {eq:traj} R = \max \!\big (0,\; 1 - \kappa \, d_{F}(y, y^{\star })\big ), \qquad \kappa = 2,                                                                                                    (9)

which rewards curves that follow the reference path while penalizing gross deviations. For
depth-aware 3D traces we combine a 2D path term with a per-waypoint metric-depth term,


                                 \label {eq:trace3d} R = 0.7\, R_{\mathrm {traj}} + 0.3\, R_{\mathrm {depth}}, \qquad R_{\mathrm {depth}} = \frac {1}{N}\sum _{k=1}^{N} \max \!\Big (0,\; 1 - 2\,\frac {\lvert d_k - d_k^{\star }\rvert }{\lvert d_k^{\star }\rvert + \varepsilon }\Big ),    (10)


so that trajectory correctness is never masked out by missing or noisy depth predictions.

Discrete and constrained outputs. For outputs with discrete or strongly constrained
formats we use lighter-weight exact-match-style rewards. Multiple-choice, binary judg-
ment, and counting use R = 1[ŷ = y⋆ ]. Sequential-but-discrete targets such as order-
ing use a partial-credit reward based on the normalized longest common subsequence,
R = LCS(ŷ, y⋆ )/|y⋆ |. Continuous estimation tasks (object size, absolute distance, room size)
use a regression reward that decays smoothly with relative error,

                                                                                                           \label {eq:regression} R = \max \!\Big (0,\; 1 - 2\,\frac {\lvert p - p^{\star }\rvert }{\lvert p^{\star }\rvert + \varepsilon }\Big ),                                            (11)

which provides more informative gradients than hard-threshold accuracy. For direction- and
navigation-style spatial-relation questions, we extract the model’s final committed direction
set D (ignoring intermediate directions mentioned during reasoning) and score it against
the reference set D ⋆ under a “hit-and-no-contradiction” rule: R = 1 if D ∩ D ⋆ ̸= ∅ and D
contains no axis-opposite of any reference direction, and R = 0 otherwise.

Open-ended fallback and masking. For open-ended embodied reasoning whose correct-
ness cannot be robustly determined by rules, we use an LLM-based judge as a fallback,

                                                                                                                  \label {eq:judge} r_{\mathrm {free}} = J(q, y, y^{\star }) \in \{0,1\}.                                                                                                     (12)
The judge is also used to extract structured answers (choice letters, numbers, directions)
when rule-based parsing fails, so that a correct answer is not penalized for formatting alone.
When the judge service itself fails to return a verdict, we emit a sentinel reward and mask
the corresponding sample from the gradient update, ensuring that infrastructure noise is
never confused with an incorrect answer. Overall, this design follows one rule—reward
structure should match output structure—which we find essential for stabilizing RL across
heterogeneous embodied capabilities.

4.3.3                Stage I: Reasoning-Elicitation RL
The first RL stage acts directly on the cold-started policy θsft , whose reasoning is shallow
and inconsistent, and rewards trajectories that arrive at verifiably correct action-relevant
conclusions across the taxonomy. The RL data is refreshed adaptively around the current
model, retaining samples near the capability frontier and keeping the mix balanced across

                                                                                                                                                                        14

## Page 15

the taxonomy so that no capability is over-optimized. Because the reward is verifiable
and remains dense wherever partial correctness is meaningful, this stage transforms the
seeded thinking format into genuine embodied agentic reasoning, producing the policy θrl .
Rather than training on the RL trajectories directly, which entangle correct and spurious
reasoning and reflect a narrow end-of-RL distribution, we use θrl as a generator for the
rejection-sampling stage of Section 4.4.

4.3.4    Stage II: Reward-Specialized RL

The second RL stage is applied after reasoning has been scaled and consolidated by RFT,
starting from the consolidated checkpoint θcons of Section 4.4. Its purpose is to squeeze
out the last increments of precision, and it exploits a structural property of our reward
family: the tasks split cleanly into a continuous-reward regime and a discrete-reward regime,
and these two regimes impose conflicting optimization pressures. Continuous rewards,
covering pointing, grounding, trajectory, depth, and metric estimation, provide dense,
smoothly varying gradients that reward sub-pixel and sub-unit precision and generally
favor concise, decisive outputs. Discrete rewards, covering multiple-choice, judgment,
ordering, navigation direction, and open-ended reasoning, are sparse and threshold-like,
and typically benefit from longer, more exploratory reasoning. Optimizing both with a
single policy forces a compromise: the sparse-reward tasks pull the model toward longer
chains that slightly blur the fine-grained precision demanded by the dense tasks, and vice
versa.
To avoid this interference, we train two specialists from the shared initialization θcons using
the same GRPO objective (Eq. 1) and global batch reward normalization (Eq. 4), but on
disjoint reward regimes: θcont is optimized on the continuous-reward mixture to maximize
geometric and metric precision, and θdisc is optimized on the discrete-reward mixture to
maximize decision, planning, and reflection accuracy. We then fuse the two sets of parame-
ters into a single model. The fused model θfinal is the deployed Hy-Embodied-VLM-1.0 A3B:
an efficient physical-world agent that unifies precise action-relevant state understanding,
grounded action and transition reasoning, and robust sequential and adaptive reasoning
within a single 3B-active-parameter model.

4.4     Rejection-Sampling Fine-Tuning

Rejection-sampling fine-tuning bridges the two RL stages: it turns the reasoning elicited by
Stage-I RL into a large, clean, and broadly-covering corpus, and then consolidates it into
a fresh model that becomes the initialization for Stage-II RL. Following the self-evolving
paradigm of rejection-sampling fine-tuning (DeepSeek-AI et al., 2025), this proceeds in
two steps: synthesizing high-quality long-CoT data with the RL policy (Section 4.4.1), and
re-training from the clean pre-training checkpoint (Section 4.4.2).

4.4.1    Reasoning Data Synthesis via Rejection Sampling

RL sharpens reasoning but is an expensive way to scale it. We therefore use the reasoning-
elicited policy θrl (Section 4.3.3) as a generator of high-quality long-CoT data. Concretely,
we take queries from the large direct-answer pool of Section 4.2 and, for each query, draw
a small number of candidate reasoning trajectories under a best-of-N rollout with N = 4.
Each candidate is then filtered along three complementary axes:


        1. Answer correctness. The final answer must pass the same verifiable reward Rτ
           used during RL (Section 4.3.2), i.e., Rτ (y, y⋆ ) ≥ ητ for a task-specific threshold ητ .
        2. Thinking quality. The reasoning trace is scored by an LLM critic for logical coher-
           ence, absence of repetition, and grounding of intermediate steps in the visual input;
           low-quality or shortcut chains are rejected.

                                                 15

## Page 16

3. Self-consistency. We favor queries whose retained trajectories agree on the final
           answer across the N samples, using inter-sample agreement as a proxy for the
           reliability of the reasoning rather than a lucky guess.

Because the source queries are drawn from the taxonomy-balanced direct-answer corpus,
the synthesized long-CoT data inherits the same broad capability coverage while upgrading
the supervision from a bare answer to a verified reasoning trajectory. After filtering, this
step yields approximately 1M high-quality long-CoT examples, which we denote Dcot .

4.4.2    Reasoning Internalization

We then internalize the elicited reasoning into a fresh model. Rather than continuing to
fine-tune the RL policy, which would carry over its narrow end-of-RL distribution, we
restart from the clean pre-training checkpoint θpt and fine-tune on the synthesized long-CoT
data together with the remaining direct-answer data. Learning reasoning and direct-answer
behaviors jointly from a clean base lets the model absorb long-horizon agentic reasoning
while retaining broad, decisive competence. We run this self-evolving cycle for a single
iteration, which we find sufficient to internalize stable embodied reasoning, yielding the
checkpoint θcons that initializes the reward-specialized RL of Section 4.3.4.


5   Evaluation

We evaluate Hy-Embodied-VLM-1.0 A3B as an efficient physical-world agent through both
capability-oriented benchmarking and closed-loop deployment. Rather than treating embod-
ied intelligence as a collection of isolated visual question-answering tasks, we organize 38
diagnostic benchmarks around three stages of a perception–action loop: understanding the
current physical state, reasoning about actions and their state transitions, and maintaining
adaptive behavior over extended horizons. We then examine whether these capabilities can
be integrated into persistent agent behavior by deploying the model in two complementary
vision-language navigation settings.

Comparison Protocol. To disentangle capability improvements from gains obtained simply
by increasing model size, our primary ranking on the 38 diagnostic benchmarks com-
pares Hy-Embodied-VLM-1.0 A3B only with models in a comparable active-parameter
regime: Hy-Embodied-0.5 MoT-2B (Team et al., 2026), Qwen3.6-A3B (Qwen Team, 2026b),
Embodied-R1.5 (Yuan et al., 2026), and Cosmos3-Nano (Agarwal et al., 2026). Specifically,
Embodied-R1.5 has 8B parameters, while the VLM component of Cosmos3-Nano is also
8B, placing both within the scale range considered in our comparison. Hy-Embodied-0.5
A30B (Team et al., 2026) is retained solely as a larger-scale reference and is excluded from
the best/second-best ranking and highlighting. To ensure a consistent comparison, we
independently evaluate Qwen3.6-A3B, Embodied-R1.5, and Cosmos3-Nano using the same
evaluation pipeline; hence, their scores may differ from those reported in the corresponding
papers. We also account for differences in the inference modes supported by each model.
Embodied-R1.5 is available only in its Instruct configuration and does not provide a separate
thinking mode. For Cosmos3-Nano, we observe that enabling thinking leads to substantially
degraded performance; we therefore report its non-thinking results. Qwen3.6-A3B and all
Hy-Embodied variants, including Hy-Embodied-VLM-1.0 A3B, are evaluated in thinking
mode. These configurations are explicitly indicated in the table headers. For each bench-
mark, we follow its official evaluation protocol, orient the reported metric such that higher
is better, and present scores in percentage form. Category averages are computed within
each capability category, while the overall average covers all 38 diagnostic benchmarks.
The downstream VLN experiments follow task-specific agent formulations, baselines, and
metrics, which are described separately in Section 5.4.

Overall Results. As summarized in Figure 1, Hy-Embodied-VLM-1.0 A3B achieves the
highest average score in all three diagnostic capability categories under the parameter-

                                              16

## Page 17

comparable protocol. Across the 38 benchmarks, it ranks first on 19 and second on 11,
placing among the top two on 30 benchmarks. Its overall average reaches 65.6, outper-
forming Qwen3.6-A3B, the strongest comparable baseline overall, by 4.4 points (65.6 vs.
61.2) and improving over Hy-Embodied-0.5 MoT-2B by 8.4 points (65.6 vs. 57.2). This con-
sistent advantage across state understanding, action–transition reasoning, and adaptive
planning shows that the gains cannot be attributed merely to a larger active model. Instead,
Hy-Embodied-VLM-1.0 A3B combines broad physical-world competence with a compact
active-parameter budget, establishing it as an efficient physical-world agent for practical
embodied deployment. Complementing these diagnostic results, the closed-loop evaluations
in Section 5.4 show that the same compact model attains leading navigation performance
under both route-instruction and object-goal specifications, providing system-level evidence
that these capabilities transfer to persistent embodied interaction.
To identify where these gains arise and how they translate into agent behavior, we first
structure the following three subsections around the perception–action loop that underpins
effective physical-world agency. We begin with how the agent constructs an action-relevant
representation of its current environment, then study how it converts that representation
into grounded actions and predicts their local effects, and finally evaluate how it maintains
progress, plans over extended horizons, and recovers from execution failures. Section 5.4
then moves from capability diagnosis to system-level deployment, testing whether the
model can integrate perception, action reasoning, and adaptive planning throughout closed-
loop navigation.

5.1   Action-Relevant State Understanding

Capability. Reliable physical-world action begins with an accurate estimate of the current
state. An agent must recognize relevant entities and attributes, recover geometric and
viewpoint-dependent relations, and ground objects and affordances into actionable spatial
representations. Errors at this stage propagate directly to subsequent decision-making: an
agent cannot select a safe interaction or construct a valid plan if it misidentifies the target,
its pose, or the surrounding free space. Action-relevant state understanding therefore serves
as the perceptual foundation that converts raw visual observations into a structured state
on which physical reasoning can operate.

Benchmarks. We evaluate this capability on 23 benchmarks spanning three complementary
groups. Physical and Semantic Perception assesses object, attribute, and point-level under-
standing using BLINK (Fu et al., 2024), CV-Bench (Tong et al., 2024), PixMo-Points (Deitke
et al., 2025), and PointBench (Cheng et al., 2025). Spatial Understanding evaluates depth, view-
point, geometry, and spatial-relation reasoning using our internal Depth-InHouse bench-
mark, 3DSRBench (Ma et al., 2025), All-Angles-Bench (Yeh et al., 2026), DA-2K (Yang et al.,
2024b), ERQA (Team et al., 2025), EmbSpatial-Bench (Du et al., 2024), MMSI-Bench (Yang
et al., 2025b), MindCube (Yin et al., 2025), SAT (Ray et al., 2024), SIBench-mini (Yu et al.,
2025), SITE-Bench-Image (Wang et al., 2025), and ViewSpatial-Bench (Li et al., 2025).
Robotics-Centric Understanding further measures embodied grounding, affordance under-
standing, and manipulation-relevant scene comprehension using OpenEQA (Majumdar
et al., 2024), PartAfford (Xu et al., 2022), RoboAfford (Tang et al., 2025), RoboRefIt (Lu
et al., 2023), RefSpatial-Bench (Zhou et al., 2025), RoboSpatial-Home (Song et al., 2025), and
Where2Place (Yuan et al., 2024). Together, these benchmarks test whether the model can
extract the objects, geometry, spatial relations, and actionable properties required before
acting.

Results. As shown in Table 1, Hy-Embodied-VLM-1.0 A3B achieves the highest average
among parameter-comparable models, scoring 68.6. This result exceeds Qwen3.6-A3B, the
strongest comparable baseline in this category, by 4.9 points (68.6 vs. 63.7). Hy-Embodied-
VLM-1.0 A3B ranks first on 11 of the 23 benchmarks and second on nine more, placing
among the top two on 20 benchmarks. Its leading results span physical perception, fine-
grained spatial reasoning, and robotics-centric grounding, rather than concentrating on

                                              17

## Page 18

Table 1: Results on Action-Relevant State Understanding. Physical and semantic percep-
tion, spatial understanding, and robotics-centric understanding. All scores are reported
as percentages. The primary comparison is conducted among models with a comparable
active-parameter scale; Hy-Embodied-0.5 A30B† is included only as a larger-model reference
and is excluded from ranking; Embodied-R1.5 is evaluated in its only available Instruct
configuration; Cosmos3-Nano is reported in non-thinking mode because enabling thinking
substantially degrades its performance; Qwen3.6-A3B and all Hy-Embodied variants are
evaluated in thinking mode.      and      denote the best and second-best results among
the parameter-comparable models, respectively.
                                       Hy-Embodied Hy-Embodied Qwen3.6 Embodied-R1.5 Cosmos3-Nano Hy-Embodied
Subcategory        Benchmark            0.5 MoT-2B   0.5 A30B†    A3B         8B           8B         VLM-1.0 A3B
                                         thinking    thinking    thinking   Instruct   non-thinking     thinking

                    BLINK                  82.7        87.1       87.9       77.8         82.4            87.3
Physical & Semantic
                    CV-Bench               89.2        88.8       88.6       86.8         88.0           89.7
Perception
                    PixMo-Points           51.4        62.6       57.5       57.1          59.8          64.6

                   PointBench              69.0        74.8       35.1       59.1         39.2           71.7

                   Depth-InHouse           45.7        57.6        63.0      52.0         47.0           67.6

                   3DSRBench               57.0        56.6       49.9       42.6         31.9            52.6

                   All-Angles-Bench        55.1        71.8       64.0       48.4         51.9            63.4

                   DA-2K                   92.3        90.2       81.4       80.5         82.8            83.2
Spatial
Understanding      ERQA                    54.5        62.3        57.5      37.3         45.0           60.8

                   EmbSpatial-Bench        82.8        84.1       83.2       76.0         80.0           82.7

                   MMSI-Bench              33.2        39.2       41.9       29.8         34.0            41.8

                   MindCube                66.3        69.2       55.0       27.9         32.8           70.0

                   SAT                     76.7        87.3       80.7       60.7         54.0            78.0

                   SIBench-mini            58.2        67.3        60.9      51.9         52.5           64.5

                   SITE-Bench-Image        62.7        74.7        71.7      60.3         59.6           72.3

                   ViewSpatial-Bench       53.1        59.8       49.0       43.7         52.0           53.3

                   OpenEQA                 54.4        73.2       73.2       53.9         53.8            63.1

                   PartAfford              30.1        65.2       25.5       82.6         32.2            63.7
Robotics-Centric
                   RoboAfford              73.5        75.4       66.7       60.6         76.2           71.5
Understanding
                   RoboRefIt               82.8        85.2       78.5       77.2         55.4           88.2

                   RefSpatial-Bench        45.8        57.2        53.1      52.4         44.4           53.4

                   RoboSpatial-Home        55.7        76.6       70.9       69.1         58.3            69.4

                   Where2Place             68.0        70.0       70.0       73.0          71.0          65.0

Category Average                           62.6        71.1        63.7      59.2         55.8           68.6




a single task format. This breadth indicates that the model constructs a robust, action-
relevant representation of the physical scene, providing a reliable perceptual foundation for
downstream decision-making.

Qualitative Analysis. Figure 5 illustrates how these capabilities appear in representative
cases. At the physical and semantic level, Hy-Embodied-VLM-1.0 A3B correctly counts the
flower pots containing flowers, localizes a specified bag with a point, grounds the boys
matching a compositional attribute description, and recognizes the Roman numerals on a
clock. The spatial examples require more than object recognition: the model distinguishes
whether a car lies directly beneath a road sign, infers the orientation of a bench relative to the
camera, and converts a sequence of egocentric room observations into the correct left–right

                                                       18

## Page 19

Action-Relevant State Understanding
            Physical Perception                                 Spatial Understanding                                    Robotics-centric understanding
  Object Grounding              Pointing                                Perspective                                                  Affordance

                                                                                                                                   Which part of the
                                                                                                                                   bowl can be filled
                                                                                                                                   with soup or salad?

                                                   Q: Assuming that Figure 1 was taken from the east side                                                 What part of a
                                                                                                                             In the image, there is a
Q: boy(s) with green      Q: Point to the bag in   of the object, from which side was Figure 2 taken?                                                     mug should be
                                                                                                                             speaker. Pinpoint a point
top and mushroom          the image.               Option: A: Southwest, B: Northwest, C: Southeast, D:                      within the vacant space      gripped to lift it?
haircut.                  A:<point>(370,585)       Northeast                                                                 situated to the behind the
A: [582, 237, 897, 870]   </point>                 A: D                                                                      speaker.

                  Counting                                               Route Plan                                                     Task Plan
                    Q: How many flower pots
                    have flowers in them??
                    Select from the following
                    choices.
                    Option: (A)5 (B)4 (C)6 (D)3
                    A: C
                                                   Q: You are a robot beginning at the bed facing the tv.       Q: In the video, the robotic arm executes a task. Please
             Attribute Recognition                 You want to navigate to the toilet. You will perform         break down its execution into a sequence of subtasks.
                                                   the following actions (Note: for each [please fill in],      A: 1. Approach: The robotic arm moves its gripper
                                                   choose either 'turn back,' 'turn left,' or 'turn right.'):   towards the blue cylindrical object on the table.
                                                   1. Go forward until the TV 2. [please fill in] 3. Go         2. Grasp: The gripper closes to securely grab the blue
                                                   forward until the shower 4. [please fill in] 5. Go           object.
                                                   forward until the toilet. You have reached the final         3. Lift: The arm lifts the blue object off the table.
                                                   destination.                                                 4. Move: The arm moves the object towards the small
  Q: What type of numbers are on the clock?        Option: A. Turn Back, Turn Left B. Turn Left, Turn Left C.   wooden bench with circular holes.
                                                   Turn Left, Turn Right D. Turn Right, Turn Right              5. Position: The arm hovers over the middle hole,
  A: Based on the images, the numbers on the
                                                   A: C                                                         preparing to place the object inside.
  clock are in the form of Roman numerals.



Fig. 5: Qualitative analysis of action-relevant state understanding. Hy-Embodied-VLM-1.0
A3B demonstrates physical and semantic perception, spatial understanding, and robotics-
centric understanding across counting, pointing, object grounding, attribute recognition,
spatial relations, viewpoint reasoning, navigation, affordance grounding, and manipulation-
task decomposition.


route decisions. In robotics-centric scenes, it identifies task-specific affordances—such as
where a bowl can be filled, where a mug should be grasped, and which free region is suitable
for placement—and decomposes a manipulation video into meaningful subtasks. Together,
these cases show that the model links semantic perception with geometry and actionability,
producing the structured scene understanding needed for physical interaction.

5.2     Action-Transition Reasoning

Capability. Recognizing the current state is necessary but insufficient for acting in the
physical world. An agent must also infer the intent and dynamics of an interaction, choose
an action that is feasible in the present configuration, ground that action to the correct
object or direction, and anticipate its immediate physical effect. Action-transition reasoning
provides this bridge from perception to control: it maps a state and goal to an executable
local decision while accounting for how that decision changes the environment.

Benchmarks. We assess this capability with eight benchmarks organized into three groups.
Interaction Understanding is evaluated with FineBench (Faure et al., 2026) and CrossHOI-
Bench (Lei et al., 2026), which require recognizing human–object and cross-object interac-
tions. Action Decision and Grounding is evaluated with PIO (Xue et al., 2025), VABench-Point
and VABench-Visual-Trace (Yuan et al., 2025), and the affordance and trajectory tracks of
ShareRobot-Bench (Ji et al., 2025); these tasks test interaction-point localization, affordance
prediction, action grounding, and trajectory-level reasoning. Finally, RoboBench-MCQ (Luo
et al., 2025) evaluates robotics-oriented action selection and local task reasoning. Collectively,
these benchmarks measure whether a model can convert an observed physical state into a
grounded action while anticipating the resulting local transition.

Results. Table 2 shows the clearest advantage of Hy-Embodied-VLM-1.0 A3B. It achieves
an average of 64.1, outperforming Embodied-R1.5, the strongest parameter-comparable
baseline in this category, by 5.3 points (64.1 vs. 58.8). The model ranks first on five of the

                                                                                  19

## Page 20

Table 2: Results on Action–Transition Reasoning. Interaction understanding, action deci-
sion and grounding, and local robotic task reasoning. All scores are reported as percentages.
The primary comparison is conducted among models with a comparable active-parameter
scale; Hy-Embodied-0.5 A30B† is included only as a larger-model reference and is excluded
from ranking; Embodied-R1.5 is evaluated in its only available Instruct configuration;
Cosmos3-Nano is reported in non-thinking mode because enabling thinking substantially
degrades its performance; Qwen3.6-A3B and all Hy-Embodied variants are evaluated in
thinking mode.      and      denote the best and second-best results among the parameter-
comparable models, respectively.
                                              Hy-Embodied Hy-Embodied Qwen3.6 Embodied-R1.5 Cosmos3-Nano Hy-Embodied
Subcategory     Benchmark                      0.5 MoT-2B   0.5 A30B†    A3B         8B           8B         VLM-1.0 A3B
                                                thinking     thinking   thinking   Instruct   non-thinking     thinking

Interaction     FineBench                         56.9           61.4     76.9      67.1         63.5           80.3
Understanding
                CrossHOI-Bench                    40.7           52.7     58.0      55.1         51.0           63.2

                PIO                               54.6           65.3    47.9        61.6        54.4           65.3

Action Decision VABench-Point                     26.0           57.8    50.5       61.4         45.2            59.7
& Grounding
                VABench-Visual-Trace              75.0           72.0    80.3       89.8          81.6          79.7

                ShareRobot-Bench-Affordance       26.8           28.6    28.2       25.2         23.0           26.7

                ShareRobot-Bench-Trajectory       73.3           76.9    68.9       69.2         65.5           76.7
Robot Action &
Local Reasoning RoboBench-MCQ                     49.2           62.8     59.1      41.1         43.5           61.2

Category Average                                  50.3           59.7    58.7        58.8        53.5           64.1




eight benchmarks—FineBench, CrossHOI-Bench, PIO, ShareRobot-Bench-Trajectory, and
RoboBench-MCQ—and second on VABench-Point. These gains consistently cover interac-
tion recognition, action grounding, trajectory prediction, and local robotic decision-making.
The results therefore show that the model does more than perceive a scene accurately: it can
convert observations into grounded action choices and reason about the physical transitions
induced by those actions. This strong action-oriented reasoning is central to its role as an
efficient physical-world agent.

Qualitative Analysis. The cases in Figure 6 reveal how Hy-Embodied-VLM-1.0 A3B reasons
across the state–action boundary. For interaction understanding, it identifies the social
dynamics in a short video and determines the object attended to by a person from gaze,
pose, and scene context. For action decision and grounding, the model tracks the progress
of a utensil-cleaning sequence to select “place lid on container” as the appropriate next step,
and infers the required downward motion for inserting a controller component into its slot.
The physical-feasibility cases further require embodied frame transformation: the model
selects a forward-right gripper motion to place a knife on a cloth and predicts how moving
a bicycle in one camera view changes its apparent trajectory in another. These examples
demonstrate that the model jointly uses interaction semantics, temporal progress, spatial
grounding, and local physical constraints to select actions whose effects are consistent with
the scene.


5.3   Sequential and Adaptive Reasoning

Capability. Real-world tasks unfold over multiple steps and rarely proceed exactly as
planned. A capable agent must preserve relevant history, determine how far execution has
progressed, compose local actions into a long-horizon plan, detect when an intended subtask
has failed, and revise its behavior accordingly. Sequential and adaptive reasoning enables
persistent agency: it prevents the model from treating each observation independently and
allows it to continue making progress under changing or imperfect execution conditions.

                                                            20

## Page 21

Action-Transition Reasoning
          Interaction Understanding                                 Action Decision and Grounding                                     Physical Feasibility and Local Effects

 Question                                                  Question                                                              Question


   These are the frames of a video stream. Select the
   best answer to the following multiple-choice
   question based on the middle frame (frame 3 of 5).                                                                            The robot gripper is instructed to "put the yellow knife
                                                                                                                                                              Answer
   Respond with only the letter (A, B, C, or D) of the                                                                           on top of the yellow cloth". The robot in the video is
   correct option.
                                                           Select the best answer to the following multiple-choice question      currently performing one action out of many to
   Question: How would you characterize the social
   dynamic between the person on the left and              based on the video. Respond with only the letter (A, B, C, or D) of   complete this instruction. The camera is mounted on the
   others?                                                 the correct option.                                                   robot. Given what the robot has done in the video, what
   A) listen to (a person) and grab (a person)             Considering the progress shown in the video and my current            is the most plausible next immediate action from the
   B) listen to (a person) and play with kids              observation in the last frame, what action should I take next in
                                                                                                                                 choices below?
   C) hand shake and sing to (e.g., self, a person, a      order to wash and dry utensils? Options:
                                                           A. shake off water from container                                     A. rotate clockwise
   group)
   D) listen to (a person) and watch (a person)            B. place lid on container                                             B. move forward right
                                                           C. pick lid                                                           C. move forward left
 Answer                                                    D. wipe sieved container with towel                                   D. open gripper
  Answer: D                                                Answer                                                                Please answer with the letter of your choice (A, B, C, or
                                                           Based on the sequence of actions in the video, the person has         D).
 Question                                                  just finished drying the white lid and the white strainer
                                                                                                                                 Answer
                                                           (colander) with a towel. In the final frames, they are holding
                                                           both items. The logical next step to organize the dried utensils      B. move forward right.
                                                           would be to stack them or place them together. Therefore, the
                                                           best option is: B.
                                                                                                                                 Question
                                                           Question
  综合正在与拍摄者交互的人的视线、手势和身体姿态
  等关键人体线索，该人当前最关注的目标是什么？
  Choices: A. 白色气球。 B. 黑色球。 C. 白色球。 D.
                                                                                                                                 What if the blue bicycle is movedAnswer
                                                                                                                                                                   closer to the spot where camera
  远处的篮球架。
                                                                                                                                 view is positioned in camera View 1, what would be the trajectory
 Answer                                                                                                                          of the blue bicycle in camera View 2?
                                                           Which direction does the left hand need to move to slot the blue      Options:
  The user wants me to identify the target the person in   object into the black container? Choices: A. Down. B. Right. C.       A. moving toward the left side of View 2
  the image is focusing on. 1. Analyze the image: The      Up. D. Left. Please answer directly with only the letter of the       B. moving toward the right side of View 2
  image shows a ping pong table. A person is standing      correct option and nothing else.                                      C. no moving
  on the far side, holding…
  The person's attention is entirely on the white ping     Answer                                                                Answer
  pong ball. The correct option is C.                      A                                                                     A



Fig. 6: Qualitative analysis of action-transition reasoning. Hy-Embodied-VLM-1.0 A3B rec-
ognizes interaction intent, selects progress-consistent actions, grounds directional decisions,
and reasons about local physical feasibility and viewpoint-dependent effects.



Benchmarks. We evaluate this capability on seven benchmarks spanning three groups.
History- and Progress-Aware Reasoning uses SITE-Bench-Video (Wang et al., 2025), VSI-
Bench (Yang et al., 2025a), EgoPlan2 (Qiu et al., 2024), and Cosmos (Azzolini et al., 2025) to
test whether the model can integrate temporal observations with action history and task
progress. Long-Horizon Planning and Composition is evaluated on VLABench (Zhang et al.,
2025) and RoboBench-Planning (Luo et al., 2025), which require composing multiple actions
toward a distant objective. Finally, RoboFAC (Ye et al., 2025) evaluates Reflection, Repair, and
Recovery, testing whether the model can identify a failure and revise its behavior. Together,
these benchmarks assess the temporal memory, planning, self-correction, and recovery
capabilities required in dynamic physical environments.

Results. As reported in Table 3, Hy-Embodied-VLM-1.0 A3B again achieves the highest
average among parameter-comparable models, reaching 57.4 and outperforming Qwen3.6-
A3B by 1.4 points (57.4 vs. 55.9). It ranks first on VLABench, RoboBench-Planning, and
RoboFAC and second on SITE-Bench-Video. The model consequently demonstrates compet-
itive capability across temporal understanding, long-horizon task composition, reflection,
and failure recovery—abilities that are particularly challenging for compact models but
essential for persistent interaction in dynamic environments.

Qualitative Analysis. Figure 7 demonstrates three forms of reasoning required for sustained
task execution. In long-horizon planning, the model traces how a straight dough rod is
progressively rolled and bent into a U shape, then identifies joining the two ends as the
next action needed to complete the ring. In progress-aware reasoning, it uses the current
contents of a package to select placement of the air-column film as the next subtask and
correctly orders shuffled frames of an egg-transfer sequence from approaching, to grasping,
transporting, and finally releasing the egg. The reflection examples test whether the model
can distinguish intended from actual outcomes: it recognizes that a carrot-cutting attempt
failed because the knife never contacted the carrot, and, after a failed cylinder insertion,

                                                                                              21

## Page 22

Table 3: Results on Sequential and Adaptive Reasoning. History-aware reasoning, long-
horizon planning, and reflection and recovery. All scores are reported as percentages. The
primary comparison is conducted among models with a comparable active-parameter scale;
Hy-Embodied-0.5 A30B† is included only as a larger-model reference and is excluded from
ranking; Embodied-R1.5 is evaluated in its only available Instruct configuration; Cosmos3-
Nano is reported in non-thinking mode because enabling thinking substantially degrades its
performance; Qwen3.6-A3B and all Hy-Embodied variants are evaluated in thinking mode.
     and      denote the best and second-best results among the parameter-comparable
models, respectively.
                                                                 Hy-Embodied Hy-Embodied Qwen3.6 Embodied-R1.5 Cosmos3-Nano Hy-Embodied
Subcategory                       Benchmark                         0.5 MoT-2B                    0.5 A30B†                   A3B                 8B                            8B                 VLM-1.0 A3B
                                                                       thinking                    thinking               thinking            Instruct                 non-thinking                     thinking

                                  SITE-Bench-Video                         63.5                        72.5                   71.1               59.1                          57.6                         69.2
History- & Progress-
                                  VSIBench                                 60.5                        68.3                   57.5               59.2                          50.4                        58.9
Aware Reasoning
                                  EgoPlan2                                 45.5                        51.4                    49.9              61.0                          42.6                        49.6

                                  Cosmos                                   54.3                        65.5                    67.8              68.6                          67.1                        66.9

Long-Horizon Planning VLABench                                             16.2                        51.0                    49.9              39.4                          48.9                        51.1
& Composition
                      RoboBench-Planning                                   54.2                        59.3                   53.9               39.4                          41.5                        54.9
Reflection, Repair
& Recovery                        RoboFAC                                  35.6                        42.8                   41.4               43.9                          34.4                        51.0

Category Average                                                           47.1                        58.7                    55.9              52.9                          48.9                        57.4




                                                             Sequential and Adaptive Reasoning

      Long-Horizon Planning and Composition                         Progress-Aware Sequential Reasoning                                                Reflection, Repair, and Recovery

  Q Considering the video progress and the last frame,
  what action should I take next to prepare the dough?
  Options A. roll · B. join ends · C. pick · D. cut
                     ‹Think› The frames show a person's                                                                                      Q Instruction “cut carrot” → subtask “slice carrot.” Was
                                                             Q Goal “packing in e-commerce.” What is the most
                     hands shaping a piece of dough.                                                                                         the subtask successful?
                                                             plausible next immediate subtask?
                     Initially, the single straight orange                                                                                   Options A. no B. yes
                                                             Options A. pick smart charger B. place film onto items
                     dough rod lies unoccluded on the        C. place fast charger into box D. place air-column film                         ‹Think› The user wants to know if the robot successfully completed the
                     granite board.                          into  box                                                                       subtask "slice carrot" based on the provided video frames.Verifying “slice
                                                              ‹Think› Tracking the right arm: it approaches the air-column film → grasps     carrot”: the arm lowers to the knife on the board, then lifts and sweeps
                                                              → lifts it upright → carries it over the open box. So the film is already in   sideways — away from the cutting board — instead of bringing the
                                                              hand. The box is still empty, so “onto the items” (B) can't apply; the hand
  Then the person rolls the dough rod                         is full (not A) and it holds film, not a charger (not C). The immediate next
                                                                                                                                             blade down onto the carrot. By the final frame the carrot is still whole
                                                                                                                                             and uncut. Slicing requires the knife to contact and cut the carrot, which
  back and forth on the board to thin.                        step is to place the air-column film into the empty box. Therefore             never happens. → A (failed). </Think>
                                                              D.</Think>

                                                              Answer D. place the air-column film into the box                               Answer A. no (the knife never contacts the carrot)
                     The straight rod is bent so one end
                     curls upward, starting to form a U.


       The dough now holds a clear U
     shape and the two open ends are                               img 1               img 2              img 3               img 4
    drawn upward toward each other.                          Q For task “move the egg into plate”, sort images 1-4                           Q A robotic arm erred while trying to insert the blue
                                                             by task progression.                                                            cylinder into the block. Provide high-level corrective
                                                             Options A. 3 1 2 4 B. 1 2 3 4 C. 4 2 3 1 D. 2 1 4 3                             instructions to recover.
                     Therefore, the next logical action is
                                                             ‹Think›.The user wants to order the 4 images based on the task “move the
                     to join the ends of the dough to        egg into plate”. Let‘s analyze the images: Image 1: Gripper is closed,           Answer 1. Reposition the gripper to grasp the blue
                     complete the ring shape. The best       grasping the egg. (Grabbing) Image 2: Gripper is holding the egg, moving
                                                                                                                                              cylinder horizontally.2. Lift the cylinder and rotate
                                                             it over the green plate. (Moving) Image 3: Gripper is open, above the egg.
                     option is B. </Think>                   (Approaching) Image 4: Egg is resting on the green plate, gripper is open        it to a vertical position.3. Align the cylinder with the
                                                             and retracting. (Released) Yes, 3 -> 1 -> 2 -> 4 makes perfect sense.
                                                             Option A is the correct answer.</Think>
                                                                                                                                              holes in the white block.4. Lower the cylinder to
   Answer: B. join ends                                                                                                                       insert it into the desired hole.
                                                              Answer A. 3 → 1 → 2 → 4




Fig. 7: Qualitative analysis of sequential and adaptive reasoning. Hy-Embodied-VLM-1.0
A3B performs long-horizon action composition, progress-aware temporal reasoning, failure
diagnosis, and corrective recovery across human and robotic task sequences.




proposes a concrete recovery plan that reorients the grasp, aligns the cylinder with the target
hole, and retries insertion. Rather than merely producing a plausible next action, the model
explicitly tracks state changes, diagnoses execution failures, and adapts the plan to recover.

                                                                                                 22

## Page 23

Hy-Embodied-VLM-1.0 A3B Language grounding Spatial memory                          Closed-loop planning         Goal verification       same model across all steps
 (a) Instruction-following navigation                                                                                                unseen-environment rollout
      Instruction                1 Ground landmarks                          2 Replan from history                          3 Verify & stop
       Pass the mirror           t=0 · d=8.54 m                              t=20 · d=4.34 m                                t=41 · d=0.26 m
      on your right.
      Pass between
      chairs.
      Keep the bed
      on your right and
      go into the
      hallway.
      Condition on instruction
      + RGB history
                                 Ground: mirror   chairs     Act: L, F        Action chunk                F F F F           Destination verified           STOP
 (b)Object-goal navigation                                                          next RGB + updated history
                                                                         updated RGB-D + persistent map
                                                                                                                                         target category: cushion
  1 Panoramic search                                       2 Spatial memory + reasoning                           3 Ground & approach
  30°                90°            150°                   step 3                                                 step 6 · d=0.04 m
                                                                                                                         cushion
  210°               270°           330°

                                                                                             persistent map
  PERCEIVE                                                 REASON + REMEMBER                     action 1         GROUND + VERIFY             3.31 m 0.04 m
  Score six target-conditioned headings                    Open room     likely cushion                            Cushion visible on sofa


Fig. 8: Closed-loop navigation with Hy-Embodied-VLM-1.0 A3B. R2R-CE and MP3D
ObjectNav trajectories illustrate how the policy maps successive observations and navigation
states to action sequences, replanning decisions, subgoals, and termination predictions.


5.4      Vision-Language Navigation

We deploy Hy-Embodied-VLM-1.0 A3B as the decision-making core of two closed-loop
navigation agents to evaluate persistent embodied behavior. In both settings, the model op-
erates within a recurrent loop of perception and action: each environment transition updates
the observation history and navigation state on which subsequent decisions are conditioned.
R2R-CE (Anderson et al., 2018; Krantz et al., 2020) evaluates language-conditioned trajectory
execution, whereas zero-shot Object Goal Navigation on Matterport3D (MP3D) (Chang et al.,
2017) evaluates category-conditioned exploration without route-level guidance. Together,
they provide a system-level evaluation of agentic, long-horizon decision-making under
two complementary goal specifications. Representative closed-loop rollouts of the resulting
navigation agents are illustrated in Figure 8.

5.4.1        Instruction-Following Navigation on R2R-CE

Agent Formulation and Evaluation. R2R-CE instantiates Room-to-Room navigation in con-
tinuous Matterport3D environments using Habitat (Savva et al., 2019). We evaluate on the
standard val-unseen split, whose environments are disjoint from training. At each decision
step, the policy conditions on the route instruction and accumulated egocentric RGB history.
Using role-specific prompts with shared model parameters, the policy performs both action
prediction and termination assessment. The model outputs either stop or a finite sequence
of low-level navigation actions. Following execution, the newly acquired observation is
appended to the history before the policy is queried again. This receding-horizon protocol
evaluates instruction grounding, temporal state tracking, corrective decision-making, and
terminal-state recognition over extended trajectories. We report Success Rate (SR), Oracle
Success (OS), Success weighted by Path Length (SPL), and Navigation Error (NE) under the
standard 3 m success criterion.

Results. As shown in Table 4a, Hy-Embodied-VLM-1.0 A3B achieves the best SR (57.9%),
SPL (54.2%), and NE (4.5 m), while ranking second in OS (66.4%). Compared with the
strongest baseline for each metric, it improves SR and SPL by 0.4 and 2.1 percentage points,
respectively, and reduces NE by 0.3 m. Although Qwen-VLA-Instruct obtains a higher OS,
Hy-Embodied-VLM-1.0 A3B achieves higher SR with lower NE, a pattern consistent with

                                                                                23

## Page 24

Table 4: Closed-loop navigation results. Subtable (a) reports map-free, RGB-only R2R-CE
val-unseen. Subtable (b) reports zero-shot MP3D Object Goal Navigation with RGB-D input
and identical geometric processing and spatial-memory modules across models. SR, OS,
and SPL are percentages and NE is in meters.     and       denote the best and second-best
results, respectively.
         (a) R2R-CE val-unseen (RGB-only, map-free).          (b) MP3D Object Goal Navigation (RGB-D, zero-
                                                              shot).
 Model                          SR ↑   OS ↑   SPL ↑    NE ↓
 Uni-NaVid (2024)               47.0   53.3   42.7     5.5
 InternVLA-N1 (2025)            55.4   60.6   52.1     4.8     Model                         SR ↑   SPL ↑
 Vesta (2026)                   55.5   61.4   50.8     5.1
                                                               Qwen3.5-35B-A3B (2026a)       35.8    9.7
 Qwen-VLA-Base (2026)           53.8   61.7   49.4     5.2
                                                               Qwen3.6-35B-A3B (2026b)       36.1    9.8
 Qwen-VLA-Instruct (2026)       57.5   69.0   51.2     5.1
                                                               Hy-Embodied-VLM-1.0 A3B       38.3   11.2
 Hy-Embodied-VLM-1.0 A3B        57.9   66.4   54.2     4.5




more reliable terminal-state estimation once the trajectory approaches the destination. Its
leading SPL additionally demonstrates higher success-weighted path efficiency during
closed-loop execution.

5.4.2    Zero-Shot Object-Goal Navigation on MP3D

Evaluation Protocol. Object Goal Navigation removes route-level guidance: given only a
target category and RGB-D observations, the policy must locate a corresponding instance in
an unseen environment and terminate within its success region. The navigation framework
derives traversability candidates from depth and maintains an explicit spatial representation
across successive observations. Within this framework, Hy-Embodied-VLM-1.0 A3B per-
forms direction scoring, subgoal selection, target grounding, and action selection. Following
each environment transition, the estimated pose and newly acquired observation update the
spatial state before the next policy query. All models are evaluated with identical geometric
processing and spatial-memory modules, and no model receives ObjectNav-specific pa-
rameter adaptation. This controlled protocol evaluates model-level differences in semantic
exploration and sequential decision-making. We report SR and SPL.

Results. As shown in Table 4b, Hy-Embodied-VLM-1.0 A3B achieves an SR of 38.3% and
an SPL of 11.2%. It outperforms the stronger Qwen3.6-35B-A3B baseline by 2.2 percentage
points in SR and 1.4 points in SPL. Because Object Goal Navigation requires route construc-
tion through exploration rather than execution of a provided route description, these gains
provide complementary evidence for category-conditioned planning, persistent search, and
efficient termination.

Qualitative Agent Rollouts. The complete trajectories in Figs. B18 and B19 complement
the aggregate metrics by visualizing the evolution of observations and decisions over
an episode. They illustrate instruction following and semantic exploration as temporally
extended closed-loop processes rather than isolated action predictions.

6   Conclusion

In this report, we introduce Hy-Embodied-VLM-1.0, an efficient embodied foundation
model for physical-world understanding, reasoning, and decision-making. We develop an
action-centric capability taxonomy spanning action-relevant state understanding, action-
transition reasoning, and sequential and adaptive reasoning, and use it to guide data
construction, training, and evaluation. Built on the Hy3-A3B backbone and Hy-ViT2 vision
encoder, the model activates only approximately 3B parameters per token while maintaining
strong embodied capabilities. Across 38 benchmarks, Hy-Embodied-VLM-1.0 achieves the

                                                       24

## Page 25

best overall performance among models of comparable scale and improves the average score
of Hy-Embodied-0.5 MoT-2B by 8.4%. It also demonstrates strong performance on vision-
language navigation tasks requiring multi-step interaction and long-horizon reasoning.
We hope that Hy-Embodied-VLM-1.0 provides an efficient and practical foundation for
future physical-world agents capable of understanding states, reasoning about actions and
transitions, and adapting over time.




                                           25

## Page 26

References
N. Agarwal, A. Ali, J. Allen, M. Antolini, A. Aubame, A. Azzolini, J. Bai, M. Bala, Y. Balaji,
   J. Bapst, et al. Cosmos 3: Omnimodal world models for physical ai. arXiv preprint
   arXiv:2606.02800, 2026.
P. Anderson, Q. Wu, D. Teney, J. Bruce, M. Johnson, N. Sünderhauf, I. Reid, S. Gould, and
   A. Van Den Hengel. Vision-and-language navigation: Interpreting visually-grounded
   navigation instructions in real environments. In Proceedings of the IEEE conference on
   computer vision and pattern recognition, pages 3674–3683, 2018.
Anthropic. Claude 4 system card: Claude opus 4 and claude sonnet 4. Technical report,
   Anthropic, May 2025. URL https://www.anthropic.com.
A. Azzolini, J. Bai, H. Brandon, J. Cao, P. Chattopadhyay, H. Chen, J. Chu, Y. Cui, J. Diamond,
   Y. Ding, et al. Cosmos-reason1: From physical common sense to embodied reasoning.
   arXiv preprint arXiv:2503.15558, 2025.
J. Bai, S. Bai, S. Yang, et al. Qwen-vl: A frontier large vision-language model with versatile
   abilities. arXiv preprint arXiv:2308.12966, 2023.
J. Bjorck, Z. Li, Y. Man, J. Wang, A.-C. Cheng, S. Liu, S. Wang, Z. Yu, A. Badki, S. Birchfield,
   et al. Vesta: A generalist embodied reasoning model. arXiv preprint arXiv:2606.20905, 2026.
Q. Bu, J. Cai, L. Chen, X. Cui, Y. Ding, S. Feng, X. He, X. Huang, et al. Agibot world colosseo:
   A large-scale manipulation platform for scalable and intelligent embodied systems. In
   2025 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2025.
H. Caesar, V. Bankiti, A. H. Lang, S. Vora, V. E. Liong, Q. Xu, A. Krishnan, Y. Pan, G. Baldan,
   and O. Beijbom. nuscenes: A multimodal dataset for autonomous driving. In Proceedings
   of the IEEE/CVF conference on computer vision and pattern recognition, pages 11621–11631,
   2020.
A. Chang, A. Dai, T. Funkhouser, M. Halber, M. Niessner, M. Savva, S. Song, A. Zeng, and
   Y. Zhang. Matterport3d: Learning from rgb-d data in indoor environments. 2017.
Y.-W. Chao, Y. Liu, X. Liu, H. Zeng, and J. Deng. Learning to detect human-object interactions.
   In 2018 ieee winter conference on applications of computer vision (wacv), pages 381–389. IEEE,
   2018.
L. Cheng, J. Duan, Y. R. Wang, H. Fang, B. Li, Y. Huang, E. Wang, A. Eftekhar, J. Lee, W. Yuan,
   et al. Pointarena: Probing multimodal grounding through language-guided pointing.
   arXiv preprint arXiv:2505.09990, 2025.
DeepSeek-AI, A. Liu, et al. Deepseek-v3 technical report. arXiv preprint arXiv:2412.19437,
   2024. URL https://arxiv.org/abs/2412.19437.
DeepSeek-AI, D. Guo, D. Yang, H. Zhang, J. Song, P. Wang, et al. Deepseek-r1: Incentivizing
   reasoning capability in llms via reinforcement learning. Nature, 645:633–638, 2025. https:
   //doi.org/10.1038/s41586-025-09422-z.
M. Dehghani, B. Mustafa, J. Djolonga, J. Heek, M. Minderer, M. Caron, A. Steiner,
   J. Puigcerver, R. Geirhos, I. Alabdulmohsin, A. Oliver, P. Padlewski, A. Gritsenko, M. Lučić,
   and N. Houlsby. Patch n’ pack: Navit, a vision transformer for any aspect ratio and reso-
   lution. arXiv, 2023. https://doi.org/10.48550/arxiv.2307.06304.
M. Deitke, C. Clark, S. Lee, R. Tripathi, Y. Yang, J. S. Park, M. Salehi, N. Muennighoff, K. Lo,
   L. Soldaini, et al. Molmo and pixmo: Open weights and open data for state-of-the-art
   vision-language models. In Proceedings of the Computer Vision and Pattern Recognition
   Conference, pages 91–104, 2025.
A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. De-
   hghani, M. Minderer, G. Heigold, S. Gelly, J. Uszkoreit, and N. Houlsby. An im-
   age is worth 16x16 words: Transformers for image recognition at scale. arXiv, 2020.
   https://doi.org/10.48550/arxiv.2010.11929.
M. Du, B. Wu, Z. Li, X.-J. Huang, and Z. Wei. Embspatial-bench: Benchmarking spatial
   understanding for embodied tasks with large vision-language models. In Proceedings of
   the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 2: Short
   Papers), pages 346–355, 2024.
G. J. Faure, M.-H. Chen, J.-F. Yeh, H.-T. Su, and W. H. Hsu. Finebench: Benchmarking and
   enhancing vision-language models for fine-grained human activity understanding. arXiv
   preprint arXiv:2605.19846, 2026.

                                               26

## Page 27

X. Fu, Y. Hu, B. Li, Y. Feng, H. Wang, X. Lin, D. Roth, N. A. Smith, W.-C. Ma, and R. Krishna.
   Blink: Multimodal large language models can see but not perceive. In European Conference
   on Computer Vision, pages 148–166. Springer, 2024.
Google. A new era of intelligence with gemini 3, 2025. URL https://blog.google/
   products-and-platforms/products/gemini/gemini-3.
K. Grauman, A. Westbury, E. Byrne, Z. Chavis, A. Furnari, R. Girdhar, et al. Ego4d: Around
   the world in 3,000 hours of egocentric video. In Proceedings of the IEEE/CVF Conference on
   Computer Vision and Pattern Recognition (CVPR), 2022.
C. Gu, C. Sun, D. A. Ross, C. Vondrick, C. Pantofaru, Y. Li, S. Vijayanarasimhan, G. Toderici,
   S. Ricco, R. Sukthankar, et al. Ava: A video dataset of spatio-temporally localized atomic
   visual actions. In Proceedings of the IEEE conference on computer vision and pattern recognition,
   pages 6047–6056, 2018.
Hunyuan Vision Team, P. Lyu, X. Wan, G. Li, S. Peng, W. Wang, L. Wu, H. Shen, Y. Zhou,
   C. Tang, et al. Hunyuanocr technical report. arXiv preprint arXiv:2511.19575, 2025.
Y. Ji, H. Tan, J. Shi, X. Hao, Y. Zhang, H. Zhang, P. Wang, M. Zhao, Y. Mu, P. An, et al.
   Robobrain: A unified brain model for robotic manipulation from abstract to concrete. In
   Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages
   1724–1734, 2025.
B. Jia, T. Lei, S.-C. Zhu, and S. Huang. In Advances in Neural Information Processing Systems,
   2022.
J. Krantz, E. Wijmans, A. Majumdar, D. Batra, and S. Lee. Beyond the nav-graph: Vision-
   and-language navigation in continuous environments. In European Conference on Computer
   Vision, pages 104–120. Springer, 2020.
Q. Lei, B. Wang, and R. T. Tan. Crosshoi-bench: A unified benchmark for hoi evaluation
   across vision-language models and hoi-specific methods. In Proceedings of the IEEE/CVF
   Conference on Computer Vision and Pattern Recognition, pages 38520–38531, 2026.
D. Li, H. Li, Z. Wang, Y. Yan, H. Zhang, S. Chen, G. Hou, S. Jiang, W. Zhang, Y. Shen, et al.
   Viewspatial-bench: Evaluating multi-perspective spatial localization in vision-language
   models. arXiv preprint arXiv:2505.21500, 2025.
Y. Li, J. Cheng, S. Jia, H. Kuang, S. Jiao, Q. Hou, and M.-M. Cheng. Tempsamp-r1: Effective
   temporal sampling with reinforcement fine-tuning for video llms. Advances in Neural
   Information Processing Systems, 38:40692–40716, 2026.
K. Q. Lin, J. Wang, M. Soldan, M. Wray, R. Yan, E. Z. XU, D. Gao, R.-C. Tu, W. Zhao, W. Kong,
   C. Cai, W. HongFa, D. Damen, B. Ghanem, W. Liu, and M. Z. Shou. Egocentric video-
   language pretraining. In S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and
   A. Oh, editors, Advances in Neural Information Processing Systems, volume 35, pages 7575–
   7586. Curran Associates, Inc., 2022. URL https://proceedings.neurips.cc/paper files/
   paper/2022/file/31fb284a0aaaad837d2930a610cd5e50-Paper-Conference.pdf.
H. Liu, C. Li, Q. Wu, and Y. J. Lee. Visual instruction tuning. In Proceedings of the Neural
   Information Processing Systems (NeurIPS), 2023.
Y. Lu, Y. Fan, B. Deng, F. Liu, Y. Li, and S. Wang. Vl-grasp: a 6-dof interactive grasp policy
   for language-oriented objects in cluttered indoor scenes. In 2023 IEEE/RSJ International
   Conference on Intelligent Robots and Systems (IROS), pages 976–983. IEEE, 2023.
Z. Lu, M. Gao, Q. Xie, W. Zhong, H. Cui, H. Cao, Z. Song, Y. Yang, C. Luo, B. Liu, and Y. Li.
   Token predictors are not planners: Building physically grounded causal reasoners, 2026.
   URL https://arxiv.org/abs/2606.01810.
Y. Luo, C.-K. Fan, M. Dong, J. Shi, M. Zhao, B.-W. Zhang, C. Chi, J. Liu, G. Dai, R. Zhang,
   et al. Robobench: A comprehensive evaluation benchmark for multimodal large language
   models as embodied brain. arXiv preprint arXiv:2510.17801, 2025.
W. Ma, H. Chen, G. Zhang, Y.-C. Chou, J. Chen, C. de Melo, and A. Yuille. 3dsrbench: A com-
   prehensive 3d spatial reasoning benchmark. In Proceedings of the IEEE/CVF International
   Conference on Computer Vision, pages 6924–6934, 2025.
A. Majumdar, A. Ajay, X. Zhang, P. Putta, S. Yenamandra, M. Henaff, S. Silwal, P. McVay,
   O. Maksymets, S. Arnaud, K. Yadav, Q. Li, B. Newman, M. Sharma, V. Berges, S. Zhang,
   P. Agrawal, Y. Bisk, D. Batra, M. Kalakrishnan, F. Meier, C. Paxton, S. Sax, and A. Ra-
   jeswaran. OpenEQA: Embodied Question Answering in the Era of Foundation Models.
   In CVPR, 2024.

                                                27

## Page 28

OpenAI. Gpt-5 technical report. Technical report, OpenAI, August 2025. URL https:
   //openai.com.
J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein. Generative
   agents: Interactive simulacra of human behavior. In Proceedings of the 36th Annual ACM
   Symposium on User Interface Software and Technology, pages 1–22. ACM, 2023.
L. Qiu, Y. Chen, Y. Ge, Y. Ge, Y. Shan, and X. Liu. Egoplan-bench2: A benchmark for
   multimodal large language model planning in real-world scenarios. arXiv preprint
   arXiv:2412.04447, 2024.
Qwen Team. Qwen3.5: Towards native multimodal agents, February 2026a. URL https:
   //qwen.ai/blog?id=qwen3.5.
Qwen Team. Qwen3.6-35B-A3B: Agentic coding power, now open to all, April 2026b. URL
   https://qwen.ai/blog?id=qwen3.6-35b-a3b.
A. Ray, J. Duan, R. Tan, D. Bashkirova, R. Hendrix, K. Ehsani, A. Kembhavi, B. A. Plummer,
   R. Krishna, K.-H. Zeng, et al. Sat: Spatial aptitude training for multimodal language
   models. arXiv preprint arXiv:2412.07755, 3, 2024.
S. Ross, G. Gordon, and D. Bagnell. A reduction of imitation learning and structured pre-
   diction to no-regret online learning. In Proceedings of the fourteenth international conference
   on artificial intelligence and statistics, pages 627–635. JMLR Workshop and Conference
   Proceedings, 2011.
M. Savva, A. Kadian, O. Maksymets, Y. Zhao, E. Wijmans, B. Jain, J. Straub, J. Liu, V. Koltun,
   J. Malik, et al. Habitat: A platform for embodied ai research. In Proceedings of the IEEE/CVF
   international conference on computer vision, pages 9339–9347, 2019.
J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov. Proximal policy optimization
   algorithms. arXiv preprint arXiv:1707.06347, 2017.
P. Sermanet, T. Ding, J. Zhao, F. Xia, D. Dwibedi, K. Gopalakrishnan, C. Chan, G. Dulac-
   Arnold, S. Maddineni, N. J. Joshi, et al. Robovqa: Multimodal long-horizon reasoning for
   robotics. In 2024 IEEE International Conference on Robotics and Automation (ICRA), pages
   645–652. IEEE, 2024.
Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, X. Bi, H. Zhang, M. Zhang, Y. Li, Y. Wu, et al.
   Deepseekmath: Pushing the limits of mathematical reasoning in open language models.
   arXiv preprint arXiv:2402.03300, 2024.
N. Shazeer, A. Mirhoseini, K. Maziarz, A. Davis, Q. Le, G. Hinton, and J. Dean. Outrageously
   large neural networks: The sparsely-gated mixture-of-experts layer. arXiv, 2017. https:
   //doi.org/10.48550/arxiv.1701.06538.
C. H. Song, V. Blukis, J. Tremblay, S. Tyree, Y. Su, and S. Birchfield. Robospatial: Teaching
   spatial understanding to 2d and 3d vision-language models for robotics. In Proceedings of
   the Computer Vision and Pattern Recognition Conference, pages 15768–15780, 2025.
Y. Tang, L. Zhang, S. Zhang, Y. Zhao, and X. Hao. Roboafford: A dataset and benchmark for
   enhancing object and spatial affordance learning in robot manipulation. In Proceedings of
   the 33rd ACM International Conference on Multimedia, pages 12706–12713, 2025.
G. R. Team, S. Abeyruwan, J. Ainslie, J.-B. Alayrac, M. G. Arenas, T. Armstrong, A. Bal-
   akrishna, R. Baruch, M. Bauza, M. Blokzijl, et al. Gemini robotics: Bringing ai into the
   physical world. arXiv preprint arXiv:2503.20020, 2025.
H. Team, X. Yu, Z. Liu, Z. Wang, H. Zhang, Y. Rao, F. Liu, Y. Zhang, R. Zhao, O. Wang, et al.
   Hy-embodied-0.5: Embodied foundation models for real-world agents. arXiv preprint
   arXiv:2604.07430, 2026.
S. Tong, E. Brown, P. Wu, S. Woo, M. Middepogu, S. C. Akula, J. Yang, S. Yang, A. Iyer,
   X. Pan, et al. Cambrian-1: A fully open, vision-centric exploration of multimodal llms.
   Advances in Neural Information Processing Systems, 37:87310–87356, 2024.
M. Tschannen, A. Gritsenko, X. Wang, M. F. Naeem, I. Alabdulmohsin, N. Parthasarathy,
   T. Evans, L. Beyer, Y. Xia, B. Mustafa, et al. Siglip 2: Multilingual vision-language encoders
   with improved semantic understanding, localization, and dense features. arXiv preprint
   arXiv:2502.14786, 2025.
Q. Wang, M. Li, J. Guan, J. Ye, S. Xie, Y. Liu, J. Chen, Z. Liang, J. Zhang, X. Hu, et al. Qwen-
   vla: Unifying vision-language-action modeling across tasks, environments, and robot
   embodiments. arXiv preprint arXiv:2605.30280, 2026.

                                               28

## Page 29

W. Wang, R. Tan, P. Zhu, J. Yang, Z. Yang, L. Wang, A. Kolobov, J. Gao, and B. Gong.
   Site: towards spatial intelligence thorough evaluation. In Proceedings of the IEEE/CVF
   International Conference on Computer Vision, pages 9058–9069, 2025.
M. Wei, C. Wan, J. Peng, X. Yu, Y. Yang, D. Feng, W. Cai, C. Zhu, T. Wang, J. Pang, et al.
   Ground slow, move fast: A dual-system foundation model for generalizable vision-and-
   language navigation. 2025.
B. Wilson, W. Qi, T. Agarwal, J. Lambert, J. Singh, S. Khandelwal, B. Pan, R. Kumar, A. Hart-
   nett, J. K. Pontes, et al. Argoverse 2: Next generation datasets for self-driving perception
   and forecasting. arXiv preprint arXiv:2301.00493, 2023.
T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng, D. Shin, F. Lei, Y. Liu,
   Y. Xu, S. Zhou, S. Savarese, C. Xiong, V. Zhong, and T. Yu. OSWorld: Benchmarking
   multimodal agents for open-ended tasks in real computer environments. In Advances in
   Neural Information Processing Systems, volume 37, 2024.
C. Xu, Y. Chen, H. Wang, S.-C. Zhu, Y. Zhu, and S. Huang. Partafford: Part-level affordance
   discovery from 3d objects. arXiv preprint arXiv:2202.13519, 2022.
H. Xue, Y. Ge, Y. Zeng, Z. Li, M.-Y. Liu, Y. Chen, and J. Fan. Point-it-out: Benchmarking
   embodied reasoning for vision language models in multi-stage visual grounding. arXiv
   preprint arXiv:2509.25794, 2025.
J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press. SWE-agent:
   Agent-computer interfaces enable automated software engineering. In Advances in Neural
   Information Processing Systems, volume 37, 2024a.
J. Yang, S. Yang, A. W. Gupta, R. Han, L. Fei-Fei, and S. Xie. Thinking in space: How
   multimodal large language models see, remember, and recall spaces. In Proceedings of the
   Computer Vision and Pattern Recognition Conference, pages 10632–10643, 2025a.
L. Yang, B. Kang, Z. Huang, Z. Zhao, X. Xu, J. Feng, and H. Zhao. Depth anything v2.
   Advances in Neural Information Processing Systems, 37:21875–21911, 2024b.
S. Yang, R. Xu, Y. Xie, S. Yang, M. Li, J. Lin, C. Zhu, X. Chen, H. Duan, X. Yue, et al. Mmsi-
   bench: A benchmark for multi-image spatial intelligence. arXiv preprint arXiv:2505.23764,
   2025b.
Z. Ye, W. Lu, M. Ye, T. Lin, S. Yang, J. Yan, and B. Zhao. Robofac: A comprehensive framework
   for robotic failure analysis and correction. arXiv preprint arXiv:2505.12224, 2025.
C.-H. Yeh, C. Wang, S. Tong, T.-Y. Cheng, R. Wang, T. Chu, Y. Zhai, Y. Chen, S. Gao, and Y. Ma.
   Seeing from another perspective: Evaluating multi-view understanding in mllms. In
   Proceedings of the AAAI Conference on Artificial Intelligence, volume 40, pages 12000–12008,
   2026.
C. Yeshwanth, Y.-C. Liu, M. Nießner, and A. Dai. Scannet++: A high-fidelity dataset of 3d
   indoor scenes. In Proceedings of the IEEE/CVF International Conference on Computer Vision,
   pages 12–22, 2023.
B. Yin, Q. Wang, P. Zhang, J. Zhang, K. Wang, Z. Wang, J. Zhang, K. Chandrasegaran, H. Liu,
   R. Krishna, et al. Spatial mental modeling from limited views. In Structural Priors for
   Vision Workshop at ICCV’25, 2025.
S. Yu, Y. Chen, H. Ju, L. Jia, F. Zhang, S. Huang, Y. Wu, R. Cui, B. Ran, Z. Zhang, et al. How
   far are vlms from visual spatial intelligence? a benchmark-driven perspective. arXiv
   preprint arXiv:2509.18905, 2025.
X. Yu, Z. Liu, Z. Yang, Y. Dong, S. Qian, J. Lu, H. Hu, and Y. Rao. Viq: Text-aligned visual
   quantized representations at any resolution. arXiv preprint arXiv:2606.27313, 2026.
W. Yuan, J. Duan, V. Blukis, W. Pumacay, R. Krishna, A. Murali, A. Mousavian, and D. Fox.
   Robopoint: A vision-language model for spatial affordance prediction for robotics. arXiv
   preprint arXiv:2406.10721, 2024.
Y. Yuan, H. Cui, Y. Chen, Z. Dong, F. Ni, L. Kou, J. Liu, P. Li, Y. Zheng, and J. Hao. From
   seeing to doing: Bridging reasoning and decision for robotic manipulation. arXiv preprint
   arXiv:2505.08548, 2025.
Y. Yuan, Y. Huang, X. Yao, Y. Li, S. Zhang, L. Han, P. Li, J. Sun, W. Jia, Z. Zhang, et al.
   Embodied-r1. 5: Evolving physical intelligence via embodied foundation models. arXiv
   preprint arXiv:2606.11324, 2026.

                                              29

## Page 30

A. R. Zamir, A. Sax, W. Shen, L. J. Guibas, J. Malik, and S. Savarese. Taskonomy: Disentan-
   gling task transfer learning. In Proceedings of the IEEE conference on computer vision and
   pattern recognition, pages 3712–3722, 2018.
J. Zhang, K. Wang, S. Wang, M. Li, H. Liu, S. Wei, Z. Wang, Z. Zhang, and H. Wang. Uni-
   navid: A video-based vision-language-action model for unifying embodied navigation
   tasks. 2024.
S. Zhang, Z. Xu, P. Liu, X. Yu, Y. Li, Q. Gao, Z. Fei, Z. Yin, Z. Wu, Y.-G. Jiang, et al. Vlabench: A
   large-scale benchmark for language-conditioned robotics manipulation with long-horizon
   reasoning tasks. In Proceedings of the IEEE/CVF International Conference on Computer Vision,
   pages 11142–11152, 2025.
R. Zhao, B. Li, Z. Liu, Y. Liang, J. Ye, F. Liu, D. Wu, Z. Wang, X. Yu, Y. Rao, et al. Gem:
   Generative supervision helps embodied intelligence. arXiv preprint arXiv:2605.28548, 2026.
D. Zheng, S. Huang, Y. Li, and L. Wang. Efficient-vln: A training-efficient vision-language
   navigation model. arXiv preprint arXiv:2512.10310, 2025.
E. Zhou, J. An, C. Chi, Y. Han, S. Rong, C. Zhang, P. Wang, Z. Wang, T. Huang, L. Sheng,
   et al. Roborefer: Towards spatial referring with reasoning in vision-language models for
   robotics. arXiv preprint arXiv:2506.04308, 2025.




                                                 30

## Page 31

A   Contributors

• Project Supervisors: Han Hu, Zhengyou Zhang
• Project Leader: Yongming Rao
• Core Contributors: Ziyi Wang, Xumin Yu, Yonggen Ling
• Contributors: Yunheng Li, Oran Wang, Mingqi Gao, Yuchen Zhou, Yves Liang, Zuyan
  Liu, Yani Zhang, Rui Huang, Xiaoran Xu, Bowen Yuan, Yifu Yuan, Xu Tan, He Zhang,
  Yufei Huang, Shenghao Zhang, Hongsheng Wu




                                       31

## Page 32

B   Visualizations

Physical Perception.


                            Physical Perception Case 1
                                                Question: Point to the object used to cover a
                                                person's mouth and nose. Directly give me a
                                                point <point>(x,y)</point> inside the
                                                mentioned region, where x and y should be
                                                between 0 and 1000, indicating the
                                                normalized pixel locations of the point in the
                                                image. Mark only one point that meets the
                                                requirements.

      Thinking Process: Got it, The user wants me to identify the object used to cover a
      person‘s mouth and nose in the image. Looking at the image, there is a healthcare worker
      wearing personal protective equipment. The object covering the mouth and nose is a
      blue surgical mask, located below the eyes and goggles and above the chin. The mask
      appears on the left side of the image, roughly covering the central lower part of the
      person’s face. Its approximate region is around x = 180–290 and y = 350–510, so a point
      near the center should fall safely within the mask. ... A reasonable point inside the blue
      surgical mask is <point>(235, 436)</point>.


      Response: <point>(235,436)</point>


                             Physical Perception Case 2
                                                  Question: Point to the tip of the yellow
                                                  pencil. Directly give me a point
                                                  <point>(x,y)</point> inside the
                                                  mentioned region, where x and y
                                                  should be between 0 and 1000,
                                                  indicating the normalized pixel
                                                  locations of the point in the image.
                                                  Mark only one point that meets the
                                                  requirements.

      Thinking Process: The user wants me to point to the tip of the yellow pencil. Looking at
      the image, there are four colored pencils: red, yellow, green, and blue. The yellow
      pencil is the second one from the top. … Let‘s find the coordinates of the tip of the
      yellow pencil. The yellow tip is located around x=200, y=550. … Let’s be more precise.
      The yellow part at the very left end. x is around 220, y is around 550. Let‘s check the
      crop: 200-250 for x, 540-580 for y. Compared with the other pencil tips, it appears
      around x = 210–220 and y = 550–560. Let's just give a point inside the yellow tip.
      <x=221, y=556> seems reasonable.

      Response: <point>(221,556)</point>



                             Fig.B1: Examples of physical perception.




                                                  32

## Page 33

Spatial Understanding Case 1.


                        Spatial Understanding Case 1




     Question: In this image the office chair and the cabinet (red arrows) overlap in 2D.
     Which one is actually in front of the other in 3D?
     A. cannot tell from this image
     B. the office chair is in front and partially occludes the cabinet
     C. the cabinet is in front and partially occludes the office chair
     D. they are at roughly the same distance (no clear occlusion)

     Thinking Process: The user wants me to determine the relative depth of two objects: an
     office chair and a cabinet.
     The office chair is the black chair on the right side of the image, near the window, and
     the arrow labeled “office chair” points to its seat/armrest area. The cabinet is the wooden
     or light-colored shelf/cabinet unit further back near the window, indicated by the arrow
     labeled “cabinet.”
     To determine which object is in front in 3D, I need to compare their spatial positions, not
     just their 2D overlap. The office chair appears in the mid-ground, closer to the
     foreground desk and camera. The cabinet is located farther back, near the window or
     wall area behind the chair. The chair’s seat and backrest are visible in front of the rear
     desk/window region, while the cabinet sits deeper in the scene.
     ...
     Therefore, the office chair is closer to the camera than the cabinet. The correct answer is
     B. the office chair is in front and partially occludes the cabinet.


     Response: B



                        Fig.B2: Example of spatial understanding, case 1.




                                                 33

## Page 34

Spatial Understanding Case 2.


                        Spatial Understanding Case 2




     Question: were any of the objects in the initial frame that you can still see in the second
     frame moved from their original positions? Options: A. remote was moved left and
     towards the camera B. remote was moved right and towards the camera Answer with the
     letter of the correct option directly.


     Thinking Process: The user wants me to identify if any objects moved between the first
     and second frame, so I need to carefully compare the positions of items in both images.
     In the first image, there is a remote control on the right side of the desk, positioned near
     some plastic packaging and cables. It is relatively far from the keyboard and mouse area
     and sits closer to the back-right portion of the desk. In the second image, the remote
     control appears to have changed position: it is now closer to the middle of the desk,
     nearer to the keyboard/mouse area, and also noticeably closer to the front edge of the
     desk.
     Comparing the two frames more carefully, the remote has clearly shifted from the right
     side toward the center-left area of the desk, which means it moved left. At the same time,
     because it is now closer to the front edge of the desk, it is also closer to the camera than
     before.
     Therefore, based on these observations, the remote was moved left and towards the
     camera. The correct answer is A. remote was moved left and towards the camera.


     Response: A



                        Fig.B3: Example of spatial understanding, case 2.




                                                  34

## Page 35

Robotics-Centric Understanding Case 1.


                  Robotics-centric Understanding Case 1




     Question: What part of a faucet should be turned to control the water flow?
     Directly give me a list of points, i.e. [<point>(x1,y1)</point>,<point>(x2,y2)</point>,...],
     where x and y should be between 0 and 1000, indicating the normalized pixel locations
     of the points in the image.

     Thinking Process: The user wants to identify the part of the faucet that controls the
     water flow.
     This part is usually called the handle or lever.
     Looking at the image, there is a faucet in the center. It has a main spout and a handle on
     the right side.
     The handle is what needs to be turned or lifted to control the water flow.
     I need to find the coordinates of this handle.
     The handle is located around x=570, y=190.
     Let's trace it. It's a small lever attached to the side of the main faucet body.
     Coordinates: x is roughly around 560-580, y is around 180-210.
     Let's pick a point on the handle itself.
     (point 570, 196) seems to be right on the handle.
     Let's verify. The faucet is in the center top. The spout is at ~x=520. The handle is to the
     right, at ~x=570.
     y is around the middle height of the faucet, maybe a bit lower than the top.
     Let's say x=571, y=196.
     The bounding box or point should represent the handle.
     I'll output a point around (571, 196).


     Response: [<point>(571,196)</point>]



                    Fig.B4: Example of robotics-centric understanding, case 1.




                                                  35

## Page 36

Robotics-Centric Understanding Case 2.


                  Robotics-centric Understanding Case 1




     Question: Which part of the cup holds the liquid for drinking?
     Directly give me a list of points, i.e. [<point>(x1,y1)</point>,<point>(x2,y2)</point>,...],
     where x and y should be between 0 and 1000, indicating the normalized pixel locations
     of the points in the image.

     Thinking Process: The user wants to identify the specific part of the paper cup that is
     responsible for holding the liquid.
     This corresponds to the interior portion of the cup, particularly the hollow space inside
     where the liquid is actually contained. More precisely, it is the inner surface and bottom
     area that form the container. In the image, the paper cup is positioned on the left side,
     and its opening is clearly visible from a slightly elevated viewpoint, allowing us to see
     into the cup.
     The most relevant region is therefore the visible interior area within the rim of the cup.
     Based on the spatial layout of the image, this region appears to fall approximately within
     the coordinate range of x = 180–260 and y = 240–350. Focusing on a point that lies
     within this interior space—especially closer to the bottom center of the cup—would best
     represent the part that actually holds the liquid.
     Selecting a point in this region ensures that we are identifying the functional area used
     for containing and drinking the liquid, rather than the outer surface or rim.
     A reasonable point inside the cup’s liquid-holding area is <point>(194, 311)</point>.


     Response: [<point>(194,311)</point>]



                    Fig.B5: Example of robotics-centric understanding, case 2.




                                                  36

## Page 37

Interactive Understanding Case 1.


                      Interaction Understanding Case 1

                                                     Question: Based on the video showing
                                                     an error during the robotic arm 's
                                                     execution of a task, give detailed high-
                                                     level guidance for correcting the error
                                                     and enabling task completion.




     Thinking Process: The user wants to know how to correct an error in a robotic arm's
     task execution based on a sequence of images. The images show a robot arm attempting
     to grasp a blue cylindrical object near a white block with circular holes. In the first
     attempt, the gripper moves down toward the blue object, but its position is misaligned; it
     appears to close or descend without securely grasping the object, then retracts empty-
     handed. [ ... ] This suggests that the task is likely to pick up the blue cylinder and place it
     into one of the holes in the white block, while the observed error is a grasping failure
     caused by inaccurate alignment. To correct the error, the robot should first retract to a
     safe pose, re-evaluate the target position, align the gripper directly above the center of the
     blue cylinder, and then descend slowly to grasp it again. [ ... ] After confirming a
     successful grasp, the robot can lift the object, move it above the target hole, lower it into
     place, and release it.



      Response: Based on the sequence of images, the robotic arm experiences a
      misalignment during its initial approach, causing it to miss the target object (the
      blue cylinder) it attempts to grasp.

      To recover from this failure, the robot arm should execute the following high-
      level corrections:

      1. **Reset and Retract:** The arm should lifting back to a neutral or safe retract
      position to reset the failed grasping attempt.
      2. **Realign:** Re-initiate the approach towards the blue cylinder. The critical
      correction is to momentarily hover and verify alignment, ensuring the gripper is
      positioned directly above the center of the blue cylinder.
      3. **Grasp Again:** Once properly aligned, the robot should slowly lower the
      gripper and attempt to grasp the object securely before lifting it and moving it to
      the target location (the white block with holes).



                       Fig.B6: Example of interactive understanding, case 1.




                                                   37

## Page 38

Interactive Understanding Case 2.


                      Interaction Understanding Case 2


                                     Question: 综合正在与拍摄者交互的⼈的视线、⼿势和
                                     ⾝体姿态等关键⼈体线索，该⼈当前最关注的⽬标是什
                                     么？ Choices: A. 蓝⾊冰淇淋。 B. 粉⾊冰淇淋。 C. ⼿
                                     中的冰棍。 D. 粉⾊棒棒糖。 请直接回答，仅写出正确
                                     选项的字⺟，⽆需其他内容。




      Thinking Process: The user wants me to identify the target of the person's attention
      based on the image.
      1. **Analyze the image:**
         * There's a person in the foreground, wearing a blue shirt and a cap, looking up.
         * Another person's hand (the photographer's) is holding up an ice cream cone.
         * The ice cream cone has a pinkish-red, crinkled or textured appearance. It looks
      like a frozen treat, maybe crystals or shaved ice.
         * The person on the ground is looking directly at the ice cream being held up.
         * His hand is slightly raised, indicating interest or准备接取 (preparation to take it).
         * The text overlay says "做好了 好的 谢谢你" (Done. Okay, thank you).
         * The hand holding the ice cream is wearing a clear plastic glove.
      2. **Evaluate the options:**
         * A. 蓝⾊冰淇淋 (Blue ice cream): There is no blue ice cream visible.People in the
      background are wearing blue, but that's not the focus.
         * B. 粉⾊冰淇淋 (Pink ice cream): The object being held up is pink/reddish and looks
      like ice cream. The person on the ground is looking right at it.
         * C. ⼿中的冰棍 (Ice pop in hand): The ice cream is in the photographer's
      hand/glove, not the customer's hand yet. Also, it looks more like a molded ice cream or
      shaved ice than a typical 冰棍 (popsicle/on a stick, though it is on a stick/wafer). But "粉
      ⾊冰淇淋" is more descriptive of the object itself. Wait, the object is being held by the
      photographer's hand. The customer (the guy in blue) is looking at it.
         * D. 粉⾊棒棒糖 (Pink lollipop): It doesn't look like a lollipop. It's too big and has an
      irregular, icy texture.

      Final answer should be just the letter B.




     Response: B


                       Fig.B7: Example of interactive understanding, case 2.




                                                  38

## Page 39

Action Decision and Grounding Case 1.


                 Action Decision and Grounding Case 1
                                                Question: What part of a mug should be
                                                gripped to lift it?
                                                Directly give me a list of points, i.e.
                                                [<point>(x1,y1)</point>,<point>(x2,y2)</p
                                                oint>,...], where x and y should be
                                                between 0 and 1000, indicating the
                                                normalized pixel locations of the points in
                                                the image.




     Thinking Process: The user wants to know what part of a mug should be gripped to lift
     it. The image shows two mugs: a dark blue one on the left and a light green one on the
     right. A mug has a handle. The handle is the part designed to be gripped. I need to
     provide the coordinates for the handles of the mugs.
     Mug 1 (dark blue):
     - Location: around (400, 600) to (450, 600)
     - Handle is visible on the right side of the dark blue mug.
     - Let's estimate the coordinates of the handle: x is around 420-450, y is around 570-600.
     - More precisely, the handle of the dark blue mug: (428, 591).
     Mug 2 (light green):
     - Location: around (750, 680)
     - Handle is visible on the right side of the light green mug.
     - Let's estimate the coordinates of the handle: x is around 830-870, y is around 700-740.
     - More precisely, the handle of the light green mug: (833, 712).



     Response: [<point>(428,591)</point>,<point>(833,712)</point>]



                   Fig.B8: Example of action decision and grounding, case 1.




                                                 39

## Page 40

Action Decision and Grounding Case 2.


                   Action Decision and Grounding Case 2




     Question: Select the best answer to the following multiple-choice question based on the
     video. Respond with only the letter (A, B, C, or D) of the correct option.
     Considering the progress shown in the video and my current observation in the last frame,
     what action should I take next in order to prepare bread? Options:
     A. turn off sink tap
     B. pick plates
     C. adjust plates
     D. rotate frying pan


     Thinking Process: The user wants to know the next action to take to prepare bread, based
     on the video. The video shows a person making something with dough. They scoop up a
     mixture (maybe coleslaw or shredded stuff) and some dough balls. [ ... ] Frames 1-18:
     The person is mixing shredded stuff (maybe cabbage/slaw) and dough balls. They are
     forming a mixture into a ball or flattening it. frames 19-20: The person moves towards the
     sink. frames 21-23: The person turns on the sink tap. frames 24-26: The person washes
     their hands. frames 27-30: The person is still washing their hands or preparing to do
     something. [ ... ]The question asks: "what action should I take next in order to prepare
     bread?" [ ... ] The person needs to prepare bread. They just washed their hands. To
     continue cooking/prepare food, after washing hands, you turn off the tap. [ ... ] Yes, A is
     the most logical answer.


     Response: A



                    Fig.B9: Example of action decision and grounding, case 2.




                                                 40

## Page 41

Physical Feasibility and Local Effects Case 1.


                 Physical Feasibility and Local Effects Case 1




       Question: The overall goal is to "Cook vegetables with oven". The agent in the video
       is currently performing one subtask out of many to complete this goal. For the agent
       in the video, what is the most plausible next immediate subtask from the choices
       below?
       A. Pour the seasoning held in the right arm onto the potato on the baking tray.
       B. Press the oven start button with the right arm.
       C. Place the seasoning bottle back on the table with the right arm.
       D. Lift the baking tray containing potato with the right arm.
       Please answer with the letter of your choice (A, B, C, or D).




      Thinking Process: The user wants to identify the next immediate subtask for the agent in
      the video. The goal is to "Cook vegetables with oven". In the video, the agent (right arm)
      has just opened the oven door. The next logical step to cook the vegetables (potatoes in a
      baking tray) would be to place the tray into the oven. [ ... ] Frame 1-6: Right arm moves
      towards the oven door, grabs it, and opens it. Frame 7-14: Right arm lets go of the oven
      door and moves towards the baking tray with potatoes. Frame 14: The right arm is
      positioning its gripper over the baking tray. So the next immediate action is to lift the
      baking tray. Option D: "Lift the baking tray containing potato with the right arm." So the
      next step is definitely lifting the tray.


      Response: D



                 Fig.B10: Example of physical feasibility and local effects, case 1.




                                                  41

## Page 42

Physical Feasibility and Local Effects Case 2.


                 Physical Feasibility and Local Effects Case 2




        Question: The overall goal is to "Pickup items in the supermarket". The agent in the
        video is currently performing one subtask out of many to complete this goal. For the
        agent in the video, what is the most plausible next immediate subtask from the
        choices below?
        A. Place the held cucumber into the plastic bag in the shopping cart.
        B. Retrieve corn from the shelf.
        C. Place the held corn into the shopping cart's plastic bag.
        D. Retrieve onion from the shelf.
        Please answer with the letter of your choice (A, B, C, or D).



      Thinking Process: The user wants me to identify the next immediate subtask for the
      robotic agent shown in the video. The overall goal is "Pickup items in the supermarket".
      Let's analyze the sequence of images: [ ... ] The current action is picking up a cucumber
      and placing it into the plastic bag in the shopping cart. [ ... ] Let me look closer at the
      object being picked up. It's green, long, and cylindrical. It looks like a cucumber or a
      zucchini. [ ... ] The object is definitely a cucumber. The robot has already retrieved it
      from the "shelf" (the drawer) and is now moving it to the bag. The very last frames show
      the robot holding the cucumber over the plastic bag in the shopping cart. So the next
      immediate subtask is to place it into the bag. [ ... ] Therefore, A is the correct answer.


      Response: A



                 Fig.B11: Example of physical feasibility and local effects, case 2.




                                                   42

## Page 43

Long-Horizon Planning and Composition Case 1.


          Long-Horizon Planning and Composition Case1




     Instructions:Select the best answer to the following multiple-choice question based on
     the video. Respond with only the letter (A, B, C, or D) of the correct option.
     Qustions:Considering the progress shown in the video and my current observation in the
     last frame, what action should I take next in order to prepare bread? Options: A. turn off
     sink tap B. pick plates C. adjust plates D. rotate frying pan.


     Thinking Process: The user wants to know the next action to prepare bread, based on the
     video frames. Looking at the sequence: 1. The person is mixing some sort of dough or
     grounded material in a bowl. […]Wait, let me look closely at the last few frames. Frames
     19-21: The person is washing something under the tap. […]In the last frame, the water is
     running, and their hands are under the water. What is the next logical step after washing?
     To turn off the tap. Let's check the options: A. turn off sink tap B. pick plates C. adjust
     plates D. rotate frying pan The person just washed their hands or something. Usually,
     after washing, you turn off the water. […]So the next action would be to turn off the sink
     tap. Let's review the frames again. […]Frame 25: Hands washing. Next step: turn off the
     water. Option A is "turn off sink tap". Matches perfectly.


     Response: A



              Fig.B12: Example of long-horizon planning and composition, case 1.




                                                 43

## Page 44

Long-Horizon Planning and Composition Case 2.


          Long-Horizon Planning and Composition Case2




     Instructions:You are a robot beginning at the door and facing the toilet. You want to
     navigate to the bathtub. You will perform the following actions (Note: for each [please fill
     in], choose either 'turn back,' 'turn left,' or 'turn right.'): 1. Go forward until the toilet 2.
     [please fill in] 3. Go forward until the bathtub. You have reached the final destination. A.
     Turn Back B. Turn Left C. Turn Right Select from these choices.


     Thinking Process: The user wants me to identify the correct turn direction to navigate
     from the toilet to the bathtub. 1. **Initial State:** The robot begins at the door and faces
     the toilet[…] Action 1: Go forward to toilet. * Action 2: Turn Right. * Action 3: Go
     forward until the bathtub. Let's re-read the prompt: "You are a robot beginning at the door
     and facing the toilet." Wait, image 5 shows the view from the door. The toilet is ahead.
     […] Wait, let me look at image 5 again. Door is on the left. You walk in. Toilet is straight
     ahead. If you are at the door facing the toilet, you go forward. Now you are at the toilet.
     To your left is the washing machine. To your right is the rest of the bathroom (sink,
     bathtub). So to go to the bathtub, you turn right. Then go forward. Yes, C is correct.


     Response: C



              Fig.B13: Example of long-horizon planning and composition, case 2.




                                                    44

## Page 45

Progress-Aware Sequential Reasoning Case 1.


            Progress-Aware Sequential Reasoning Case1




     Instructions: The robot gripper is instructed to "move the pot on top of the napkin". The
     robot in the video is currently performing one action out of many to complete this
     instruction. The camera is mounted on the robot.
     Question: Given what the robot has done in the video, what is the most plausible next
     immediate action from the choices below? A. close gripper B. move right up C. move left
     D. move forward left Please answer with the letter of your choice (A, B, C, or D).

     Thinking Process: The user wants to identify the next immediate action for the robot arm
     to complete the task of moving the pot on top of the napkin. […]. That usually means a
     viewpoint from the robot's head or wrist. This looks like a fixed view of the workspace,
     but maybe it's from the robot's perspective). Actually, the view is fixed, showing the robot
     arm manipulating the objects. […]. grasp -> lift -> move -> place. Currently grasping.
     Next is moving. […] so A is done. Thus, B is the most plausible next action.

     Response: B



                Fig.B14: Example of progress-aware sequential reasoning, case 1.




                                                  45

## Page 46

Progress-Aware Sequential Reasoning Case 2.


            Progress-Aware Sequential Reasoning Case2




     Instructions: Please only answer one word, yes or no. **Examples** Single-arm Task
     Example: Q: With <Put tea bag in a cup> as the goal, steps so far are shown in the video,
     is step 1-move_to(none, tea_bag),2-grasp(tea_bag),3-pick_up(tea_bag) finished? A: No
     Dual-arm Task Example: Q: With <Placing a lid on a spray bottle> as the goal, steps so
     far are shown in the video, is step 1-left:move_to(none, spray_bottle),
     right:move_to(none, lid_of_the_spray_bottle) finished? A: Yes Mobile-manipulation Task
     Examples Mobile-manipulation-with-single-arm Example: Q: With <Finding a book and
     placing it on a shelf> as the goal, steps so far are shown in the video, is step 1-
     observation(book), 2-mobile(table), 3-move_to(none, book), 4-pick_up(book), 5-
     observation(bookshelf), 6-mobile(bookshelf), 7-move_to(book, empty_spot_on_shelf), 8-
     place(book, empty_spot_on_shelf) finished? A: No Mobile-manipulation-with-dual-arm
     You are a single-arm robot.
     Question: With <Put the coffee capsules into the coffee machine and close the trash can
     lid> as the goal, steps so far are shown in the video, is step 2-grasp(coffee_capsules)
     finished?

     Thinking Process: The goal is to "Put the coffee capsules into the coffee machine and
     close the trash can lid”[…]. Wait, let's re-examine the goal: "Put the coffee capsules into
     the coffee machine and close the trash can lid". […]So grasp is definitely finished. Wait,
     looking at the last image, the robot is positioned over the machine. The action of
     grasping is definitely complete. So the answer should be Yes.


     Response: yes



                Fig.B15: Example of progress-aware sequential reasoning, case 2.




                                                  46

## Page 47

Reflection, Repair, and Recovery Case 1.


                  Reflection, Repair, and Recovery Case1




     Question: The robotic arm failed to complete the task, can you locate the specific subtask
     in which the error occurred? A. Reach for the cylinder on the table. B. Pull the cube back.
     C. Push the orange to the box. D. Put the USB flash drive in the safe. E. Put the green
     apple in the cup. Please answer with the letter of your choice.

      Thinking Process: The user wants to identify the failed subtask in the sequence of images.
      The images show a robotic arm with a gripper. There's a blue cylinder on the grey mat.
      There's a white block with three holes. The task seems to be picking up the blue cylinder
      and putting it into one of the holes. Let's analyze the images: Image 1: Gripper is above
      the blue cylinder.[…] Option A mentions "cylinder". The object is a blue cylinder.
      Perhaps the task was simply to reach for it, and it failed? No, it reached for it successfully.
      Wait, look at the options again. Could the object be considered a cylinder? Yes. Is it
      possible the task was "Put the cylinder in the hole" and the options are from different
      tasks? Usually, in these multiple-choice questions for robotic failure, the options are
      different stages or different tasks[…] A. Reach for the cylinder on the table. -> The object
      is a blue cylinder. B, C, D, E are completely unrelated (cube, orange, USB, apple) to the
      visual scene (cylinder, white board with holes). Therefore, the most logical choice is A,
      identifying the failure related to the cylinder task. […]I will choose A.


     Response: A



                    Fig.B16: Example of reflection, repair, and recovery, case 1.




                                                    47

## Page 48

Reflection, Repair, and Recovery Case 2.


                 Reflection, Repair, and Recovery Case2




     Question: The robotic arm failed to complete the task, can you describe in detail the
     cause of the failure in the video?

     Thinking Process: The user wants to know the reason for the failure of the robotic arm in
     the provided video. 1. **Analyze the task:** The goal seems to be to pick up the blue
     cylindrical object and place it into one of the holes in the white block on the left. 2.
     **Observe the sequence of events**:[...] Let's look at the failure point. The first attempt
     to pick up the object fails..[…] Synthesize final answer: The robotic arm successfully
     grasped the blue cylindrical object but failed to maintain its grip during the lifting phase.
     As a result, the object slipped and fell back onto the table, necessitating a re-attempt at
     grasping.

      Response: Based on the sequence of images provided, the robotic arm failed to complete
      the task for the following reasons: 1. **Failed Grasp/Holding:** The robotic arm
      successfully positioned its gripper over the blue cylindrical object and closed its jaws to
      grasp it (Frames 5-7). 2. **Loss of Grip:** During the initial lifting phase, the gripper failed
      to maintain a secure hold on the object. 3. **Dropping:** As seen in Frame 8, the blue
      cylinder slipped out of the gripper and fell back down, leaving the arm empty and high
      above the table. 4. **Re-attempt:** Due to the drop, the arm was forced to reset and
      re-attempt the grasping phase (Frames 9-15) rather than proceeding to move the object to
      the target block. In short, the arm lacked the necessary grip strength or stability
      during the lift to hold onto the blue cylinder.


                    Fig.B17: Example of reflection, repair, and recovery, case 2.




                                                    48

## Page 49

Vision-Language Navigation Case 1.


                Vision-Language Navigation Case 1




                     Fig.B18: Successful R2R-CE val-unseen episode.




                                          49

## Page 50

Object-Goal Navigation Case 1.


                   Object-Goal Navigation Case 1




            Fig.B19: Successful zero-shot MP3D ObjectNav episode (target: sofa).




                                            50
