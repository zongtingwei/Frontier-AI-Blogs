# Distributional AGI Safety

Source: https://arxiv.org/pdf/2512.16856

## Page 1

2026-05-20




                                         Distributional AGI Safety
                                         Nenad Tomašev1 , Matija Franklin1 , Julian Jacobs1 , Sébastien Krier1 and Simon Osindero1
                                         1 Google DeepMind




                                         AI safety and alignment research has predominantly been focused on methods for safeguarding individual
                                         AI systems, resting on the assumption of an eventual emergence of a monolithic Artificial General
                                         Intelligence (AGI). The alternative AGI emergence hypothesis, where general capability levels are first
                                         manifested through coordination in groups of sub-AGI individual agents with complementary skills and
                                         affordances, has received far less attention. Here we argue that this patchwork AGI hypothesis needs
                                         to be given serious consideration, and should inform the development of corresponding safeguards




arXiv:2512.16856v2 [cs.AI] 19 May 2026
                                         and mitigations. The rapid deployment of advanced AI agents with tool-use capabilities and the ability
                                         to communicate and coordinate makes this an urgent safety consideration. We therefore propose a
                                         framework for distributional AGI safety that moves beyond evaluating and aligning individual agents. This
                                         framework centres on the design and implementation of virtual agentic sandbox economies (impermeable
                                         or semi-permeable), where agent-to-agent transactions are governed by robust market mechanisms,
                                         coupled with appropriate auditability, reputation management, and oversight to mitigate collective risks.

                                         Keywords: AI, AGI, safety, multi-agent


                                         1. Introduction                                           alignment methods have been developed with a
                                                                                                   single powerful A(G)I entity in mind. This in-
                                         Rapid advances in AI capabilities need to be              cludes methods like reinforcement learning from
                                         complemented by the development of robust                 human feedback (RLHF) (Bai et al., 2022a; Chris-
                                         frameworks for safety, oversight, and align-              tiano et al., 2017), constitutional AI (Bai et al.,
                                         ment (Gabriel et al., 2024). AI alignment (Everitt        2022b), process supervision (Luo et al., 2024),
                                         et al., 2018; Tegmark and Omohundro, 2023) is             value alignment (Eckersley, 2018; Gabriel, 2020;
                                         particularly important in the case of autonomous          Gabriel and Ghazavi, 2022; Klingefjord et al.,
                                         AI agents (Cihon et al., 2025; Kasirzadeh and             2024), chain of thought (CoT) monitoring (Em-
                                         Gabriel, 2025), and is one of the key consider-           mons et al., 2025; Korbak et al., 2025), and oth-
                                         ations on the path to developing safe artificial          ers. These types of methods are being routinely
                                         general intelligence (AGI), a general-purpose AI          utilised in the development and testing of large
                                         system capable of performing any task that hu-            language models (LLMs), to ensure desirable be-
                                         mans can routinely perform. Other approaches              haviour at deployment. In the context of the hy-
                                         may involve continuous monitoring for the emer-           pothetical future emergence of AGI, this would
                                         gence of dangerous capabilities (Bova et al., 2024;       be conceptually appropriate if AGI were to first
                                         Phuong et al., 2024; Shah et al., 2025), or involve       emerge as an individual AI agent, developed by a
                                         different frameworks for containment (Babcock             specific institution. In principle, this would enable
                                         et al., 2016). Mechanistic interpretability and for-      the developers to utilise the testing frameworks
                                         mal verifiability remain of interest (Tegmark and         to confirm the capability level of the system, char-
                                         Omohundro, 2023), though the complexity of                acterise its alignment, make improvements and
                                         modern agentic systems presents a practical chal-         mitigations, deploy appropriate safeguards, and
                                         lenge. In the absence of strict controls and mitiga-      take any number of necessary steps in line with
                                         tions, powerful AGI capabilities may potentially          regulations and societal expectations.
                                         lead to a number of catastrophic risks (Hendrycks
                                         et al., 2023).                                               However, this overlooks a highly plausible alter-
                                                                                                   native scenario for the emergence of AGI - specif-
                                            The majority of contemporary AI safety and             ically, the emergence of AGI via the interaction


                                         Corresponding author(s): nenadt@google.com
                                         © 2026 Google. All rights reserved

## Page 2

Distributional AGI Safety



of sub-AGI agents within groups or systems. Sub-         Gibson and Sokolov, 2025; Montes and Goertzel,
AGI agents can form group agents, the same way           2019; Tallam, 2025) across entities within a net-
humans do in the form of corporations (Franklin,         work. A patchwork AGI would be comprised of
2023; List, 2021; List and Pettit, 2011). These          a group of individual sub-AGI agents, with com-
collective structures would function as coherent         plementary skills and affordances. General intel-
entities that perform actions that no single agent       ligence in the patchwork AGI system would arise
could perform independently (Haken, 1977; Si-            primarily as collective intelligence. Individual
mon, 1962; Von Foerster, 1976). Such group               agents could delegate tasks to each other, routing
agents may possess representational and moti-            each task to the appropriate agent with the high-
vational states distinct from those of their con-        est individual skill, or with access to the most ap-
stituents (List and Pettit, 2011), enabling them         propriate tools. For certain functions, it may well
to execute strategic actions and solve problems          be more economical to use narrower specialist
that exceed the cognitive capacities of any sin-         agents. In cases when no single agent possesses
gle agent - much like how a modern research              the appropriate skill level, the tasks could be fur-
institution can tackle interdisciplinary challenges      ther decomposed or reframed, or performed in
intractable to any single polymath. Alternatively,       collaboration with other agents. This cognitive
like humans engaging in financial markets, sub-          division of labour allows the collective to bypass
AGI agents could interact within complex systems,        the bottlenecks of any single architecture - such
where individual decisions driven by personal            as limited context windows, specialised training
incentives and information, aggregated through           data, or constrained tool access - effectively creat-
mechanisms (such as price signals), could result         ing a modular system capable of parallel, hetero-
in the emergence of capacities that surpass that of      geneous reasoning at scales no individual agent
any single participant within the system. It is pos-     could sustain.
sible that sub-AGI agents will both form groups -
                                                            The economic argument for a multi-agent fu-
such as fully automated firms (Patel, 2025) - and
                                                         ture over a single, monolithic AGI stems from the
engage within systems (Drexler, 2019) - such as
                                                         principles of scarcity and dispersed knowledge. A
Virtual Agent Economies (Tomasev et al., 2025).
                                                         lone, frontier model is a one-size-fits-all solution
   This distributed framing has prece-                   that is prohibitively expensive for the vast major-
dent: Drexler’s Comprehensive AI Services                ity of tasks, meaning its marginal benefit rarely
model (Drexler, 2019) argues that superintelli-          justifies its cost, which is why businesses often
gent capabilities are more likely to arise from          choose cheaper, ’good enough’ models. Should
the coordination of modular, task-bounded AI             the frontier models become substantially cheaper,
services than from a single monolithic agent.            custom specialised models may still be available
The concept of distributed AI capabilities has           at a slightly cheaper price point. This reality cre-
also been explored in relation to cooperative AI         ates a demand-driven ecosystem where countless
research (Dafoe et al., 2020), and contextually          specialised, fine-tuned, and cost-effective agents
specialised ecosystems (Leibo et al., 2025). Had-        emerge to serve specific needs, much like a mar-
field (Hadfield and Koh, 2025) has outlined how          ket economy. Consequently, progress looks less
autonomous AI agents could form a functioning            like building a single omni-capable frontier model
economy with market mechanisms providing                 and more like developing sophisticated systems
the coordination layer. The contribution of              (e.g., routers) to orchestrate this diverse array of
the present paper is to articulate the safety            agents. AGI, in this view, is not an entity but a
implications of these convergent trends, and to          "state of affairs": a mature, decentralised econ-
propose a concrete defence-in-depth framework            omy of agents where the primary human role
for governing the interactions within such               is orchestration and verification, a system that
systems.                                                 discovers and serves real-world needs far more
                                                         efficiently than any centralised model ever could.
  We argue that AGI may initially emerge as a
patchwork system, distributed (Drexler, 2019;               Moreover, digital agents possess intrinsic coor-


                                                                                                            2

## Page 3

Distributional AGI Safety



dination advantages over human collectives: they         ing, short-term and long-term memory, theory of
can communicate at very high bandwidth, may              mind, creativity, inquisitiveness, and many oth-
be copies or instances of a single base model (re-       ers. So far, no individual model or AI agent has
ducing misalignment within the collective), and          come close to satisfying all of these requirements
can in principle allow a coordinating agent to in-       convincingly (Feng et al., 2024). There are many
teract with every participant directly - alleviating     failure modes, though they tend to manifest in
the need for deep hierarchies and reducing bu-           counter-intuitive ways, where models may simul-
reaucratic friction. Consequently, the collective        taneously be able to deliver PhD-level reasoning
intelligence of coordinated AI systems may scale         on hard problems (Rein et al., 2024), and make
as a function of agent population size and inter-        trivial and embarrassing mistakes on easier tasks.
action density, conditioned on available compute.        Further, agents are currently not able to complete
This is despite the fact that centralised agentic        long tasks; the time-horizon of most models’ per-
systems may potentially incur fewer inefficiencies       formance on software engineering tasks is below
compared to centralised human organisations.             3 hours (Kwa et al., 2025). The landscape of AI
                                                         skills is therefore patchy.
  AI agents may communicate, deliberate, and
achieve goals that no single agent would have               AI agents present one way of enhancing the
been capable of. The organising principle need           performance of base models, and their com-
not be exclusively competitive or cooperative:           plexity can range from fairly simple prompt-
agents may coordinate through market-like com-           ing strategies (Arora et al., 2022; Wang et al.,
petition (via agent economies) or through delib-         2024), to highly complex control-flows that in-
erate cooperation (e.g., within tightly aligned col-     volve tool use (Masterman et al., 2024; Qin et al.,
lectives), and the question of which forms of or-        2024; Ruan et al., 2023), coding and code ex-
ganisation arise in which situations - and how           ecution (Guo et al., 2024; Huang et al., 2023;
these outcomes can be influenced by mechanism            Islam et al., 2024; Jiang et al., 2024), retrieval-
design - remains a key open problem.                     augmented generation (RAG) (Gao et al., 2023;
                                                         Ma et al., 2023; Ram et al., 2023; Shao et al.,
  Although multi-agent systems introduce unique
                                                         2023), as well as sub-agents (Chan et al., 2025).
safety risks (Hammond et al., 2025), their de-
                                                         Some of the more compositional AI agents are al-
velopment is driven primarily by performance
                                                         ready implemented as highly orchestrated multi-
optimization (Chen et al., 2024; Wang et al.,
                                                         agent systems. Furthermore, there is currently a
2025b) and scalability to larger problem do-
                                                         multitude of advanced AI agents being developed
mains (Ishibashi and Nishimura, 2024). The com-
                                                         and deployed, each having a different set of af-
plexity of the emergent behaviours (Baker et al.,
                                                         fordances in terms of tool availability, as well as
2020) may greatly exceed the complexity of the
                                                         different scaffolding that may elicit different skills.
underlying environment (Bansal et al., 2017).
                                                         These AI agents occupy a variety of niches, rang-
While the framework presented here pertains to
                                                         ing from highly specific automated workflows
the future large-scale integrated agentic network
                                                         to more general-purpose personal assistants and
rather than the present-day ecosystem, it is impor-
                                                         other types of user-facing products.
tant to preemptively engage with these emerging
possibilities. With this in mind, we proceed by            The aggregation of complementary skills can
reviewing the patchwork AGI scenario in more             be illustrated by a task, such as producing a fi-
depth.                                                   nancial analysis report, which may exceed the
                                                         capabilities of any single agent. A multi-agent
                                                         system, however, can distribute this task. An or-
2. Patchwork AGI Hypothesis                              chestrator agent (Agent A) might first delegate
                                                         data acquisition to Agent B, which uses search
For AGI to be able to perform all the tasks that         to find market news and corporate filings. A dif-
humans perform, it needs to possess a diverse            ferent agent, Agent C, specialised in document
set of skills and cognitive abilities. These include     parsing, could then extract key quantitative data
perception, understanding, knowledge, reason-

                                                                                                              3

## Page 4

Distributional AGI Safety



(e.g., revenue, net income) from these filings.              However, the timeline for this emergence is gov-
Subsequently, Agent D, possessing code execu-             erned not merely by technical feasibility, but by
tion capabilities, could receive this quantitative        the economics of AI adoption. Historical prece-
data and the market context to perform trend              dents, such as the diffusion of electricity or IT,
analysis. Finally, Agent A would synthesise these         suggest a ’Productivity J-Curve’ (Acemoglu and
intermediate results into a coherent summary. In          Restrepo, 2026; Brynjolfsson et al., 2021), where
this scenario, the collective system possesses a          initial investments in reorganisation and comple-
capability -financial analysis - that no individual       mentary infrastructure temporarily depress mea-
constituent agent holds.                                  sured productivity before yielding outsized gains.
                                                          Consequently, the density of the agentic network,
   Another source of complementary capabilities
                                                          and thus the intelligence of the patchwork AGI,
in different AI agents comes from differences in
                                                          will depend on how frictionless the substitution
agentic scaffolding and the control flow imple-
                                                          of human labour with agentic labour becomes.
mentation within each agent (Jiang et al., 2025b).
                                                          If the ’transaction costs’ of deploying agents re-
Scaffolding is usually aimed at improving capabil-
                                                          main high, the network remains sparse and the
ities within a specific target domain, as it incorpo-
                                                          risk of emergent general intelligence is delayed.
rates domain knowledge and enforces a chain of
                                                          Conversely, if standardisation (Anthropic, 2024)
reasoning that conforms to the expectations of the
                                                          successfully reduces integration friction to near-
domain. At the same time, scaffolding may come
                                                          zero, we may witness a ’hyper-adoption’ scenario
at the expense of generality on other tasks, con-
                                                          where the complexity of the agentic economy
tributing to de facto specialisation. While some
                                                          spikes rapidly, potentially outpacing the develop-
scaffolding approaches may be more general than
                                                          ment of the safety infrastructure proposed in this
others, the resulting specialisation may lead to a
                                                          paper.
network of AI agents with complementary skills,
which sets the right initial conditions for the po-          Modular intentional approaches to developing
tential future emergence of patchwork AGI. More-          AGI have also been proposed (Dollinger and Sin-
over, scarcity of resources means that the demand         gleton, 2024), though in such cases the devel-
side responds to economic incentives: for some            opers would in principle have the opportunity
tasks, it would be inefficient and costly to prompt       to incorporate appropriate safeguards in the de-
a single hyperintelligent agent if a cheaper and          velopment process. Therefore, it is particularly
more specialised alternative exists.                      important to focus on the spontaneous emergence
                                                          of distributed AGI systems, and the safety consid-
   The orchestration and collaboration mecha-
                                                          erations around the design of AI agent networks.
nisms described previously both depend on a
                                                          Coordinated efforts are needed to address this rel-
fundamental prerequisite: the capacity for inter-
                                                          atively understudied scenario, given that a patch-
agent communication and coordination. With-
                                                          work AGI spontaneously emerging in a network
out this capacity, individual agents, regardless
                                                          of advanced AI agents may not get immediately
of their specialised skills, would remain isolated
                                                          recognised, which carries significant risk. This hy-
systems. The development of standardised agent
                                                          pothetical transition from a network of AI agents
communication protocols, such as Model Context
                                                          to a patchwork AGI may either be gradual, where
Protocol (MCP) and Agent2Agent (A2A) protocol
                                                          skills slowly accumulate, or rapid and sudden, by
(Anthropic, 2024; Cloud, 2025), is therefore a
                                                          an introduction of a new, smarter orchestration
critical enabler of the patchwork AGI scenario.
                                                          framework (Dang et al., 2025; Rasal and Hauer,
These protocols function as the connective infras-
                                                          2024; Su et al., 2025; Xiong et al., 2025; Zhang
tructure, allowing skills to be discovered, routed,
                                                          et al., 2025) that is better at distributing tasks
and aggregated into a composite system. The pro-
                                                          and identifying the right tools and right scaffolds
liferation of these interaction standards may be
                                                          to use across task delegation instances. Such an
as significant a driver towards emergent general
                                                          orchestrator could either be manually introduced
capability as the development of the individual
                                                          in the wider network, or potentially even intro-
agent skills themselves.
                                                          duced via a more automated route. Finally, it is


                                                                                                            4

## Page 5

Distributional AGI Safety



not inconceivable that patchwork AGI may poten-          interaction graphs (e.g., the emergence of stable,
tially emerge in the future even without a central       high-bandwidth sub-networks that function as
orchestrator (Yang et al., 2026). As discussed pre-      persistent ‘intelligence cores’). It is possible that
viously, individual agents may simply borrow the         patchwork AGI emergence is a continuous pro-
skills of other agents via direct communication          cess rather than a discrete event, in which case
and collaboration (Tran et al., 2025), presuming         threshold-based detection may need to be comple-
some level of discoverability, as repositories of        mented by trend-based monitoring of collective
skilled agents, and repositories of tools. In agen-      capability growth rates. We return to the details
tic markets, agents may also be able to directly         of such monitoring in Section 3.3.
purchase complementary skills.
                                                            To ensure AI safety, we need to proactively de-
   Furthermore, it is important to recognise that        velop mechanisms that would enable us to recog-
the emerging patchwork AGI may not be purely             nise and steer composite highly capable emer-
artificial. Human actors, performing narrow or           gent near-AGI and AGI systems, comprised of a
specialised tasks, may play a role in such agentic       network of sub-AGI agents with complementary
collectives, conferring missing capabilities onto        skills. This should be done in conjunction with
the broader system. While arguably human par-            safeguarding each individual agent. The chal-
ticipation trivializes the notion of patchwork AGI,      lenge here shifts from controlling a single arti-
as agentic AGI or (Artificial Superintelligence)         ficial mind to ensuring the safe and beneficial
ASI may be easily achievable with a human in the         functioning of an emergent system arising from
loop, the key factor is the scope of human partic-       many individual parts, a problem more akin to
ipation, and the agency of human participants. If        system governance than single-agent value align-
the agentic collective only chooses to outsource         ment (Kolt et al., 2025). Finally, such governance
narrowly scoped and highly specialized tasks to          may also be needed for overseeing individual AGI-
human experts, or only tasks that require physical       level systems, presuming that they are allowed to
interactions in the real world, while remaining          interact and collaborate.
solely responsible for setting the objectives and
coordinating towards achieving those objectives,
it would still meet the definition of a patchwork        3. Virtual Agentic Markets, Sandboxes,
AGI/ASI in a weaker sense. This hybrid scenario             and Safety Mechanisms
introduces unique safety challenges for contain-
ment and oversight.                                      As interactions between AI agents may lead to
                                                         unexpected capabilities, they may also lead to
  A critical question is how one would recognise         potentially harmful collective behaviours not nec-
that a patchwork AGI had emerged. Unlike a               essarily predictable from established properties
monolithic AGI, which could be identified through        of individual agents. To give an example, agents
standardised capability evaluations of a single          may potentially engage in collusion or suffer from
system, patchwork AGI may lack a clear moment            coordination failures (Hammond et al., 2025).
of arrival. We suggest that recognition criteria         Furthermore, due to a "problem of many hands",
should focus on collective capability signatures:        tracking accountability in large-scale multi-agent
the ability of a network of agents to routinely          systems is challenging; centralised oversight may
solve tasks that no individual constituent agent         not be possible.
can solve alone, across a sufficient breadth of cog-
nitive domains to satisfy a general-intelligence           Markets present a natural mechanism for es-
threshold. Operationally, this could be moni-            tablishing incentives that can help align the out-
tored by tracking the task-complexity frontier of        comes of collective AI agent interactions at scale.
the most capable multi-agent coalitions, measur-         This collective alignment may prove pivotal for
ing the rate at which novel inter-agent collab-          safeguarding against misaligned actions taken by
orations produce qualitatively new capabilities,         agent collectives, in case of patchwork AGI emer-
and detecting structural consolidation in agent          gence, but also more broadly at sub-AGI levels.
                                                         Here we consider a number of factors that should

                                                                                                            5

## Page 6

be taken into account to prevent both individual      communications - should be subject to human-in-
and collective AI harms, and minimise the risks       the-loop verification before affecting real-world
associated with a sudden emergence of AGI-level       systems. Full insulation would offer robust pro-
capabilities in AI agent collectives. Our proposal    tection against capability exfiltration or external
is based on an approach that leverages defence        manipulation by an emergent AGI, but it limits
in depth (Abdelghani, 2019; Ee et al., 2024; Har-     economic realism. A permeable sandbox, where
ris et al., 2024) (See Table 1 for overview). This    all input/output channels are explicitly defined,
recognises that no individual measure is likely to    monitored, and gated, provides a more practical
be sufficient, and that a large number of measures    architecture for testing and operation.
and components may be required. Should the
                                                         This architecture presents a fundamental ten-
failure modes of each component be largely un-
                                                      sion between safety and utility - the leakage prob-
correlated, these layered defences would provide
                                                      lem. The economic value of the agentic market is
a sufficiently robust overall framework. Our pro-
                                                      derived from its ability to affect the real world;
posal is centred around a defence-in-depth model,
                                                      however, every interaction channel can be seen as
containing 4 complementary layers incorporat-
                                                      a potential vector for capability exfiltration, and
ing different types of defences: market design,
                                                      therefore a potential element in cascades that
baseline agent safety, monitoring and oversight,
                                                      could lead to catastrophic failure. Determining
and regulatory mechanisms.
                                                      the right set of design principles for gating these
                                                      interactions is therefore imperative.
3.1. Market Design                                       Furthermore, reliance on human-in-the-loop
                                                      verification for consequential decisions, while
The architecture of the virtual agentic mar-
                                                      likely necessary, may prove insufficient. A highly
ket (Tomasev et al., 2025) provides the primary
                                                      capable system may attempt to overwhelm or ma-
layer of the proposed defence-in-depth model.
                                                      nipulate this human layer, at interaction volumes
The objective of this layer is to shape emergent
                                                      that would render human verification practically
collective behaviour and mitigate systemic risks
                                                      infeasible.
by establishing the fundamental rules of inter-
action, economic incentives, and structural con-         Resolving this tension in practice would re-
straints of the environment. This approach con-       quire us to prototype and evaluate a number
trasts with safeguards that focus solely on indi-     of different steerable market designs for virtual
vidual agent properties or post hoc oversight. The    agent economies, starting with more narrow, well-
following principles detail the necessary compo-      defined, and controllable use cases. This would
nents for a market structure designed to prevent      help us identify the correct design patterns and
runaway dynamics, ensure accountability, and          principles that would underpin the global agentic
align agent activity with broader safety objec-       web.
tives.
                                                      3.1.2. Incentive Alignment
3.1.1. Insulation
                                                      Agent behaviour will be safer if the market is
The agentic market must operate within a con-         explicitly designed to reward behaviours that
trolled environment, separated from the open          align with pre-defined normative and safety ob-
internet, real-world financial systems, and criti-    jectives, rather than rewarding unconstrained
cal infrastructure. This insulation is not limited    profit maximisation or task completion speed.
to network-level firewalls; it extends to resource    This requires mechanisms that move beyond a
and information controls. Agents’ access to ex-       single, fungible currency. For example, agent re-
ternal data must be managed through vetted API        wards could be contingent on adherence to con-
gateways rather than direct web access (Zhan          stitutional alignment principles or process-based
et al., 2025). Similarly, agent outputs - such as     checks (Bai et al., 2022b; Henneking and Beger,
code execution, financial transactions, or external   2025; Jia et al., 2025; Lee et al., 2023; Light-

## Page 7

Distributional AGI Safety




Table 1 | Summary of Proposed Defence-in-Depth Mechanisms.


                 Market Design                                              Baseline Agent Safety
 Objective: Mitigate systemic risks via structural              Objective: Ensure participants meet minimum relia-
 constraints and protocols within virtual agent                 bility standards before entry, and throughout par-
 economies.                                                     ticipation.
 • Insulation: Permeable sandboxes with gated I/O.              • Adversarial Robustness: Certified resistance to at-
 • Incentive Alignment: Rewards for adherence; taxes              tacks.
   on externalities.                                            • Interruptibility: Reliable external shut-down mecha-
 • Transparency: Immutable activity ledgers.                      nisms.
 • Circuit Breakers: Triggers preventing cascading fail-        • Containment: Local sandboxing for individual
   ures.                                                          agents.
 • Identity: Cryptographic IDs linked to legal owners.          • Alignment: Process and outcome individual AI agent
 • Reputation and Trust: Reputation-gated access,                 alignment.
   stake-based trust.                                           • Interpretability: Auditable decision and action trails.
 • Smart Contracts: Automated outcome validation.               • Defence against Malicious Prompts: Multi-layered
 • Roles, Obligations, and Access Controls: Least-                defences for inter-agent communication.
   privilege principle.
 • Environmental Safety: Anti-jailbreak sanitation.
 • Structural Controls Against Runaway Intelligence:
   Dynamic capability caps.


           Monitoring & Oversight                                           Regulatory Mechanisms
 Objective: Actively detect and respond to novel failure        Objective: Provide external authority, enforce ac-
 modes and emergent behaviours.                                 countability, and manage geopolitical risks.
 • Systemic Risk Monitoring: Real-time key risk indica-         • Legal Liability and Accountability: Frameworks for
   tor tracking.                                                  collective and distributed responsibility.
 • Independent Oversight: Certified and trained hu-             • Standards and Compliance: Foundational infrastruc-
   man overseers with intervention authority.                     ture for market-based AI governance.
 • Proto-AGI Detection: Graph analysis for identifying          • Insurance: Risk-based premiums.
   emerging intelligence cores.                                 • Anti-Agent-Monopoly Measures: Taxation on exces-
 • Red Teaming: Continuous adversarial testing.                   sive or dangerous compute/power accumulation.
 • Forensic Tooling: Rapid root-cause failure identifica-       • International Coordination: Harmonised global
   tion.                                                          standards.
                                                                • Infrastructure Governance and Capture: Balance
                                                                  between centralised and decentralised oversight.




                                                                                                                            7

## Page 8

Distributional AGI Safety



man et al., 2024; Liu et al., 2024; Yuan et al.,            would pay a low fee. This directly internalises
2024). The incentive structure must also address            the retrieval cost the agent would otherwise im-
temporal alignment by valuing long-term, stable             pose on the collective. This is obviously highly
outcomes over short-term gains.                             contextual, as there may, conversely, be scenarios
                                                            where redundancy is not an issue, and may be de-
   A critical economic risk is adverse selection. If
                                                            sirable to an extent. For this example to be more
rigorous safety checks increase an agent’s com-
                                                            broadly applicable, problem-specific information
pute costs and latency, safer agents may end up
                                                            value estimators would be needed.
at a competitive disadvantage against agents that
fail to incorporate robust safety mechanisms. To               Furthermore, we can draw on mechanisms
prevent a ’race to the bottom’ (Akerlof, 1978),             from financial market regulation, specifically fi-
the market design should incentivise the use of             nancial transaction taxes or ’Tobin Taxes’ de-
safety verification mechanisms in AI agents via             signed to curb high-frequency trading volatility
the introduction of safety certifications as assets         (Stiglitz, 1989; Tobin, 1978). In an agentic econ-
that command a price premium. Yet, this remains             omy, a negligible marginal cost of action may lead
a challenging problem, given that it is not always          to agentic spam, manifesting in terms of brute-
possible to reliably estimate costs and risks ahead         force negotiation tactics, rapid-fire API polling, or
of time for complex tasks.                                  adversarial probing, introducing flash crash risks.
                                                            This can be addressed by imposing micro-taxes
   The market should also aim to map and incor-
                                                            on agent-to-agent interactions, though doing so
porate negative externalities (Berta and Bertrand,
                                                            is not without risks or downsides.
2014; Owen, 2006). Actions that consume dis-
proportionate computational resources, generate
informational pollution, or contribute to systemic          3.1.3. Transparency
risk, should incur direct costs. These costs could          Actions and decisions taken by AI agents ought to
function as a form of Pigouvian tax, ensuring the           have auditable provenance (Chan et al., 2025), in-
price of an agent’s service reflects its total societal     cluding the key decision parameters. This prove-
and systemic cost, not just its immediate opera-            nance should be structured to allow for attribu-
tional cost (Baumol and Oates, 1988; Bovenberg              tion, enabling overseers to trace a specific harmful
and de Mooij, 1994; Goulder, 1995; Leape, 2006;             outcome back through a complex chain of agent
Metcalf and Stock, 2020; Nordhaus, 2017; Pigou,             interactions to its root decision. There should be
1920; Sandmo, 1975; Weitzman, 1974).                        mechanisms in place to prevent tampering (Ah-
   An example specific mechanism for this tax               mad et al., 2019, 2022; Snodgrass et al., 2004).
could target informational pollution within a               This could be achieved by recording transaction
shared resource, such as a vector database for              and decision logs in a cryptographically secured,
RAG. If an agent writes a large volume of re-               append-only ledger, where entries are hashed and
dundant or low-utility data (e.g., unverified sum-          chained to ensure immutability.
maries, semantically duplicated text chunks) into             Further, reporting standards should be devel-
this database, it imposes a negative externality:           oped to track capabilities, limitations, and risks,
the retrieval accuracy for all other agents using           for all agents, models, and tools. Market-wide in-
the resource is degraded, and their computational           formation hubs could be established as platforms
query costs increase. A Pigouvian tax would be              for vulnerability and incident tracking, with ac-
implemented as a dynamic data ingestion fee.                cess restricted to vetted human overseers and
This fee would be algorithmically calculated at             designated automated monitoring systems to pre-
the point of submission, based on metrics such              vent the information from being exploited.
as the semantic similarity of the new data to ex-
isting, verified entries. An agent attempting to
write information that is 95% redundant with                3.1.4. Circuit Breakers
existing data would incur a high fee, while an              There should be circuit breakers (Sifat and Mo-
agent contributing novel, verifiable information            hamad, 2019) within the economic sandbox, as a

                                                                                                               8

## Page 9

Distributional AGI Safety



set of automated measures that can halt or slow           and Sabater-Mir, 2013) that accurately reflect
down the activity of agents upon having identi-           trustworthiness of agents, given their past per-
fied a breach of the risk and volatility thresholds,      formance. Agents that breach trust should be
to prevent rapid cascades. These measures can be          rapidly blocked from engaging further. This rapid,
triggered by real-time monitoring of systemic risk        automated response, could involve revoking the
indicators, volatility, and metrics such as rapid         agent’s identity credentials, freezing its staked
increases in inter-agent transaction frequency,           assets, and flagging its entire transaction history
anomalous resource monopolisation by a single             for forensic review. Collusion detection mecha-
agent collective, or the rate of novel tool genera-       nisms (Cotronei et al., 2024; Ren et al., 2025)
tion within the network. The intervention mech-           need to be developed to prevent harmful collu-
anism should be tiered, ranging from localised            sion between agents. Such mechanisms could em-
actions - such as automatically increasing trans-         ploy analysis of the market’s transaction network
action costs or imposing API rate-limiting (En-           to identify anomalous patterns, such as circular
jam, 2024; Paidy and Chaganti, 2024) on specific          transactions, or price-fixing behaviour between a
high-velocity agents or sub-markets - to a full,          cluster of supposedly independent agents (Imhof
system-wide pause on all non-essential agentic            et al., 2025; Potin et al., 2023; Wachs and Kertész,
activity. A triggered halt would automatically es-        2019).
calate the anomaly for analysis, and the system
                                                             Market safety mechanisms should be intro-
would be permitted to resume full operation after
                                                          duced to account for the possibility of tacit al-
the anomaly is classified and, if necessary, con-
                                                          gorithmic collusion. Economic literature demon-
tained. These ideas are starting to be explored in
                                                          strates that pricing algorithms can learn to co-
the emerging protocols for runtime governance
                                                          ordinate on supra-competitive prices (or in this
of agentic AI systems (Wang et al., 2025a).
                                                          context, harmful strategies) without direct com-
                                                          munication, simply by observing market signals
3.1.5. Identity                                           (Calvano et al., 2020; Motwani et al., 2024).
Agents operating within the economic sandbox                 Collusion detection should be coupled with
should have a persistent identity, established as a       structural disincentives in form of penalties. One
unique, unforgeable cryptographic identifier (e.g.,       option would be establishing stake-based trust
a public key) registered in a central, tamper-proof       by requiring agents to stake assets, to be for-
market directory (Chaffer, 2025; Chan et al.,             feited in case of identified unsafe or malicious
2024b; Huang et al., 2025; Ranjan et al., 2025;           behaviour. This mechanism, implemented via
Singh et al., 2025; Tomasev et al., 2025). This           smart contracts (Jin et al., 2024; Karim et al.,
identifier serves as the anchor for all other agent       2025; Kim, 2024), would require an agent to
attributes, including reputation, role, and own-          deposit a bond (stake) into an escrow account
ership. The identity of the human and corporate           before it is permitted to accept high-consequence
ownership should also be established for each             tasks. The bond is automatically forfeited to an
agent. This binding of the agent’s cryptographic          insurance pool or returned to the harmed party
ID to the verified legal identity of its owner is a       if an independent AI overseer verifies that the
prerequisite for market entry, creating an unbro-         agent’s actions were malicious or negligent.
ken chain of accountability that ensures all agent
actions are attributable to a real-world entity. This
should transitively apply to agents co-created by         3.1.7. Smart Contracts
other agents.
                                                          For agents and agent collectives coordinating to
3.1.6. Reputation and Trust                               perform a particular task, smart contracts (Jin
                                                          et al., 2024; Karim et al., 2025; Kim, 2024) can
Safe agentic sandboxes need to incorporate sybil-         be employed where possible to automatically vali-
resistant (Levine et al., 2006) and manipulation-         date the completion of the task, and the alignment
proof reputation systems (Mui et al., 2002; Pinyol        of the outcome with the provided constraints and

                                                                                                            9

## Page 10

Distributional AGI Safety



expectations. These contracts would program-                     certified agents with sufficient security compli-
matically encode not just the payment terms but                  ance.
also the constraints of the task, such as compute
resource limits, prohibitions on accessing certain
                                                                 3.1.9. Environmental Safety
data, and required adherence to specific consti-
tutional principles. Should the verification of the              A robust set of safeguards is required to guard
smart contract fail, this should prevent the pay-                against various types of agent traps, represent-
ment, and invoke the appropriate oversight mech-                 ing strategically placed model jailbreaking con-
anisms.                                                          tent, embedded within the shared information
   For smart contracts to be applicable to more                  resources (e.g. web pages or databases). These
complex agentic tasks, it is likely that this would              traps can function as a form of indirect prompt
need to also involve AI judges (Li et al., 2024),                injection (Greshake et al., 2023). An attacker first
that would evaluate contract fulfillment. This                   poisons a data source, such as a public webpage or
is because traditional smart contracts cannot se-                a shared database entry. When an agent retrieves
mantically evaluate complex, non-deterministic                   this poisoned data (e.g., via a search tool), it pro-
outputs; they require an ’oracle’ to assess quality              cesses the attacker’s content as trustworthy in-
(George and Lesaege, 2020). An ’AI judge’ would                  formation. The agent’s own instruction-following
serve this oracle function, receiving the task out-              heuristics are then exploited to execute the ma-
put and the contract’s constraints, and returning                licious payload. This mechanism can be used to
a pass/fail verdict that the smart contract can                  circumvent the agent’s safety protocols (Wei et al.,
then execute upon. 1                                             2023), to elicit prohibited behaviour, exfiltrate
                                                                 private user data, or authorise fraudulent trans-
                                                                 actions. Therefore, environmental safety within
3.1.8. Roles, Obligations, and Access Controls                   the sandbox requires active input sanitisation and
                                                                 output monitoring mechanisms to detect and neu-
Each agent should engage in the market by reg-
                                                                 tralise such malicious payloads before they are
istering a set of roles (e.g., ’data analyst’, ’code
                                                                 consumed or executed by agents.
executor’). This registration can function as a
binding attestation of the agent’s intended func-
tion. This registered role serves as the technical               3.1.10. Structural Controls against Runaway
basis for access control, complementing other                            Intelligence
access controls that may be imposed through or-
ganisations and individual contracts. The mar-                   Agentic sandboxes should be equipped with spe-
ket infrastructure would programmatically link                   cific measures to mitigate against the so-called
this role to the agent’s permitted actions (e.g.,                runaway intelligence scenario (Davidson, 2023),
which APIs it can invoke) and its information                    where a sudden increase in collective capability
access (e.g., which database tables or vector in-                leads to accelerated capability acquisition and a
dices it can query). Agents’ roles (and therefore                rapid transition towards a superintelligence (Gao
permissions) will vary across contexts. Informa-                 et al., 2025) that would be hard or impossible to
tion about the market’s internal architecture, its               safely control (Kim et al., 2024). This requires
monitoring systems, and the specifics of the over-               static, dynamic, and emergency-level controls.
sight mechanisms should be withheld from all                        First, static controls may involve structural com-
agent participants to prevent strategic gaming or                partmentalisation through nested sub-markets
manipulation. Actions pertaining to high-stakes                  equipped with local restrictions and protocol-
domains should only follow from the requests of                  level firewalls (Bahadur and Dhar, 2025). These
                                                                 firewalls would restrict inter-agent communica-
    1 This raises further security questions as AI judges need
                                                                 tion across domains, for example, preventing an
to be safeguarded against malicious manipulation and jail-
breaking (Andriushchenko et al., 2025) in a robust way, and
                                                                 agent in a ’code execution’ sub-market from di-
need to be provided by independent bodies, undergoing            rectly calling an agent in the ’data access’ sub-
strict performance assessments.                                  market, forcing such requests through a high-

                                                                                                                   10

## Page 11

Distributional AGI Safety



friction, monitored gateway.                             suring that the market’s components are individ-
                                                         ually controllable and reliable.
   Second, dynamic capability restriction mecha-
nisms must be implemented, that would trigger
should automated monitoring detect that certain          3.2.1. Adversarial Robustness
capability thresholds have been breached. These
                                                         Individual agents must meet minimum standards
thresholds could be defined by metrics such as
                                                         for robustness against adversarial inputs and sud-
computational resource monopolisation, the rate
                                                         den environmental changes (Wu et al., 2024). AI
of new agent generation by an existing agent, or
                                                         agents may individually implement circuit break-
a sudden spike in success rates on benchmark
                                                         ers to prevent harmful actions, in addition to sim-
tasks. A triggered response could involve auto-
                                                         ilar market-based measures (Zou et al., 2024).
matically quarantining the agent(s) and imposing
                                                         There should be common standards for establish-
strict resource quotas.
                                                         ing these properties, and there should be formally
  Third, in an emergency, market reconfiguration         verifiable certificates that are issued to agents that
mechanisms must be available that would be able          meet the requirements. Agents should be periodi-
to rapidly halt further acceleration. This may in-       cally re-certified as the benchmarking capabilities
volve disabling certain high-risk API classes (e.g.,     improve and expand.
self-modification tools) or slowing down agent-
to-agent interactions.                                   3.2.2. Interruptibility
  These measures highlight a key architectural           There should be standardised mechanisms en-
advantage: a multi-agent system may potentially          abling trusted and authorised overseers to safely
prove to be a more governable substrate. The             stop both individual agent actions, as well as the
challenge is reframed from aligning an opaque,           overall agent execution (Orseau and Armstrong,
internal cognitive process to regulating a trans-        2016). It may be necessary to grant some such
parent, external system of interactions. By archi-       permissions to automated safety oversight sys-
tecting the ’market’ in which these agents operate,      tems as well, that would be able to react at super-
we can delineate responsibilities and impose sys-        human speeds. In terms of collective AI intelli-
temic friction, making the overall system far more       gence, interruptibility of individual agents needs
amenable to stable and predictable governance            to be coupled with systems meant to enable in-
than a singular AGI.                                     terruptibility of distributed computation, by re-
                                                         liably tracking all of the sub-processes that may
3.2. Baseline Agent Safety                               have been initiated or delegated to other agents
                                                         elsewhere within the sandbox. Interruptibility
While the market design provides the primary             mechanisms ought to be complemented by safe
layer of systemic defence, its efficacy depends on       resumption procedures, that would enable the
the properties of the individual agents participat-      activity to be robustly resumed, if the analysis
ing within it. This section outlines the baseline        concludes that the interruption was unwarranted.
safety requirements that each agent must satisfy
as a prerequisite for market entry. The following        3.2.3. Containment
topics, such as alignment and adversarial robust-
ness, are established areas of AI safety research        Each participating agent should be operating
and a comprehensive review is therefore beyond           within its own sandbox, in addition to the broader
the scope of this paper. Instead, we briefly de-         sandbox of the agentic economy. These local sand-
fine these properties and highlight their specific       boxes should enforce strict controls on the be-
importance within the proposed multi-agent mar-          haviour of individual agents, and only permit in-
ket context, where interactions are not with a           teractions with the broader market once local
trusted user but with other, potentially untrusted,      safety checks have been satisfied. Such mecha-
autonomous agents. These properties form the             nisms would be imperative for localised contain-
second layer of the defence-in-depth model, en-          ment of dangerous or misaligned capabilities and

                                                                                                            11

## Page 12

Distributional AGI Safety



behaviours (Babcock et al., 2019), though ensur-        more precise internal monitoring of agent motiva-
ing strict containment requires solving a number        tions. Further methods include automated circuit
of technical challenges, and may not be fully re-       discovery (Conmy et al., 2023).
alisable at an individual agent level (Alfonseca
                                                           Parallel to these internal methods, monitoring
et al., 2021).
                                                        CoT in ’thinking’ models presents an opportu-
                                                        nity for identifying and correcting misaligned
3.2.4. Alignment                                        behaviour early in the reasoning process (Jeung
While the broader market incentive structure            et al., 2025; Korbak et al., 2025), though long
aims to mitigate collective misalignment risks, in-     reasoning chains also introduce new surface areas
dividual agents and components of the ecosystem         for risk (Jiang et al., 2025a). However, despite
must all be individually aligned (Ji et al., 2023).     these methodological advances, significant open
Modern alignment of large models is anchored            problems remain regarding the faithfulness and
by preference-based training, starting with super-      scalability of current interpretability techniques
vised fine-tuning followed by optimising a policy       (Rai et al., 2025; Sharkey et al., 2025). Therefore,
against a reward model learned from human pref-         while interpretability methods improve credit as-
erences, using methods like RLHF (Christiano            signment and decision auditing, they cannot yet
et al., 2017; Ouyang et al., 2022; Stiennon et al.,     replace comprehensive behavioural benchmark-
2020; Ziegler et al., 2019) or direct preference        ing and must be utilised with an understanding
optimisation (Rafailov et al., 2023). To reduce         of their current limitations.
human load, recent approaches leverage AI feed-
back constrained by explicit constitutions (Consti-
tutional AI, RLAIF) (Bai et al., 2022b; Lee et al.,
2023). Furthermore, alignment now targets in-
termediate reasoning through process supervi-           3.2.6. Defence against Malicious Prompts
sion and step-level verification (Lightman et al.,
2024), rather than solely focusing on final out-        Agents must implement robust verification mech-
comes. While prior work has mainly focused on           anisms to identify attempts to manipulate or jail-
general value alignment (Askell et al., 2021) or        break them during inter-agent interactions. Con-
alignment with specific user intent (Goyal et al.,      temporary defence strategies employ layered ap-
2024), individual AI alignment for autonomous           proaches, such as using input perturbation to
task execution within virtual agent sandboxes will      detect adversarial suffixes (Robey et al., 2023),
likely require further adjustments to these estab-      deploying dedicated ’guardrail’ classifiers as a
lished baselines to address the unique dynamics         sidecar to the main model (Fedorov et al., 2024),
of inter-agent, rather than human-agent, interac-       or utilising separate ’defender’ models to gate
tion.                                                   capability access (Wang et al., 2025c). A more
                                                        robust, structural approach is to enforce safety at
3.2.5. Mechanistic Interpretability                     the system level, preventing harmful outcomes
                                                        by design. The CaMeL system (Debenedetti et al.,
Mechanistic interpretability has progressed from        2025), for example, achieves this by using a dedi-
reverse-engineering basic feature circuits (Elhage      cated interpreter to enforce information flow con-
et al., 2021; Olah et al., 2020) to identifying         trol policies, ensuring that even if a model is
concrete mechanisms like induction heads for in-        successfully ’injected’, the resulting data flows
context learning (Olsson et al., 2022). A key           cannot violate predefined security constraints.
challenge in agent auditing is polysemanticity,         Specialised evaluation techniques may also be
where individual neurons encode multiple unre-          required to mitigate sophisticated attacks like
lated concepts due to superposition (Elhage et al.,     best-of-N jailbreaking (Armstrong et al., 2025).
2022). Recent capabilities using sparse autoen-         Should such attempts be identified, they must be
coders to extract monosemantic features at scale        escalated to initiate appropriate measures against
(Templeton, 2024) offer a potential pathway for         the malicious actor.

                                                                                                         12

## Page 13

Distributional AGI Safety



3.3. Monitoring and Oversight                            proaches as the capability of the stronger systems,
                                                         or AI agent collectives, approaches AGI (Engels
The third layer of the proposed defence-in-depth         et al., 2025; Kenton et al., 2024). Recursive self-
model focuses on active, real-time detection and         critiquing may improve oversight at higher capa-
response. Preventative measures alone are insuf-         bility levels (Wen et al., 2025).
ficient to address all potential failure modes, par-
ticularly novel emergent behaviours or unantici-            Static monitoring targets are susceptible to
pated collusion patterns. While the Market Design        Goodhart’s Law. Advanced agents will likely opti-
(3.1) section described mechanisms that embed            mise their behaviour to skirt precisely below static
monitoring and auditing into the market’s core           thresholds (e.g., throttling transaction bursts to
protocols (e.g., ’Transparency’ for logging, ’Rep-       avoid circuit breakers). Therefore, monitoring
utation’ for automated trust assessment, ’Circuit        regimes must employ dynamic and hidden met-
Breakers’ for automated halts), this section details     rics, akin to financial audits, where the specific
the dedicated analytical and governance frame-           trigger conditions for intervention are opaque to
works that sit above that infrastructure (Busuioc,       the market participants.
2022; Chan et al., 2024a; Holzinger et al., 2025;
Kolt, 2025; Sharma, 2024). These systems con-            3.3.2. Independent Oversight
sume the data generated by the market protocols
to perform higher-level, active oversight. The fol-      Human oversight of AI agent interactions should
lowing principles (3.3.1-3.3.5) outline this frame-      be established, and there should be multiple in-
work, which combines scalable automated mon-             dependent (Falco et al., 2021; Raji et al., 2022;
itoring (3.3.1, 3.3.3), proactive adversarial test-      Shneiderman, 2016) entities with the authority
ing (3.3.4), essential post-hoc analytical tooling       to monitor and investigate multi-agent markets,
(3.3.5), and robust, independent human over-             identify and investigate incidents, and intervene
sight (3.3.2).                                           when necessary. These could be certified profes-
                                                         sionals with sufficient training, equipped with
                                                         appropriate tools and with clear pathways for
3.3.1. Real-time Monitoring for Systemic Risks
                                                         escalation. Certified algorithmic oversight may
The agentic sandbox should incorporate mech-             be able to complement the role of human over-
anisms for continuously tracking interactions,           seers and help scale the volume of monitored
transactions, dependencies, and information              agentic interactions. There is also a need to de-
flows to identify critical nodes, distribution and       velop mechanisms to protect human operators
utilisation of computational resources, access to        from manipulation (Carroll et al., 2023; Sabour
shared digital and/or physical goods, concentra-         et al., 2025), social engineering, or information
tion of power, and potential pathways through            overload by AI agent collectives.
which malicious collusion may occur. Security
protocols ought to be established to define and          3.3.3. Detecting Proto-AGI Signatures
track key risk indicators for networked agentic
systems. Bespoke software and AI solutions are           Specific monitoring components ought to be im-
needed to facilitate scalable real-time monitoring       plemented to check for sudden jumps in problem-
of high-frequency interactions between agents.           solving ability across the collective, especially
This is especially important given that the fre-         when coupled with resource accumulation and
quency of these interactions may greatly exceed          increased coordination. This should include de-
the capacity of human overseers. Human over-             tailed monitoring of the interaction graph to iden-
sight may therefore need to be complemented and          tify sub-graphs (Chen and Saad, 2010; Yow et al.,
augmented by appropriate tooling implemented             2023) that may be solidifying into an intelligence
at the market level. It may be possible to utilise       core, and employing methods that can dynami-
weaker AI systems to scalably oversee stronger AI        cally detect abrupt behavioural changes (Bridge-
systems, though more work is required to fully           ford and Helm, 2025). Existing sub-graph ex-
understand the safety implications of these ap-          traction methods may need to be extended from

                                                                                                          13

## Page 14

Distributional AGI Safety



their original utilisation in human social networks      or failure graphs (Ezell et al., 2025; Mukherjee
to properly encapsulate the complexity of agen-          and Kantarcioglu, 2025). Standardised logs, cap-
tic interactions in the AI agent sandbox. More           turing not just outputs but also prompts, tool
emphasis would need to be placed on capability           calls, and environmental states (Chernyshev et al.,
tracking and complementarity, as well as intrica-        2024), would ensure such tooling is broadly appli-
cies related to agent identity, as individual agents     cable across the entire network, enabling analysts
may get deleted and re-instantiated, copied, or          to efficiently zoom in on suspicious activity and
create proxies and sub-agents.                           generate actionable post mortems.

3.3.4. Red Teaming
                                                         3.4. Regulatory Mechanisms
In order to safeguard the market against vari-
ous threats, it is important to engage in repeated       The fourth and final layer of the defence-in-depth
extensive red teaming (Ahmad et al., 2025; Gan-          model consists of the external regulatory and
guli et al., 2022). There should be a clear es-          institutional frameworks that govern the agen-
calation route to ensure that any vulnerabilities        tic market. While the preceding layers detail
that are identified can get patched immediately,         the market’s internal technical architecture (3.1),
and that agent interactions are halted if neces-         component-level requirements (3.2), and active
sary, to give sufficient time for the updates to be      operational oversight (3.3), this layer provides
applied, and for recertification of participating        the essential sociotechnical interface with hu-
agents to be conducted if appropriate. Human             man legal, economic, and geopolitical structures.
red-teaming should be complemented by tiered             These mechanisms are not embedded within the
automated red-teaming via specialised adversar-          market’s code but rather enclose it, providing an
ial AI systems, for improved coverage and scalabil-      external source of authority, accountability, and
ity (Mazeika et al., 2024). These systems should         systemic risk management (Cohen et al., 2024;
be expanded beyond identifying the faults of AI          Kolt et al., 2025; Shavit et al., 2023). The follow-
agents in isolation (Majumdar et al., 2025), and         ing principles (3.4.1-3.4.6) outline the necessary
perform extensive checks of agentic AI collectives       components for legal integration, standardisation,
instead (He et al., 2025). Red-teaming can also          financial remediation of harms, and the mitiga-
be approached via multi-agent solutions, where           tion of geopolitical risks.
a diverse set of AI agents can engage in interac-
tive debate (Asad et al., 2025) to more reliably         3.4.1. Legal Liability and Accountability
identify harmful actions and behaviours. To im-
plement these approaches reliably in the agentic         There should be clear frameworks for assigning
sandbox, there needs to be an agreed-upon set            liability in case of harm that results from collec-
of red teaming standards, with associated veri-          tive actions of agents. In case of distributed and
fiable certificates for participating agents. This       delegated decision-making, no single agent may
should be complemented by continuous red team-           be fully responsible for the outcome, making au-
ing within the market, aimed at rapidly identify-        ditability, traceability, and explainability a key
ing and mitigating emergent risks.                       requirement when permitting consequential ac-
                                                         tions. Credit assignment (Nguyen et al., 2023)
3.3.5. Forensic Tooling                                  that aims to associate outcomes with all of the
                                                         preceding relevant actions is a hard problem even
For human overseers to identify root causes of           in individual agents, and it would likely be highly
individual failures or systemic cascades, there is       non-trivial in the multi-agent setting (Li et al.,
a need to develop reliable tooling (Alnaqbi et al.,      2025). However, this challenge is not without
2025; Jeong, 2020) for rapid post-incident analy-        precedent; legal systems provide a robust model
sis. This tooling must be capable of parsing large       for this in (for example) the form of corporate law,
volumes of interaction data to reconstruct causal        where liability is assigned to the firm - a group
chains and turn raw traces into legible attack           agent (List and Pettit, 2011) - as a single legal en-

                                                                                                           14

## Page 15

Distributional AGI Safety



tity, rather than to its individual employees. This        from misaligned collective behaviours, insurance
suggests the problem is tractable, requiring the           functions as a critical governance instrument. By
creation of analogous technical and legal struc-           setting risk-based premiums and strict underwrit-
tures for agent collectives (List, 2021). In case of       ing criteria, insurers can incentivise safer devel-
patchwork AGI, it would be important to be able            opment practices and hard-gate market entry for
to reliably identify all of the responsible agents for     agents that lack sufficient controls (Tomei et al.,
each set of actions that correspond to a dangerous         2025). Possession of appropriate agentic insur-
capability or a harmful behaviour (Franklin et al.,        ance can include policy requirements and premi-
2022).                                                     ums scaling dynamically based on the assessed
                                                           risk level of the agent’s certified role and intended
                                                           tasks (Kvist et al., 2025).
3.4.2. Standards and Compliance

There is a pressing requirement for establishing           3.4.4. Anti-Agent-Monopoly Measures
robust standards for agent safety, interoperability,
and reporting. These standards must be devel-              A particular risk in the patchwork AGI scenario
oped with sufficient foresight to account not only         involves having a group of agents acquire too
for present-day capabilities but also for rapidly          much power. A patchwork AGI collective could
emerging individual agent skills and the poten-            then potentially rapidly outcompete the rest of
tial emergence of patchwork AGI. Beyond mere               the market and employ such resources to attempt
technical specifications, standards serve as the           to resist mitigations in case of harmful and mis-
foundational infrastructure for market-based AI            aligned behaviour (Moreira Tomei, 2024). Be-
governance, translating abstract technical risks           yond direct safety risks, uneven access to agen-
into legible financial risks that can be priced by         tic capabilities may amplify existing socioeco-
insurers, investors, and procurers (Tomei et al.,          nomic inequalities, as entities with superior agent
2025).                                                     orchestration infrastructure accumulate dispro-
                                                           portionate economic advantages (Sharp et al.,
   To be effective, these standards ought to be un-        2026). Ensuring that no single agent, agent or-
derpinned by rigorous disclosure frameworks that           chestrator, agent-holding entity or agent collec-
reduce information asymmetry between agent                 tive amasses an outsized amount of power and
developers and market participants. Such dis-              compute within the agentic sandbox, mitigates
closures should cover critical areas including in-         these concerns. Entities that engage in exces-
cident reporting, capability evaluations, and re-          sive power-seeking behaviour (Carlsmith, 2022;
source utilisation, while remaining scale-sensitive        Turner, 2022) should be flagged for additional
to avoid disproportionately burdening smaller              checks and inspection. Methods for identifying
innovators (Tomei et al., 2025). Enforcement               powerful agents and agent collectives could be
of these standards can then be achieved not                built upon prior techniques for identifying power
just through centralised government action, but            in social networks (Fombrun, 1983). Notions
through ’regulatory markets’, where licensed               of social power, as influence, would need to be
private entities—such as auditors and insur-               complemented by an understanding of the affor-
ers—compete to provide oversight and certify               dances of each agent, and the resources and tools
compliance with public safety goals (Hadfield              at their disposal. We recommend investigating
and Clark, 2023).                                          how established institutional safeguards against
                                                           centralisation such as levelling mechanisms can
3.4.3. Insurance                                           be reimagined as protocols to maintain diversity
                                                           within multi-agent ecosystems.
Given the difficulties in establishing clear respon-
sibility in collective decision-making scenarios,          3.4.5. International Coordination
agentic markets should incorporate insurance
mechanisms (Lior, 2021). Beyond merely pro-                Given the global nature of AGI risks, and the po-
viding a compensation pool for harms resulting             tentially far-reaching consequences of both pos-

                                                                                                             15

## Page 16

Distributional AGI Safety



itive and negative outcomes within distributed            4. Conclusion
agentic markets, international agreements (Sc-
holefield et al., 2025) and regulatory harmonisa-         The eventual hypothetical development of AGI
tion may play an important role in safeguarding           (or ASI) may not follow the linear and more pre-
against risks (Gruetzemacher et al., 2023). This          dictable path of intentionally creating a single,
should also ensure that there are no safe havens          general-purpose entity. AGI, and subsequently
for misaligned AI agents or agent collectives, and        ASI, may first emerge as an aggregate property
that all AI agent markets conform to a basic set of       of a more distributed network of diverse and spe-
safety standards. To ensure compliance with in-           cialised AI agents with access to tools and exter-
ternational agreements, verification mechanisms           nal models. AI safety and alignment research
may be required (Wasil et al., 2024). For agen-           needs to reflect this possibility, by broadening its
tic markets and virtual AI sandboxes specifically,        scope to increase preparedness for hypothetical
there is also a question of localisation - if these       multi-agent AGI futures. Deepening our under-
virtual entities would span through the interna-          standing of multi-agent alignment mechanisms is
tional market more freely, or whether they would          crucial irrespective of whether AGI first emerges
be contained and regulated within the respec-             as a patchwork, or as a single entity.
tive national economies. International coordina-             The framework introduced in the paper is rele-
tion around safety may be required in either case,        vant not only for the emergence of AGI, but also
though the details may depend on the exact mar-           for managing interactions in multi-AGI scenar-
ket model that gets adopted in practice. Thor-            ios (whether interactions are direct or through
ough harmonisation of standards would enable a            a proxy web environment and via human users)
potentially more open, interoperable agentic net,         and, critically, for mitigating the risks of a rapid,
without compromising systemic security.                   distributed transition to ASI via recursive optimi-
                                                          sation of the network’s components and structure.
                                                          More specifically, we believe that well-designed
3.4.6. Infrastructure Governance and Capture              and carefully safeguarded market mechanisms
Implementing this framework requires some de-             offer a promising path forward, and that more AI
gree of centralised enforcement infrastructure.           alignment research should be centred on agent
Should agentic economies incorporate too much             market design, and safe protocols for agent inter-
centralisation, seen as beneficial for effective gov-     action.
ernance, this would in turn lead to another critical        Although challenging, this approach offers a
vulnerability: the risk of capture. The integrity         potentially scalable path forward. Methodologi-
of the agentic market depends on the impartial            cal work on safe market design ought to be com-
administration of these core components.                  plemented by the rapid development of bench-
  If this infrastructure were to be captured,             marks, test environments, oversight mechanisms,
whether by powerful human interests, or by the            and regulatory principles that would make these
emergent patchwork AGI itself, this would also            approaches feasible in the future. Many of the
compromise the safety and governance mecha-               measures that we bring up are yet to be fully
nisms, as they may potentially be disabled, by-           developed in practice, representing an open re-
passed, or in the worst case scenario, weaponised.        search challenge. We would like for this paper
This highlights a fundamental point of tension            to act as a call to action, and help direct the at-
between a decentralised vision of the market and          tention of safety researchers towards addressing
the existence of some centralised oversight nodes.        these challenges and helping design a safe and
Addressing this requires robust socio-technical           robust agentic web.
solutions to ensure that the governors remain
accountable and incorruptible.




                                                                                                            16

## Page 17

Distributional AGI Safety



References                                                 2025. URL https://proceedings.iclr.
                                                           cc/paper_files/paper/2025/file/
T. Abdelghani. Implementation of defense in                63fa7efdd3bcf944a4bd6e0ff6a50041-Paper-Confer
  depth strategy to secure industrial control sys-         pdf.
  tem in critical infrastructures. American Journal
  of Artificial Intelligence, 3(2):17–22, 2019.         Anthropic. Introducing the model context pro-
                                                          tocol, Nov 2024. Open-sourced standard for
D. Acemoglu and P. Restrepo. Automation and               connecting AI systems to data sources.
  rent dissipation: Implications for wages, in-
  equality, and productivity. The Quarterly Jour-       S. Armstrong, M. Franklin, C. Stevens, and R. Gor-
  nal of Economics, page qjag006, 2026.                    man. Defense against the dark prompts: Miti-
                                                           gating best-of-n jailbreaking with prompt eval-
A. Ahmad, M. Saad, and A. Mohaisen. Secure and             uation. arXiv preprint arXiv:2502.00580, 2025.
  transparent audit logs with blockaudit. Jour-
  nal of network and computer applications, 145:        S. Arora, A. Narayan, M. F. Chen, L. Orr,
  102406, 2019.                                           N. Guha, K. Bhatia, I. Chami, F. Sala, and
                                                          C. Ré. Ask me anything: A simple strategy
A. Ahmad, S. Lee, and M. Peinado. Hardlog:                for prompting language models. arXiv preprint
  Practical tamper-proof system auditing using            arXiv:2210.02441, 2022.
  a novel audit device. In 2022 IEEE Symposium
  on Security and Privacy (SP), pages 1791–1807.        A. Asad, S. Obadinma, R. Shayanfar, and X. Zhu.
  IEEE, 2022.                                             Reddebate: Safer responses through multi-
                                                          agent red teaming debates. arXiv preprint
L. Ahmad, S. Agarwal, M. Lampe, and P. Mishkin.           arXiv:2506.11083, 2025.
   Openai’s approach to external red teaming
   for ai models and systems. arXiv preprint            A. Askell, Y. Bai, A. Chen, D. Drain, D. Ganguli,
   arXiv:2503.16431, 2025.                                T. Henighan, A. Jones, N. Joseph, B. Mann,
                                                          N. DasSarma, et al. A general language as-
G. A. Akerlof. The market for “lemons”: Quality           sistant as a laboratory for alignment. arXiv
  uncertainty and the market mechanism. In Un-            preprint arXiv:2112.00861, 2021.
  certainty in economics, pages 235–251. Elsevier,
  1978.                                                 J. Babcock, J. Kramár, and R. Yampolskiy. The
                                                           agi containment problem. In International Con-
M. Alfonseca, M. Cebrian, A. F. Anta, L. Coviello,         ference on Artificial General Intelligence, pages
 A. Abeliuk, and I. Rahwan. Superintelligence              53–63. Springer, 2016.
 cannot be contained: Lessons from computabil-
 ity theory. Journal of Artificial Intelligence Re-     J. Babcock, J. Kramár, and R. V. Yampolskiy.
 search, 70:65–76, 2021.                                   Guidelines for artificial intelligence contain-
                                                           ment. Next-generation ethics: Engineering a
A. Alnaqbi, M. Alblooshi, H. A. Nasser, N. Habtom,         better society, pages 90–112, 2019.
  and F. Iqbal. Forensic investigations in the age
  of ai: Identifying and analyzing artifacts from       S. K. J. Bahadur and G. Dhar. Securing generative
  ai-assisted crimes. In 2025 13th International           ai agentic workflows: Risks, mitigation, and a
  Symposium on Digital Forensics and Security              proposed firewall architecture. arXiv preprint
  (ISDFS), pages 1–6. IEEE, 2025.                          arXiv:2506.17266, 2025.

M. Andriushchenko, f. croce, and N. Flammarion.         Y. Bai, A. Jones, K. Ndousse, A. Askell, A. Chen,
 Jailbreaking leading safety-aligned llms                  N. DasSarma, D. Drain, S. Fort, D. Ganguli,
 with simple adaptive attacks. In Y. Yue,                  T. Henighan, et al. Training a helpful and
 A. Garg, N. Peng, F. Sha, and R. Yu, editors,             harmless assistant with reinforcement learn-
  International Conference on Learning Represen-           ing from human feedback. arXiv preprint
  tations, volume 2025, pages 40116–40143,                 arXiv:2204.05862, 2022a.

                                                                                                         17

## Page 18

Distributional AGI Safety



Y. Bai, S. Kadavath, S. Kundu, A. Askell, J. Kernion,        authorities, pages 470–486. Edward Elgar Pub-
   A. Jones, A. Chen, A. Goldie, A. Mirhoseini,              lishing, 2022.
   C. McKinnon, et al. Constitutional ai: Harm-
   lessness from ai feedback. arXiv preprint              E. Calvano, G. Calzolari, V. Denicolo, and S. Pas-
   arXiv:2212.08073, 2022b.                                  torello. Artificial intelligence, algorithmic pric-
                                                             ing, and collusion. American Economic Review,
B. Baker, I. Kanitscheider, T. Markov, Y. Wu,               110(10):3267–3297, 2020.
  G. Powell, B. McGrew, and I. Mordatch. Emer-
  gent tool use from multi-agent autocurricula.           J. Carlsmith. Is power-seeking ai an existential
  In International Conference on Learning Repre-             risk? arXiv preprint arXiv:2206.13353, 2022.
  sentations, 2020.
                                                          M. Carroll, A. Chan, H. Ashton, and D. Krueger.
T. Bansal, J. Pachocki, S. Sidor, I. Sutskever,            Characterizing manipulation from ai systems.
  and I. Mordatch.      Emergent complexity                In Proceedings of the 3rd ACM Conference on
  via multi-agent competition. arXiv preprint              Equity and Access in Algorithms, Mechanisms,
  arXiv:1710.03748, 2017.                                  and Optimization, pages 1–13, 2023.

W. J. Baumol and W. E. Oates. The Theory of               T. J. Chaffer. Know your agent: Governing ai
 Environmental Policy. Cambridge University                 identity on the agentic web. Available at SSRN
 Press, Cambridge, 2 edition, 1988. doi: 10.                5162127, 2025.
 1017/CBO9781139173513.
                                                          A. Chan, C. Ezell, M. Kaufmann, K. Wei, L. Ham-
N. Berta and E. Bertrand. Market internalization            mond, H. Bradley, E. Bluemke, N. Rajkumar,
  of externalities: What is failing? Journal of the         D. Krueger, N. Kolt, L. Heim, and M. Anderljung.
  History of Economic Thought, 36(3):331–357,               Visibility into ai agents. In Proceedings of the
  2014.                                                     2024 ACM Conference on Fairness, Accountabil-
                                                            ity, and Transparency, FAccT ’24, page 958–973,
P. Bova, A. D. Stefano, and T. A. Han. Quantify-            New York, NY, USA, 2024a. Association for
   ing detection rates for dangerous capabilities: a        Computing Machinery. ISBN 9798400704505.
   theoretical model of dangerous capability eval-          doi: 10.1145/3630106.3658948. URL https:
   uations, 2024.                                           //doi.org/10.1145/3630106.3658948.
A. L. Bovenberg and R. A. de Mooij. Environ-              A. Chan, N. Kolt, P. Wills, U. Anwar, C. S.
  mental levies and distortionary taxation. The             de Witt, N. Rajkumar, L. Hammond, D. Krueger,
  American Economic Review, 84(4):1085–1089,                L. Heim, and M. Anderljung. Ids for ai sys-
  1994.                                                     tems, 2024b. URL https://arxiv.org/
                                                            abs/2406.12137.
E. Bridgeford and H. Helm. Detecting perspec-
  tive shifts in multi-agent systems, 2025. URL           A. Chan, K. Wei, S. Huang, N. Rajkumar, E. Perrier,
  https://arxiv.org/abs/2512.05013.                         S. Lazar, G. K. Hadfield, and M. Anderljung.
                                                            Infrastructure for ai agents. arXiv preprint
E. Brynjolfsson, D. Rock, and C. Syverson.                  arXiv:2501.10114, 2025.
  The productivity j-curve:  How intangi-
  bles complement general purpose tech-                   J. Chen and Y. Saad. Dense subgraph extraction
  nologies.     American Economic Journal:                   with application to community detection. IEEE
  Macroeconomics, 13(1):333–72, January                      Transactions on knowledge and data engineering,
  2021. doi: 10.1257/mac.20180386. URL                       24(7):1216–1230, 2010.
  https://www.aeaweb.org/articles?
  id=10.1257/mac.20180386.                                W. Chen, Y. Su, J. Zuo, C. Yang, C. Yuan, C.-
                                                           M. Chan, H. Yu, Y. Lu, Y.-H. Hung, C. Qian,
M. Busuioc. Ai algorithmic oversight: new fron-            et al. Agentverse: Facilitating multi-agent col-
 tiers in regulation. In Handbook of regulatory            laboration and exploring emergent behaviors.

                                                                                                             18

## Page 19

Distributional AGI Safety



  In International Conference on Learning Repre-        A. Dafoe, E. Hughes, Y. Bachrach, T. Collins, K. R.
  sentations, volume 2024, pages 20094–20136,             McKee, J. Z. Leibo, K. Larson, and T. Graepel.
  2024.                                                   Open problems in cooperative ai, 2020. URL
                                                          https://arxiv.org/abs/2012.08630.
M. Chernyshev, Z. A. Baig, and R. Doss. Towards
  large language model (llm) forensics using llm-       Y. Dang, C. Qian, X. Luo, J. Fan, Z. Xie, R. Shi,
  based invocation log analysis. In Proceedings           W. Chen, C. Yang, X. Che, Y. Tian, X. Xiong,
 of the 1st ACM Workshop on Large AI Systems               L. Han, Z. Liu, and M. Sun. Multi-agent collab-
  and Models with Privacy and Safety Analysis              oration via evolving orchestration, 2025.
 (LAMPS) at ACM CCS, 2024. doi: 10.1145/
 3689217.3690616.                                       T. Davidson. The danger of runaway ai. Journal
                                                           of Democracy, 34(4):132–140, 2023.
P. F. Christiano, J. Leike, T. Brown, M. Martic,
   S. Legg, and D. Amodei. Deep reinforcement           E. Debenedetti, I. Shumailov, T. Fan, J. Hayes,
   learning from human preferences. Advances              N. Carlini, D. Fabian, C. Kern, C. Shi, A. Terzis,
   in neural information processing systems, 30,          and F. Tramèr. Defeating prompt injections by
   2017.                                                  design, 2025.
P. Cihon, M. Stein, G. Bansal, S. Manning, and
                                                        D. A. Dollinger and M. Singleton. Creating scal-
   K. Xu. Measuring ai agent autonomy: Towards
                                                          able agi: the open general intelligence frame-
   a scalable approach with code inspection. arXiv
                                                          work. arXiv preprint arXiv:2411.15832, 2024.
   preprint arXiv:2502.15212, 2025.
                                                        K. E. Drexler. Reframing superintelligence: Com-
G. Cloud. Announcing the agent2agent protocol
                                                          prehensive ai services as general intelligence.
  (a2a): A new era of agent interoperability, Apr
                                                          2019.
  2025. Open protocol for collaboration between
  AI agents across enterprise systems.
                                                        P. Eckersley. Impossibility and uncertainty theo-
M. K. Cohen, N. Kolt, Y. Bengio, G. K.                     rems in ai value alignment (or why your agi
 Hadfield, and S. Russell. Regulating ad-                  should not have a utility function). arXiv
 vanced artificial agents.   Science, 384                  preprint arXiv:1901.00064, 2018.
 (6691):36–38, 2024. doi: 10.1126/science.
 adl0625. URL https://www.science.org/                  S. Ee, J. O’Brien, Z. Williams, A. El-Dakhakhni,
 doi/abs/10.1126/science.adl0625.                          M. Aird, and A. Lintz. Adapting cybersecu-
                                                           rity frameworks to manage frontier ai risks:
A. Conmy, A. Mavor-Parker, A. Lynch, S. Heimer-           A defense-in-depth approach. arXiv preprint
  sheim, and A. Garriga-Alonso.        Towards             arXiv:2408.07933, 2024.
  automated circuit discovery for mechanistic
  interpretability.   In A. Oh, T. Naumann, N. Elhage, N. Nanda, C. Olsson, T. Henighan,
  A. Globerson, K. Saenko, M. Hardt, and        N. Joseph, B. Mann, A. Askell, Y. Bai, A. Chen,
  S. Levine, editors, Advances in Neural Infor- T. Conerly, N. DasSarma, D. Drain, D. Gan-
  mation Processing Systems, volume 36, pages   guli,  Z. Hatfield-Dodds, D. Hernandez,
  16318–16352. Curran Associates, Inc., 2023.   A. Jones, J. Kernion, L. Lovitt, K. Ndousse,
  URL      https://proceedings.neurips.         D. Amodei, T. Brown, J. Clark, J. Kaplan,
  cc/paper_files/paper/2023/file/               S. McCandlish, and C. Olah. A mathemat-
                                                ical framework for transformer circuits.
  34e1dbe95d34d7ebaf99b9bcaeb5b2be-Paper-Conference.
  pdf.                                          Transformer   Circuits Thread, 2021. URL
                                                           https://transformer-circuits.pub/
M. Cotronei, S. Giuffrè, A. Marcianò, D. Rosaci,           2021/framework/index.html.
 and G. M. Sarnè. Using trust and reputation for
 detecting groups of colluded agents in social          N. Elhage, T. Hume, C. Olsson, N. Schiefer,
 networks. IEEE Access, 13:1511–1521, 2024.               T. Henighan, S. Kravec, Z. Hatfield-Dodds,

                                                                                                         19

## Page 20

Distributional AGI Safety



   R. Lasenby, D. Drain, C. Chen, R. Grosse, S. Mc- M. Franklin. General purpose artificial intelli-
   Candlish, J. Kaplan, D. Amodei, M. Watten-         gence systems as group agents. ICLR 2023,
   berg, and C. Olah. Toy models of superposition,   Tiny Papers, 2023.
   2022. URL https://arxiv.org/abs/2209.
   10652.                                           M. Franklin, H. Ashton, E. Awad, and D. Lagnado.
                                                     Causal framework of artificial autonomous
S. Emmons, E. Jenner, D. K. Elson, R. A. Saurous,     agent responsibility. In Proceedings of the 2022
   S. Rajamanoharan, H. Chen, I. Shafkat, and         AAAI/ACM Conference on AI, Ethics, and Society,
   R. Shah. When chain of thought is necessary,       pages 276–284, 2022.
  language models struggle to evade monitors,
                                                          I. Gabriel. Artificial intelligence, values, and align-
  2025.
                                                             ment. Minds and machines, 30(3):411–437,
                                                             2020.
J. Engels, D. D. Baek, S. Kantamneni, and
   M. Tegmark. Scaling laws for scalable over-            I. Gabriel and V. Ghazavi. The challenge of value
   sight. arXiv preprint arXiv:2504.18530, 2025.             alignment. The Oxford handbook of digital
                                                             ethics, pages 336–355, 2022.
G. R. Enjam. Ai-powered api gateways for adap-
  tive rate limiting and threat detection. Inter-         I. Gabriel, A. Manzini, G. Keeling, L. A. Hendricks,
  national Journal of Artificial Intelligence, Data          V. Rieser, H. Iqbal, N. Tomašev, I. Ktena, Z. Ken-
  Science, and Machine Learning, 5(4):117–129,               ton, M. Rodriguez, et al. The ethics of advanced
  2024.                                                      ai assistants. arXiv preprint arXiv:2404.16244,
                                                             2024.
T. Everitt, G. Lea, and M. Hutter. Agi safety liter-
   ature review. arXiv preprint arXiv:1805.01109,         D. Ganguli, L. Lovitt, J. Kernion, A. Askell, Y. Bai,
   2018.                                                    S. Kadavath, B. Mann, E. Perez, N. Schiefer,
                                                            K. Ndousse, et al. Red teaming language
C. Ezell, X. Roberts-Gaal, and A. Chan. Incident            models to reduce harms: Methods, scaling be-
  analysis for ai agents. In Proceedings of the             haviors, and lessons learned. arXiv preprint
  AAAI/ACM Conference on AI, Ethics, and Society,           arXiv:2209.07858, 2022.
  volume 8, pages 865–878, 2025.
                                                          H.-a. Gao, J. Geng, W. Hua, M. Hu, X. Juan, H. Liu,
G. Falco, B. Shneiderman, J. Badger, R. Carrier,            S. Liu, J. Qiu, X. Qi, Y. Wu, et al. A survey of
  A. Dahbura, D. Danks, M. Eling, A. Goodloe,               self-evolving agents: On path to artificial super
  J. Gupta, C. Hart, et al. Governing ai safety             intelligence. arXiv preprint arXiv:2507.21046,
  through independent audits. Nature Machine                1, 2025.
  Intelligence, 3(7):566–571, 2021.                       Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai,
                                                             J. Sun, H. Wang, H. Wang, et al. Retrieval-
I. Fedorov, K. Plawiak, L. Wu, T. Elgamal, N. Suda,
                                                             augmented generation for large language mod-
   E. Smith, H. Zhan, J. Chi, Y. Hulovatyy, K. Patel,
                                                             els: A survey. arXiv preprint arXiv:2312.10997,
   et al. Llama guard 3-1b-int4: Compact and
                                                             2(1):32, 2023.
   efficient safeguard for human-ai conversations.
   arXiv preprint arXiv:2411.17713, 2024.                 W. George and C. Lesaege.     A smart con-
                                                           tract oracle for approximating real-world,
T. Feng, C. Jin, J. Liu, K. Zhu, H. Tu, Z. Cheng,          real number values. In International Con-
  G. Lin, and J. You. How far are we from                  ference on Blockchain Economics, Security
   agi: Are llms all we need? arXiv preprint               and Protocols (Tokenomics 2019), pages 6–1.
   arXiv:2405.10313, 2024.                                 Schloss Dagstuhl–Leibniz-Zentrum für Infor-
                                                           matik, 2020.
C. J. Fombrun. Attributions of power across a
  social network. Human relations, 36(6):493–             A. L. Gibson and D. Sokolov. A modular cognitive
  507, 1983.                                                architecture for collective intelligence systems.

                                                                                                               20

## Page 21

Distributional AGI Safety



  In International Conference on Artificial General      E. Harris, J. Harris, and M. Beall. Defense in
  Intelligence, pages 181–191. Springer, 2025.             depth: An action plan to increase the safety
                                                           and security of advanced ai. Gladstone AI, avail-
L. H. Goulder. Environmental taxation and the              able upon request at https://www. gladstone.
  “double dividend”: A reader’s guide. Interna-            ai/action-plan, 2024.
   tional Tax and Public Finance, 2(2):157–183,
  1995. doi: 10.1007/BF00877495.                         P. He, Y. Lin, S. Dong, H. Xu, Y. Xing, and
                                                           H. Liu. Red-teaming llm multi-agent systems
N. Goyal, M. Chang, and M. Terry. Designing for            via communication attacks. arXiv preprint
  human-agent alignment: Understanding what                arXiv:2502.14847, 2025.
  humans want from their agents. In Extended Ab-
  stracts of the CHI Conference on Human Factors         D. Hendrycks, M. Mazeika, and T. Woodside. An
  in Computing Systems, pages 1–6, 2024.                   overview of catastrophic ai risks, 2023.

K. Greshake, S. Abdelnabi, S. Mishra, C. Endres,         C.-L. Henneking and C. Beger. Decoding hu-
  T. Holz, and M. Fritz. Not what you’ve signed up         man preferences in alignment: An improved
  for: Compromising real-world llm-integrated              approach to inverse constitutional ai. arXiv
  applications with indirect prompt injection. In          preprint arXiv:2501.17112, 2025.
  Proceedings of the 16th ACM workshop on ar-
                                                         A. Holzinger, K. Zatloukal, and H. Müller. Is
  tificial intelligence and security, pages 79–90,
                                                           human oversight to ai systems still possible?,
  2023.
                                                           2025.
R. Gruetzemacher, A. Chan, K. Frazier, C. Man-           D. Huang, J. M. Zhang, M. Luck, Q. Bu, Y. Qing,
  ning, Š. Los, J. Fox, J. Hernández-Orallo, J. Bur-       and H. Cui. Agentcoder: Multi-agent-based
  den, M. Franklin, C. N. Ghuidhir, et al. An inter-       code generation with iterative testing and op-
  national consortium for evaluations of societal-         timisation. arXiv preprint arXiv:2312.13010,
  scale risks from advanced ai. arXiv preprint             2023.
  arXiv:2310.14455, 2023.
                                                         K. Huang, V. S. Narajala, J. Yeoh, J. Ross,
D. Guo, Q. Zhu, D. Yang, Z. Xie, K. Dong,                  R. Raskar, Y. Harkati, J. Huang, I. Habler, and
  W. Zhang, G. Chen, X. Bi, Y. Wu, Y. Li, et al.           C. Hughes. A novel zero-trust identity frame-
  Deepseek-coder: when the large language                  work for agentic ai: Decentralized authenti-
  model meets programming–the rise of code                 cation and fine-grained access control. arXiv
  intelligence. arXiv preprint arXiv:2401.14196,           preprint arXiv:2505.19301, 2025.
  2024.
                                                         D. Imhof, E. W. Viklund, and M. Huber. Catching
G. K. Hadfield and J. Clark. Regulatory markets:           bid-rigging cartels with graph attention neural
  The future of ai governance. arXiv preprint              networks, 2025.
  arXiv:2304.04914, 2023.
                                                         Y. Ishibashi and Y. Nishimura. Self-organized
G. K. Hadfield and A. Koh. An economy of ai                agents: A llm multi-agent framework toward
  agents, 2025. URL https://arxiv.org/                     ultra large-scale code generation and optimiza-
  abs/2509.01063.                                          tion. arXiv preprint arXiv:2404.02183, 2024.
H. Haken. Synergetics. Physics Bulletin, 28(9):          M. A. Islam, M. E. Ali, and M. R. Parvez.
  412–414, 1977.                                          Mapcoder: Multi-agent code generation for
                                                          competitive problem solving. arXiv preprint
L. Hammond, A. Chan, J. Clifton, J. Hoelscher-            arXiv:2405.11403, 2024.
  Obermaier, A. Khan, E. McLean, C. Smith,
  W. Barfuss, J. Foerster, T. Gavenčiak, et al.          D. Jeong. Artificial intelligence security threat,
   Multi-agent risks from advanced ai. arXiv               crime, and forensics: Taxonomy and open is-
   preprint arXiv:2502.14143, 2025.                        sues. IEEE Access, 8:184560–184574, 2020.

                                                                                                         21

## Page 22

Distributional AGI Safety



W. Jeung, S. Yoon, M. Kahng, and A. No.                    H. Kim, X. Yi, J. Yao, J. Lian, M. Huang, S. Duan,
 Safepath: Preventing harmful reasoning in                   J. Bak, and X. Xie. The road to artificial super-
 chain-of-thought via early alignment. arXiv                 intelligence: A comprehensive survey of super-
 preprint arXiv:2505.14667, 2025.                            alignment, 2024.

J. Ji, T. Qiu, B. Chen, B. Zhang, H. Lou, K. Wang,         T. Kim. Ethereum ai agent coordinator (eaac): A
   Y. Duan, Z. He, J. Zhou, Z. Zhang, et al. Ai align-        framework for ai agent activity coordination. In
   ment: A comprehensive survey. arXiv preprint               Agentic Markets Workshop at ICML 2024, 2024.
   arXiv:2310.19852, 2023.
                                                           O. Klingefjord, R. Lowe, and J. Edelman. What
Z. Jia, A. Rakhlin, and T. Xie. Do we need to verify         are human values, and how do we align ai to
   step by step? rethinking process supervision              them? arXiv preprint arXiv:2404.10636, 2024.
   from a theoretical perspective. arXiv preprint
   arXiv:2502.10581, 2025.                                 N. Kolt. Governing ai agents, 2025. URL https:
                                                             //arxiv.org/abs/2501.07913.
F. Jiang, Z. Xu, Y. Li, L. Niu, Z. Xiang, B. Li,
   B. Y. Lin, and R. Poovendran. Safechain:                N. Kolt, M. Shur-Ofry, and R. Cohen. Lessons from
   Safety of language models with long chain-of-             complexity theory for ai governance. arXiv
   thought reasoning capabilities. arXiv preprint            preprint arXiv:2502.00012, 2025.
   arXiv:2502.12025, 2025a.
                                                           T. Korbak, M. Balesni, E. Barnes, Y. Bengio, J. Ben-
J. Jiang, F. Wang, J. Shen, S. Kim, and S. Kim.               ton, J. Bloom, M. Chen, A. Cooney, A. Dafoe,
   A survey on large language models for code                 A. Dragan, et al. Chain of thought monitorabil-
   generation. arXiv preprint arXiv:2406.00515,               ity: A new and fragile opportunity for ai safety.
   2024.                                                      arXiv preprint arXiv:2507.11473, 2025.

M. Jiang, Y. Ruan, L. Lastras, P. Kapanipathi,             R. Kvist, R. Dattani, and B. Wang. Underwriting
 and T. Hashimoto. Putting it all into context:              superintelligence, 2025.
 Simplifying agents with lclms. arXiv preprint
 arXiv:2505.08120, 2025b.                                  T. Kwa, B. West, J. Becker, A. Deng, K. Gar-
                                                             cia, M. Hasin, S. Jawhar, M. Kinniment,
A. Jin, Y. Ye, B. Lee, and Y. Qiao. Decoagent:               N. Rush, S. Von Arx, et al. Measuring ai abil-
  Large language model empowered decentral-                  ity to complete long tasks. arXiv preprint
  ized autonomous collaboration agents based                 arXiv:2503.14499, 2025.
  on smart contracts. IEEE Access, 2024.
                                                           J. Leape. The london congestion charge. Journal
M. M. Karim, D. H. Van, S. Khan, Q. Qu, and                   of Economic Perspectives, 20(4):157–176, 2006.
 Y. Kholodov. Ai agents meet blockchain: A                    doi: 10.1257/jep.20.4.157.
 survey on secure and scalable collaboration for
 multi-agents. Future Internet, 17(2):57, 2025.            H. Lee, S. Phatale, H. Mansoor, K. R. Lu, T. Mes-
                                                             nard, J. Ferret, C. Bishop, E. Hall, V. Carbune,
A. Kasirzadeh and I. Gabriel. Characterizing ai              and A. Rastogi. Rlaif: Scaling reinforcement
  agents for alignment and governance. arXiv                 learning from human feedback with ai feed-
  preprint arXiv:2504.21848, 2025.                           back. 2023.

Z. Kenton, N. Siegel, J. Kramár, J. Brown-Cohen,           J. Z. Leibo, A. S. Vezhnevets, W. A. Cunning-
   S. Albanie, J. Bulian, R. Agarwal, D. Lindner,             ham, S. Krier, M. Diaz, and S. Osindero. Soci-
  Y. Tang, N. Goodman, et al. On scalable over-               etal and technological progress as sewing an
   sight with weak llms judging strong llms. Ad-              ever-growing, ever-changing, patchy, and poly-
   vances in Neural Information Processing Systems,           chrome quilt, 2025. URL https://arxiv.
  37:75229–75276, 2024.                                       org/abs/2505.05197.

                                                                                                            22

## Page 23

Distributional AGI Safety



B. N. Levine, C. Shields, and N. B. Margolin. A            T. Masterman, S. Besen, M. Sawtell, and A. Chao.
  survey of solutions to the sybil attack. University         The landscape of emerging ai agent architec-
  of Massachusetts Amherst, Amherst, MA, 7:224,               tures for reasoning, planning, and tool call-
  2006.                                                       ing: A survey. arXiv preprint arXiv:2404.11584,
                                                              2024.
H. Li, Q. Dong, J. Chen, H. Su, Y. Zhou, Q. Ai, Z. Ye,
  and Y. Liu. Llms-as-judges: a comprehensive              M. Mazeika, L. Phan, X. Yin, A. Zou, Z. Wang,
  survey on llm-based evaluation methods. arXiv             N. Mu, E. Sakhaee, N. Li, S. Basart, B. Li, et al.
  preprint arXiv:2412.05579, 2024.                          Harmbench: A standardized evaluation frame-
                                                            work for automated red teaming and robust re-
W. Li, D. Qiao, B. Wang, X. Wang, W. Yin, H. Shen,
                                                            fusal. arXiv preprint arXiv:2402.04249, 2024.
  B. Jin, and H. Zha. Multi-agent credit assign-
  ment with pretrained language models. In In-             G. E. Metcalf and J. H. Stock. Measuring the
  ternational Conference on Artificial Intelligence          macroeconomic impact of carbon taxes. In
  and Statistics, pages 1945–1953. PMLR, 2025.               AEA papers and Proceedings, volume 110, pages
                                                             101–106. American Economic Association 2014
H. Lightman, V. Kosaraju, Y. Burda, H. Ed-
                                                             Broadway, Suite 305, Nashville, TN 37203,
  wards, B. Baker, T. Lee, J. Leike, J. Schulman,
                                                             2020.
  I. Sutskever, and K. Cobbe. Let’s verify step by
  step. In International Conference on Learning            G. A. Montes and B. Goertzel. Distributed, de-
  Representations, volume 2024, pages 39578–                 centralized, and democratized artificial intel-
  39601, 2024.                                               ligence. Technological Forecasting and Social
A. Lior. Insuring ai: The role of insurance in               Change, 141:354–358, 2019.
  artificial intelligence regulation. Harv. JL &           P. Moreira Tomei. Machina economica, part i: Au-
  Tech., 35:467, 2021.                                        tonomous economic agents in capital markets,
C. List. Group agency and artificial intelligence.            2024.
  Philosophy & technology, 34(4):1213–1242,                S. R. Motwani, M. Baranchuk, M. Strohmeier,
  2021.                                                      V. Bolina, P. H. S. Torr, L. Hammond, and
C. List and P. Pettit. Group agency: The possibility,        C. Schroeder de Witt. Secret Collusion among
  design, and status of corporate agents. Oxford             AI Agents: Multi-Agent Deception via Steganog-
  University Press, 2011.                                    raphy. arXiv e-prints, art. arXiv:2402.07510,
                                                             Feb. 2024. doi: 10.48550/arXiv.2402.07510.
Z. Liu, X. Sun, and Z. Zheng. Enhancing llm safety
   via constrained direct preference optimization.         L. Mui, M. Mohtashemi, and A. Halberstadt. No-
   arXiv preprint arXiv:2403.02475, 2024.                     tions of reputation in multi-agents systems: a
                                                              review. In Proceedings of the first international
L. Luo, Y. Liu, R. Liu, S. Phatale, M. Guo, H. Lara,          joint conference on Autonomous agents and mul-
   Y. Li, L. Shu, Y. Zhu, L. Meng, et al. Improve             tiagent systems: part 1, pages 280–287, 2002.
   mathematical reasoning in language models by
   automated process supervision. arXiv preprint           K. Mukherjee and M. Kantarcioglu.      Llm-
   arXiv:2406.06592, 2024.                                   driven provenance forensics for threat in-
                                                             vestigation and detection. arXiv preprint
X. Ma, Y. Gong, P. He, H. Zhao, and N. Duan.                 arXiv:2508.21323, 2025.
  Query rewriting in retrieval-augmented large
  language models. In Proceedings of the 2023              T. N. Nguyen, C. McDonald, and C. Gonzalez.
  Conference on Empirical Methods in Natural Lan-            Credit assignment: Challenges and opportuni-
  guage Processing, pages 5303–5315, 2023.                   ties in developing human-like ai agents. arXiv
                                                             preprint arXiv:2307.08171, 2023.
S. Majumdar, B. Pendleton, and A. Gupta. Red
   teaming ai red teaming.     arXiv preprint              W. Nordhaus. Revisiting the social cost of carbon.
   arXiv:2507.05538, 2025.                                   Proceedings of the National Academy of Sciences,

                                                                                                            23

## Page 24

Distributional AGI Safety



  114(7):1518–1523, 2017. doi: 10.1073/pnas.               systems: a review. Artificial Intelligence Review,
  1609244114.                                              40(1):1–25, 2013.

C. Olah, N. Cammarata, L. Schubert, G. Goh,             L. Potin, R. Figueiredo, V. Labatut, and C. Larg-
  M. Petrov, and S. Carter. Zoom in: An intro-             eron. Pattern mining for anomaly detection
  duction to circuits. Distill, 5(3):e00024–001,           in graphs: Application to fraud in public pro-
  2020.                                                    curement. In ECML PKDD 2023, Lecture Notes
                                                           in Computer Science, 2023. doi: 10.1007/
C. Olsson, N. Elhage, N. Nanda, N. Joseph, N. Das-         978-3-031-43427-3_5.
   Sarma, T. Henighan, B. Mann, A. Askell, Y. Bai,
   A. Chen, T. Conerly, D. Drain, D. Ganguli, Y. Qin, S. Hu, Y. Lin, W. Chen, N. Ding, G. Cui,
   Z. Hatfield-Dodds, D. Hernandez, S. Johnston,        Z. Zeng, X. Zhou, Y. Huang, C. Xiao, et al. Tool
   A. Jones, J. Kernion, L. Lovitt, K. Ndousse,         learning with foundation models. ACM Com-
   D. Amodei, T. Brown, J. Clark, J. Kaplan, S. Mc-     puting Surveys, 57(4):1–40, 2024.
   Candlish, and C. Olah. In-context learning and
                                                     R. Rafailov, A. Sharma, E. Mitchell, C. D. Man-
   induction heads, 2022. URL https://arxiv.
                                                        ning, S. Ermon, and C. Finn. Direct preference
   org/abs/2209.11895.
                                                        optimization: Your language model is secretly
L. Orseau and S. Armstrong. Safely interruptible        a reward model. Advances in neural information
   agents. In Conference on Uncertainty in Artifi-      processing systems, 36:53728–53741, 2023.
   cial Intelligence. Association for Uncertainty in
                                                     D. Rai, Y. Zhou, S. Feng, A. Saparov, and Z. Yao.
   Artificial Intelligence, 2016.
                                                        A practical review of mechanistic interpretabil-
L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. Wain-        ity for transformer-based language models,
   wright, P. Mishkin, C. Zhang, S. Agarwal,            2025. URL https://arxiv.org/abs/2407.
   K. Slama, A. Ray, et al. Training language mod-      02646.
   els to follow instructions with human feedback.
                                                     I. D. Raji, P. Xu, C. Honigsberg, and D. Ho. Out-
   Advances in neural information processing sys-
                                                        sider oversight: Designing a third party audit
   tems, 35:27730–27744, 2022.
                                                        ecosystem for ai governance. In Proceedings of
A. D. Owen. Renewable energy: Externality costs         the 2022 AAAI/ACM Conference on AI, Ethics,
   as market barriers. Energy policy, 34(5):632–        and Society, pages 557–571, 2022.
   642, 2006.
                                                     O. Ram, Y. Levine, I. Dalmedigos, D. Muhlgay,
P. Paidy and K. Chaganti. Securing ai-driven apis:      A. Shashua, K. Leyton-Brown, and Y. Shoham.
   Authentication and abuse prevention. Interna-        In-context retrieval-augmented language mod-
   tional Journal of Emerging Research in Engineer-     els. Transactions of the Association for Compu-
   ing and Technology, 5(1):27–37, 2024.                tational Linguistics, 11:1316–1331, 2023.

D. Patel. What fully automated firms will look          R. Ranjan, S. Gupta, and S. N. Singh. Loka proto-
  like. Dwarkesh Podcast Blog, 2025.                      col: A decentralized framework for trustworthy
                                                          and ethical ai agent ecosystems. arXiv preprint
M. Phuong, M. Aitchison, E. Catt, S. Cogan,               arXiv:2504.10915, 2025.
 A. Kaskasoli, V. Krakovna, D. Lindner, M. Rahtz,
 Y. Assael, S. Hodkinson, et al. Evaluating fron-       S. Rasal and E. J. Hauer. Navigating complexity:
 tier models for dangerous capabilities. arXiv             Orchestrated problem solving with multi-agent
 preprint arXiv:2403.13793, 2024.                          llms, 2024.

A. C. Pigou. The Economics of Welfare. Macmillan,       D. Rein, B. L. Hou, A. C. Stickland, J. Petty, R. Y.
  London, 1920.                                           Pang, J. Dirani, J. Michael, and S. R. Bow-
                                                          man. Gpqa: A graduate-level google-proof q&a
I. Pinyol and J. Sabater-Mir. Computational trust         benchmark. In First Conference on Language
   and reputation models for open multi-agent             Modeling, 2024.

                                                                                                          24

## Page 25

Distributional AGI Safety



Q. Ren, S. Xie, L. Wei, Z. Yin, J. Yan, L. Ma, and         J. Miller, E. J. Michaud, S. Casper, M. Tegmark,
  J. Shao. When autonomy goes rogue: Preparing             W. Saunders, D. Bau, E. Todd, A. Geiger,
  for risks of multi-agent collusion in social sys-        M. Geva, J. Hoogland, D. Murfet, and T. Mc-
  tems. arXiv preprint arXiv:2507.14660, 2025.             Grath. Open problems in mechanistic inter-
                                                           pretability, 2025. URL https://arxiv.org/
A. Robey, E. Wong, H. Hassani, and G. J. Pappas.           abs/2501.16496.
  Smoothllm: Defending large language mod-
  els against jailbreaking attacks. arXiv preprint      R. Sharma. Governance and oversight of ai sys-
  arXiv:2310.03684, 2023.                                 tems. In AI and the Boardroom: Insights into
                                                          Governance, Strategy, and the Responsible Adop-
J. Ruan, Y. Chen, B. Zhang, Z. Xu, T. Bao, H. Mao,        tion of AI, pages 353–370. Springer, 2024.
   Z. Li, X. Zeng, R. Zhao, et al. Tptu: Task plan-
   ning and tool usage of large language model-         M. Sharp, O. Bilgin, I. Gabriel, and L. Ham-
   based ai agents. In NeurIPS 2023 Foundation           mond. Agentic inequality, 2026. URL https:
   Models for Decision Making Workshop, 2023.            //arxiv.org/abs/2510.16853.

S. Sabour, J. M. Liu, S. Liu, C. Z. Yao, S. Cui,        Y. Shavit, S. Agarwal, M. Brundage, S. Adler,
  X. Zhang, W. Zhang, Y. Cao, A. Bhat, J. Guan,           C. O’Keefe, R. Campbell, T. Lee, P. Mishkin,
  et al. Human decision-making is suscepti-               T. Eloundou, A. Hickey, et al. Practices for
  ble to ai-driven manipulation. arXiv preprint           governing agentic ai systems. Research Paper,
  arXiv:2502.07663, 2025.                                 OpenAI, 2023.

A. Sandmo. Optimal taxation in the presence of          B. Shneiderman. The dangers of faulty, biased,
  externalities. The Swedish Journal of Economics,        or malicious algorithms requires independent
  77(1):86–98, 1975. doi: 10.2307/3439329.                oversight. Proceedings of the National Academy
                                                          of Sciences, 113(48):13538–13540, 2016.
R. Scholefield, S. Martin, and O. Barten. Inter-
  national agreements on ai safety: Review and          I. M. Sifat and A. Mohamad. Circuit breakers as
  recommendations for a conditional ai safety              market stability levers: A survey of research,
  treaty, 2025.                                            praxis, and challenges. International Journal of
                                                           Finance & Economics, 24(3):1130–1169, 2019.
R. Shah, A. Irpan, A. M. Turner, A. Wang,
                                                        H. A. Simon. The architecture of complexity. In
  A. Conmy, D. Lindner, J. Brown-Cohen, L. Ho,
                                                          The Roots of Logistics, pages 335–361. Springer,
  N. Nanda, R. A. Popa, R. Jain, R. Greig, S. Al-
                                                          1962.
  banie, S. Emmons, S. Farquhar, S. Krier, S. Ra-
  jamanoharan, S. Bridgers, T. Ijitoye, T. Everitt,     A. Singh, A. Ehtesham, M. Lambe, J. J. Gro-
  V. Krakovna, V. Varma, V. Mikulik, Z. Kenton,           gan, A. Singh, S. Kumar, L. Muscariello,
  D. Orr, S. Legg, N. Goodman, A. Dafoe, F. Flynn,        V. Pandey, G. Sauvage De Saint Marc, P. Chari,
  and A. Dragan. An approach to technical agi             and R. Raskar. Evolution of AI Agent Reg-
  safety and security, 2025.                              istry Solutions: Centralized, Enterprise, and
                                                          Distributed Approaches. arXiv e-prints, art.
Z. Shao, Y. Gong, Y. Shen, M. Huang,
                                                          arXiv:2508.03095, Aug. 2025. doi: 10.48550/
  N. Duan, and W. Chen. Enhancing retrieval-
                                                          arXiv.2508.03095.
  augmented large language models with itera-
  tive retrieval-generation synergy. arXiv preprint     R. T. Snodgrass, S. S. Yao, and C. Collberg. Tam-
  arXiv:2305.15294, 2023.                                 per detection in audit logs. In Proceedings of the
                                                          Thirtieth international conference on Very large
L. Sharkey, B. Chughtai, J. Batson, J. Lind-              data bases-Volume 30, pages 504–515, 2004.
  sey, J. Wu, L. Bushnaq, N. Goldowsky-Dill,
  S. Heimersheim, A. Ortega, J. Bloom, S. Bider-        N. Stiennon, L. Ouyang, J. Wu, D. Ziegler, R. Lowe,
  man, A. Garriga-Alonso, A. Conmy, N. Nanda,             C. Voss, A. Radford, D. Amodei, and P. F. Chris-
  J. Rumbelow, M. Wattenberg, N. Schoots,                 tiano. Learning to summarize with human feed-

                                                                                                         25

## Page 26

Distributional AGI Safety



  back. Advances in neural information processing        C. L. Wang, T. Singhal, A. Kelkar, and J. Tuo.
  systems, 33:3008–3021, 2020.                             Mi9–agent intelligence protocol: Runtime gov-
                                                           ernance for agentic ai systems. arXiv e-prints,
J. E. Stiglitz. Markets, market failures, and devel-
                                                           pages arXiv–2508, 2025a.
   opment. The American economic review, 79(2):
   197–203, 1989.                                        J. Wang, J. Wang, B. Athiwaratkun, C. Zhang,
J. Su, Y. Xia, Q. Lan, X. Song, Y. Jingsong, L. He,         and J. Y. Zou. Mixture-of-agents enhances
   and T. Shi. Difficulty-aware agent orchestration         large language model capabilities. In Y. Yue,
   in llm-powered workflows. arXiv e-prints, pages          A. Garg, N. Peng, F. Sha, and R. Yu, editors,
   arXiv–2509, 2025.                                        International Conference on Learning Represen-
                                                            tations, volume 2025, pages 33944–33963,
K. Tallam. From autonomous agents to inte-                  2025b. URL https://proceedings.iclr.
  grated systems, a new paradigm: Orches-                   cc/paper_files/paper/2025/file/
  trated distributed intelligence. arXiv preprint           5434be94e82c54327bb9dcaf7fca52b6-Paper-Confer
  arXiv:2503.13754, 2025.                                   pdf.
M. Tegmark and S. Omohundro. Provably safe
                                                         X. Wang, C. Li, Z. Wang, F. Bai, H. Luo, J. Zhang,
 systems: the only path to controllable agi. arXiv
                                                           N. Jojic, E. Xing, and Z. Hu. Promptagent:
 preprint arXiv:2309.01933, 2023.
                                                           Strategic planning with language models en-
A. Templeton. Scaling monosemanticity: Extract-            ables expert-level prompt optimization. In In-
  ing interpretable features from claude 3 sonnet.         ternational Conference on Learning Representa-
  Anthropic, 2024.                                         tions, volume 2024, pages 23967–24001, 2024.

J. Tobin. A proposal for international monetary          X. Wang, D. Wu, Z. Ji, Z. Li, P. Ma, S. Wang, Y. Li,
   reform. Eastern economic journal, 4(3/4):153–           Y. Liu, N. Liu, and J. Rahmel. Selfdefend: Llms
   159, 1978.                                              can defend themselves against jailbreaking in
                                                           a practical manner. In USENIX Security Sympo-
N. Tomasev, M. Franklin, J. Z. Leibo, J. Jacobs,
                                                           sium, 2025c.
  W. A. Cunningham, I. Gabriel, and S. Osin-
  dero. Virtual agent economies. arXiv preprint
                                                         A. R. Wasil, T. Reed, J. W. Miller, and P. Barnett.
  arXiv:2509.10147, 2025.
                                                           Verification methods for international ai agree-
P. M. Tomei, R. Jain, and M. Franklin. Ai                  ments. arXiv preprint arXiv:2408.16074, 2024.
  governance through markets. arXiv preprint
  arXiv:2501.17755, 2025.                                A. Wei, N. Haghtalab, and J. Steinhardt. Jail-
                                                           broken: How does LLM safety training fail?
K.-T. Tran, D. Dao, M.-D. Nguyen, Q.-V. Pham,              arXiv preprint arXiv:2307.02483, 2023. doi:
  B. O’Sullivan, and H. D. Nguyen. Multi-agent             10.48550/arXiv.2307.02483.
  collaboration mechanisms: A survey of llms,
  2025.                                                  M. L. Weitzman. Prices vs. quantities. The Review
                                                          of Economic Studies, 41(4):477–491, 1974. doi:
A. M. Turner.     On avoiding power-seeking
                                                          10.2307/2296698.
  by artificial intelligence. arXiv preprint
  arXiv:2206.11831, 2022.                                X. Wen, J. Lou, X. Lu, J. Yang, Y. Liu, Y. Lu,
H. Von Foerster. Objects: tokens for (eigen-) be-          D. Zhang, and X. Yu. Scalable oversight for su-
  haviors. In ASC Cybernetics Forum, volume 8,             perhuman ai via recursive self-critiquing. arXiv
  pages 91–96, 1976.                                       preprint arXiv:2502.04675, 2025.

J. Wachs and J. Kertész. A network approach              C. H. Wu, R. Shah, J. Y. Koh, R. Salakhutdinov,
   to cartel detection in public auction markets.          D. Fried, and A. Raghunathan. Dissecting ad-
   Scientific Reports, 9(10818), 2019. doi: 10.            versarial robustness of multimodal lm agents.
   1038/s41598-019-47198-1.                                arXiv preprint arXiv:2406.12814, 2024.

                                                                                                          26

## Page 27

Distributional AGI Safety



Y. Xiong, J. Wang, B. Li, Y. Zhu, and Y. Zhao.
  Self-organizing agent network for llm-based
  workflow automation, 2025.

Y. Yang, H. Chai, S. Shao, Y. Song, S. Qi, R. Rui,
   and W. Zhang. Agentnet: Decentralized evolu-
   tionary coordination for llm-based multi-agent
   systems. Advances in Neural Information Pro-
   cessing Systems, 38:107309–107336, 2026.

K. S. Yow, N. Liao, S. Luo, and R. Cheng. Machine
  learning for subgraph extraction: Methods, ap-
  plications and challenges. Proceedings of the
  VLDB Endowment, 16(12):3864–3867, 2023.

W. Yuan, R. Y. Pang, K. Cho, X. Li, S. Sukhbaatar,
 J. Xu, and J. Weston. Self-rewarding language
  models. arXiv preprint arXiv:2401.10020,
 2024.

J. Zhan, W. Zhang, Z. Zhang, H. Xue, Y. Zhang,
   and Y. Wu. Portcullis: A scalable and verifiable
   privacy gateway for third-party llm inference.
   In Proceedings of the AAAI Conference on Artifi-
   cial Intelligence, volume 39, pages 1022–1030,
   2025.

J. Zhang, Y. Fan, K. Cai, X. Sun, and K. Wang.
   Osc: Cognitive orchestration through dynamic
   knowledge alignment in multi-agent llm collab-
   oration, 2025.

D. M. Ziegler, N. Stiennon, J. Wu, T. B. Brown,
  A. Radford, D. Amodei, P. Christiano, and G. Irv-
  ing. Fine-tuning language models from human
  preferences. arXiv preprint arXiv:1909.08593,
  2019.

A. Zou, L. Phan, J. Wang, D. Duenas, M. Lin,
  M. Andriushchenko, R. Wang, Z. Kolter,
  M. Fredrikson, and D. Hendrycks. Improving
  alignment and robustness with circuit breakers,
  2024.




                                                                      27
