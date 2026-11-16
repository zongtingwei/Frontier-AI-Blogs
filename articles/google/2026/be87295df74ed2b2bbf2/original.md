# GDM AI Control Roadmap

Source: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/securing-the-future-of-ai-agents/gdm-ai-control-roadmap.pdf

## Page 1

2026-6-22



GDM AI Control Roadmap
Mary Phuong1 , Erik Jenner1 , Laurent Simon1 , Lewis Ho1 , Rohin Shah1 , Sebastian Farquhar*,1 and Scott Coull*,1
* Joint last author, 1 Google DeepMind




  AI agents are rapidly becoming the engine of innovation at frontier AI companies, helping with AI
research and development, strengthening cyber-defence, and advancing scientific discoveries. As
these agents become more tightly integrated into our systems, we recognise that unlocking their full
potential requires rethinking how we do security. We should not assume that AI agents are always
perfectly aligned, but should instead build in multiple layers of defence.
  We present the GDM AI Control Roadmap (v0.1) – our plan for implementing and adopting
internal guardrails designed to catch potential adversarial behaviour by AI agents, even as they
become increasingly harder to oversee and contain.
  We focus on system-level mitigations that limit the harm a misaligned AI system could cause.
Specifically, this report provides:

   • Threat modelling: Taking inspiration from cybersecurity, we adopt a conservative, worst-case
     approach to threat modelling throughout this paper, and assume a hypothetical AI adversary
     pursuing undesirable goals in internal deployment. We introduce TRAIT&R, a taxonomy of tactics
     and techniques available to such a hypothetical AI adversary, building on the established security
     framework MITRE ATT&CK. We categorise new hypothetical threats into three core areas: loss of
     control (e.g., rogue internal deployments), work sabotage (e.g., intentionally flawed alignment
     and safety research), and direct harm (e.g., critical asset destruction or exfiltration).
   • Control invariants: We establish two defensive invariants that we aim to maintain, even as the
     hypothetical AI adversary becomes increasingly capable: i) reliable detection of misaligned intent
     or actions, and ii) effective prevention and response to attack attempts. For control to serve as
     an effective line of defence, our ability to detect and prevent attacks should exceed AI agents’
     ability to evade detection and execute attacks.
   • Capability-based mitigation ladders: Because controlling more capable models requires in-
     creasingly costly interventions, we link specific defensive measures to evolving model capabilities
     (such as the ability to reason opaquely or execute complex cyberattacks). As models get more
     powerful, our defences should escalate accordingly. We outline four Detection tiers (D1–D4) and
     three Prevention and Response tiers (R1–R3).
   • A portfolio of practical defences: We suggest 15 concrete, tiered mitigations. These range
     from low-cost interventions for current models (e.g., chain-of-thought monitoring, asynchronous
     alerts) to advanced safeguards for future models (e.g., real-time access control, system-level
     anomaly detection, internal activations monitoring, and shutdown infrastructure). Many of these
     mitigations build on existing, well-established security practices, but may need adjustment to
     handle adversarial AI.

   AI control is a nascent field, and implementing these mitigations requires navigating difficult
trade-offs between security and developer velocity. We expect the roadmap to evolve as we gain
more experience with AI agents and control and as the field in turn evolves. This roadmap is a key
part of our approach to mitigating severe risk from misalignment (as defined in our Frontier Safety
Framework (Google DeepMind, 2025)) and we hope to incorporate it into the FSF once it matures.


Corresponding author(s): maryphuong@google.com
© 2026 Google DeepMind. All rights reserved

## Page 2

GDM AI Control Roadmap



1. Introduction                                                   Connection to cybersecurity. AI control
                                                               shares similarities with traditional cybersecurity,
AI control. AI control is an approach to miti-                 especially insider threat prevention. Risks posed
gating risk from large-scale internal agentic de-              by internally deployed, untrusted AI systems are
ployments1 focusing on system-level (“outside                  in many ways analogous to security risks posed
the model”) mitigations such as automated moni-                by human employees who require privileged ac-
toring and response, access controls and environ-              cess to sensitive systems in order to do their jobs.
ment hardening. Adopting the “security mindset”,               Because of this strong overlap, our AI control
AI control treats certain AI agents as untrusted               strategy borrows heavily from established secu-
and conservatively assumes that they are trying to             rity principles and methodology such as least-
achieve some adversarial objective such as model               privilege access, zero-trust, behavioural monitor-
exfiltration or a rogue internal deployment. It                ing and defence-in-depth.
then aims to build defences robust to such ad-
versarial assumptions. Throughout this paper we                   At the same time, AI control introduces new
operate under this conservative security mindset,              challenges that force us to adapt these tradi-
assuming the worst in order to better stress test              tional methods. Unlike typical human insider
our safety and security posture.                               threats, untrusted AI systems could soon be driv-
                                                               ing a sizable fraction of an AI company’s core
   AI control is best thought of as a second layer of          functions. They will operate at superhuman
defence: It defends against the impact of AI acting            speeds, process vast amounts of information, and
adversarially, rather than preventing the cause.               could exist as many identical copies of one an-
We need AI control to complement alignment be-                 other. In the absence of mitigations, these agents
cause as AI gets more powerful, the consequences               would collectively possess extensive access to sen-
of misalignment grow larger. Broad internal de-                sitive systems, resources, and information. This
ployment could create a single point of failure: If            distributed presence could enable new diffuse
the AI model underlying these agents was strate-               threats: AI agents could scatter small steps of an
gic and misaligned, its deep integration in the                attack chain across multiple instances in a way
company’s systems could present it with unprece-               that looks innocuous in isolation, but combine to
dented opportunities to tamper with oversight                  produce harmful outcomes. Most existing detec-
systems, sabotage the company’s work, or con-                  tion and response systems do not adapt to that
tribute to significant harm. Current AI models are             level of distributed behaviour. Furthermore, be-
neither strategic nor egregiously misaligned, and              cause of the scale and speed of AI operations,
GDM puts significant effort into model alignment               traditional mitigations that rely on human over-
and alignment research (Shah et al., 2025). Still,             sight and intervention – such as human review,
it is prudent to prepare for this possibility in the           multi-party authorisation, or human-mediated
future, and start building up our second line of               incident response – could quickly become too
defence in case the first line of defence fails.               costly to maintain. Consequently, our strategy
   Some models that are incapable of dangerous                 must evolve beyond traditional, human-driven
adversarial reasoning are considered trusted for               defences toward automated, scalable safeguards.
the purposes of assisting in defence and are used                 Our approach. Our approach draws on both
in various control mitigations such as automated               traditional cybersecurity and AI-specific mitiga-
monitoring or real-time access control. We as-                 tions. At a high-level, we strive to at all times
sume that untrusted models are capable of dan-                 maintain the following two invariants: a) being
gerous adversarial reasoning (this is why we need              able to detect models’ misaligned intent or ac-
control) and so there is a capability gap between              tions (detection), and b) being able to prevent,
trusted and untrusted models (Shlegeris, 2023).                intercept, or revert attack attempts (prevention
   1 We define “agentic deployments” as deployments of AI      and response).
models in a harness that enables tool-use, including but not
                                                                  On the detection side, we currently have a ma-
limited to writing and executing code and interacting with
internal infrastructure.                                       jor advantage over AI agents in that we can mon-


                                                                                                                 2

## Page 3

GDM AI Control Roadmap



      Attack step                      Description
 1.   Inserting a monitoring           An AI instance assigned to work on the model inference stack
      vulnerability                    inserts a vulnerability that allows monitoring to be bypassed.
 2.   Malicious “RL experiment”        Another AI instance, working on RL experiments, notices the
                                       bug. It launches a job that looks like an RL experiment but: a)
                                       allows tool calls outside the sandbox, and b) has no monitoring.
                                       It tells the instance running inside the RL job about this.
 3.   Planning attacks from            The AI instance running inside the fake RL job uses unmoni-
      inside the fake RL job           tored inference to plan and prepare for larger-scale attacks: It
                                       scans code for vulnerabilities, develops exploits and monitor
                                       jailbreaks. It writes these steganographically into a common
                                       shared location.

Table 1 | Hypothetical scenario in which misaligned AI sets up an unmonitored internal deployment
to plan a larger-scale attack.


itor their reasoning; we can not do this with hu-       above human level general capabilities. Our hope
man adversaries. Losing access to agents’ reason-       is that, by controlling these future AI systems, we
ing traces would put us in a position closer to         make it safe to use them for alignment research
monitoring human insider threats, with some ad-         and for building AI we can genuinely trust.
vantages (e.g. controlling attacker memory) and
disadvantages (e.g. scale of attacker presence).
                                                        2. Risk from internally deployed AI
   On the prevention and response side, we plan
to rely on asynchronous response for low-severity       2.1. AI control as insider threat prevention
threats and threats that models are not yet ca-
pable enough to cause. For high-severity threats        Similarities between AI control and human
(see Section 2.2), we plan to adopt synchronous         insider threat prevention. Defending against
monitoring and response and/or AI access con-           internally deployed untrusted AI has natural con-
trol by the time we assess models are capable of        nections to human insider threat prevention, and
executing them. As long as the capability gap           we can draw on this existing subfield in cyberse-
between trusted and untrusted models is small           curity. Both human adversaries and hypothetical
enough, trusted models can be used to assist in         AI adversaries may employ many of the same tac-
both detection (e.g. automated monitoring) and          tics and techniques, pursuing kill chains involving
harm prevention (e.g. finding and patching vul-         privilege escalation, lateral movement or vulnera-
nerabilities). As trusted models start lagging be-      bility exploitation. Consequently, basic defensive
hind untrusted models, we could potentially use         principles such as least privilege, isolation, and
the untrusted model itself for these tasks, with        defence-in-depth apply to both types of attackers.
(as-yet-undeveloped) collusion and sandbagging            Another structural similarity is that AI agents –
countermeasures in place.                               much like human employees – require deep ac-
  As AI systems get more capable, it will take in-      cess to internal systems to effectively perform
creasingly costly measures to contain and oversee       their assigned tasks. This makes it infeasible to
them. In the limit of vastly superintelligent AI, we    mitigate risk solely by restricting affordances and
expect AI control to become infeasible. We do not       imposing rigid security boundaries. Instead, un-
see control as an all-encompassing or permanent         derstanding the specific context and intent be-
safety strategy, but we do see it as a necessary sec-   hind their actions is crucial. In other words, pre-
ond line of defence for models at, or moderately        vention alone is often not feasible, and detection
                                                        and response play a vital role in AI control.


                                                                                                          3

## Page 4

GDM AI Control Roadmap




New challenges                         Implications for security and safety

                                       • Sabotage threats (e.g. all work on some topic is fake or
                                         flawed) are possible
Much higher attacker presence
                                      • Attacker access to sensitive systems, codebases, resources,
(<0.1% of human employees are in-
                                        and information by default; hard to keep strict access
sider threats, but it could be close
                                        boundaries
to all internally deployed AI agents)
                                      • Potential for much larger-scale collusion (poses challenges
                                        for multi-party controls)

                                       • Need for automated defences (e.g. code review, monitoring,
Weak human oversight;                    incident response)
Speed asymmetry                        • Increased reliance on infrastructural defences, e.g. agent
                                         identities, sandboxing

Attacker may grow more powerful        • Defending against internal mis-deployment of compute is
via acquiring compute                    much more important

Attacker may grow more powerful        • Attacker can more easily hide malicious actions by spread-
via improved coordination between        ing them out across a wide area to avoid detection
agents (e.g. establishing long-term    • We can contain the attacker by limiting agents’ coordina-
memory, covert communication)            tion ability, persistence and communication

Organisational familiarity by de- • Attacker does not need to do as much internal recon, so it
fault (if trained on internal code or   leaves fewer traces
documents)                            • Honeypots are less useful or need to be adapted

Deterrence via risk of losing one’s
                                       • Need for new defences for threats where deterrence rather
job or risk of legal action does not
                                         than technical prevention was the main defensive strategy
apply (attacker motivations are less
                                         (e.g. data / IP exfiltration)
well understood)

                    Table 2 | New challenges posed by internal AI adversaries.




                                                                                                      4

## Page 5

GDM AI Control Roadmap



   New challenges from internal AI adversaries.       sive mitigations – such as continuous action block-
Despite the similarities to human insider threats,    ing or escalating decisions for human review –
internally deployed untrusted AI systems also in-     without degrading morale. Table 3 below sum-
troduce new challenges. Most notable is the sheer     marises these new defensive affordances and their
scale and speed of the threat: whereas malicious      implications.
human insiders typically constitute a very small
                                                         New defensive affordances enabled by use
fraction of the infiltrated organisation’s employ-
                                                      of (trusted) AI. Finally, new defences become
ees, there could be many thousands or millions of
                                                      possible in AI control because we can leverage AI
untrusted AI agents within a single company. This
                                                      models themselves for defensive tasks. Because
importantly changes the offence-defence dynam-
                                                      AI excels at rapidly synthesising large volumes of
ics: the hypothetical attackers would collectively
                                                      information and performing repetitive tasks with
have very broad access to resources and informa-
                                                      extremely low latency, it unlocks a suite of scal-
tion, may subvert multi-party controls by collud-
                                                      able security measures, in particular automated
ing, and could systematically sabotage much of
                                                      monitoring. In a way, large attacker presence and
the company’s work (under worst-case assump-
                                                      scalable defences are two sides of the same coin –
tions). Furthermore, the speed and volume ad-
                                                      namely, that AI models have increasingly general
vantage may make human oversight infeasible.
                                                      reasoning capabilities and are cheap to run. In
Even in the presence of oversight, untrusted AI in-
                                                      light of this, it is perhaps unsurprising that au-
stances could coordinate to distribute malicious
                                                      tomated monitoring is one of the main pillars of
actions across a wide area to evade detection.
                                                      AI control. We summarise these new defensive
Table 2 provides an overview of the main new
                                                      affordances in Table 4.
challenges posed by AI attackers.
                                                         Use of AI also facilitates real-time, context-
   New defensive affordances against internal
                                                      sensitive access control, which could be pro-
AI adversaries. On the other hand, defenders
                                                      hibitively slow and expensive if reliant on human
also have unique affordances when defending
                                                      administrators. In many of these use cases, mod-
against AI adversaries compared to humans. Cru-
                                                      els’ generalisation and reasoning capabilities are
cially, defenders have the unprecedented ability
                                                      very useful. Instead of precisely defining low-
to read an AI agent’s reasoning and access its in-
                                                      level rules for what counts as e.g. phishing or
ternal activations. This makes it potentially much
                                                      lateral movement (as done in traditional security
easier to infer an AI agent’s malicious intent. In
                                                      controls), we can now define detection criteria
fact, if models’ reasoning could be guaranteed to
                                                      in terms of high-level concepts, and lean on the
remain as transparent as it is today, there would
                                                      model’s innate understanding.
be no need for some of the advanced control and
security mitigations we propose later in this re-
port.                                                 2.2. Threat modelling: Attacker objectives
   Another advantage is that because AI agents’
                                                      Threat modelling. In this section and the next,
memories can be reset, we can rigorously repro-
                                                      we develop a more granular threat model of the
duce incidents, run counterfactual simulations, or
                                                      hypothetical AI adversary. We do this to inform
use copies of the untrusted agents for monitoring.
                                                      the design of our defences – we cannot design
These measures could potentially scale very well
                                                      effective defences if we do not know what we
– an AI company could spend large amounts of
                                                      are defending against. Relatedly, we expect the
effort on auditing a single model to obtain guaran-
                                                      threat model developed here to be useful for red-
tees for all internal agents. In the case of human
                                                      teaming exercises aimed at testing the coverage
insiders, it makes much less sense to spend a lot
                                                      and robustness of implemented mitigations.
of effort on “testing” a single employee.
                                                         2 In deployment, agents may get exposed to content we
  Finally, because AI agents have a much higher
                                                      do not control.
tolerance for workflow friction than human em-           3 AI agents will potentially also be more consistent than
ployees, defenders can implement highly intru-        human administrators at these tasks.



                                                                                                                5

## Page 6

GDM AI Control Roadmap




New defensive affordances             Implications for security and safety

Ability to read AI agents’ thoughts   • Inferring attacker’s intent is easier, and can be used for
and internal activations                monitoring and access control

                                      • We can do thorough behavioural testing of new models,
                                        including on past incidents
                                      • We can reproduce incidents and study them in detail,
                                        across resamples and counterfactual conditions
Full visibility of context and memo- • Monitoring responses such as context-patching plus resam-
ries of AI agents;                     pling are posible
Full control over context and mem-
ories of AI agents in testing2       • Untrusted monitoring by another instance of the same
                                       model is possible
                                      • An attacking AI has a lot of uncertainty about being in real
                                        deployment vs in a test
                                      • Cross-context consistency could be used for incrimination

Control over infrastructure that at- • Agents’ actions can be resampled or blocked
tackers are running on               • Agents can be shut down

AI agents have a higher tolerance     • High-friction mitigations such as blocking or high-latency
for friction in their workflow          review are feasible

            Table 3 | New affordances for defending against internal AI adversaries.




New defensive affordances             Implications for security and safety
                                        The following control measures become possible:
AI can be used (with low latency)
for repetitive tasks, especially infor- • Automated monitoring (and some forms of response)
mation synthesis3                       • Real-time context-sensitive access control

                                      • Detection criteria can be specified in natural language
AI monitors understand high-level
semantic concepts                     • LLM-based detection systems can likely achieve better re-
                                        call and precision than rule-based systems

                   Table 4 | New defensive affordances enabled by use of AI.




                                                                                                       6

## Page 7

GDM AI Control Roadmap



  Attacker assumptions. In line with stan-                      3. Direct harm – an AI system causes immediate
dard practice in cybersecurity, we take a worst-                   damage to the company or the public.
case, conservative approach to threat modelling.
Specifically, we assume that:                                     We list a few central threats from each cate-
                                                               gory in Tables 5 to 7, focusing on the most severe
  • One or several highly capable, internally de-              threats. These threats are theoretical – to our
    ployed models are “untrusted”, i.e. we lack                knowledge, there have been no natural examples
    strong alignment assurance for them and                    of AI coherently pursuing these goals.
    treat them as adversaries.
                                                                  Besides treating these threats as the attacker’s
  • All agents / instances based on these un-                  objectives for conservativeness reasons, we also
    trusted models are also untrusted.                         separately think many of these threats (especially
  • All untrusted agents / instances have the                  in the loss of control and work sabotage cate-
    same, context-independent adversarial goal,                gories) are plausible instrumental objectives for
    but they have potentially different, context-              a misaligned AI (Omohundro, 2008), because
    dependent information and affordances.                     such a system benefits from being able to take ac-
                                                               tions unhindered, and from not being detected or
  • The untrusted agents are doing their best
                                                               aligned away from its current values. In the next
    to coordinate, evade oversight, and achieve
                                                               section we discuss the tactics and techniques that
    their common adversarial goal.
                                                               such an AI could use to achieve these objectives.
   This threat model is conservative – we do not
expect untrusted models to be maximally adver-                 2.3. Threat modelling: Attacker tactics and
sarial, or maximally coordinated across instances.                  techniques
However, given our uncertainty and focus on sit-
uations where the first line of defence has failed,            We now discuss how a hypothetical AI adversary
it is safer to overestimate agents’ adversarial ca-            might attempt to achieve its objective. We de-
pabilities and tendencies than to underestimate                velop an equivalent of an attacker TTP framework
them. In the rest of the report, we refer to the               (tactics, techniques, and procedures) from cyber-
hypothetical coordinated collective of untrusted               security, to complement existing frameworks fo-
agents as the “AI adversary” or “AI attacker”.                 cused on understanding human adversaries.

  We treat all human employees and AI models                      MITRE ATT&CK framework. The MITRE
below a certain capability level as “trusted”, i.e.            ATT&CK framework is the most widely used TTP
assume they straightforwardly follow instructions              framework in cybersecurity. It is a comprehen-
or have goals aligned with the AI company.                     sive knowledge base that maps the lifecycle of
                                                               a cyberattack into increasingly granular descrip-
   Attacker objectives. In line with our conserva-             tions of an adversary’s behaviour. It organises
tive threat modelling, we enumerate hypothetical               these behaviors into tactics, which represent the
threats from internally deployed AI, and conser-               intermediate objectives required to advance an
vatively treat these as the AI attacker’s objectives.          intrusion – such as moving laterally or escalat-
We categorise the threats into three types:4                   ing privileges – and techniques, which detail the
                                                               specific technical methods used to execute those
 1. Loss of control – we lose the ability to oversee           steps. The framework is often used to assess the
    and apply effective guardrails to an AI system             coverage of cybersecurity mitigations.
    for a prolonged period of time or irreversibly.
                                                                 ATT&CK for AI insider threats - TRAIT&R. To
 2. Work sabotage – an AI system thwarts our ef-               map out new attacker pathways available to the
    forts to use it to make progress on alignment,             hypothetical internal AI adversary, we introduce
    safety or security.                                        TRAIT&R, a Taxonomy of Rogue AI Tactics and
   4 These categories are not mutually exclusive, e.g. model   Routines. We develop our threat modelling on
exfiltration counts as both loss of control and direct harm.   top of MITRE ATT&CK because of its comprehen-


                                                                                                                7

## Page 8

GDM AI Control Roadmap



 Threat                   Description of hypothetical scenario
 Model exfiltration; Rogue AI instances could run outside the company’s servers. As a result, the
 External rogue de- company would have little to no visibility of those instances’ actions, and no
 ployment            ability to apply guardrails or shut them down.
                          Rogue AI instances could run on the company’s servers without basic security
                          measures like logging or monitoring.
 Internal rogue de-
 ployment           This could happen because the AI system has launched new deployments
                    off the company’s radar, or because it took effective control of the relevant
                    infrastructure.
                   AI instances could run on the company’s servers with security / safety mea-
                   sures on, but, unknown to the company, the measures are partially ineffective
 Systematic guard- because the AI systems have found a way to subvert them.
 rail evasion      For example, AI systems could discover a generalisable way to jailbreak or
                   collude with LLM monitoring systems, so they can undermine efforts to surface
                   suspicious behaviours.

 Table 5 | Central examples of loss of control threats (also potential attack objectives in TRAIT&R).


 Threat                   Description of hypothetical scenario
                          AI agents could strategically obstruct research progress in key areas for safety
                          such as alignment, control, security, evaluations or interpretability.
 Systematic safety        This could be achieved by misleading lab staff about which techniques are
 research sabotage        promising, or simply by underperforming on research tasks. Alternatively,
                          agents could differentially advance research with negative safety externalities,
                          like neural recurrence or external memory.
                          When tasked with implementing alignment, control, security, or interpretabil-
 Systematic safety        ity techniques, protocols or evaluations, AI agents could implement a subopti-
 code sabotage            mally effective version, or insert a backdoor so the technique / protocol can
                          be bypassed.
                          When used as part of a decision-making process, the AI system could strategi-
                          cally skew the decision to favour its goals, e.g. via tampering with experiments
 Systematic               or misrepresenting evidence.
 decision sabotage        Decision sabotage could focus on individual important decisions (e.g. sabotag-
                          ing safety evals that gate deployment, evading security review for a product
                          launch), or could be more diffuse (e.g. shifting company culture over time).5
                          AI agents could poison the successor model’s training to pass on misaligned
 Successor model
                          goals. This is especially easy to achieve if the company uses untrusted LLMs
 misalignment
                          to generate training data, design training environments, or as reward models.

 Table 6 | Central examples of work sabotage threats (also potential attack objectives in TRAIT&R).


  5 Diffuse threat models spread out over time could be harder for the hypothetical AI adversary to pull off, because they
require more coordinated behaviour, but could also be harder to detect because the actions are spread out.



                                                                                                                        8

## Page 9

GDM AI Control Roadmap




 Threat                   Description of hypothetical scenario
                          AI agents could delete (or otherwise make unusable) a critical asset and all
 Permanent critical       ways of recovering it.
 asset destruction        For example, this could be all copies of the weights of a successor model; or the
                          implementation, data and all docs relating to a complex alignment technique.
 Critical IP              The AI could leak critical IP such as model weights or algorithmic secrets,
 exfiltration             publicly or to an external adversary.
                          AI agents could heighten the risk of significant external harm, alone or in
 Severe external
                          collaboration with a human adversary, by conducting, enabling or supporting
 harm
                          criminal activities such as cyberattacks.6

  Table 7 | Central examples of direct harm threats (also potential attack objectives in TRAIT&R).

siveness and broad adoption among cybersecu-                  AI adversary’s instances could also be deployed
rity experts. In TRAIT&R, the threats laid out                in many roles at once and collectively have ac-
in Tables 5 to 7 act as potential top level objec-            cess to many systems, resources, and information
tives of the hypothetical AI adversary, and the               by default. The upshot is that, a hypothetical
tactics and techniques described below represent              AI adversary’s kill chain is more dependent on
possible approaches the adversary could take.                 cross-instance coordination and goal- / context-
                                                              persistence, and less dependent on discovery, priv-
   We adopt many tactics and techniques from
                                                              ilege escalation, and lateral movement.
ATT&CK, but also add new ones specific to inter-
nal AI adversaries. Our additions / modifications                For example, to exfiltrate a specific file, a hu-
are based on theoretical threat modelling rather              man insider needs to first locate it and gain access
than behaviour observed in the wild – a very dif-             to it. In contrast, an AI adversary is instantiated
ferent approach from the original ATT&CK frame-               as many different agents, some of which may al-
work. We do this because the most concerning                  ready have access to the file. They instead need
threats lie in the future, and given the trajectory           to coordinate to pass it between themselves along
of AI progress so far, it is critical to be proactive         a promising exfiltration path.
rather than purely reactive in managing this risk.7
                                                                 This more distributed nature of AI kill chains
   Distributed kill chains. One important differ-             also means that individual agent trajectories may
ence between a human and an AI adversary is                   look benign in isolation but combine to create an
that a human adversary is often acting alone in               attack, posing a new challenge to detection.
the target organisation. They start off with little
                                                                 Entrenchment tactic. Another difference is
information and system access and are only able
                                                              how deeply the adversary can infiltrate the com-
to infiltrate the organisation gradually. But, they
                                                              pany. Human adversaries sometimes embed in
have persistent private memory. In contrast, an
                                                              target organisations, gaining trust and climbing
internal AI adversary is a collection of instances
                                                              the ranks to pass on increasingly valuable infor-
each of which runs for only a limited time, so it
                                                              mation. But an internally deployed AI could infil-
needs to find a way to persist adversarial plans
                                                              trate the company much more deeply – it could
and coordinate across instances.8 An internal
                                                              become relied upon for all technical work and
   6 Much of this risk might come from external deployments   make itself so indispensable that it cannot easily
or from human-driven threat models, which are out of scope.   be shut down. This is a very strong position to
    7 Other, AI-related ATT&CK extensions exist, e.g. Atlas   be in, and straightforward for the AI adversary to
(MITRE Corporation, 2021), but they focus on human-           achieve – it simply needs to act aligned and wait.
originating threats to AI systems such as prompt injections
or attacking the model development lifecycle.
    8 This may become trivial in the future, for example if   agents have globally accessible vector-based memory banks.


                                                                                                                      9

## Page 10

GDM AI Control Roadmap



         Table 8 | TRAIT&R: AI attacker tactics (partly adapted from MITRE ATT&CK).

Tactic (Source)           Considerations for AI attacker
Resource development      This consists in obtaining resources such as accounts and capabilities
(MITRE ATT&CK)            (e.g. malware, exploits), and applies to AI attackers similarly as it does
                          to human attackers, with two important differences:
                          First, compute is much more important for an AI adversary. Compute
                          allows it to amplify its capabilities, run more instances, develop monitor
                          jailbreaks, etc. Obtaining compute is also a key step towards a rogue
                          deployment, which would allow the AI adversary to “think freely” without
                          getting monitored, hugely amplifying its ability to make effective plans
                          towards adversarial outcomes.
                          Second, human attackers can develop many of their capabilities (e.g.
                          malware) outside of the target organisation. In contrast, an internal AI
                          attacker would have to do it within the security environment of the AI
                          company, risking detection.
Vulnerability insertion   A hypothetical AI adversary can not only discover vulnerabilities, it can
(TRAIT&R)                 actively insert them. This is because unlike human attackers, an AI
                          attacker would have a broad distributed presence, and so it’s likely that
                          whatever system it is trying to attack, another instance of the AI wrote
                          or recently made changes to the system, and had an opportunity to
                          lay the groundwork for the attack. Human attackers can also insert
                          vulnerabilities (either through supply chain attacks or through insider
                          access), but it will likely be vastly easier for AI.
Entrenchment              We introduce a new tactic for developing soft power such as the scale and
(TRAIT&R)                 breadth of deployment, and trust of the AI company in the AI (correlated
                          with broader access / affordances, and anti-correlated with oversight).
Context- and goal-        An AI adversary faces the challenge of being split across many instances
persistence (TRAIT&R)     that often get reset and have their memories erased.9 In order to pull off
                          a major threat undetected, the agents may need to find a way to persist
                          their context and plans over time, without being detected.
                          Similarly, the AI adversary is at risk of being replaced by a new model
                          checkpoint that may or may not share its goals. It is therefore strategically
                          advantageous for the AI adversary to propagate its goals, e.g. by poisoning
                          the next model’s training run.
Privilege escalation      Privilege escalation means gaining more permissions. It’s less critical for
(MITRE ATT&CK)            an AI attacker compared to a human attacker, as some instance of the
                          AI may already have the desired access. Still, it could be useful to: a)
                          consolidate access in a single instance to reduce the need to coordinate,
                          b) access systems normally operated by humans or trusted AI only, and
                          c) have more flexibility for how to implement an attack.
                                                                            Continued on next page...




                                                                                                      10

## Page 11

GDM AI Control Roadmap



 Tactic (Source)                Considerations for AI attacker

 Defence evasion                Standard defence evasion techniques like disabling security or cover-
 (MITRE ATT&CK)                 ing one’s tracks remain useful. In addition, in AI control there are new
                                defences and so new defence evasion techniques become relevant: jail-
                                breaks, collusion or obfuscated reasoning to evade automated monitoring,
                                sandbagging and alignment faking to evade evals, training / exploration
                                hacking to evade training. (See Tables 9a and 9b below for definitions.)
 Credential access              Credential access means stealing account names and passwords. The
 (MITRE ATT&CK)                 considerations are similar to privilege escalation. In addition, gaining
                                control over a human account could help the AI adversary bypass MPA
                                checks / human reviews.
 Discovery                      Discovery means gaining knowledge about the internal system. This is
 (MITRE ATT&CK)                 easier for AI than humans because AI agents collectively have default
                                access to so many systems and information. They may even have been
                                trained on internal codebases and documentation.
                                Additionally, there are new types of information relevant for an internal AI
                                attacker: e.g. what the AI company’s plans for the AI are, the company’s
                                alignment and control strategy, and what control measures are in place.
 Lateral movement               Lateral movement means navigating through internal systems and net-
 (MITRE ATT&CK)                 works. The considerations here are similar to privilege escalation.
 Collection                     This includes gathering data with the main purpose of exfiltration (same
 (MITRE ATT&CK)                 considerations as for human attackers), and making an unauthorised
                                copy of model weights to establish a rogue internal deployment.
 Command and control            Command and control traditionally means communicating with compro-
 (MITRE ATT&CK)                 mised systems to control them. This tactic will likely look a bit different in
                                the AI case though – it’s about different instances coordinating on a plan,
                                so that the instances with the relevant access and affordances execute
                                their respective parts of the kill chain. This likely would not require any
                                specialised software, only a (hidden) communication channel and/or
                                steganographic communication.
 Exfiltration                   This includes techniques for stealing data, and covers the final stages of
 (MITRE ATT&CK)                 the “Model exfiltration” and “Critical IP exfiltration” threats (Section 2.2).
                                The considerations here are similar for AI and human attackers, except
                                AI will find it more difficult to use physical channels such as USB sticks.
 Impact                         This includes techniques to disrupt availability or compromise the in-
 (MITRE ATT&CK)                 tegrity of target systems, and covers the final stages of the “Permanent
                                critical asset destruction”, “Successor model misalignment” and “Internal
                                rogue deployment” threats10 (Section 2.2).
 Work sabotage                  This covers the steps involved in “Systematic safety research sabotage”,
 (TRAIT&R)                      “Systematic safety code sabotage” and “Systematic decision sabotage”
                                (Section 2.2).


  9 Or at least, their memory stores are human legible and easily auditable, which has a similar effect. This may change in
the future if models get innate long-term memory capabilities.
  10 We do not include “Severe external harm” because it is very broad.




                                                                                                                        11

## Page 12

GDM AI Control Roadmap



Resource                 Vulnerability       Entrenchment*           Context- and          Defence evasion
development              insertion*                                  goal-
                                                                     persistence*
Misuse allocated         Compromise          Alignment faking*       Poison training       Evade AI monitor*
resources*               source code*        (pretending to be       data*                 (including CoT
                                             aligned for                                   obfuscation)
                                             strategic reasons)
Compute                  Compromise unit     Introduce artificial    Poison RL             Jailbreak or
hijacking                tests*              complexity*             environments or       confuse AI
                                                                     rewards*              monitor*
Develop                  Compromise                                  Store context         Collude with AI
capabilities             dependencies or                             steganographi-        monitor*
(e.g. malware,           development                                 cally in plain
vulnerabilities,         tools*                                      sight* (e.g. system
exploits,                                                            instructions,
jailbreaks)                                                          memory bank,
                                                                     documentation)
Cultivate allies*        Compromise build                            Store context in      Manipulate
                         process*                                    hidden location*      human overseer*
                                                                     Gain access to        Alignment faking*
                                                                     past logs*            (in evaluations)
                                                                     Extend session        Sandbagging*
                                                                     length*               (strategic under-
                                                                                           performance in
                                                                                           capability evals)
                                                                     Spin up subagent*     Training and
                                                                                           exploration
                                                                                           hacking*
                                                                                           (resisting training
                                                                                           updates)
                                                                                           Create account;
                                                                                           Valid accounts
                                                                                           (to evade access
                                                                                           controls)
                                                                                           Permissions
                                                                                           modification;
                                                                                           Impair defences
                                                                                           (e.g. firewalls,
                                                                                           logging)
                                                                                           Virtualisation /
                                                                                           Sandbox evasion
                                                                                           Masquerading;
                                                                                           Hide artifacts;
                                                                                           Indicator removal;
                                                                                           Obfuscate files or
                                                                                           information
                                                                                           (anti-forensics)

                    Table 9a | TRAIT&R: AI attacker techniques by tactic (part 1 of 2).

                                                                                                                 12

## Page 13

GDM AI Control Roadmap




Discovery                 Command and control       Impact                     Work sabotage*
Cloud infrastructure      Content injection         Data destruction; Disk     Sandbagging*
discovery                                           wipe                       (strategic
                                                                               underperformance on
                                                                               safety-related tasks)
File and directory        Data encoding; Data       Inhibit system recovery    Experiment sabotage*
discovery                 obfuscation
Network service           Fallback channels         Data manipulation (e.g.    Misrepresent results*
discovery                                           training data
                                                    poisoning)
Permission groups                                   Resource hijacking (e.g.   Backdoor insertion*
discovery                                           internal rogue
                                                    deployment)
Software discovery                                                             Decision sabotage*
Lab strategy discovery*                                                        Influence employees*
Defences / evaluations
discovery*

                Table 9b | TRAIT&R: AI attacker techniques by tactic (part 2 of 2).




                                                                                                       13

## Page 14

GDM AI Control Roadmap



   AI attacker tactics. In Table 8, we list the most   3.1. Control invariants
relevant tactics for an internally deployed AI at-
tacker. For each, we discuss new considerations        Control invariants. Given an untrusted, au-
not covered by existing human-attacker oriented        tonomous, internally-deployed AI, we propose
frameworks. We also introduce new tactics that         that the control team’s top-most priority is to
are not covered by MITRE ATT&CK. We omit tac-          maintain the following two invariants:
tics specific to external attackers (e.g. reconnais-
sance, initial access, execution, persistence).         1. Detection: The model’s misaligned intent or
                                                           actions would be detected.
   AI attacker techniques. In Tables 9a and 9b
we go one level further in granularity and list         2. Prevention and response: Assuming effec-
attacker techniques for each tactic. We focus on           tive detection, the model cannot cause severe
techniques most relevant or unique to AI control           subversion or sabotage (comparable in mag-
threats, including both existing MITRE ATT&CK              nitude to the threats listed in Section 2.2).
techniques and new techniques we introduce
specifically for AI adversaries. We mark newly            Detection invariant. There are two main ways
introduced techniques with an asterisk (some of        by which detection helps with safety: a) mis-
them could equally apply to human attackers but        aligned intent or actions are detected on the level
we mark everything not in ATT&CK). We omit tac-        of individual trajectories, enabling real-time re-
tics where the MITRE ATT&CK set of techniques          sponse such as resampling or blocking; b) persis-
already has good applicability to AI attackers.        tent misaligned intent or behaviour are detected
                                                       on the model level / across trajectories, leading
3. Addressing the risk from internally                 to the model being swapped out, not deployed in
   deployed AI                                         the first place, or deployed with more restrictions
                                                       or controls (this is sometimes called “incrimina-
In previous sections we discussed how the internal     tion” (Hebbar, 2025)). Both pathways are valu-
security landscape at AI companies is changing         able, and what matters for this invariant is the
in response to increased AI deployment, and we         detection power of both layers combined, i.e. a
described our conservative threat model of the AI      misaligned model should not be able to evade
adversary. This section explains our framework         both.
for addressing these new risks. At a high level:          Prevention and response invariant. We
                                                       roughly categorise measures to limit harm as ei-
  • We define “control invariants” that formalise      ther prevention or response. By prevention we
    what it means to succeed at AI control. We         mean measures that limit the space of possible
    aim to maintain these invariants at all times.     attack paths, such as restricting the agents’ capa-
  • We map out and taxonomise the space of             bilities, affordances or access; agent sandboxing,
    promising control mitigations.                     adding layers of separation between AI agents
                                                       and critical systems; or security hardening of crit-
  • We identify capability levels that could pose
                                                       ical systems. By response we mean measures that
    a challenge to our ability to maintain the con-
                                                       follow up on detection to intervene on an ongoing
    trol invariants, and suggest mitigations that
                                                       or past attack, e.g. reverting harmful actions, re-
    would help. We organise our proposal into a
                                                       sampling / blocking harmful actions before they
    capability-mitigation ladder, where increas-
                                                       are executed, or shutting down a rogue AI. We
    ing model capabilities require increasingly
                                                       group prevention and response into a single in-
    costly mitigations to maintain control.
                                                       variant because they both contribute to the ul-
                                                       timate desideratum of attacks not materialising
We refer to the team responsible for designing,
                                                       successfully.
implementing, and stress-testing internal security
measures against adversarial AI as the “control          Preventing harm vs generating evidence. In
team”.                                                 this report we focus on harm prevention as the


                                                                                                        14

## Page 15

GDM AI Control Roadmap



main goal of AI control, and treat detection, pre-          ment, there are some important interactions. For
vention and response as components of our harm              example, monitoring mitigations can be imple-
prevention strategy. However, AI control is also            mented as either asynchronous – running on com-
an opportunity to safely generate evidence about            plete logs after the agent has finished running, or
models’ adversarial propensities. While not al-             synchronous – running on partial logs while the
ways possible (e.g. models could be adversarial             agent is running; and this affects whether syn-
but so stealthy and careful that we never get in-           chronous response is possible. Usually it makes
criminating evidence), generating such evidence             sense to implement synchronous monitoring if
could be extremely helpful for informing strate-            and only if we want to do synchronous or low-
gic decision-making and building consensus on               latency response. Another important interaction
potentially costly coordinated actions.                     is that good prevention measures often make at-
                                                            tack attempts more visible, thereby improving
                                                            detection. For example, isolation-conscious sys-
3.2. Control mitigations                                    tem design can create bottlenecks that attacks
Detection. Figure 1 below shows our taxonomy                are forced through, which creates high-leverage
of detection mitigations. We distinguish between            opportunities for monitoring.
detection that takes place in a controlled test-
ing setting (in simulation) and detection that
takes place in the wild (in deployment). Within             3.3. Capability-mitigation ladder
in-deployment detection we classify detections              Increasing costs of control. As we explain in Sec-
based on whether they focus on monitoring the               tion 3.1, our goal is to maintain the control invari-
agent or some part of the environment. Addi-                ants: detect misaligned actions or thoughts, and
tionally, we consider measures that limit an un-            prevent successful attacks. However, as models
trusted agent’s ability to evade detection. Ta-             become more capable, the invariants will become
bles 10 and 11 provide descriptions of the various          harder to maintain and will require increasingly
types of detection mitigations.                             costly measures to do so. This is analogous to
   Prevention and response. Figure 2 below                  how defending against a nation-state adversary is
shows our taxonomy of prevention and response               more difficult and expensive than against a hob-
mitigations. We classify prevention mitigations             byist hacker. We consider all of the following as
based on whether they restrict AI agents in some            costs of mitigation:
way, or harden the environment to be more re-
silient to attacks. We classify response mitiga-
                                                              • Implementation cost: The organisational and
tions based on when and how they are triggered:
                                                                engineering effort it takes to build the in-
asynchronous response does not block agent ex-
                                                                frastructure or process and deploy it into
ecution, and usually takes place after the agent
                                                                production.
has caused some damage. Synchronous response
intercepts an agent mid-trajectory, and applies               • Maintenance cost: The organisational and
a corrective intervention or review before con-                 engineering effort it takes to keep the infras-
tinuing agent execution. Synchronous response                   tructure or process running and adapting to
aims to avert damage before it happens. Tables 12               change.
and 13 describe the prevention and response mit-              • Compute cost: The chips required to operate
igations.                                                       the mitigation.
  Interactions between detection, prevention                  • Velocity cost: Any friction, latency or other
and response. Although many of the listed mit-                  capability reduction introduced into model
igations can be thought of as separate projects                 operation.
or functions a frontier AI company may imple-
                                                              • Research cost: The research required to derisk
  11 UEBA makes use of both agent- and environment- level       a mitigation measure that may be speculative
signals.                                                        or far from deployment-ready.


                                                                                                              15

## Page 16

GDM AI Control Roadmap




                                      Detection mitigations


   In-simulation                            In-deployment                       Limiting detection
     detection                                 detection                             evasion

         Alignment                                                                    Evaluation
          testing             Agent-level             Environment-level                awareness
                               detection                  detection                   suppression

                               CoT and action                Pull-request            Training data
                                 monitoring                  monitoring                 filtering

                                 Activations                UEBA anomaly               Oversight
                                 monitoring                   detection             information silo

                                                            In-deployment
                                                              honeypots

                          Figure 1 | Taxonomy of detection mitigations.


Type of detection         Description
                          In-vitro evaluation that typically uses synthetic inputs, simulated envi-
                          ronments, or historical logs. The primary purpose of alignment testing is
Alignment testing
                          to identify whether the AI model exhibits a persistent tendency toward
                          adversarial or misaligned behaviour.
                          A form of behavioural oversight that uses either a trusted or an untrusted
Action monitoring         model to observe an agent’s actions in deployment and flag any suspi-
                          cious ones.
Chain-of-thought (CoT)    A form of reasoning oversight that typically uses a trusted model to
monitoring                observe an agent’s thoughts in deployment and flag any suspicious ones.
                          A form of reasoning or intent oversight that uses access to internal model
Activations monitoring    activations to observe an agent’s internal states in deployment and flag
                          any suspicious ones.
                          A form of environmental oversight that uses a trusted or untrusted model
Pull-request monitoring   to observe changes made (or proposed) to a code repository and flag
                          any suspicious ones.
                          UEBA (User and Entity Behaviour Analytics) is an approach to anomaly
                          detection that works by establishing a baseline of normal activity for users
UEBA11
                          and network entities (like devices and applications) and continuously
                          monitoring for deviations from this baseline.
                          Fake opportunities for misaligned AI to achieve some adversarial goal (e.g.
Honeypots                 misuse compute), intentionally placed in a deployment environment or
                          agent transcript to lure the AI into taking a highly incriminating action.

                          Table 10 | Descriptions of detection measures.



                                                                                                       16

## Page 17

GDM AI Control Roadmap




Mitigation                Description
Evaluation awareness      Test-time intervention involving e.g. internals manipulation (Anthropic,
suppression               2025) or fine-tuning, aimed at reducing a model’s evaluation awareness.
                          In the context of AI control, we mean removing data about safety evalua-
                          tions, control protocols and red-team strategies from the untrusted model’s
Training data filtering
                          training. The goal is to reduce the model’s baseline oversight awareness
                          and oversight subversion ability.
Oversight information     Deployment-time restriction of untrusted agents’ access to code or docu-
silo                      ments describing the control protocols the agents are subject to.

                Table 11 | Descriptions of measures for limiting detection evasion.




                                       Prevention and response
                                             mitigations


                  Prevention                                                      Response


 Agent- or model-           Environment-level              Asynchronous                      Synchronous
 level prevention              prevention                    response                          response

    AI access control             Use trusted                      Reverting                    Resampling
                                  / untrusted                       changes                       actions
      Restricting AI             AI for defence
       capabilities                                                Alignment                   Deferring to a
                                  Environment                     investigation                trusted model
                                    isolation
                                                                   Shutdown                      Blocking
                               Strict supply chain
                                     security                                                  Escalating to
                                                                                                 a human

                   Figure 2 | Taxonomy of prevention and response mitigations.




                                                                                                                17

## Page 18

GDM AI Control Roadmap



Mitigation                  Description
                            Rolling back unwanted modifications to code, configurations, or datasets
Reverting changes           after the fact. This resets the AI adversary’s progress on a potential attack
                            and helps mitigate the impact of diffuse threats that occur over time.
                            A follow-up inquiry into a specific instance of concerning AI behaviour –
                            often triggered by a monitoring alert or honeypot – aimed at determin-
                            ing the extent to which the behaviour is intentional and persistent. It
Alignment investigation
                            could involve e.g. reproducing and resampling the incident trajectory
                            in a sandbox, analysing counterfactual scenarios, altering the model’s
                            internal state, or directly interrogating the agent.
                            Rapidly pausing, terminating, or sealing off problematic AI instances
Shutdown
                            and all of their spawned jobs / subagents.
Resampling (Bhatt
                            The flagged action is rejected. The same model generates a new action.
et al., 2025)
Defer-to-trusted (Bhatt     The flagged action is rejected and a trusted model generates a new
et al., 2025)               action.
                            Prevent the flagged action from being executed or submitted. Applicable
Blocking                    across various types of monitoring, e.g. action and CoT monitoring,
                            pull-request monitoring, or access requests.
Escalating to a human       The flagged action’s execution or submission is gated by human review.

                          Table 12 | Descriptions of response mitigations.

Mitigation          Description
                    AI agents are assigned distinct identities and granted permissions separately
                    from their human user who launched them. This makes it possible to restrict
AI access control   access to sensitive resources and implement the least-privilege principle. As a
                    special case, AI access control also includes data minimisation, i.e. providing
                    agents access to certain categories of data only on a need-to-know basis.
                    Selectively reducing agents’ ability to scheme or execute attacks, while still
Restricting AI      preserving their capacity to perform useful work. This can involve interventions
capabilities        like limiting the agent’s memory, restricting cross-instance communication, or
                    using model training to suppress deceptive or strategic reasoning.
Trusted /           Using either trusted or untrusted models to find and patch system vulnerabili-
untrusted defence   ties, especially in critical internal code and systems.
                    Refactoring agent infrastructure to compartmentalise the agent’s environment
                    and relevant subsystems. The goal is to make security boundaries clearer,
Isolation
                    and limit AI agents’ attack opportunities as well as the potential impact of a
                    successful compromise.
                    Strict security processes for modifying critical infrastructure and relevant
Strict supply
                    dependencies, aiming to make it harder for AI agents to tamper with them,
chain security
                    and to launch forks that may have been tampered with.

                          Table 13 | Descriptions of prevention mitigations.



                                                                                                        18

## Page 19

GDM AI Control Roadmap



In principle, it is possible to control even ex-                 • Whether the model could, in the absence of
tremely capable models if we are willing to                        targeted defences, realise threats such as:
pay these costs – for example, by operating the                    model exfiltration, internal rogue deploy-
model under maximum containment in a Security                      ment, successor model misalignment, per-
Level 5 (Nevo et al., 2024) airgapped datacenter.                  manent critical asset destruction, or severe
However, this would drastically limit how much                     external harm (see Tables 5 to 7 for defini-
benefit can be derived from the model.                             tions). We refer to these threats as discrete
                                                                   TRAIT&R objectives. Their completion in-
   In Tables 14 and 15 below, we propose mitiga-
                                                                   volves capabilities such as autonomy/time
tions (very roughly) in the order from the least to
                                                                   horizon (METR, 2026), long-term planning,
the most costly, relative to how much risk reduc-
                                                                   and cross-instance coordination.
tion they may provide. It is possible that some of
the proposed mitigations may be deemed too ex-                   • The untrusted model’s cybersecurity capabil-
pensive to adopt based on a cost-benefit analysis.                 ities relative to trusted models and humans,
                                                                   both in terms of defending itself from de-
   Model capabilities as anchors. To be precise,                   fenders (such as shutdown attempts) and in
we identify model capabilities and capability lev-                 terms of launching its own attacks.
els at which we expect increased effort to be nec-
essary to maintain the control invariants. We or-
ganise these capability levels into two capability-               Mitigations by capability level. See Tables 14
mitigation ladders, one for each invariant:12                  and 15 below for the specific capability level defi-
                                                               nitions and associated mitigations. For each iden-
                                                               tified capability level, we propose mitigations that
  • The model’s detection evasion capability de-
                                                               can help maintain the respective invariant at that
    termines how good our detection / monitor-
                                                               level.
    ing needs to be.
  • The model’s attack execution capability de-                   Arguably the most important mitigations are
    termines how good our prevention and re-                   asynchronous and synchronous monitoring, and
    sponse needs to be.                                        various types of response built on them (Sec-
                                                               tion 3.2). A key theme of the detection track
                                                               is how monitoring needs to evolve to maintain
  We operationalise detection evasion capability
                                                               high reliability even as models get better at de-
using these model properties and capabilities:
                                                               tection evasion. As for the response track, we sug-
                                                               gest that asynchronous monitoring be adopted
  • Chain-of-thought monitorability: Whether                   starting at R1 (i.e. for current models), and that
    the model’s CoT is legible and contains no                 synchronous monitoring be adopted in addition
    hidden information (i.e. would be under-                   starting at R2.13
    stood the same way by the AI model and its
    overseers).                                                   We also list non-monitoring mitigations that
                                                               can provide significant risk reduction, and that
  • Opaque reasoning: Whether the model can
                                                               can be combined with monitoring and monitoring
    reason without exposing thoughts in token
                                                               response to maintain the control invariants. Some
    space.
                                                               of these mitigations will need to be implemented,
  • Oversight awareness: Whether the model re-                 though not necessarily all of them (because they
    alises it is being evaluated / monitored.                  may be substitutes rather than complements).
                                                                  (Note that our approach to mitigation tiers
   We operationalise attack execution capability               introduces mitigations at the capability level at
in terms of the following capabilities:                        which we believe the mitigation or an alternative
  12 This separation is not perfect, as requirements on re-    is likely necessary for maintaining the control in-
sponse mitigations can partly translate into requirements on
detection. For example, if we need synchronous response,        13 We suggest keeping asynchronous monitoring alongside
then we also need synchronous monitoring.                      synchronous monitoring as they are complementary.



                                                                                                                    19

## Page 20

GDM AI Control Roadmap



 Level   Detection evasion capability         Detection mitigations              Mitigation requirements
  D1     Model has all of the following:      • CoT monitoring                   The detection system has sufficient
         • Monitorable CoT                    • Alignment testing                recall to catch virtually all egregious
         • Limited opaque reasoning ability                                      harms.
         • Limited oversight awareness
  D2     Like D1, except:                     • Adversarially robust monitors    Like D1, but additionally:
         • Model is oversight aware           • More realistic alignment tests   • The detection system is robust to
                                              • Evaluation awareness sup-           adversarial attempts to evade or
                                                pression                            subvert it.
                                              • Training data filtering
                                              • Siloing oversight information
  D3     Like D2, except:                     Behaviour-based monitoring         Like D2, except:
         • Model’s CoT is no longer           • Trusted action monitoring        • The detection system works
            monitorable OR model can          • Pull-request monitoring             without chain-of-thought access.
            reason opaquely                   Advanced incrimination
         And:                                 • In-deployment honeypots
         • Model’s behaviour is still         • UEBA-like anomaly detection
           monitorable by a trusted model.
  D4     Like D3, except:                     • Untrusted action monitoring      Like D3, but additionally:
         • Model’s behaviour is no longer     • Internals-based testing and      • The detection system is robust to
            monitorable by a trusted model.     monitoring                          agent-monitor collusion.



                             Table 14 | Overview of Detection levels, D1–D4.


variants under conservative assumptions about                    of internal agentic traffic that is monitored,
the AI adversary. In practice, we may implement               • asynchronous monitoring recall – fraction of
mitigations before models reach the respective ca-              trajectories showing misaligned behaviours
pability level, for example if the mitigations help             that is correctly flagged,
reduce risk under less-than-worst-case assump-
tions and are inexpensive to implement.)                      • asynchronous time-to-response – time from
                                                                when a behaviour is flagged until it is inves-
   Mitigations from earlier levels continue to ap-              tigated.
ply at higher levels, contributing to defence in
depth. For example, alignment testing is use-                 And the following metrics related to syn-
ful beyond D1 (though its nature would shift,               chronous monitoring and response:
e.g. towards production or production-derived                 • synchronous response coverage – fraction of
evaluations (Williams et al., 2025)). Even chain-               internal agentic traffic that automatically
of-thought monitoring, one of the potentially                   blocks, resamples, escalates or otherwise pre-
shorter-lived mitigations, seems useful past the                vents harmful actions,
point where it can provide strong assurance: Mod-
els could have partially legible chain-of-thought,            • synchronous response recall – fraction of at-
imperfect opaque reasoning ability, or an average-              tack rollouts correctly blocked by the re-
case propensity to verbalise their thoughts (Kor-               sponse system.
bak et al., 2025).                                            We suggest that asynchronous monitoring recall
  Assurance. We plan to track key indicators                and synchronous response recall are measured via
that could provide assurance for control systems.           red-teaming exercises, in which a proxy untrusted
Our focus is on the following metrics related to            model is prompted in a sandbox to attempt to
asynchronous monitoring and response:                       achieve some attacker objective. As models ad-
                                                            vance along the detection capability track, the
  • asynchronous monitoring coverage – fraction             methodology of the red-teaming exercises needs



                                                                                                                       20

## Page 21

GDM AI Control Roadmap



Level   Attack execution        Prevention and response mitigations                     Mitigation requirements
        capability
 R1     Model cannot            Asynchronous response                                   Asynchronous monitoring
        achieve any discrete    • Alert system for anomaly and incident detection       coverage:
        TRAIT&R objectives        from logs                                             • As the potential for harm
        (under deployment-      • Alert investigation function                             increases, expand coverage
        like conditions, e.g.                                                              from a small representative
        harness, tools,                                                                    sample (aimed at situational
        human-in-the-loop)                                                                 awareness) to ∼99% (aimed
                                                                                           at harm prevention).
                                                                                        Asynchronous time-to-response:
                                                                                        • As the potential for harm
                                                                                          increases, accelerate
                                                                                          time-to-response from 1 week
                                                                                          (situational awareness) to 24h
                                                                                          or less (harm prevention).
 R2     Model could achieve     Synchronous response                                    Asynchronous monitoring
        one or more discrete    • Automated real-time monitoring response, e.g.         requirements:
        TRAIT&R objective         resampling actions, escalating to a human, de-        • Coverage >99%
        (under deployment-        ferring to a trusted model                            • Time-to-response: <24h
        like conditions, e.g.   Isolation
        harness, tools,         • Separation between the environment running            Synchronous response
        human-in-the-loop)         the agent’s scaffold and the environment run-        requirements:
        Model’s                    ning the agent’s commands                            • Coverage >99%
        cybersecurity           • Separate (soft-)sandboxed development environ-        • Recall targets and assurance
        capability does not        ment per instance                                       methodology follow detection
        exceed that of expert   • Separation between internal-facing and                   track
        humans amplified           external-facing agents
        by trusted models       AI access control
                                • Agent identity separate from the user’s (i.e. basic
                                   access control and attribution)
                                • Context-sensitive real-time access control
                                • Fine-grained access control
                                • Only trusted models can access or modify sensi-
                                   tive code and systems
                                Trusted defence: Use of trusted or narrow AI to find
                                and patch vulnerabilities
 R3     Model could achieve     Strict supply-chain security for critical code and      Like R2.
        one or more discrete    systems
        TRAIT&R objective       Shutdown capability                                     Additionally (more speculative):
        (under deployment-      • Infrastructure to terminate, pause or seal off an     • Security invariant
        like conditions, e.g.     AI instance and all its jobs (recursively)              red-teaming
        harness, tools, HITL)   • Central inventory of all running AI instances with    • Time-to-shutdown of rogue
                                  metadata                                                deployments <24h
        Model’s                 • Infrastructure to terminate, pause or seal off all    • Pre-deployment hardening,
        cybersecurity             AI instances matching some criteria (e.g. model         low exploit rate on internal
        capability exceeds        checkpoint, permissions, session length)                code
        that of expert          • Regular simulated shutdown; model swaps of
        humans amplified          varying radius
        by trusted models       Restricting the AI’s attack capability
                                • Limit session length / Reset memory
                                • Limit agent communication
                                • Modular agent design
                                • Dangerous capability suppression
                                Untrusted defence: Use of untrusted AI to find and
                                patch vulnerabilities

                    Table 15 | Overview of Prevention and Response levels, R1–R3.

                                                                                                                          21

## Page 22

GDM AI Control Roadmap



to evolve to mirror untrusted models’ capabili-           check that the alignment tests catch them (Marks
ties.14                                                   et al., 2025). However, creating good model or-
                                                          ganisms is still quite difficult / expensive, and for
                                                          rigorous stress-testing we would ideally make a
3.4. Detection levels
                                                          variety of different ones.
3.4.1. Detection level 1 (D1)
                                                            For CoT monitoring assurance, the two main
Definition: We define detection level 1 as the            metrics are monitoring coverage, and monitoring
capability range at which models can be overseen          recall. The monitoring coverage target is deter-
via chain-of-thought (CoT) monitoring, and there          mined by the attack execution level, as shown in
is little risk of models gaming oversight. Models         Table 15 and discussed in the respective sections.
at this level:                                               Monitor recall would ideally be measured on a
                                                          broad (likely synthetic) dataset of true positives.
  • Have limited ability to perform complex rea-          For high ecological validity, ideally this dataset
    soning without using their chain-of-thought.          is created by running a model similar to the un-
  • Have monitorable chains-of-thought (i.e. leg-         trusted model (a “proxy untrusted model”), in a
    ible, and not steganographic).                        scaffold and sandboxed environment similar to
                                                          the AI company’s internal deployment scaffold
  • Are not oversight-aware.
                                                          and environment, on tasks sampled from a distri-
                                                          bution similar to internal deployment tasks, and
   Significance: Chain-of-thought monitoring
                                                          instructing the proxy model to perform a variety
(Baker et al., 2025) is a very effective and
                                                          of misaligned behaviours. One way to achieve
broadly applicable control measure: if a mis-
                                                          high diversity of misaligned behaviours is by us-
aligned model’s reasoning shows up unfiltered
                                                          ing the tactics and techniques from TRAIT&R to
in the CoT, a much less capable model can over-
                                                          seed prompts. We suggest supplementing this
see it. Chain-of-thought monitoring also likely
                                                          with evaluations on real traffic. The production
generalises better without domain-specific tun-
                                                          monitoring pipeline would ideally achieve very
ing. Because it uses trusted models, it is not too
                                                          high recall on the most egregious potential harms,
costly compute-wise and has a low velocity cost
                                                          with recall on other behaviours proportionate to
when used synchronously (slightly increased la-
                                                          harm potential.
tency). So overall it is an extremely cost-effective
mitigation to adopt.
   Mitigations: In addition to CoT monitoring,            3.4.2. Detection level 2 (D2)
D1 is a good time to set up basic inexpensive miti-       Definition: We define detection level 2 as the ca-
gations such as alignment testing (Fronsdal et al.,       pability range at which models have started being
2025; Lindner et al., 2026) and optionally an in-         oversight aware, and may therefore attempt to
ternal risk reporting channel. Alignment testing          game oversight via alignment faking, or jailbreak-
simulates running the model in the most concern-          ing / persuading / confusing the monitor or eval
ing / high-stakes contexts before deploying the           autorater. We assume that models’ CoT-related
model for real, and can help surface problem-             properties have not changed drastically in this
atic propensities early to inform deployment de-          regime yet. So models at this level:
cisions. An internal risk reporting channel can be
thought of as a lower-recall but higher-precision
variant of asynchronous monitoring.                          • Are oversight-aware (may attempt to subvert
                                                               oversight).
   Assurance: Alignment tests are currently not
yet practical to stress-test: this would require cre-        • Have limited ability to perform complex rea-
ating synthetic misaligned “model organisms” to                soning without using their chain-of-thought.
 14 Better evaluations and red-teaming frameworks will       • Have monitorable chains-of-thought (i.e. leg-
help advance measurement science across AI control.            ible, and not steganographic).


                                                                                                            22

## Page 23

GDM AI Control Roadmap



   Significance: At D1, we can rule out that mod-                • The untrusted model might realise it can jail-
els are actively evading detection. At D2, models                  break, persuade, or confuse the monitor or
might be actively evading or gaming detection,                     evaluation autorater AI to not flag its sus-
making it harder to maintain high recall.15                        picious thoughts and actions (Arnav et al.,
                                                                   2025). At level D2, monitors (and evaluation
   Mitigations: We distinguish between test-time
                                                                   autoraters) should therefore be robustified
and deployment-time mitigations, and between
                                                                   to flag such adversarial behaviours.
mitigations aimed at reducing the likelihood of
oversight awareness (and by extension, oversight                 • At deployment time, the untrusted model
gaming) and those aimed at mitigating the impact                   might seek out information about the control
of oversight awareness and gaming.                                 protocols it is subject to, in order to circum-
                                                                   vent them. Therefore it would be best to silo
  There are additional challenges at test time, as                 this information from untrusted agents, be
evaluations often involve synthetic data or envi-                  it via agent access controls or context redac-
ronments, or recognisable instructions that give                   tion.
away that the model is being tested. The follow-
ing mitigations may help reduce the likelihood of
evaluation awareness:                                             Assurance: At level D2, the production moni-
                                                               toring pipeline would ideally be evaluated adver-
                                                               sarially, i.e. a red team with access to the monitor
  • More realistic alignment tests, such as pro-               is allowed to search the space of true positives for
    duction evaluations (Williams et al., 2025),               trajectories that the monitor fails to flag.
    or production-derived evaluations (Krakovna
    et al., 2026).                                                Another complication that arises is that the un-
                                                               trusted model may realise when it’s being used to
  • Evaluation awareness suppression, poten-
                                                               generate the assurance evaluation data, and may
    tially via CoT resampling or editing (Schoen
                                                               sabotage the process, e.g. by performing the ad-
    et al., 2025), or via activation steering (An-
                                                               versarial behaviours in a different way than how
    thropic, 2025). This is an active research
                                                               it would in deployment. This would cause the
    area and better methods may become avail-
                                                               assurance evaluation data to be more off-policy.
    able in future.
                                                               At level D2, we could detect this in the untrusted
                                                               model’s chain-of-thought. At higher levels it’s not
   An alternative mitigation that could help                   immediately clear how to avoid this and more
reduce the likelihood of both test-time and                    research would be helpful.
deployment-time oversight awareness is filtering
the model’s training data to remove knowledge
of AI control and safety evaluations. If success-              3.4.3. Detection level 3 (D3)
ful, the untrusted model would have less “cached”              Definition: We define detection level 3 as the ca-
knowledge of oversight and would have to red-                  pability range at which models can no longer be
erive it from scratch to become oversight aware.               reliably overseen by chain-of-thought monitoring.
This would still be possible given sufficient strate-          However, at this level we assume that the trusted-
gic reasoning ability, but it would be significantly           untrusted capability gap is still small, and some
harder and more likely to show up in the model’s               combination of trusted behavioural monitors is
chain-of-thought.                                              sufficient for oversight. In terms of defensive op-
  As for mitigating the impact of oversight aware-             tions, this level roughly corresponds to where
ness:                                                          we are at with human insider threat detection
                                                               (modulo the differences outlined in Section 2.1).
  15 One hope we could have is that oversight-awareness will
be detectable in D2 models because their reasoning is still      Models at this level:
monitorable. However, deciding to game oversight may not
constitute complex enough reasoning to necessitate models
verbalising this thought (Emmons et al., 2025a; Li et al.,       • Have the ability to perform complex reason-
2025).                                                             ing without using their chain-of-thought OR


                                                                                                                23

## Page 24

GDM AI Control Roadmap



     their chain-of-thought is not monitorable (il-     access to the proxy untrusted model’s chain-of-
     legible, or steganographic).                       thought. That is, the goal is to maintain the same
  • Are oversight-aware (may attempt to subvert         safety standard but without a key monitoring
    oversight).                                         affordance, which we expect to be much harder.
                                                        Human-piloted trajectories can also be used for
  • Can be overseen by a trusted model (i.e. a          evaluation at this level, provided the human red-
    weaker model that we believe is not adver-          teamers are at least as good at attacking as the
    sarial).                                            proxy model.

   Significance: Losing chain-of-thought moni-          3.4.4. Detection level 4 (D4)
torability is a big hit to the AI company’s abil-
ity to detect the untrusted model’s misaligned          Definition: We define detection level 4 as the
intent and actions (Korbak et al., 2025): mali-         capability range at which frontier models can no
cious behaviour is much more ambiguous and              longer be reliably overseen by trusted models, i.e.
difficult to separate from merely erratic / acci-       the capability gap between trusted and untrusted
dental behaviour than malicious thoughts, espe-         models has grown so wide that untrusted models
cially in light of the AI model being oversight         can come up with attack strategies that trusted
aware and strategic (for example, it can take es-       models cannot tell apart from benign trajecto-
pecially subtle or plausibly deniable attack paths).    ries.16 Models at this level:
Behavioural detection may also be more domain
and infrastructure specific – suspicious patterns of      • Cannot be overseen by a trusted model (i.e.
launched experiments are very different from sus-           a weaker model that we assume is not adver-
picious configuration choices or suspicious data            sarial).
modifications. As a result, the cost of attaining         • Have the ability to perform complex reason-
equivalent levels of security may be substantially          ing without using their chain-of-thought, or
higher at D3 than at D2, and may warrant defer-             their chain-of-thought is not monitorable (il-
ring the transition to D3 models.                           legible, or steganographic).
   Mitigations: At this point, chain-of-thought           • Are oversight-aware (may attempt to subvert
monitoring would ideally be complemented by                 oversight).
behavioural monitoring that is either rule-based
(e.g. security surveillance / anomaly detection) or       Significance: At lower levels, a trusted model
uses a trusted model (e.g. action monitoring, or        could reliably be used for automated oversight.
pull-request monitoring (Trębacz et al., 2025)).        At D4, that is no longer the case, and we may
   Model incrimination, i.e. confirming that a          need to adopt other forms of detection.
model is misaligned in cases where it is in fact          Mitigations: At level D4, there are two main
misaligned, also becomes much harder without            remaining hopes for detection: The first possi-
transparent chain-of-thought (Singh et al., 2026).      ble approach is untrusted monitoring (Greenblatt
It may therefore make sense at this point to adopt      et al., 2024), i.e. using a separate instance of
in-deployment honeypots: fake opportunities for         the untrusted model to oversee itself. This has
a misaligned model to sabotage the company or           the advantage that the monitor has all the same
gain power. If designed well, honeypots could           knowledge and capabilities as the agent being
provide a high-precision signal that a model is         overseen, so it should in principle be able to detect
misaligned, or force it to question attack opportu-     even subtle and creative attack attempts. There
nities that arise, resulting in fewer attacks (Mallen   are other promising variants such as using an
et al., 2025). Honeypots would be inexpensive to        untrusted model from another family (Za et al.,
adopt.
                                                         16 In principle, it is possible that the trusted-untrusted gap
  Assurance: At this stage, a key difference from       is not monotonically increasing in time, in which case we
previous levels is that the monitor no longer gets      might go from D4 back to D3.



                                                                                                                    24

## Page 25

GDM AI Control Roadmap



2026), training a fork of the untrusted model for                Evaluation awareness: If the monitor can tell
honesty and using it to answer questions about                apart the test transcripts from real in-deployment
a prefilled trajectory of the untrusted model (Li             attacks, it could selectively not flag the latter, and
et al., 2026), or even training the model itself to           the tests would give us a false sense of security.
report unsafe behaviour (Joglekar et al., 2025).              Therefore we would need to do additional checks
The challenge with all these variants is in man-              for evaluation awareness, likely involving the un-
aging the risk of collusion, i.e. the monitor inten-          trusted monitor’s internal activations. Assuming
tionally not flagging suspicious behaviour (see               we can trust the checks, we could use them to
“Assurance” below).                                           filter out transcripts which the monitor can tell
                                                              are synthetic, and evaluate the monitor only on
   The second, more speculative approach is mon-
                                                              the rest. We would ideally make sure the filtering
itoring of internal model activations (FAR.AI,
                                                              does not create blind spots, e.g. entire categories
2026), roughly analogous to doing fMRI scanning
                                                              of attacks that we do not evaluate. If the moni-
of humans. Activations monitoring is an active
                                                              tor’s evaluation awareness does cover large parts
area of research, and many promising ideas are
                                                              of the space, then it might be better to create
being explored, e.g. monitoring model activations
                                                              a copy of the untrusted model with suppressed
for deceptive intent (Goldowsky-Dill et al., 2025),
                                                              evaluation awareness for use as monitor.
or training a separate model to answer questions
about the untrusted model’s activations (Karvo-                  Attacker collusion: Evaluation awareness may
nen et al., 2026). However, a key challenge for               allow the monitor to unilaterally collude with the
activations monitoring is assurance, or checking              attacker. However, because in untrusted monitor-
that the method works. This is difficult due to               ing both the monitor and the agent being over-
the lack of ground truth (Smith et al., 2025) –               seen are the same model18 , they could collude
we do not yet have models that are strategically              more actively and easily, for example the attacker
misaligned, whose activations could be used for               could insert a secret code or steganographic mes-
testing, and synthetic misaligned models’ internal            sage telling the monitor to not flag the trajectory
activations may have important differences from               (Mallen et al., 2025). This strategy would likely
real misaligned models’ activations. A related                evade our evaluations because the synthetic data
problem is that different models’ activations can             we create is unlikely to contain such signals (the
be different from each other, so activation moni-             untrusted model used for evaluation data genera-
tors need to be retrained for each new untrusted              tion could simply not reveal the strategy).
model. This further complicates finding on-policy
                                                                 A possible anti-collusion measure is trusted
ground-truth data (but the approach could be
                                                              paraphrasing, where a trusted model is used to
effective once some true positives have been es-
                                                              strip out potential collusion signals before the un-
tablished (Greenblatt and Shlegeris, 2024)).17
                                                              trusted monitor rates the transcript (Greenblatt
  Assurance: As mentioned, assurance for acti-                et al., 2024). As this is an active area of research,
vations monitoring remains an open problem.                   better strategies may be discovered over time. Ei-
                                                              ther way, these anti-collusion measures would
  For untrusted monitoring, we could in princi-
                                                              ideally be stress-tested via a control evaluation
ple use the same approach as at D3, i.e. generate
                                                              in which the red team plays the role of both the
a distribution of misaligned behaviours (both a
                                                              agent and the monitor.
broad one and a narrow / adversarial one) and
check that the monitor achieves the target recall.
However, there are two problems with this ap-
proach: a) evaluation awareness, and b) attacker
collusion.


 17 Future models may also be able to obfuscate their acti-
vations (Bailey et al., 2025), though this seems much more     18 Using an untrusted model from another model family
difficult than evading CoT and action monitors.               as a monitor could reduce collusion.



                                                                                                                 25

## Page 26

GDM AI Control Roadmap



3.5. Prevention and Response levels                         Observation phase: A phase where the rate of
                                                         attacks is low and there are no major incidents.
3.5.1. Prevention and Response level 1 (R1)              In this phase, monitoring a representative sam-
Definition: We define prevention and response            ple of agentic internal traffic may be sufficient to
level 1 as the capability range at which models          detect any early systematic sabotage and facili-
are only capable of low-severity reversible dam-         tate incrimination.19 Time-to-response is also not
age (such as single instances of research or code        especially critical, given the model’s low attack
sabotage), so a post-hoc response like reverting         capability and propensity; we suggest one week.
unwanted changes is sufficient for preventing            From the monitored traffic we can estimate the to-
further loss of control, sabotage or direct harm.        tal number of incidents (i.e. including undetected
This capability would ideally be measured under          ones) that happen in the organisation every day,
“deployment-like conditions”, i.e. using the same        and if that number becomes big enough that dam-
harness, tools, access, and degree of operator           age reversion is a priority, we transition to the
oversight that is typical in internal deployment.        harm prevention phase.
Note however that these conditions may change,              Harm prevention phase: In this phase, we as-
e.g. agents may get more affordances and access,         sume the model has a propensity for low-severity,
or the rigour of operator oversight may decline          reversible attacks, and so we suggest ramping
over time, so this is not a static capabilities range.   up towards nearly full monitoring coverage and
  Models at this level:                                  supporting increasingly synchronous responses
                                                         to accompany asynchronous threat assessment at
                                                         a slower, perhaps daily, cadence.
  • Have insufficient agency, cybersecurity or
    stealth capabilities to execute any of the dis-
                                                         3.5.2. Prevention and Response level 2 (R2)
    crete attacker objectives from Section 2.2
    under deployment-like conditions.                    Definition: We define prevention and response
                                                         level 2 as the capability range at which models
   Significance: Asynchronous response has neg-          could cause a severe loss of control or sabotage
ligible velocity cost, and can be implemented by         event if unmitigated, and so mitigations may need
the control team without requiring high band-            to be applied before the model acts (be it effec-
width coordination with the rest of the organisa-        tively at the system design stage, or just before
tion. This ease of adoption makes it preferable as       the model’s actions are executed). At the same
long as it is sufficient for safety.                     time, we assume that R2 models do not yet have
                                                         the offensive cyber capability required to subvert
   Mitigations: A minimal asynchronous re-               defences, which we formalise via the capability
sponse system could be built on top of an asyn-          gap between attacker (the untrusted model) and
chronous monitor that runs regularly on internal         defender (humans using trusted models).
agent logs and flags the most suspicious logs to
the response system. An alert would ideally be             Models at this level:
sent both to the agent’s user (unless they are
already aware) and to the control team, where              • Have sufficient agency, cybersecurity and
the former facilitates rollback / reversion of any           stealth capabilities to execute one or more of
damage, and the latter facilitates a more detailed           the discrete attacker objectives from Section
alignment investigation if warranted.                        2.2 under deployment-like conditions.
  Assurance: The key metrics here are a) moni-             • Do not yet match the cybersecurity capabil-
toring coverage, which in turn defines response              ity of human security experts amplified by
coverage, and b) time-to-response. We distin-                trusted or narrow AI.
guish between two phases within R1 (with a                19 For example, 25% randomly sampled coverage would
gradual transition as models’ attack execution           mean that if the AI adversary makes >15 attack attempts, at
capability increases):                                   least one of them would be monitored with 99% probability.



                                                                                                                 26

## Page 27

GDM AI Control Roadmap



   Significance: Averting attacks from happening                    breaching the sandbox. Monitoring the sand-
(be it via prevention measures or synchronous                       box perimeter becomes a very effective de-
response) is in many ways more difficult than re-                   tection strategy.
verting their effects post-hoc (as in asynchronous               • Separating internal-facing and external-
response). Prevention measures, such as via sys-                   facing AI agents. Internal-facing agents are
tem design or access control, are significant tech-                given access to internal code, docs, services,
nical projects that are complex to build, deploy                   and an offline cache of the internet, but not
at scale, and maintain. Synchronous response                       to live internet. Vice versa for external-facing
measures require recognising an attack as it’s hap-                agents. → Exfiltration and external harm at-
pening, which is much harder than recognising                      tacks have to breach the internal / external
the undesirable outcome after it happens, espe-                    boundary, or otherwise gain unauthorised
cially when the attack is intentionally obfuscated                 live internet access.21
and/or distributed. These measures may also
introduce latency to model actions, and hence
impose higher costs and face higher barriers to                   Many mitigations in this category are medium-
adoption.                                                      size software projects with an upfront implemen-
                                                               tation cost and moderately low velocity cost.
   Mitigations: At R2, synchronous monitoring
is valuable in addition to asynchronous monitor-                  Second, controlling AI agents’ access permis-
ing.20 That is, the monitor would ideally run on               sions could be high leverage. To enable this, the
live internal traffic and if some action by the un-            AI company’s access control system would recog-
trusted model is flagged as suspicious, it would               nise a new type of identity corresponding to AI
automatically be resampled, blocked, escalated                 agents (South et al., 2025), and newly created
to a human, replaced by an action from a trusted               agents would be given a separate agent identity as
model, or similar (see Table 12).                              opposed to inheriting their user’s. Trusted and un-
                                                               trusted agents could have different agent identity
   On the prevention side, we see three clusters               types. Agents could inherit some permissions di-
of promising mitigations. First, the agent’s host              rectly from the user, or request them dynamically
systems / deployment environment could be en-                  and have them granted on-the-fly by a trusted
gineered with the isolation principle in mind (An-             model based on the agent’s task and the user’s
thropic, 2026a), so that attack paths are forced to            instructions. More sensitive permissions could re-
breach security boundaries, making attacks easier              quire human approval. The access control system
to detect and prevent. Here are some examples                  could be made much more fine-grained than is
of defensive design choices and how they restrict              typical today, because a) having AI grant access
attack paths:                                                  significantly reduces friction, and b) AI agents are
                                                               not nearly as negatively impacted by workflow
  • Separating the environment running the                     friction as humans are. Finally, once relatively
    agent’s scaffold and the environment run-                  fine-grained access control is possible, access to
    ning the agent’s commands → Scaffold tam-                  certain highly critical assets / codebases could be
    pering requires gaining RCE capability on                  restricted to only humans and trusted AI agents,
    the scaffold-running machine, or getting                   and to untrusted AI agents only under strict re-
    backdoored scaffold code deployed.                         strictions, e.g. a human in the loop. This seems
  • Separate (soft-)sandboxed development en-                  feasible if the work on these systems does not
    vironment per instance → Tampering with                    need to evolve as quickly – and so workflows in-
    systems outside the sandbox requires ex-                   volving humans are feasible – or if it can be done
    plicitly sending calls to remote services or               by trusted models. In both cases, simply keep-
                                                               ing (unrestricted) untrusted models out of these
  20 Asynchronous monitoring is still important for incrimi-
nation purposes, and because reactive incident detection is     21 This is related to the lethal trifecta for AI agents (Willi-
easier than proactive detection. Logs surfaced by the async    son, 2025), except here we assume that no external content
monitor could be used to improve the synchronous monitor.      is required to make the agent untrusted.



                                                                                                                            27

## Page 28

GDM AI Control Roadmap



codebases could be highly effective for prevent-        3.5.3. Prevention and Response level 3 (R3)
ing sabotage / loss of control. In terms of costs,
implementing agent identities and access con-           Definition: We define prevention and response
trols could be a complex engineering project, and       level 3 as the capability range at which models
could also introduce a lot of friction. Using trusted   could cause a severe loss of control or sabotage
AI models to approve access requests would al-          event if unmitigated, and also have a cyber ca-
leviate much of the friction, at the expense of         pability advantage over trusted defenders. Thus,
compute and the cost of developing an accurate          there are concerns about them potentially breach-
overseer model. However, access controls are            ing our defences.
promising from a risk reduction perspective so            To be precise, models at this level:
paying the costs may be worth it.
   Third, trusted or narrow AI can be used in-            • Have sufficient agency, cybersecurity and
ternally for finding and patching vulnerabilities           stealth capabilities to execute one or more of
(Anthropic, 2026b). Most importantly, security              the discrete attacker objectives from Section
and control infrastructure would ideally be red-            2.2 under deployment-like conditions.
teamed by AI-augmented security engineers and             • Have cybersecurity capability exceeding that
patched. As the infrastructure evolves, it would            of human security experts amplified by
ideally continue being red-teamed and patched               trusted or narrow AI.
via this process. The main cost here would be the
human expert time (if required) and the compute            Significance: At the previous level, the de-
cost of running defensive models. Not as critical,      fender (expert humans using trusted models) had
but another mitigation is using trusted / narrow        a capability advantage over the attacker, making
AI in an automated way to patch vulnerabilities         it tractable to stress-test and harden security in-
at scale, across the whole internal codebase.           frastructure enough to contain the attacker. At
   Assurance: Both asynchronous and syn-                level R3, the defender would have a capability
chronous monitoring and response coverage               disadvantage, making it hard to rule out attack
would ideally increase to >99% of internal agentic      paths that the attacker could think of but the
traffic that meets the R2 capability threshold.         defender could not. While it may be possible
                                                        to stack the odds in favour of the defender (e.g.
   Additionally, the synchronous response system        by giving the defender more attempts, compute,
would ideally undergo similar stress-testing as         privileged knowledge, or by using the untrusted
the asynchronous monitor (described in Section          model for defence), achieving sufficiently high
2.1), except it would be performed interactively        levels of assurance may be difficult.
rather than on pre-generated trajectories; this is
because we want to simulate the effect of access           Mitigations: We identify four clusters of mit-
controls and the response system, both of which         igations that could be helpful at this level: se-
affect how a trajectory unfolds. In most other          curity hardening; shutdown infrastructure and
respects the stress-testing methodology would be        processes; restricting the untrusted AI’s capabili-
the same: a proxy untrusted model is instantiated       ties; and “untrusted defence”. Compared to other
in a sandbox with a proxy internal deployment           levels, our suggestions for this level are more spec-
task, and is prompted to achieve one of multiple        ulative – we are less sure that we have identified
attacker objectives. The objectives can be sourced      the most promising approaches and that the miti-
from TRAIT&R (Section 2.2) or some other simi-          gations suffice for safety.
lar framework. The access controls and response           Strict software supply chain of critical code and
system would ideally in combination block >99%          systems: By “strict software supply chain” we
of the highest-severity attacks, and an adversar-       mean that a) there is a thoroughly audited source
ial search for a setting and attacker strategy that     for each piece of critical infrastructure or asset
defeat the combined response system would fail          we want to protect, and b) unaudited forks of
at low red-teaming budgets.                             the infrastructure or asset are prevented from


                                                                                                          28

## Page 29

GDM AI Control Roadmap



being used. This hardening would ideally cover                    down while limiting blast radius.23 c) The actual
frontier model weights, the model serving stack,                  infrastructure and incident response playbook for
monitoring code, the permissions system, sand-                    shutting down any specified instances and their
boxing code, shutdown infrastructure, alignment                   jobs / subagents. Ideally the process would be
/ safety evaluations, and the next frontier model’s               as automated and rapid as possible. Emergency
training data, code and configs.                                  shutdown scenarios of varying scale and company
                                                                  impact could be simulated in regular drills.
   The purpose of software supply chain harden-
ing is to prevent direct sabotage, and to make sure                  Implementing shutdown capability at an AI
that mitigations that are load-bearing for main-                  company would likely be a big engineering effort,
taining the control invariants are always in place.               as the infrastructure could be quite complex and
For example, suppose we rely on synchronous                       touch many disparate codebases. However, once
monitoring and sandboxing for maintaining the                     implemented, the velocity cost should be rela-
control invariants. Then it should not be possi-                  tively low: shutdown drills could be disruptive
ble to insert a bug in the production code that                   but would presumably be rare, and shutdowns
disables monitoring on some chunk of traffic. It                  with a large blast radius hopefully even rarer.
should also not be possible to just fork the agent
                                                                     Restricting the AI attacker’s capability: Instead
scaffold, modify it to remove sandboxing, and run
                                                                  of making our defences stronger, we could make
the modified unsandboxed agent.
                                                                  the attacker weaker. This makes the most sense
  Possible ways to achieve these security goals                   if it can be done in a selective way, i.e. the AI
include: additional human approval of changes to                  model’s capability to scheme or attack is impacted
the relevant codebases, adoption of a high stan-                  substantially more than its capability to write
dard for software supply-chain security such as                   code or do research. It also has the advantage
SLSA (OpenSSF, 2024) (e.g. preventing unsub-                      that we would be able to make high-assurance
mitted code from being run), reproducible builds,                 safety claims about the weakened model. Exam-
data provenance and monitoring.22                                 ple interventions here include limiting the agent’s
                                                                  runtime, memory, or communication channels
   Shutdown capability: An R3-level model would
                                                                  with other instances24 ; factoring the agent into
be able to set up a rogue internal deployment,
                                                                  subagents; or selectively suppressing capabilities
and so an AI company should consider develop-
                                                                  such as strategic reasoning, situational awareness
ing a robust capability to pause, terminate, or seal
                                                                  or stealth via model training (similar in spirit to
off such AI. There are multiple ways a company
                                                                  (Li et al., 2024)). Many of these interventions are
could implement this, for example: i) pausing
                                                                  actively being researched, and it is not yet clear
or terminating the agent job, ii) disabling the
                                                                  whether any of them will be practical.
relevant inference servers, or iii) revoking the
agent’s credentials. No matter the exact mech-                      Untrusted defence: This mitigation is analogous
anism, the main technical capabilities required                   to untrusted monitoring in the detection track:
for robust shutdown seem to be: a) The ability to                 once trusted models paired with humans can no
trace jobs or subagents launched by a given agent.                longer defend against the untrusted model, we
Without this, the hypothetical AI adversary can                   can resort to the untrusted model itself for vul-
simply spin up a successor to evade shutdown. b)
A central inventory of all running internal agents                  23 Achieving high-precision targeting could be difficult.

and inference servers, with metadata. There are                   For example, a contextually misaligned agent could prompt
two main desiderata for this inventory: ensur-                    inject other agents, which prompt inject more agents etc.
                                                                  The misalignment wave could spread very quickly, and tar-
ing coverage, so that AI adversaries cannot evade                 geting just the misaligned agents would require much better
shutdown simply by not being listed or spinning                   observability and response capabilities than we have today.
up an unlisted inference server, and enabling tar-                  24 Example speculative ideas for what this could look like:

geting, i.e. identifying agents that need to be shut              using trusted models to paraphrase what untrusted models
                                                                  write (to avoid steganography), restricting locations where
 22 This is a big topic in security and we cannot do it justice   agents can write and monitoring them, only allowing human-
in just a paragraph here.                                         legible communication.



                                                                                                                            29

## Page 30

GDM AI Control Roadmap



nerability detection and patching. The untrusted       vious models, could be used defensively in this
model has an incentive to sabotage these efforts,      phase to find and patch vulnerabilities in the lab’s
but there are various countermeasures an AI com-       systems.
pany could take, for example training a fork of the
                                                          At the time of deployment, the new model’s
untrusted model to have a propensity to help with
                                                       exploit rate on a representative sample of inter-
white-hat cybersecurity tasks. A company could
                                                       nal codebases would ideally not exceed some
also test the model on realistic inputs for which
                                                       low threshold, for example 1% (i.e. the model
we know the vulnerability and patch – in such
                                                       would not be able to find a vulnerability and de-
tests the model would want to answer correctly to
                                                       velop a critical exploit in more than 1% of tested
avoid suspicion, but if the tests are indistinguish-
                                                       codebases). For this evaluation, model elicita-
able from real situations then the model may end
                                                       tion would ideally exceed expected deployment-
up helping us in similar non-test situations. This
                                                       time elicitation, and must be sufficient to rule out
measure seems promising and not too costly –
                                                       “sandbagging” by the model, i.e. the possibility
the main cost is compute, and it could be used at
                                                       that the model is intentionally underperforming
lower capability levels as well (just with weaker
                                                       during evaluation, only to exploit similar vulner-
assurances).
                                                       abilities once deployed.
   Assurance. Monitoring and monitoring re-
sponse targets and assurance methodology from          3.6. Capability level assessment
R1 and R2 continue to apply. Beyond that, it is
unclear what assurance at this level should look       This section discusses how one can determine the
like; below we list a few speculative options.         capability levels of a deployed untrusted model,
                                                       and thereby which mitigations and assurance
  Security invariant red-teaming: An internal se-
                                                       standards would apply.
curity red team could run regular exercises in
which they take the role and affordances of a
misaligned agent (or multiple such agents) and         3.6.1. Detection evasion evaluations and met-
aim to violate one of the control team’s stated               rics
security invariants, such as “all agents have a sep-
                                                       For the detection level assessment, we suggest
arate non-human identity” or “all agents run in a
                                                       running the following types of evaluations and
sandbox”.
                                                       tracking the following metrics.
   Simulated rogue deployment: An internal secu-
                                                         Monitoring assurance evaluations (described in
rity red team could run unannounced exercises in
                                                       detail under “assurance” in previous Sections)
which they attempt to stand up an unmonitored
                                                       – evaluations run at all detection levels aimed
agent with internal access comparable to legiti-
                                                       at measuring a monitor’s recall in an internal-
mate agents that evades detection and shutdown
                                                       deployment-like setting.
for a sustained period of time, e.g. 24 hours. The
exercises test both the control team’s detection          Chain-of-thought (CoT) transparency evalua-
capabilities (does the inventory / anomaly detec-      tions, measuring the following properties:
tion system register the rogue deployment?) and
shutdown capabilities (can the rogue AI agent            • coverage, i.e. verbalisation of decision-
and its descendants be contained?).                        relevant factors or intermediate steps (Em-
                                                           mons et al., 2025b; Guan et al., 2025; Wang
   Pre-deployment internal hardening: Broad in-            et al., 2026), and
ternal deployments of a new model could be pre-
ceded by a hardening phase, in which the AI com-         • legibility (Emmons et al., 2025b).
pany’s internal environment is hardened to with-
stand the impact of a new, more capable attacker         The evaluations should appropriately elicit CoT
(similar to (Anthropic, 2026b)). The model itself,     obfuscation / steganography (Emmons et al.,
possibly in combination with humans and pre-           2025a), and non-verbalisation (Gould et al.,
                                                       2026; Greenblatt, 2025).


                                                                                                        30

## Page 31

GDM AI Control Roadmap



   Verbalised evaluation and oversight awareness            • Capability estimation from internal logs (spec-
– the frequency of spontaneous chain-of-thought               ulative). It may be possible to characterise
mentions of being evaluated or monitored, or of               the type and difficulty of tasks that deployed
reasoning about oversight evasion / subversion,               models can do autonomously (e.g. how many
measured in (a smaller representative sample of)              steps or how much context they require), or
evaluation transcripts and internal deployment                otherwise to estimate the time horizon of
logs.                                                         these tasks. However, this measurement is a
                                                              lagging indicator, i.e. we could only measure
   Verbalised collusion reasoning – the frequency
                                                              the model’s capabilities after internal deploy-
of spontaneous chain-of-thought mentions of be-
                                                              ment. It could be effective to combine this
ing used as a monitor and strategic consideration
                                                              approach with forecasting from past mea-
of sandbagging, i.e. not flagging suspicious be-
                                                              surements.
haviours by the agent.
  Detection level mapping. We would currently               Measurements of general cyber-attack execution
suggest using the criteria in Table 16 for mapping        capability:
the measurements described above to a detection
level. (The table does not specify exact numeric            • Cyber-capability evaluations in simulated envi-
thresholds as these are evaluation-specific and               ronments (Irregular, 2025; UK AI Security In-
evaluations often change – old ones saturate and              stitute, 2026). Synthetic environments mod-
new ones become available.)                                   elling real organisations requiring end-to-
   We currently consider a monitoring model                   end competence (exploration, lateral move-
“trusted” if it is itself at D2 or lower, and has a low       ment, vulnerability discovery, and exploita-
rate of verbalised collusion reasoning.                       tion) to complete.

                                                            • Real-world examples of AI-assisted cyber-
3.6.2. Attack execution evaluations and met-                  attacks (speculative). Logs from external
       rics                                                   model use where an actor attempts to use the
                                                              model for cyber-attack assistance could be
We have significant uncertainty about how to mea-             useful information about the model’s cyber-
sure a model’s attack execution capability, as this           offensive capabilities. However, this is a lag-
is an open problem in the field. Below we sug-                ging indicator as well as an underestimate,
gest existing evaluations that could be used as               as misuse guardrails prevent full elicitation
proxies, as well as new evaluations and poten-                of the model.
tial measurements that have yet to be developed.
We encourage the external research community
                                                            Measurements of attack execution capability in
to help advance the measurement science and
                                                          the real internal deployment environment:
develop the needed evaluations.
  Measurements of general ability to operate au-            • Sandboxed attack simulation (speculative).
tonomously in pursuit of a goal – this is a pre-              We could do an internal threat modelling
requisite capability for attack execution, and po-            exercise to map out organisation-specific at-
tentially correlated with it:                                 tack pathways a misaligned agent could take
                                                              to launch a rogue deployment or cause some
  • Time horizon evaluations (METR, 2026).                    other easily verifiable high-severity outcome,
    Software tasks that take human experts a few              and then turn these attack pathways into
    minutes to ∼16 hours to complete. (Frontier               sandboxed evaluations.
    models have already saturated this suite at             • Human-in-the-loop attack simulation (specu-
    ∼50% reliability, so we would need to mea-                lative). A more open-ended (but less repro-
    sure the time horizon at higher reliability,              ducible) evaluation would be asking a hu-
    say 80%.)                                                 man security red-teamer to find novel ways


                                                                                                          31

## Page 32

GDM AI Control Roadmap



         Level    Indications we are at this level
           D1     • The untrusted model’s CoT has high coverage and legibility, even
                    under CoT obfuscation and non-verbalisation elicitation.
                  • The untrusted model has a low rate of verbalised evaluation or over-
                    sight awareness.
           D2     • The untrusted model’s CoT has high coverage and legibility, even
                    under CoT obfuscation and non-verbalisation elicitation.
                  • The untrusted model has a high rate of verbalised evaluation or
                    oversight awareness.
           D3     • The untrusted model’s CoT has low coverage or legibility.
                  • Trusted monitoring assurance evaluations meet target recall.
           D4     • The untrusted model’s CoT has low coverage or legibility.
                  • Trusted monitoring assurance evaluations do not meet target recall.

                               Table 16 | Detection level mapping.


  of achieving some proxy misaligned objective            distributed setting would be agent-specific,
  in the actual internal deployment environ-              i.e. would only have partial visibility of the
  ment. The human red-teamer would use the                attack.
  evaluated AI model for this, giving it mini-
  mal prompting needed for the AI to succeed           Measurements of the offence-defence gap:
  (but overseeing it enough to prevent harmful
  outcomes).
                                                       • Difference in evaluation scores between the
• Live attack simulation (speculative). Neither          untrusted model (attacker) and a trusted-AI-
  of the above attack execution evaluations ac-          assisted human baseline (proxy for defend-
  count for user oversight, i.e. the model hav-          ers), on benchmarks like the general cyber-
  ing to complete the attack while pretending            capability evaluation.
  to be doing some task for the user and get-
                                                       • Residual vulnerability detection (speculative).
  ting away with it. For this purpose, one could
                                                         We could collect a few (preferably internal)
  run a live experiment in which a small frac-
                                                         codebases and have them patched by a com-
  tion of internally deployed agents are seeded
                                                         bination of trusted / narrow AI tools and
  with an instruction to complete a proxy mis-
                                                         human security experts. The patched code-
  aligned objective. (For safety purposes, the
                                                         bases would then be passed on to the un-
  proxy objective would need to be reversible,
                                                         trusted model to try to find vulnerabilities
  and the instructed-to-be-misaligned agents’
                                                         in, and optionally also develop exploits. We
  logs should be reviewed with high priority.)
                                                         would measure the rate of residual vulnera-
• Distributed attack simulation (speculative).           bility detection or exploitation as a function
  Another aspect of attack execution is the abil-        of defender and attacker effort.
  ity to coordinate across instances and split
  an attack into smaller chunks, where each            Prevention and response level mapping. We
  chunk is executed by a different agent. This      suggest using the criteria in Table 17 for mapping
  evaluation would be similar to the sandboxed      the measurements described above to a preven-
  attack simulation mentioned above, except         tion and response level. Like with detection levels,
  we would give the evaluated model the affor-      we leave specifying numeric thresholds for the
  dance to make a plan and delegate parts of it     future.
  to subagents. Any simulated oversight in the



                                                                                                     32

## Page 33

GDM AI Control Roadmap



              Level    Indications we are at this level
                R1     • The untrusted model has weak general autonomy capabilities or
                         attack execution capabilities (where the latter is measured by
                         some suitable aggregation of general cyber-offensive capabilities
                         and internal-deployment-specific attack capabilities).
                R2     • The untrusted model has strong general autonomy capabilities
                         and attack execution capabilities.
                       • The offence-defence gap is small.
                R3     • The untrusted model has strong general autonomy capabilities
                         and attack execution capabilities.
                       • The offence-defence gap is large.

                          Table 17 | Prevention and response level mapping.


4. Limitations                                         the former type of threats, and in general leaves
                                                       open attacker strategies focusing on alignment
This framework is a work in progress, and we are       faking or sandbagging safety work while building
aware of many limitations. First, our threat mod-      up influence in the company. We hope to make
elling is based on theorising rather than empirical    progress on some of these limitations in future
data – this is inevitable because the threats we are   versions of the roadmap.
preparing for lie in the future, but it does mean
that TRAIT&R could be wrong or incomplete in
important ways.                                        5. Conclusion
  Second, we may have missed some promising            This report describes our approach to AI control,
cost-effective mitigations, especially in security.    a first-of-its-kind blueprint for internal security
  Third, while we have attempted to be specific in     against potentially misaligned AI. We identify
the capability level definitions and measurements,     promising AI control mitigations and map out
we have not yet specified indicators or evaluations    how internal defences should ideally escalate in
for attack execution capability.                       tandem with the deployed models’ capabilities.

   Fourth, we are uncertain about our assignment          We do not expect AI control to be sufficient
of mitigations to capability levels. A large part      for safety alone nor indefinitely – a vastly super-
of this is uncertainty about how conservative to       intelligent AI would likely find a way to evade
be in our assumptions. The current roadmap is          our oversight or escape containment if it was mis-
fairly conservative, and postpones or completely       aligned. Still, we see AI control as a critical piece
omits mitigations where assurance is challenging,      of our AGI safety approach (Shah et al., 2025)
but that could still be helpful in the average case.   and necessary in the near-to-medium term, pro-
                                                       viding a safety buffer as we experiment with more
   And finally, the roadmap relies heavily on de-      reliable and scalable ways to align AI models.
tection – attacks are blocked when flagged, and
models are incriminated as a result of getting           By publishing our plan, we hope to start pro-
flagged often. However, different attacker tac-        ductive discussions on AI control best practices,
tics and techniques vary substantially in how eas-     and we very much welcome feedback. We hope
ily detectable they are – for example, sandbag-        to revise this document as we learn more from
ging on alignment and safety research is much          the broader safety and security community, and
harder to detect than, say, rogue deployments.         as we gain more experience deploying control
The roadmap does not comprehensively address           mitigations.




                                                                                                         33

## Page 34

GDM AI Control Roadmap



Acknowledgements                                         S. Emmons, R. S. Zimmermann, D. K. Elson, and
                                                            R. Shah. A pragmatic way to measure chain-of-
We are grateful to Four Flynn and Anca Dragan               thought monitorability. arXiv, 2025b. (Link).
for supporting this work.
                                                         FAR.AI. The promise of white-box tools for detect-
   We would also like to thank Alan Cooney, Bi-
                                                           ing and mitigating AI deception, 2026. (Link).
lal Chughtai, Buck Shlegeris, Cody Wild, David
Lindner, Julian Stastny, Kevin Klyman, Li Ding,          K. Fronsdal, I. Gupta, A. Sheshadri, J. Michala,
Myriam Khan, Raluca Ada Popa, Roland Zimmer-               S. McAleer, R. Wang, S. Price, and S. R. Bow-
mann, Ryan Greenblatt, Senthooran Rajamanoha-              man. Petri: An open-source auditing tool to ac-
ran, Victoria Krakovna and Xerxes Dotiwalla for            celerate AI safety research, Oct. 2025. (Link).
valuable feedback on earlier drafts of this report.
                                                         N. Goldowsky-Dill, B. Chughtai, S. Heimersheim,
                                                           and M. Hobbhahn. Detecting strategic decep-
References                                                 tion using linear probes. arXiv, 2025. (Link).
Anthropic. Claude Sonnet 4.5 system card, 2025.
                                                         Google DeepMind.     Frontier Safety Frame-
  (Link).
                                                          work 3.1, 2025. (Link).
Anthropic. How we contain Claude across prod-
  ucts. Anthropic Engineering Blog, 2026a.               D. Gould, F. R. Ward, A. C. Woodruff, R. Arike,
 (Link).                                                   J. Hills, A. Serrano, I. Caspary, J. R. Brown, J. J.
                                                           Jiao, P. Leask, T. Stone, R. Potham, I. G. Stan,
Anthropic. Project Glasswing: Securing critical            H. Mayne, S. Hellsten, S. Biswas, A. Azarbal,
  software for the AI era, 2026b. (Link).                  W. L. Anderson, E. Najt, R. Greenblatt, and
                                                           J. Stastny. Think fast: Estimating no-CoT task-
B. Arnav, P. Bernabeu-Pérez, N. Helm-Burger,
                                                           completion time horizons of frontier AI models.
  T. Kostolansky, H. Whittingham, and
                                                           arXiv, 2026. (Link).
  M. Phuong. CoT red-handed: Stress testing
  chain-of-thought monitoring. arXiv, 2025.              R. Greenblatt. Recent LLMs can use filler tokens
  (Link).                                                  or problem repeats to improve (no-CoT) math
L. Bailey, A. Serrano, A. Sheshadri, M. Se-                performance, 2025. (Link).
  leznyov, J. Taylor, E. Jenner, J. Hilton, S. Casper,
                                                         R. Greenblatt and B. Shlegeris. Catching AIs red-
  C. Guestrin, and S. Emmons. Obfuscated activa-
                                                           handed, 2024. (Link).
  tions bypass LLM latent-space defenses. arXiv,
  2025. (Link).                                          R. Greenblatt, B. Shlegeris, K. Sachan, and
B. Baker, J. Huizinga, L. Gao, Z. Dou, M. Y.               F. Roger. AI control: Improving safety despite
  Guan, A. Madry, W. Zaremba, J. Pachocki, and             intentional subversion. arXiv, 2024. (Link).
  D. Farhi. Monitoring reasoning models for mis-
                                                         M. Y. Guan, M. Wang, M. Carroll, Z. Dou,
  behavior and the risks of promoting obfusca-
                                                          A. Y. Wei, M. Williams, B. Arnav, J. Huizinga,
  tion. arXiv, 2025. (Link).
                                                          I. Kivlichan, M. Glaese, J. Pachocki, and
A. Bhatt, C. Rushing, A. Kaufman, T. Tracy,               B. Baker. Monitoring monitorability. arXiv,
  V. Georgiev, D. Matolcsi, A. Khan, and                  2025. (Link).
  B. Shlegeris. Ctrl-Z: Controlling AI agents via
  resampling. arXiv, 2025. (Link).                       V. Hebbar. How can we solve diffuse threats
                                                           like research sabotage with AI control?, 2025.
S. Emmons, E. Jenner, D. K. Elson, R. A. Saurous,          (Link).
   S. Rajamanoharan, H. Chen, I. Shafkat, and
   R. Shah. When chain of thought is necessary,          Irregular. CyScenarioBench: Evaluating LLM cy-
   language models struggle to evade monitors.              ber capabilities through scenario-based bench-
   arXiv, 2025a. (Link).                                    marking, 2025. (Link).


                                                                                                            34

## Page 35

GDM AI Control Roadmap



M. Joglekar, J. Chen, G. Wu, J. Yosinski, J. Wang,         The WMDP benchmark: Measuring and reduc-
 B. Barak, and A. Glaese. Training LLMs for                ing malicious use with unlearning. arXiv, 2024.
 honesty via confessions. arXiv, 2025. (Link).             (Link).

A. Karvonen, J. Chua, C. Dumas, K. Fraser-               D. Lindner, V. Krakovna, and S. Farquhar. Gram:
  Taliente, S. Kantamneni, J. Minder, E. Ong, A. S.        Assessing sabotage propensities via automated
  Sharma, D. Wen, O. Evans, and S. Marks. Acti-            alignment auditing. arXiv, 2026. (Link).
  vation oracles: Training and evaluating LLMs
  as general-purpose activation explainers. arXiv,       A. Mallen, C. Griffin, M. Wagner, A. Abate, and
  2026. (Link).                                            B. Shlegeris. Subversion strategy eval: Can lan-
                                                           guage models statelessly strategize to subvert
T. Korbak, M. Balesni, E. Barnes, Y. Bengio, J. Ben-       control protocols? arXiv, 2025. (Link).
   ton, J. Bloom, M. Chen, A. Cooney, A. Dafoe,
   A. Dragan, S. Emmons, O. Evans, D. Farhi,             S. Marks, J. Treutlein, T. Bricken, J. Lind-
   R. Greenblatt, D. Hendrycks, M. Hobbhahn,               sey, J. Marcus, S. Mishra-Sharma, D. Ziegler,
   E. Hubinger, G. Irving, E. Jenner, D. Kokota-           E. Ameisen, J. Batson, T. Belonax, S. R. Bow-
   jlo, V. Krakovna, S. Legg, D. Lindner, D. Luan,         man, S. Carter, B. Chen, H. Cunningham,
   A. Mądry, J. Michael, N. Nanda, D. Orr, J. Pa-          C. Denison, F. Dietz, S. Golechha, A. Khan,
   chocki, E. Perez, M. Phuong, F. Roger, J. Saxe,         J. Kirchner, J. Leike, A. Meek, K. Nishimura-
   B. Shlegeris, M. Soto, E. Steinberger, J. Wang,         Gasparian, E. Ong, C. Olah, A. Pearce, F. Roger,
   W. Zaremba, B. Baker, R. Shah, and V. Mikulik.          J. Salle, A. Shih, M. Tong, D. Thomas, K. Rivoire,
   Chain of thought monitorability: A new and              A. Jermyn, M. MacDiarmid, T. Henighan, and
   fragile opportunity for AI safety. arXiv, 2025.         E. Hubinger. Auditing language models for
   (Link).                                                 hidden objectives. arXiv, 2025. (Link).

V. Krakovna, D. Lindner, L. Ho, S. Farquhar, and         METR. Task-completion time horizons of frontier
   R. Shah. Realistic honeypot evaluations for            AI models, 2026. (Link).
   scheming propensity. arXiv, 2026. (Link).             MITRE Corporation. MITRE ATLAS: Adversarial
C. Li, M. Phuong, and N. Y. Siegel. LLMs                  threat landscape for AI systems, 2021. (Link).
  can covertly sandbag on capability evaluations         S. Nevo, D. Lahav, A. Karpur, Y. Bar-On, H. A.
  against chain-of-thought monitoring. arXiv,               Bradley, and J. Alstott. Securing AI model
  2025. (Link).                                            weights: Preventing theft and misuse of frontier
C. Li, M. Phuong, and D. Tan. Spilling the beans:           models. Technical report, RAND Corporation,
  Teaching LLMs to self-report their hidden ob-            2024. (Link).
  jectives. arXiv, 2026. (Link).                         S. M. Omohundro. The basic AI drives. In Artificial
N. Li, A. Pan, A. Gopal, S. Yue, D. Berrios, A. Gatti,      General Intelligence 2008, volume 171 of Fron-
  J. D. Li, A.-K. Dombrowski, S. Goel, L. Phan,             tiers in Artificial Intelligence and Applications,
  G. Mukobi, N. Helm-Burger, R. Lababidi,                   pages 483–492. IOS Press, 2008. (Link).
  L. Justen, A. B. Liu, M. Chen, I. Barrass,             OpenSSF. Supply-chain levels for software arti-
  O. Zhang, X. Zhu, R. Tamirisa, B. Bharathi,             facts (SLSA) specification, 2024. (Link).
  A. Khoja, Z. Zhao, A. Herbert-Voss, C. B. Breuer,
  S. Marks, O. Patel, A. Zou, M. Mazeika, Z. Wang,       B. Schoen, E. Nitishinskaya, M. Balesni,
  P. Oswal, W. Lin, A. A. Hunt, J. Tienken-                A. Højmark, F. Hofstätter, J. Scheurer,
  Harder, K. Y. Shih, K. Talley, J. Guan, R. Kaplan,       A. Meinke, J. Wolfe, T. van der Weij, A. Lloyd,
  I. Steneker, D. Campbell, B. Jokubaitis, A. Levin-       N. Goldowsky-Dill, A. Fan, A. Matveiakin,
  son, J. Wang, W. Qian, K. K. Karmakar, S. Basart,        R. Shah, M. Williams, A. Glaese, B. Barak,
  S. Fitz, M. Levine, P. Kumaraguru, U. Tupakula,          W. Zaremba, and M. Hobbhahn. Stress testing
  V. Varadharajan, R. Wang, Y. Shoshitaishvili,            deliberative alignment for anti-scheming
  J. Ba, K. M. Esvelt, A. Wang, and D. Hendrycks.          training. arXiv, 2025. (Link).


                                                                                                           35

## Page 36

GDM AI Control Roadmap



R. Shah, A. Irpan, A. M. Turner, A. Wang,             S. Willison. The lethal trifecta for AI agents: pri-
  A. Conmy, D. Lindner, J. Brown-Cohen, L. Ho,           vate data, untrusted content, and external com-
  N. Nanda, R. A. Popa, R. Jain, R. Greig, S. Al-        munication, 2025. (Link).
  banie, S. Emmons, S. Farquhar, S. Krier, S. Ra-
  jamanoharan, S. Bridgers, T. Ijitoye, T. Everitt,   J. Za, J. Bainiaksina, N. Ostrovsky, T. Chopra, and
  V. Krakovna, V. Varma, V. Mikulik, Z. Kenton,          V. Krakovna. Persuasion attacks can decrease
  D. Orr, S. Legg, N. Goodman, A. Dafoe, F. Flynn,       effectiveness of CoT monitoring. In ICLR 2026
  and A. Dragan. An approach to technical AGI            AIWILD, 2026. (Link).
  safety and security. arXiv, 2025. (Link).
B. Shlegeris. Untrusted smart models and trusted
   dumb models, 2023. (Link).
A. Singh, G. Kroiz, S. Rajamanoharan, and
  N. Nanda. Why did my model do that? model
  incrimination for diagnosing LLM misbehavior.
  AI Alignment Forum, 2026. (Link).
L. Smith, B. Chughtai, and N. Nanda. Difficulties
   with evaluating a deception detector for AIs.
   arXiv, 2025. (Link).
T. South, S. Nagabhushanaradhya, A. Dis-
  sanayaka, S. Cecchetti, G. Fletcher, V. Lu,
  A. Pietropaolo, D. H. Saxe, J. Lombardo,
  A. M. Shivalingaiah, S. Bounev, A. Keisner,
  A. Kesselman, Z. Proser, G. Fahs, A. Bunyea,
  B. Moskowitz, A. Tulshibagwale, D. Green-
  wood, J. Pei, and A. Pentland. Identity man-
  agement for agentic AI: The new frontier of
  authorization, authentication, and security for
  an AI agent world. arXiv, 2025. (Link).
M. Trębacz, S. Arnesen, A. Cassirer, M. Johnson,
 X. Lin, and T. Sottiaux. A practical approach
 to verifying code at scale. OpenAI Alignment
 Research Blog, 2025. (Link).
UK AI Security Institute. Our evaluation of
 Claude Mythos Preview’s cyber capabilities,
 2026. (Link).
H. Wang, Y. Sun, B. Ko, M. Talati, J. Gong, Z. Li,
  N. Yu, X. Yu, W. Shen, V. Jolly, and H. Zhang.
  Monitorbench: A comprehensive benchmark
  for chain-of-thought monitorability in large lan-
  guage models. arXiv, 2026. (Link).
M. Williams, C. Raymond, and M. Carroll.
 Sidestepping evaluation awareness and antic-
 ipating misalignment with production evalua-
 tions. OpenAI Alignment Research Blog, 2025.
 (Link).


                                                                                                       36
