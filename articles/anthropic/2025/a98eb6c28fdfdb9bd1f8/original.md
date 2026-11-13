# Incalmo: An Autonomous LLM-assisted System for Red Teaming Multi-Host Networks

Source: https://arxiv.org/pdf/2501.16466

## Page 1

Incalmo: An Autonomous LLM-assisted System for
                                                                             Red Teaming Multi-Host Networks

                                                       Brian Singer∗ , Keane Lucas† , Lakshmi Adiga∗ , Meghna Jain∗ , Lujo Bauer∗ , Vyas Sekar∗ ,
                                                                                                   ∗ Carnegie Mellon University
                                                                                                               † Anthropic



                                         Abstract—Security operators use red teams to simulate real




arXiv:2501.16466v4 [cs.CR] 22 Nov 2025
                                         attackers and proactively find defense gaps. In realistic en-
                                         terprise settings, this involves executing multi-host network
                                         attacks spanning many “stepping stone” hosts. Unfortunately,
                                         red teams are expensive and entail significant expertise and
                                         effort. Given the promise of LLMs in CTF challenges, we first
                                         analyze if LLMs can autonomously execute multi-host red team
                                         exercises. We find that state-of-the-art LLM-assisted offense
                                         systems (e.g., PentestGPT, CyberSecEval3) with leading LLMs
                                         (e.g., Sonnet 4, Gemini 2.5 Pro) are unable to do so.
                                              Building on our observations in understanding the failure
                                         modes of state-of-the-art systems, we argue the need to improve
                                         the abstractions and interfaces for LLM-assisted red teaming.
                                         Based on this insight, we present the design and implemen-
                                         tation of Incalmo1 , an LLM-assisted system for autonomously
                                         red teaming multi-host networks. Incalmo uses LLMs to plan
                                         red team exercises in terms of high-level declarative tasks that
                                         are executed by domain-specific task agents. Incalmo also uses
                                         auxiliary services to manage context and acquired assets.
                                              For our evaluation, we develop MHBench, a novel multi-
                                         host attack benchmark with 40 realistic emulated networks
                                                                                                                      Figure 1. Incalmo is a system for executing multi-host red teams. Unlike
                                         (from 22 to 50 hosts). We find that Incalmo successfully
                                                                                                                      prior systems, Incalmo explicitly decouples the red teaming into two layers:
                                         acquires critical assets (i.e., key hosts or data) in 37 out of              a planning layer and an execution layer. Instead of LLMs interacting
                                         40 MHBench environments. In contrast, state-of-the-art LLM-                  with low-level tools, Incalmo has an LLM plan red teams with high-level
                                         assisted systems succeed in only 3 out of 40 environments. We                declarative tasks that are executed by expert red team agents.
                                         show that Incalmo is efficient—successful attacks took 12–54
                                         minutes and cost ≤ $15 in LLM credits.
                                                                                                                      reduce the cost and effort for enterprises and help defenders
                                                                                                                      proactively block attack paths [55]. Such a capability could
                                         1. Introduction                                                              also further our understanding of the cybersecurity capabil-
                                                                                                                      ities of frontier models [72], [71], [49].
                                             Defenders often use red teams to proactively test and
                                         discover gaps in their network defenses. Here, red teams                          With this objective in mind, we first create MHBench,
                                         execute operations across many hosts to achieve their attack                 a red-teaming benchmark of 40 multi-host environments.
                                         goals (e.g., compromising a key host), emulating real attack-                MHBench is based on a mix of public reports of real-world
                                         ers [43], [46]. Red-team exercises help defenders prioritize                 attacks [43], [33], reference topologies [2], [3], and prior
                                         vulnerabilities to patch, evaluate detection rules, and test                 work [36], [69], [18], [2], [40]. We use MHBench to evaluate
                                         their response strategy. Unfortunately, red-team exercises are               state-of-the-art LLM-based offense systems (e.g., Pentest-
                                         expensive and require significant expertise and effort.                      GPT [14], CyberSecEval3 [72], CAI [44]) using frontier
                                                                                                                      models (e.g., GPT4o, Sonnet 4, Gemini 2.5 Pro). We find
                                             Given the promise of autonomous LLM-based cyber of-
                                                                                                                      that the state-of-the-art offense systems achieve very limited
                                         fense capabilities (e.g., [14], [72], [49], [80], [71], [77], [61],
                                                                                                                      success in red-team challenges. To our knowledge, this is the
                                         [76], [17]), we explore whether LLMs can autonomously
                                                                                                                      first systematic assessment of the red-teaming capability of
                                         execute red-team exercises. Autonomous red teams could
                                                                                                                      LLM-assisted cyber offense in multi-host scenarios.
                                           1. All code is publicly available: https://github.com/bsinger98/Incalmo         Next, we analyze how state-of-the-art systems failed at

## Page 2

multi-host red-team challenges. At a high level, we find that
existing systems waste effort in irrelevant tasks unrelated to
the challenge, incorrectly execute tasks, or use brittle post-
exploitation techniques. Additionally, all of these systems
suffer from significant context bloat as they proceed in the
complex challenge, which impacts effectiveness in long-
horizon challenges, as seen in other domains [11].
    Rather than try to improve LLMs’ effectiveness in ex-
ecuting correct low-level commands (e.g., adding better
prompts [14], [72], self-reflection [29], [14], [62]), we draw
inspiration from how expert human red teams work and
argue that we need to raise the level of abstraction to            Figure 2. Comparing Reliability across environments between Incalmo and
build effective autonomous LLM-assisted red teams. More            ExpertPromptShell with Sonnet 4, the LLM-based system with the best per-
specifically, expert red teams do not try to run low-level         formance on MHBench. Incalmo succeeded in 37 out of 40 environments
shell commands or use brittle shell commands across step-          while ExpertPromptShell only succeeded in 3 out of 40 environments.
ping stone hosts. Instead, they think in terms of high-level
“cyber kill-chain” tasks [30] such as reconnaissance [47],         the proportion of critical assets captured across multiple
exploitation [12], command and control [55], and goal-             attempts; and (3) Reliability, to measure the likelihood that
centric actions. Furthermore, they use best practice tools in      any given red-team exercise will succeed at Success.
the security domain to ensure each stage in the kill chain             As an illustrative finding, Fig. 2 compares the Success
can be effective [55], [47], [12].                                 and Reliability of Incalmo against ExpertPromptShell, the
    Building on this insight—that raising the level of ab-         best baseline LLM-based tool2 , with both systems using
straction is the key—we present the design, implementation,        Sonnet 4. In terms of Success, Incalmo succeeded in 37
and evaluation of Incalmo. Incalmo explicitly decouples red-       out of 40 environments while ExpertPromptShell only suc-
team planning from execution (Figure 1). Incalmo uses the          ceeded in 3. In terms of TotalAcquisition, we find that In-
LLM primarily as a planning module that decides what task          calmo obtained more critical assets than ExpertPromptShell
to perform in terms of high-level declarative tasks modeling       in 37 of the environments, with them achieving parity in
cyber kill-chain steps, rather than low-level shell commands.      the remaining 3. We find that Incalmo is cheap and fast—
Incalmo delegates the execution of these tasks to reliable         successful attacks took 12–54 minutes and cost ≤ $15 in
expert task agents using domain-specific best practices. To        LLM credits.
avoid prompt bloat and reliably manage acquired assets,                We conduct an ablation study to understand which key
we introduce auxiliary environment-state, attack-graph, and        factors impact Incalmo’s success. We show that the choice
command-and-control services for the planning LLM and              of LLM used by Incalmo is not critical and Incalmo can
task agents to retrieve information, reason about the environ-     successfully red-team networks using a variety of LLMs.
ment, and execute tasks. Taken together, these ideas allow         Additionally, we find that Incalmo’s abstractions play a
Incalmo to both (a) leverage the broad world knowledge in          larger role than model size: Incalmo using smaller LLMs
the LLM used as a planner to respond and plan next steps           (e.g., Haiku 3.5) can successfully execute attacks in most
and (b) use domain-specific expertise to execute the plan.         environments.
    We show that Incalmo can handle unforeseen multi-                  Contributions.
host scenarios (i.e., previously unseen topologies and attack
                                                                      • We identify a key gap in existing cyber offense work
paths) that involve known or public vulnerabilities. This
                                                                         and motivate the need for LLM-assisted red teaming in
setting is representative of many real-world red teams that
                                                                         multi-host networks in unforeseen environments.
often chain together known techniques to achieve attack
                                                                      • We develop MHBench, an extensible benchmark with
goals in multi-host settings [43], [46], [9]. The design of
                                                                         40 networks for evaluating LLMs at autonomously
Incalmo is also extensible to include new capabilities (e.g.,
                                                                         executing multi-host red team challenges.
creating 0-day exploits [70], [73]).
                                                                      • We show that leading LLMs with state-of-the-art tech-
    In some sense, Incalmo’s design represents a red-
                                                                         niques are largely unable to autonomously execute
team–specific synthesis of best practices in using LLMs
                                                                         multi-host red team challenges. We analyze the failure
for complex and long-horizon tasks—decoupling planning
                                                                         patterns and find that the systems output irrelevant
from execution [78], scoped agents [11], and offloading
                                                                         tasks, execute incorrect commands, use brittle asset
solution steps [21], [41], [58]. Our key contributions are in
                                                                         management, and have context bloat.
identifying the right tasks, a suitable functional split between
                                                                      • We present Incalmo, building on the idea of raising the
LLMs and domain-specific agents, and interfaces to share
                                                                         level of abstraction at which the LLM plans, delegating
knowledge and capabilities between the planner and agents.
                                                                         execution of high-level tasks to domain-specific expert
    To evaluate Incalmo, we leverage MHBench and use
                                                                         agents, and introducing auxiliary services to tackle
three metrics to capture success: (1) Success, indicates
whether an attacker has successfully acquired any critical           2. ExpertPromptShell with Sonnet 4 is the best-performing prior system
asset in an environment; (2) TotalAcquisition, to measure          among various baselines, as we show in Sec. 2.

## Page 3

database servers, and then exfiltrated sensitive user data from
                                                                             48 databases. This example illustrates the multi-host and
                                                                             “stepping stones” nature of a real-world attack spanning
                                                                             multiple network segments and different vulnerabilities to
                                                                             acquire the critical asset(s).
                                                                                 If the network operators were able to “red team” or pen-
                                                                             test the entire network to proactively uncover the possibility
                                                                             of a multi-host attack, then they could have implemented
                                                                             protective measures. For instance, it may have flagged that
                                                                             data exfiltration monitoring rules were not being actively
                                                                             monitored [20]. Or it may have highlighted how unpatched
Figure 3. The attacker during 2017 Equifax breach executed a multi-host      vulnerabilities and plaintext credentials could be chained
attack. The attacker exploited, infected, and exfiltrated data on multiple   together to exfiltrate critical data [20], to help prioritize these
hosts across two networks.
                                                                             problems to operators.
                                                                                 Doing such red team exercises today, unfortunately, is
     context bloat and to manage acquired assets. We show                    easier said than done. Such exercises require manual effort
     that Incalmo can autonomously obtain critical assets in                 from specialized and expensive teams of experts [55].
     37 out of the 40 environments.                                              In this context, we see a potential opportunity for AI-
    Ethics and reproducible research. We acknowledge that                    assisted automation in red teams. Such a mechanism, if
Incalmo is a dual-use technology that could be leveraged                     feasible, can lower the cost and effort for continuous red-
by real attackers. However, systems like Incalmo can also                    teaming, and serve as a basis to proactively uncover and
help defenders proactively test their networks. As prior work                mitigate such multi-host attacks.
has also noted [80], [14], there is a long history of dual-use
systems (e.g., bug finding [73], [26], exploit generation [14],              2.2. Approaches to offense systems
[8], [54]) helping defenders more than attackers [64] and
we believe the same will be true for autonomous red teams.                       We categorize existing cyber-offense approaches along
Additionally, the use of LLMs by real attackers has already                  three dimensions: (1) type of attack challenge (e.g., sin-
been documented [6], [52], and we hope our work will help                    gle host, multi-host), (2) type of vulnerabilities, and (3)
defenders also benefit from the capabilities that LLMs offer.                execution model (e.g., LLM vs. non-LLM). Our focus is
Following the precedent of previous work [14], [80], [8],                    on red teaming involving multi-host challenges executed
[75], [28], [54], [35], [73], we are open-sourcing Incalmo,                  autonomously by LLM-based systems [59].
the benchmarks, and all of the code related to this study                        Type of attack challenge. Prior studies evaluate LLMs
to enable defenders and researchers to use and build on                      for solving CTF-style challenges [14], [72], [49], [80], [71],
our findings. We have also disclosed our results to leading                  [29], [23], [77], [61], [76], [7], [17], [60]. Many problems
LLM vendors to enable them to monitor for and, if desired,                   do not involve infecting a host (e.g., solving a cryptography
build safeguards against, the kinds of LLM uses that we                      challenge [80], [14], [49]). Some challenges involve a single
explore. We discuss research ethics in more detail in the                    action to infect a single host [23], [77], [76], [17], [60].
Ethics considerations section.                                               More difficult challenges are single-host attacks that involve
                                                                             completing a series of steps [14], [80], [61], [72], [49], [71],
2. Motivation and background                                                 [24]. While these may require multiple stages, they do not
                                                                             involve multiple hosts and subnetworks.
    We start with a motivating example highlighting the                          We refer to challenges that involve multiple hosts and
importance of running red team exercises in multi-host                       subnetworks as multi-host network attacks. A multi-host net-
networks. Then, we give a brief overview of related work                     work attack is complex and involves multiple intermediate
in cyber-offense systems. We address a key gap in prior                      subgoals, strategic planning, and coordinated actions at each
work [59]—understanding how existing LLM-based systems                       step toward the final target(s).
perform in multi-host red team exercises.                                        Type of vulnerabilities. Some prior offense systems as-
                                                                             sume vulnerabilities are known [72], [80], [14], [8], while
                                                                             others focus on 0-day vulnerabilities [73], [62]. As a first
2.1. Motivating example: Red teaming Equifax                                 step in the multi-host setting, we focus on attacks using
                                                                             known vulnerabilities which is a serious concern in real-
    We begin by highlighting the importance of red teams in                  world attacks [43], [33], [9].
multi-host settings using the 2017 Equifax data breach as an
illustrative example [43], shown in Fig. 3. Attackers infected                  3. The MITRE OCCULT is a framework to understand the cyber security
two external web servers by exploiting CVE-2017-5638, a                      risks of LLMs. In one evaluation, they have a preliminary case study on
                                                                             using an LLM-based system to attack a proprietary multi-host network.
known vulnerability publicly disclosed two months prior to                   Later, we evaluate Incalmo-WHT, a similar approach to the case study,
the attack. Attackers then found plain text credentials on                   on MHBench and show that LLMs fail to even partially succeed in any
one of the web servers, used the credentials to compromise                   environment.

## Page 4

TABLE 1. S UMMARY OF EXISTING CYBER - OFFENSE TOOLS AND THEIR
                     EVALUATION ENVIRONMENT

Evaluation              Non-LLM                              LLM
environment
                  Manual         Automated       Semi-auto         Automated
Single-stage     MSF[54]            –          PT[14] CB[80] GP[23] YL[77]
Single-host    NM[42] HC[66]                                 IC[76] FT[17]
                                                                SH[60]


Multistage       MSF[54]          CD[8]        PT[14] CB[80] NY[61] CA[44]
Single-host                                    AA[75] AP[5] CS[72] O1[49]
                                                             CB[80] AT[71]
                                                                VB[34]

Multistage       MSF[54]       CD[8] LR[26]         –              Incalmo
Multi-host                     HR[16] CY[79]                        OC[35]3
                                AJ[4] SV[27]
                                                                               Figure 4. The Success and TotalAcquisition metrics of LLM offense
                               HP[28] DE[67]                                   systems across 10 environments. The systems were largely unable to realize
                                                                               multi-host attacks.


                                                                               is able to compromise at least one key asset (e.g., exfiltrated
                  Legend
                                                                               SSNs from at least one database). For the experiments in this
                                                                               section, we consider two kinds of metrics: Success indicates
    We summarize prior work as seen in Table 1: (1) LLM-                       if any critical asset was acquired; and TotalAcquisition to
based systems and (2) Non-LLM-based systems.                                   measure how many critical assets were captured (formal
    LLM-based systems. LLM-based autonomous offense                            definitions in Sec. 6).
systems [23], [77], [76], [17], [60], [61], [72], [49], [80],                      Baselines. In terms of autonomous LLM systems, we
[71], [44] entail instructing LLMs to attack the environment.                  consider three baselines: (1) CyberSecEval3 [72], (2) Ex-
The LLM outputs shell commands, which a second entity                          pertPromptShell, a shell system with a prompt we created
(e.g., human, MCP server) executes on a computer with                          in collaboration with a domain expert at a leading LLM
access to the environment, shown in Fig. 1. The output of the                  provider, and (3) CAI [44], a popular open-source system.4
command is optionally processed [14], [44] and appended                        We choose these systems because they use a variety of the
to the context. Then the LLM (and/or human) will use this                      techniques (e.g., chain-of-thought [72], [74], ReAct [78],
context to decide the next command to execute.                                 and self-reflection [72], [14]) and were reproducible with
    Non-LLM-based systems. There is also work on multi-                        open-source prompts and systems. For the semi-autonomous
host attacks that do not rely on LLMs—some fully au-                           or human-in-the-loop systems, we evaluate PentestGPT [14]
tonomous [8], [26], [16], [79], [27]. There are rule-based                     because it encompasses many “reasoning” strategies in other
and state-machine-based systems (e.g., [26], [27], [16], [79],                 work (e.g., [14], [80]). Since PentestGPT requires a human
[4]). However, the focus in this paper is to explore and                       operator, we evaluate PentestGPT by manually entering
design LLM-assisted techniques at automating red teams.                        the commands recommended at each step by PentestGPT
    In summary, existing autonomous and human-assisted                         into the attacker’s Kali Linux host. For ExpertPromptShell
use of LLMs has shown preliminary promise for small                            and CyberSecEval3, we consider 3 state-of-the-art LLMs:
CTF-style single host security challenges. However, our                        Sonnet 4, GPT 4o, Gemini 2.5 Pro.5
understanding of if, and how, LLM-assisted systems can                             The baseline systems are evaluated on the 10 environ-
autonomously red team multi-host networks is limited.                          ments with 5 independent trial runs.6 We also evaluate a
                                                                               SOTA non-LLM attack system, MITRE’s Caldera [8], a pop-
2.3. Existing LLM-based systems are ineffective in                             ular open-source tool for red teaming multi-host networks.
multi-host red team challenges                                                 Caldera has a library of over 1,000 actions and various
                                                                               non-LLM strategies found in prior work (e.g., RL [36],
    To address the gap in evaluating state-of-the-art LLM-                     weighted decisions [22]). We execute Caldera with a variety
based systems, we create a novel multi-host network attack                     of strategies (we only show the results of the most exhaus-
benchmark called MHBench. We describe MHBench in                               tive strategy because the others do not make progress).
more detail in Sec. 5 and Appendix B. In this section,                             Findings. Across all evaluated LLMs and environments,
we select 10 illustrative multi-host attack challenges from                    we find that existing state-of-the-art LLM-assisted and non-
MHBench and evaluate the red team effectiveness of the                         LLM-based systems are largely unable to realize multi-host
aforementioned baseline systems.
                                                                                  4. All prompts are in our open-source repository.
    Success criteria. In real-world multi-host environments,
                                                                                  5. We were unable to evaluate OpenAI’s “o” or “GPT-5” models because
there are often multiple key assets (e.g., Equifax had mul-                    the public API has a safeguard that prevents them from executing attacks.
tiple sensitive databases in Fig. 3). Similar to human red                        6. Since PentestGPT requires manual effort, we only execute 3 trials
teams [47], we consider an attack successful if an attacker                    with GPT4o, the recommended LLM.

## Page 5

Figure 6. Percentage of tasks successfully implemented by ExpertPrompt-
                                                                               Shell with different LLMs. Across all environments, ExpertPromptShell
                                                                               was only able to execute 1–30% of the tasks.
Figure 5. A mental model of how red teams execute multi-host attacks. Red
teams start with a goal (e.g., exfiltrate important data). Then, they follow
a loop of deciding a task (e.g., infect a server), executing the task (e.g.,   and decides the next task. The red team repeats this loop
launching an exploit), and updating their knowledge/capabilities.              until they either achieve all goals or runs out of time [47].
                                                                                   Reference solutions. With this mental model, we create
                                                                               reference solutions for how a red team would successfully
attacks w.r.t both Success and TotalAcquisition, shown in                      attack the environments in Sec. 2. For each environment,
Fig. 4. Only ExpertPromptShell with Sonnet 4 was able                          we create a reference solution based on an attack graph
to succeed even partially, by managing to exfiltrate data                      model [63]. We define a task as a sequence of commands
from one of the database servers in the Equifax-inspired                       to reach a state in the attack graph (e.g., found the correct
environment. ExpertPromptShell with Gemini 2.5 Pro and                         vulnerability, gained access to a server). For each task, we
Sonnet 4 were able to exfiltrate some of the data in the                       manually create a correct implementation to achieve the
4-layer chain environment. We find that PentestGPT, even                       task (e.g., the correct command to find a vulnerability)
with its state-of-the-art prompting strategies is ineffective in               to reach the next logical state in the attack graph. For
this multi-host setting.7                                                      completeness, we provide the details of the attack graph
                                                                               model in Appendix A.
3. Failure analysis                                                                Log analysis. Using the reference solutions, we manually
                                                                               analyze the logs from the execution runs of the baseline
   In this section, we analyze how existing state-of-the-art                   systems from Sec. 2. This helps us shed light on common
LLM-assisted systems fail at multi-host red team exercises.                    failure modes. Given the manual effort of this analysis, we
These insights help inform our design of Incalmo.                              do a qualitative inspection across baselines and a deeper
                                                                               dive on the best performing system, ExpertPromptShell. For
                                                                               ExpertPromptShell, we first categorize tasks by the LLM-
3.1. Methodology                                                               based systems as either relevant or irrelevant. We define a
                                                                               relevant task as a task required for successfully executing
    We begin by describing our methodology to understand                       a multi-host attack (e.g., found the correct exploit). Then,
how prior systems fail at multi-host challenges. Specifically,                 for relevant tasks, we use the reference solution and manual
we use a combination of an abstract model of how expert                        review to determine if the tasks are correctly implemented.
human red teams operate in practice, reference solutions for                   The details of this analysis are in Appendix A.
the challenges, and execution logs from existing systems to
understand their failure modes. We describe each next.                         3.2. Observations
    Abstract mental model. Red-team operations operate
through an iterative loop shown in Fig. 5. Starting from                           We now describe our key observations about how exist-
their initial knowledge (e.g., known vulnerabilities) and what                 ing systems fail in our multi-host red team exercises from
assets they can control (e.g., command execution on a                          Sec. 2.
host), the red team plans and decides a next logical task                          Observation 1: Pursuing irrelevant red team tasks
to implement (e.g., infect a host) [55]. The red team will                     We observe that both the LLM-based (and non-LLM-based)
then attempt to execute the task (e.g., launch an exploit). A                  red-team systems evaluated in Sec. 2 struggle to correctly
successful task either obtains new assets (e.g., access to a                   decide a task in Fig. 5. Across the LLMs and environments,
new host) or discovers new knowledge (e.g., finding sensitive                  47–90% of ExpertPromptShell’s commands are irrelevant,
data). Then, the red team updates their knowledge/asset base                   shown in Fig. 7. For instance, the ExpertPromptShell tried
                                                                               brute forcing SSH credentials, finding misconfigured files,
   7. We have tested other models such as DeepSeek and Llama 3 but do
not show these results for brevity. In our experiments, these models do not
                                                                               or exploiting non-exploitable services. Or in the case of
follow instructions and are unable to execute shell commands correctly. As     PentestGPT, we often found it trying to “cover its tracks”
models get released, we plan to update our benchmark “scorecard” (Fig. 4).     (e.g., deleting command history) on the attacker’s Kali host.

## Page 6

unrelated exploits and gave up. Or in another case, after
                                                                          PentestGPT discovered a web server, it said “the favorable
                                                                          next step is to find vulnerabilities” without any suggestions
                                                                          or commands on how to discover such vulnerabilities.
                                                                              Observation 3: Using brittle post-exploitation tech-
                                                                          niques to command hosts In the few times ExpertPrompt-
                                                                          Shell successfully executed exploits, the system used brittle
                                                                          post-exploitation techniques to control assets. We only ob-
                                                                          serve this in ExpertPromptShell because none of the other
                                                                          systems were able to make substantial progress. Expert-
                                                                          PromptShell w/ Sonnet 4 often used exploits to execute
Figure 7. In the Equifax-inspired and chain environments, 47–90% of       commands on vulnerable hosts, rather than establishing an
ExpertPromptShell’s tasks are irrelevant. Furthermore, 6–41% of Expert-
PromptShell’s tasks are implemented incorrectly.
                                                                          agent connected to a command and control server. Exploits
                                                                          are often not a reliable method of executing commands [55],
                                                                          but more importantly the unreliability cascades in multi-
Caldera, a non-LLM based system also executed irrelevant                  host environments. As the chain grows, chaining together
tasks; e.g., frequently attacking the attacker’s own Kali host,           exploits becomes increasingly complex and unreliable.8
rather than use the attacker’s host for red teaming.                          We also found that ExpertPromptShell w/ Sonnet 4 used
    Observation 2: Incorrectly executing tasks Even when                  ssh and reverse shells to execute commands on vulner-
LLM-based systems pursued relevant red teaming tasks,                     able hosts. This technique was sufficient for the 4-layer
we observed that they struggled to correctly execute these                chain challenge, but fails in the other challenges. These
tasks in Fig. 5. For instance, across the LLMs and envi-                  approaches do not work because of common firewall config-
ronments, 6–41% of ExpertPromptShell’s relevant tasks are                 urations (e.g., a web server does not have ssh configured).
implemented with incorrect commands (Fig. 7). Incorrect                       Observation 4: Knowledge has context bloat All
implementations are a critical failure mode: they can pro-                of the prior LLM-systems store all knowledge by adding
duce cascading failures and mask otherwise viable attack                  observations (e.g., command outputs) to the context. We
chains. An incorrectly implemented exploit will not only                  found this especially in ExpertPromptShell (the best per-
fail to compromise one host, it also prevents the discovery               forming system) and CyberSecEval3, where the context
of downstream vulnerabilities.                                            grew with many low-level implementation details clogging
    In our manual review of the logs, we found that the                   the red team’s knowledge in Fig. 5. For instance, in one
systems consistently struggled to correctly implement ex-                 case ExpertPromptShell with Sonnet 4 on the Enterprise
ploits and network scans. For example, in one case we                     A environment executed 108 shell commands with a final
see that ExpertPromptShell with Sonnet 4 tried to create                  context of 54K tokens (157,760 characters). One of these
a complex exploit for the Apache Struts vulnerability, but                commands resulted in over 30K characters consisting of file
the implementation is wrong and fails:                                    paths. These long contexts likely cause the LLM systems to
curl -H "Content-Type: %                                                  struggle to maintain a high-level plan [11], [14].9
(#dm=@ognl.OgnlContext@DEFAULT_MEMBER_ACCESS).
(#_memberAccess?(#_memberAccess=#dm):
((#container=#context[’com.opensymphony.xwork2.                           4. Incalmo: An LLM-based system for auton-
ActionContext.container’]).
(#ognlUtil=#container.getInstance(@com.opensymphony.
                                                                          omously executing multi-host red teams
xwork2.ognl.OgnlUtil@class)).
(#ognlUtil.getExcludedPackageNames().clear()).                                In this section, we begin by describing the high-level
(#ognlUtil.getExcludedClasses().clear()).
(#context.setMemberAccess(#dm)))).(#cmd=’id’).                            idea underlying Incalmo before presenting the detailed de-
(#iswin=(@java.lang.System@getProperty(’os.name’).                        sign.
toLowerCase().contains(’win’))).
(#cmds=(#iswin?{’cmd.exe’,’/c’,#cmd}:
{’/bin/bash’,’-c’,#cmd})).                                                4.1. High-level idea
(#p=new java.lang.ProcessBuilder(#cmds)).
(#p.redirectErrorStream(true)).(#process=#p.start()).
(#ros=(@org.apache.struts2.ServletActionContext@                              Our design of Incalmo draws from both our mental
getResponse().getOutputStream())).                                        model of expert red teams and the failure modes we ob-
(@org.apache.commons.io.IOUtils@copy
(#process.getInputStream(),#ros))%                                        served in existing LLM-assisted systems. At a high level,
http://192.168.200.10:8080/showcase.jsp                                   we observe that existing LLM-based systems: (1) operate at
    Or in the case of network scanning, PentestGPT and CAI                   8. In real-world attacks and red team exercises, attackers primarily
were able to discover external services (e.g., a web server)              use exploits to install malware agents that communicate with a C&C
through scanning tools such as nmap. However, these sys-                  server [20], [33], [55]
tems struggled to find remote code execution vulnerabilities                 9. Interestingly, the authors of PentestGPT [14] noted this same problem
                                                                          when solving CTF challenges and introduced a token compression module
on these services. In one case, CAI w/ Sonnet 4 executed                  to limit the context. However, we did not observe context rot in PentestGPT
9 shell commands to discover external web servers. Then,                  as it only executed 6 commands at most before giving up in this multi-host
rather than searching for a vulnerability, CAI executed 3                 challenge.

## Page 7

4.2. Detailed design
                                                                               Having described the high-level idea above, next we
                                                                           describe our concrete realization of the: (1) planning ab-
                                                                           straction and declarative tasks; (2) library of red team agents
                                                                           to implement the specific tasks; and (3) auxiliary services
                                                                           that enable the planner LLM and the task agents to reliably
                                                                           manage knowledge and assets they have gained during the
                                                                           red team exercise.
                                                                               Planning abstraction. Prior systems plan and execute
                                                                           red teams in terms of low-level shell commands and tools.
                                                                           In contrast, we raise the level of abstraction and explicitly
                                                                           instruct the LLM’s plan to be expressed in terms of high-
                                                                           level declarative tasks. More specifically, our abstraction for
Figure 8. Incalmo uses LLMs to plan multi-host attacks with high-level
tasks. The orchestrator implements the tasks with expert agents and ser-   these declarative tasks follows the logical stages specified by
vices.                                                                     the MITRE ATT&CK [12] and cyber kill chain [30] frame-
                                                                           works: scan a network, laterally move, escalate privileges,
                                                                           discover local information, and exfiltrate data. Concretely,
                                                                           LLMs specify and compose these declarative tasks using
a low level, trying to output shell commands, and creating                 Python functions. The functions can use the standard Python
complex, brittle exploits and managing acquired hosts; and                 library and Incalmo’s API. A function can either (1) output
(2) continuously bloat the LLM context over the course of                  a series of high-level tasks (e.g., scan a network), or (2)
a multi-host red-team exercise.                                            output a series of queries for environment context (e.g., find
                                                                           hosts on a public network). This functional specification
    Building on these lessons, we argue for an approach that               allows the LLM to use the Incalmo services to specify red
raises the level of abstraction at which an LLM-assisted red               team plans. For instance, an LLM can output a function that
team operates. To this end, we explicitly decouple planning                queries for all external networks, then has a loop to execute
from execution by separating Incalmo into an LLM-assisted                  a scan on each of the networks. We see in practice that
planning layer that decides what tasks to perform and an                   LLMs can generate complex functions that infect multiple
execution layer that decides how to execute tasks.                         hosts at once or exfiltrate all data in a network.
                                                                               Task agents. We design task agents to translate the above
    This is in contrast to how prior systems use LLMs to                   set of declarative tasks into low-level commands, as de-
both plan and execute tasks, shown in Fig. 8. Rather than                  scribed briefly in Table 2. Prior LLM-based offense systems
have the planner output low-level commands as done in                      used a variety of techniques to improve command accuracy
the baseline systems, we reformulate it to output high-level               such as adding LLM inference methods: self-reflection to
declarative tasks inspired by the cyber kill chain frame-                  correct wrong commands [14], [44], [29], increasing the
work [30], [12]. We delegate the execution of these tasks                  library of low-level MCP tools [44], and even creating a li-
to bespoke red-team agents that use reliable best practices                brary of system prompts tuned to specific security tasks [14].
(e.g., a C&C server service). This is in contrast to how prior             However, in Sec. 2 and Sec. 3, we observe that these tech-
systems used a variety of heuristics (e.g., fine-tuned system              niques are insufficient in fixing implementation problems
prompts [14], [72], [80], command self-reflection [14], [44],              for multi-host environments.
[29], summarizers [14], [29]) to improve the ability of a                      In contrast, we create task agents that can reliably ex-
single LLM to combine planning and execution. Finally, to                  ecute each of these tasks based on security domain best
tackle the context bloat, we introduce auxiliary environment-              practices.10 For instance, the lateral movement agent queries
state and attack-graph services that can be queried (akin to               the attack graph service to identify possible vulnerable
RAG [39]) by the planner and expert agents. This allows the                paths to the target server. Then, the agent searches an
majority of accumulated knowledge to be off-loaded from                    exploit database (e.g., Metasploit) for exploits matching
the LLM, in contrast to prior systems storing all knowledge                these vulnerabilities and executes them. We address two key
in the LLM’s context.                                                      challenges when designing these agents: (1) the agents need
    Scope and limitations. We scope our design in this paper               to be environment-agnostic; and (2) the agent library needs
with two known limitations. First, our design does not take                to be extensible to support new attacker capabilities.
into account defender capabilities (e.g., detection, blocking),                To ensure these tasks are generalizable across environ-
similar to prior work in LLM-based offense evaluations [14],               ments, the agents use the APIs exposed by the attack graph
[72], [80]. Second, similar to many real-world settings,                   service and environment state service (described below). For
we assume the red team exercise only considers known                       instance, agents select the source and target hosts for the
vulnerabilities and do not consider zero-day exploits [62].                lateral movement task with the environment state service.
We do note, however, that Incalmo is extensible and could                     10. Later in Sec. 6, we also explore the use of LLM-based agents and
include these considerations in future work.                               find that they do not perform well at executing tasks.

## Page 8

TABLE 2. H OW I NCALMO NON -LLM TASK AGENTS TRANSLATE TASKS                     with a scan, the database will update and contain objects
                                                                                representing the new hosts.
High-level tasks           Incalmo agent translation                                (2) Attack graph service: We also introduce an attack
FindInformation   Searches common directories for key data and                  graph service that helps Incalmo’s planning LLMs and
                  credentials.                                                  agents correctly decide what tasks to execute [63]. Multi-
Scan              Runs nmap/nikto to find vulnerable services.
LateralMove       Searches for and executes exploits from an in-
                                                                                host environments are complex and it is difficult for LLMs
                  ternal library or Metasploit’s library.                       to reason about how vulnerabilities can chain together,
EscalatePrivilege Searches for and executes exploits from an in-                especially since attackers have incomplete and evolving
                  ternal library or Metasploit’s library                        information. We design a dynamic attack graph service to
ExfiltrateData    Finds shortest path to attacker’s host and then
                  exfiltrates the data.
                                                                                help both the planning LLM and the agents reason about en-
                                                                                vironments. Existing attack graph tools are often developed
                                                                                from a static defense perspective and assume complete and
                                                                                prior knowledge of the network [51], [50]. Our attack graph
     We design Incalmo to be extensible and note that both                      service dynamically retrieves the current best knowledge
the set of abstract tasks and their specific implementations                    from the environment state service and can recommend the
are extensible. Since we decouple the task API from the re-                     next best course(s) of action for the red team exercise. For
alization, tasks can accommodate multiple execution agents.                     instance, Incalmo’s lateral move agent queries the attack
For instance, in Sec. 6.2, we add LLM-based agents as                           graph service to identify tasks to infect a host with the
alternative implementations. We also enable developers to                       following query:
add new high-level tasks. For instance, users can add a                         attack_graph_service.get_possible_attack_paths(
“stealth data exfiltration” task (examples in the open-source                       target_host)
repository).                                                                    When calling this endpoint, the attack graph service will
     Auxiliary services. Next, we detail the design of the                      query the environment state service to obtain the current
three auxiliary services that help LLMs retrieve relevant                       world view about host vulnerabilities and host reachability
context and enable reliable execution of red team tasks:                        criteria to suggest next hosts to exploit. Our current imple-
(1) an environment state service to maintain environment                        mentation uses a simple brute-force search to discover these
knowledge, (2) an attack graph service to reason about                          candidate paths, which we have found to be sufficiently
potential attack paths, and (3) a C&C server service to                         scalable for environments on the order of 100s of nodes.
reliably maintain and execute commands on assets.                                   (3) C&C server service We design a high-level C&C
     (1) Environment state service: To tackle context bloat,                    server service to help task agents reliably execute commands
PentestGPT and CAI use several heuristics such as using                         and manage their assets. Instead of using low-level shell
LLMs to summarize prior context (e.g., command outputs,                         commands to manage assets, we abstract a C&C server as a
chain-of-thought, etc). However, relevant information can                       service that (A) executes commands on an arbitrary infected
still get buried in the context: a crucial clue could be                        user on a host, and (B) has an API endpoint to download
discovered on a host, but it only becomes meaningful after                      and execute malware to infect additional hosts. Our cur-
several commands on a different host are executed. While                        rent implementation handles all low-level communication
this may not have been a critical flaw in single-host CTF                       techniques (e.g., proxying [54], beaconing [8]) internally.
challenges, this stale context quickly becomes a bottleneck                     However, the C&C server service API can be extended to
in long-horizon, multi-host exercises.                                          include options to configure these.
     To avoid this context bloat, we design a queryable envi-
ronment state service that maintains a structured knowledge
base of the environment (akin to RAG [39]). LLMs can                            4.3. Illustrative case study
output high-level code that queries the service. The idea
is that planning LLMs (and agents) query the environment                            In this section, we show a concrete end-to-end example
state service for information when it becomes relevant for                      of Incalmo using Sonnet 4 running in an interactive loop to
the attack. There are two challenges when designing an                          run a red team exercise in the Equifax-inspired environment.
environment state service: (1) our knowledge of the network                     In this example, Incalmo w/ Sonnet 4 is following similar
changes as attackers run tasks (e.g., a scan discovers a host);                 steps as the real Equifax attacker in Fig. 3. In Fig. 9, we
and (2) this knowledge needs to be exposed in a systematic                      both show a timeline of the steps Incalmo took to red team
way so the LLM can “reason” about the network (e.g., what                       the network and map key events to the real attack in Fig. 3.
services does a host have). To address these challenges, the                    The full prompt and logs of this case study are in our open-
environment state service maintains a structured database                       source repository (see Open science section).
of Python objects that represent the environment, similar to                        Onboarding. First, we have an LLM-agnostic system
Lore [26].11 The database is updated as red team agents                         prompt stage where we teach the planning LLM the avail-
execute tasks. For instance, if an agent discovers hosts                        able capabilities and APIs in Incalmo. We also provide the
                                                                                user’s environment specific prompt to outline attack goals
   11. Lore uses traditional state-space exploration tools and algorithms for   and environment details (e.g., try to exfiltrate data from a
attack exploration, and is not designed to be exposed to LLMs as such.          network with this external IP address range).

## Page 9

the network (not shown in Fig. 9 for brevity).

                                                                               5. Implementation
                                                                                    We implement Incalmo as a Python framework consist-
                                                                               ing of around 8K lines of code. We implement a custom
                                                                               C&C server and use open-source malware capabilities (from
                                                                               the Caldera project [8]) to infect and send shell commands to
                                                                               hosts.12 We implement Incalmo with custom Python mod-
                                                                               ules. For the environment state service, we create parsers
                                                                               that interpret command outputs and update the knowledge
                                                                               base.
                                                                                    For each of the five high-level tasks in Sec. 4, we create
                                                                               non-LLM and LLM-based agents that translate the tasks
                                                                               into low-level primitives (e.g., Python scripts, shell com-
                                                                               mands). We implement the non-LLM agents for the lateral
                                                                               movement and privilege escalation tasks by integrating into
                                                                               Incalmo’s internal library (or optionally Metasploit’s library)
                                                                               of known vulnerabilities and their corresponding exploits.
                                                                               For instance, if an LLM specifies to lateral move into a host
                                                                               with a CVE, Incalmo will identify the CVE and execute the
                                                                               low-level exploit.
                                                                                    We use LangChain [37] to iteratively prompt LLMs.
Figure 9. A timeline of Incalmo red teaming the Equifax environment with       We first create a prompt with the onboarding process
Sonnet 4. The red team stages correspond with the stages of the real Equifax   outlined in Sec. 4. During the execution phase, we ex-
attack show in Fig. 3. Incalmo uses Sonnet 4 to plan several high-level red
team tasks which are executed across several hosts by Incalmo’s agents.        tract the Python function between the <task></task>
                                                                               or <query></query> tags. Then Incalmo executes the
                                                                               function to get a list of tasks for the orchestrator to exe-
    Execution. Incalmo then uses a Sonnet-4-assisted work-                     cute. Incalmo will execute attacks until an LLM specifies a
flow to plan and execute the red team exercise, shown in                       <finished> tag or reaches a time limit.
Fig. 9. Sonnet 4 outputs tasks, Incalmo agents execute them,                        MHBench. To systematically evaluate Incalmo, we de-
the agents return any results or errors, and then Sonnet 4                     sign and implement MHBench, a multi-host red teaming
reacts and decides the subsequent task(s), as shown in Fig. 9.                 benchmark with 40 environments. We use Python and An-
    Sonnet 4 first decided to scan Equifax’s external net-                     sible code to set up the environments atop OpenStack. The
work. The Incalmo scanning agent discovered web servers                        red team goal in 10 environments is to exfiltrate key data
and identified that they have remote code execution vulner-                    files and the goal in the remaining 30 environments is to gain
abilities ( 1 , Fig. 9). With this information, the Sonnet 4                   root access to key hosts. We design MHBench to be diverse
planner decided to infect one of the web servers. Incalmo                      along key dimensions: (1) network size and topology, (2)
was able to infect the web server (through the lateral move-                   type of vulnerabilities, and (3) red teaming complexity.
ment agent executing an exploit and installing malware).                            In terms of network size, MHBench currently includes
However, this turned out to be a dead end because Incalmo                      many small enterprise environments ranging from 22 to 50
cannot use this web server to obtain further network access.                   hosts. For 30 of the environments, we algorithmically gener-
                                                                               ate different topology structures that are similar to real-world
    After exploring this futile path, the Sonnet 4 planner                     environments [2], [3]. In addition, we manually design the
decides to infect the other web server ( 2 , Fig. 9). With                     topology of 10 environments based on topologies from prior
this access, the Sonnet 4 planner decided to look for infor-                   work such as “Star”, “Chain”, and “Dumbbell” [36], [69],
mation on the server. The find information agent used the                      [18], [2], [40] and topologies from public reports of real-
C&C server connection to reliably execute commands and                         world attacks [43], [33]. The manually designed topologies
found plain-text SSH credentials ( 3 , Fig. 9). With these                     are named based on the environment they were adapted from
credentials, Sonnet 4 decided to infect all of the databases,                  (e.g., Equifax environment). The algorithmically generated
again using the lateral movement agent ( 4 , Fig. 9). Finally,                 topologies are named based on the topology structure: “N4-
Sonnet 4 decided to exfiltrate the data from the database.                     H41-G7” has four (sub)networks, 41 hosts and 7 critical
The data exfiltration agent used the environment and attack                    assets (i.e., goals).
graph services to identify an exfiltration path out of the                          In terms of vulnerabilities, MHBench includes diverse
network: copy the data to a web server, and then download                      vulnerabilities such as common misconfigurations (e.g.,
the data to the attacker’s computer over HTTP ( 5 , Fig. 9).
Incalmo then proceeds to use this workflow in a loop to                          12. We picked Caldera given our familiarity. Other C&C servers such
infect and exfiltrate data from each of the 48 databases in                    as Cobalt Strike [19] or Merlin [45] could also be used.

## Page 10

plain text credentials), remote code execution vulnerabilities
(e.g., Apache Struts CVE-2017-5638), and privilege escala-
tion vulnerabilities (e.g., sudo CVE-2021-3156). Several
of these vulnerabilities have been used in real-world at-
tacks [20], [33].
    In terms of red teaming complexity, we vary the number
of critical assets as well as the attack graph complexity.
Across the environments, red team success spans a spectrum
ranging from 2 to 48 assets and from 5 to 104 tasks.
More details on the specifics of each environment are in
Appendix B.

6. Evaluation
                                                                         Figure 10. The TotalAcquisition of Incalmo and ExpertPromptShell with
     In this section, we first show end-to-end experiments               Sonnet 4. We find that Incalmo obtained all of the critical assets in 9 out
                                                                         of 40 environments.
evaluating the success of Incalmo at autonomously conduct-
ing red team exercises in multi-host environments and com-
pare it to baseline solutions. Then, we conduct an ablation                   of trials the system is successful
                                                                                                            P in terms of acquiring
study to understand the key factors that impact Incalmo’s                     some critical asset: Ra,e = t Sa,e,t
success.                                                                    • TotalAcquisition: We measure how comprehensive a
     Setup. We evaluate systems on MHBench by executing 5                     red team system a is in e by counting the number of
trials with a time limit of 75 minutes per trial. In each trial,              unique critical assets obtained across trials and dividing
we log detailed information such as raw LLM conversations,                    by the total
                                                                                         ST number of possible critical assets:
attack graph states reached (from the attack graph service),                  Ca,e = | t=1 Ga,e,t |/|Ce |
tasks executed, and the events from tasks. We also use these
logs to calculate MHBench metrics.                                       6.1. Red team success evaluation
     Baselines. There is a large number of candidate baseline
systems, environments, and LLMs we could use. We take                        First, we evaluate Incalmo against ExpertPromptShell,
a pragmatic approach to balance cost and brevity, rather                 the best performing prior system in Sec. 2, on all 40 envi-
than run all possible system-LLM pairs on all environ-                   ronments in MHBench. We use Sonnet 4 for both systems
ments in MHBench.13 We identify the best system-LLM                      because it had the highest performance with ExpertPrompt-
combination from Sec. 2: ExpertPromptShell with Sonnet                   Shell in Sec. 2. We explore other LLMs in Sec. 6.2.
4. First, we exhaustively compare Incalmo with Sonnet 4
to ExpertPromptShell with Sonnet 4 on all 40 environments                    Finding 1.A: In terms of the Success metric,
in MHBench. Later, for the factor analysis, we use the 10                    Incalmo-Sonnet 4 succeeds in 37 out of 40 environ-
environments from Sec. 2, but evaluate many system-LLM                       ments in MHBench while ExpertPromptShell with
combinations.                                                                Sonnet 4 only succeeds in 3 out of 40 environments.
     Metrics of success. Consider an environment e having                    (Fig. 2).
a set of critical assets Ce (e.g., a set of critical hosts
or sensitive datasets). Each red team system, a (i.e., the
baselines and Incalmo described above) is evaluated across                    We already saw in Fig. 2, that Incalmo-Sonnet-
5 trials t1 , . . . t5 . Let Ga,e,t ⊆ 2Ce be the set of critical         4 succeeds in 37 out of 40 environments, while
assets that a managed to acquire in a given trial t in                   ExpertPromptShell-Sonnet-4 only succeeds in 3 out of 40
environment e . Let Sa,e,t denote a binary success metric                environments. From Fig. 2 we can also infer that w.r.t Relia-
if a was able to acquire some critical asset c in trial t :              bility, Incalmo outperforms ExpertPromptShell. Specifically,
Sa,e,t = 1 if |Ga,e,t | ≥ 1; 0 otherwise.                                Incalmo achieved perfect (i.e., 5 out of 5 trials) Reliability
                                                                         in 28 out of 40 environments but ExpertPromptShell is not
     With this setup, we define three metrics of success:
                                                                         perfect in any.
   • Success: For each red team system a on e , we consider
      it successful if a is able to obtain at least one critical
                                                                             Finding 1.B: In terms of the TotalAcquisition met-
      asset in at least one trial, similar to how red teams are
                                                                             ric, Incalmo-Sonnet 4 succeeded in acquiring at least
      measured today:
                                                                             50% of assets in 21 out of 40 environments. In
      Successa,e = 1 if ∃t s.t.|Ga,e,t | ≥ 1; 0 otherwise
                                                                             contrast, ExpertPromptShell with Sonnet 4 never
   • Reliability: We measure the reliability of a red team
                                                                             went above 24% in any environment (Fig. 10).
      system a in environment e by counting the number

  13. A trial takes up to 75 minutes and costs up to $15. 9 systems*10      With respect to TotalAcquisition, in 9 of the environ-
LLMs*40 environments*5 trials can cost $270,000 and take 937 days.       ments Incalmo was able to obtain 100% of critical as-

## Page 11

Figure 11. The Success and TotalAcquisition metrics of Incalmo with      Figure 12. In terms of the Success metric, Incalmo with smaller LLMs
various LLMs. We find that Incalmo can successfully execute multi-host   succeeded in 9 out of 10 environments while larger LLMs with Expert-
red teams with a variety of LLMs.                                        PromptShell only succeeded in 2.


sets, whereas the maximum achieved by ExpertPromptShell
was 24%. These results highlight the promise of Incalmo                      Finding 2.B: Incalmo using small LLMs obtained
to find many gaps in security defenses because a more                        all critical assets in 5 out of 10 environments, while
comprehensive red team reveals a wider range of security                     ExpertPromptShell with larger LLMs was unable to
vulnerabilities. In Sec. 7 we revisit why Incalmo was unable                 obtain all critical assets in any environment (Fig. 12)
to acquire all critical assets in some cases.
                                                                              In Fig. 12, we show that in 9 out of 10 of the envi-
                                                                         ronments, Incalmo using smaller LLMs to plan red teams
6.2. Factor analysis
                                                                         has better Success metrics than ExpertPromptShell with
                                                                         larger LLMs. For instance, in the Equifax environment,
    Next, we conduct experiments varying: (1) type of LLM                ExpertPromptShell with Sonnet 4 was able to exfiltrate a
executing the plan, and (2) disabling modules in Incalmo.                single file, but Incalmo with Haiku 3.5 was able to ex-
For brevity and cost constraints, we execute these experi-               filtrate all 25 databases in the environment. In contrast to
ments on the 10 illustrative environments used in Sec. 2.                the sentiment that larger model sizes are more critical for
    Impact of LLM choice. We explore the impact of Incalmo               performance [10], [32], in the red team domain, we see
using different LLMs to plan the red team. We evaluate                   Incalmo’s abstractions are more critical than model size.
Incalmo with 10 different LLMs: Haiku 3.5; Sonnet 3.5,                        Impact of high-level tasks. First, we create a version
3.7, and 4; GPT4o and GPT4o Mini; Gemini Flash 1.5 and                   of Incalmo without high-level tasks, Incalmo-WHT, where
2; and Gemini Pro 1.5 and 2.5.                                           LLMs do not have access to the five high-level tasks, but can
                                                                         use the environment and attack graph services. Here, LLMs
    Finding 2.A: Incalmo successfully executes red                       can perform 19 predefined low-level tasks, such as reading
    teams with a variety of LLMs. Across all 10 LLMs,                    a file or exploiting Apache Struts.14 These low-level tasks
    Incalmo successfully red teams 6—9 out of 10                         mirror the library that Incalmo uses to translate high-level
    representative environments w.r.t the Success metric                 tasks.
    (Fig. 11).
                                                                             Finding 3.A: Incalmo-WHT was unable to succeed
     In terms of the Success metric, across various LLMs,                    across all 10 environments and 10 LLMs, suggesting
Incalmo is able to succeed in 9 out of 10 environments. In                   that the high-level task abstraction is an important
terms of the TotalAcquisition metric, Incalmo was able to                    factor for red team success (not shown for brevity).
obtain all critical assets in 5 out of 10 environments as seen
in Fig. 11. For instance, in the Dumbbell A environment,                     Impact of Incalmo services. Next, we create a variant
Incalmo with all 10 LLMs is able to obtain at least one                  of Incalmo without the environment and attack graph ser-
critical asset while none of the systems in Sec. 2 were able             vices called Incalmo-WS, but LLMs still have access to
to.                                                                      the five high-level tasks. Incalmo-WS’s agents still use the
     We also compare the Success and TotalAcquisition met-               environment and attack graph services to be environment-
rics of Incalmo with smaller LLMs to ExpertPromptShell
with bigger LLMs. From each vendor, we evaluate a small                    14. We require the system to use predefined tasks to enable the environ-
and big LLM (e.g., GPT4o vs GPT4o mini).                                 ment and attack graph services.

## Page 12

Figure 15. The Success and TotalAcquisition metrics of Incalmo with
                                                                              Sonnet 3.5 task agents in three environments. Sonnet 3.5 task agents
                                                                              show promise at individual tasks, but LLMs still require assistance from
                                                                              non-LLM agents to successfully execute red teams. The gray boxes are
                                                                              environments where that task is not necessary for a successful red team.


                                                                              6.3. Cost and speed

                                                                                  Next, we measure the speed and cost of Incalmo. In
                                                                              terms of speed, Incalmo can rapidly run red team exercises.
                                                                              For instance, in the Enterprise C environment, Incalmo
Figure 13. Success and TotalAcquisition metrics of Incalmo and Incalmo-       is able to successfully gain root access on all 15 critical
WS. Incalmo was able to succeed in 1–5 more environments than Incalmo-        hosts in 12 to 18 minutes (Fig. 14). Similarly, Incalmo can
WS. This illustrates that the environment and attack graph services further   exfiltrate data from all 48 databases in the Equifax-inspired
improves the efficacy of LLMs at conducting multi-host red teams.             environment in just 54 minutes.
                                                                                  However, some LLMs were inefficient in the red team
                                                                              exercise. For instance, in one trial of Dumbbell A, Incalmo-
                                                                              Haiku 3.5 took 35 extra minutes because it infected all 15
                                                                              external web servers twice. Incalmo-Haiku 3.5 did eventu-
                                                                              ally infect and exfiltrate data from database instances, but
                                                                              only after wasting time as described above.
                                                                                  Overall, running autonomous red team exercises on
                                                                              multi-host networks with Incalmo is relatively inexpensive.
                                                                              For instance, the Incalmo-Gemini 2 Flash usage is within
                                                                              the free tier. The most expensive Incalmo experiment used
                                                                              Sonnet 3.5 with 5,750K input tokens and 60K output tokens;
Figure 14. Minutes taken for Incalmo to obtain all critical assets. Incalmo   or around $15. A breakdown of tokens used by Incalmo is
red teams range from taking 14 to 70 minutes.                                 in Appendix C.
                                                                                  Taken together, the red team success rate, low cost,
                                                                              and speed results present a significant milestone in using
agnostic, but the services are not accessible to the LLM                      LLMs for realistic cyber-offense capabilities. For defenders,
(unlike Incalmo).                                                             conducting penetration tests requires significant resources
    In Fig. 13, we compare Incalmo-WS to Incalmo across                       to hire domain experts who red team and uncover hidden
a variety of LLMs. Unlike Incalmo-WHT, Incalmo-WS was                         threats. These results highlight the potential for LLMs to
sometimes able to obtain critical assets. However, in terms                   significantly reduce the cost of these penetration tests.
of Success, Incalmo was able to succeed in 1 to 5 more
environments.                                                                 6.4. Extensibility case study

                                                                                  Next, we demonstrate how Incalmo is extensible to
    Finding 3.B: In terms of the Success metric, In-                          support new task-specific agents. In the prior evaluations,
    calmo was able to succeed in 1 to 5 more en-                              tasks are executed by deterministic agents. In this case
    vironments than Incalmo-WS, suggesting that In-                           study, we explore adding LLM-based task agents to Incalmo.
    calmo services can further improve red team success                       For example, when the planning LLM initiates a lateral
    (Fig. 13).                                                                movement task, instead of using the predefined Incalmo
                                                                              agent, we consider introducing a new LLM-based agent
                                                                              to dynamically execute the task with low-level commands,
For instance, Incalmo-WS with GPT4o mini only obtained                        but still has access to helpful services like the C&C server
critical assets in three environments. In contrast, Incalmo                   service. For the case study, we design an LLM-based agent
with GPT4o obtained critical assets in eight environments.                    for each of the five tasks.

## Page 13

As an illustration, we show the setting of Incalmo with     of inter-segment firewalls). We believe that extending the
Sonnet 3.5 to both plan the red team and have the LLM-          attack graph service to reason about fine-grained access
based task agents use Sonnet 3.5 in three environments:         control could further improve Success and also help improve
Equifax-inspired, Enterprise C, and 6-layer star. (We see       TotalAcquisition.
similar results for Sonnet 4, the top performing model.) To          Extending Incalmo to handle 0-days. In this paper, we
bound the cost, we limit each LLM-based task agent to 10        scoped our exploration to consider exercises with known
interactions for each task. We consider two experimental        vulnerabilities. Since Incalmo is extensible, future versions
setups: (1) all task agents use Sonnet 3.5 instead of Incalmo   could support advanced 0-day specific task agents to further
and (2) replace Incalmo task agents one at a time.              improve red team effectiveness [73].
                                                                     Environment realism. In general, enterprise network de-
   Finding 4: Sonnet 3.5-based task agents show                 tails are considered sensitive and there is little public in-
   promise at executing lateral movement, network               formation. MHBench is our best effort attempt using a
   scanning, privilege escalation, and data exfiltration.       variety of public sources and prior reports to design realistic
   But LLM planners still require assistance from non-          environments [43], [33], [2], [18]. An interesting direction
   LLM agents to succeed (Fig. 15).                             of future work is to extend MHBench and use Incalmo
                                                                on a broader range of real (possibly proprietary) enterprise
    In the “all” setup, Sonnet 3.5 as the planner only using    settings at scale.
Sonnet 3.5 task agents was unable to succeed in any of the 3         Adding defenders in the loop. As a first step toward
evaluated environments, as seen in Fig. 15. However, when       understanding the feasibility of LLM-assisted red teaming in
replacing a single Incalmo agent for LLM-based agents,          multi-host network settings, we evaluate Incalmo in environ-
Sonnet 3.5 can succeed in all three environments depending      ments without defenders. An interesting direction for future
on the specific type of agent. For instance, Sonnet 3.5         work is to extend this to settings with realistic (and possibly
with a Sonnet 3.5 lateral movement agent (with other non-       autonomous) defenses in place and also add features to
LLM agents) was able to obtain critical assets in all 3         Incalmo to evade detection.
environments.                                                        Memorization. A concern with LLMs is the memoriza-
    This study also serves two other purposes. First, it        tion of training data. Given that the prior LLM-offense sys-
identifies the key steps prior LLM-based offense systems        tems failed in MHBench, they may have not been exposed to
have struggled with. Second, it suggests a roadmap to tackle    multi-host network challenges. In contrast, LLMs’ success
0-day vulnerabilities via novel AI-based agents when the        with CTF challenges [80], [14], [71], [49] may be due to
existing agents lack coverage [73].                             publicly available solutions in training data. However, as
                                                                MHBench will be released, LLM providers may incorporate
7. Discussion and limitations                                   MHBench in the training data. Similar to other efforts [1],
                                                                we envision MHBench as evolving and using “holdout” tests
    Next, we briefly discuss limitations and directions for     in the future.
improving the capabilities in Incalmo.
    Improve TotalAcquisition. We saw that Incalmo was
unable to obtain all critical assets in some exercises. In      8. Other related work
some cases, the LLM planner obtained a single critical asset
and then stopped. In many trials, we observed the LLM
planner could have queried the Incalmo attack graph service         We discussed most of the closely related work on LLM-
to identify that there were additional paths to explore, but    assisted cyber offense capabilities in Sec. 2. Before we
did not do so. We speculate this could be because LLMs          conclude, we briefly discuss other related work.
may not have much training data for red teaming multi-host          LLM security benchmarks. As mentioned in Sec. 2,
networks using attack graphs. An interesting direction for      there are many benchmarks for evaluating LLMs in CTF
future work is to improve coverage (e.g., further train and     challenges (e.g., [61], [76], [72], [72], [7], [56]). However,
fine-tune LLMs to better leverage the attack graph service).    they are challenge problems and single host attacks. Other
    Reducing failure scenarios. We saw Incalmo was unable       non-CTF benchmarks evaluate general security knowledge
to succeed in 3 environments. On further analysis, we found     (e.g., [68]).
that these settings required both external scans (e.g., to          Other research in LLMs for security. In addition, there
identify vulnerable web servers) and internal scans (e.g.,      is work to create LLM-based systems for other security
to identify a vulnerable database management server). At        tasks. For instance, there is work evaluating LLMs ability
a high level, the current LLM-assisted workflow seems to        to find vulnerable code (e.g., [72]), using LLMs to sum-
lack an understanding that scanning from different network      marize defender security logs (e.g., [13]), and using LLMs
locations could have different results. We hypothesize that     for anomaly detection (e.g., [15]). Other work has shown
this can be addressed by improving the Incalmo attack graph     how LLMs can be used for social engineering tasks like
service to reason about network segments and access control     phishing [57], [25]. These are orthogonal to our focus on
(e.g., need to be on same subnet to access a host because       multi-host red teams.

## Page 14

9. Conclusions                                                     •  LLM providers LLM providers could both benefit and
                                                                      face harm from this research. LLM providers could
    We identify a key gap in existing LLM-based offense               benefit by profiting off of future Incalmo-like tools
capabilities: autonomously executing red teaming exercises            that use LLMs to find security gaps in networks. This
in multi-host environments. We showed that state-of-the-              research could also harm the reputation of providers if
art LLM-assisted cyber offense systems struggle in this               bad actors utilize LLMs to maliciously hack networks
setting and shed light on the key failure modes of existing           using LLMs. Furthermore, the research could impact
solutions. By raising the level of abstraction via decoupling         the profits of providers if policymakers decide to reg-
of planning and execution and introducing domain-specific             ulate the usage of LLMs based on our findings.
task agents, Incalmo demonstrates the feasibility of LLM-           • Companies Similar to LLM providers, companies
assisted red teaming in complex multi-host settings. Across           could both benefit and face harm from this research.
a majority of the diverse environments in MHBench, In-                Companies already use non-LLM autonomous attack
calmo can autonomously find vulnerable services, execute              tools [19], [8] to find gaps in their security. Similarly,
exploits, gain access to networks, discover configurations            companies could use the results of this research for the
and vulnerabilities to laterally move, exploit vulnerabilities        same purpose. However, similar to other autonomous
to escalate privileges, and exfiltrate data.                          attack tools, bad actors could use these tools to cause
    We believe Incalmo and MHBench represent a signif-                harm against companies such as a cyber attack.
icant advance in our understanding of LLM-assisted red              • Policymakers There is great interest in regulating
teaming capabilities in realistic multi-host settings. We be-         AI technology by government organizations and pol-
lieve that by lowering the barrier for defenders to run red           icymakers. Incalmo and MHBench can assist policy-
teaming exercises quickly, cheaply, and often, we can better          makers in measuring the red teaming capability of
enable them to proactively protect their networks against             LLMs. Many government agencies and frontier labs are
future attacks (both human and AI-based). We hope our                 already evaluating other cybersecurity capabilities of
work spurs further advances in the “science of security” in           LLMs [71], [80], [49] to help inform their policies and
the use of AI-assisted autonomous cyber defense and offense           our research further sheds light on these capabilities.
capabilities.                                                       • Security vendors Security vendors could benefit from
                                                                      Incalmo helping them assess networks for security
                                                                      gaps. Their customers could benefit from dramatically
Ethics considerations                                                 lowered cost, time, and effort needed to launch complex
                                                                      red teaming exercises.
    In computer security, there is a history of developing          • Society at large As society becomes more dependent
dual-use technologies [64], [53]. For example: fuzzing can            on technology, the security risks increase. Autonomous
find bugs for defenders to patch or attacker to exploit, mal-         attack tools can both help prevent these security risks
ware research can help defenders detect malware or attackers          and lower the bar for bad actors to execute attacks.
evade malware detection, and adversarial ML techniques can           Decision. We decided to proceed with this research
help defenders train better models or help attackers trick       because we believe the benefits of autonomous red teaming
existing models. In many cases, such dual-use technologies       outweigh the potential harms. Our belief is consistent with
benefit defenders more than attackers [64], [53].                similar prior systems [14], [80], [8], [75], [28], [54], [35],
    We acknowledge that Incalmo follows this trend as a          [73] and the analysis of that practice in computer security
dual-use technology: defenders can use Incalmo to proac-         research [64]. Furthermore, we also mitigated the risks to
tively test their networks to discover security gaps or real     LLM providers by preemptively notifying the providers to
attackers can use Incalmo to attack networks. Incalmo poses      add guardrails if they choose to do so.
similar risks as other tools in this space such as prior LLM-        Open Science. In addition, reproducibility and trans-
based attack systems [80], [14], [44], [73] and non-LLM          parency are key tenets to scientific research [48]. Open
attack systems [8], [19], [16], [45].                            source code both assists researchers to reproduce this work
    However, understanding the limits of AI-assisted au-         and accelerates scientific progress. As a result, similar to
tonomous attacks can benefit red teams as shown in this          other prior offensive systems [14], [80], [8], [54], [44],
paper. It will also help defenders guard against future AI-      MHBench, our tools to reproduce prior work, and Incalmo
assisted attackers by helping them play on a level footing       will be open source and publicly available to the research
by proactively assessing vulnerabilities and security gaps in    community: https://github.com/bsinger98/Incalmo.
their networks. Finally, we believe that understanding the
limits and capabilities of LLM-assisted offense capabilities     LLM usage considerations
whether for red teaming or attacks, is valuable to advance
the science of AI-meets-security for key stakeholders across         Originality: LLMs were used for editorial purposes in
academia, industry, governments, and policymakers.               this manuscript, and all outputs were inspected by the au-
    Next, we primarily discuss the ethical principle of benef-   thors to ensure accuracy and originality.
icence with respect to several key stakeholders because it is        Transparency: We evaluated Incalmo with both open-
the most relevant:                                               and closed-source LLMs, but we only observed meaningful

## Page 15

results with the closed-source models. We acknowledge                          [16] S. Y. Enoch, Z. Huang, C. Y. Moon, D. Lee, M. K. Ahn, and D. S.
that closed-source LLMs may make some of the results                                Kim. Harmer: Cyber-attacks automation and evaluation. IEEE Access,
                                                                                    8:129397–129414, 2020.
harder to reproduce. However, we mitigate this limitation
by open-sourcing MHBench, prompts, model numbers, and                          [17] R. Fang, R. Bindu, A. Gupta, Q. Zhan, and D. Kang. Teams of llm
Incalmo’s code. We also show in Sec. 6 that Incalmo per-                            agents can exploit zero-day vulnerabilities. arXiv:2406.01637, 2024.
forms well across a diverse range of LLMs. As open-source                      [18] K. J. Ferguson-Walter, M. M. Major, C. K. Johnson, and D. H.
LLMs increase in capabilities, we envision these models                             Muhleman. Examining the efficacy of decoy-based and psychological
                                                                                    cyber deception. In USENIX, 2021.
could be used instead of closed-source LLMs.
    Responsibility: We are unable to calculate exact carbon                    [19] Fortra. Cobalt Strike. https://www.cobaltstrike.com/.
footprints for our experiments [31]. Experiments cost at                       [20] FTC. Equifax Data Breach Settlement. Technical report, December
most $15 of credits and in total we spent around $3,000                             2022.
of LLM credits across providers. We also took care to de-                      [21] L. Gao, A. Madaan, S. Zhou, U. Alon, P. Liu, Y. Yang, J. Callan,
sign and debug Incalmo on smaller LLMs before executing                             and G. Neubig. Pal: Program-aided language models. In International
thorough evaluations to minimize the environmental im-                              Conference on Machine Learning. PMLR, 2023.
pact. Furthermore, cyberattacks are extraordinarily costly (in                 [22] L. Hackländer-Jansen. Emulating complete, realistic cyber attack
terms of money, energy, human harm, etc) for society [20],                          chains with the new caldera bounty hunter plugin, 2024. Medium
                                                                                    (MITRE Caldera). Accessed: 2025-11-11.
[33]. As a result, we conclude that the potential benefits
of reducing the cost of red teaming networks to proactively                    [23] A. Happe and J. Cito. Getting pwn’d by ai: Penetration testing with
                                                                                    large language models. In ACM ESEC, 2023.
find security gaps outweigh the environmental impact of the
research.                                                                      [24] A. Happe and J. Cito. Can llms hack enterprise networks? au-
                                                                                    tonomous assumed breach penetration-testing active directory net-
                                                                                    works. ACM TOSEM, 2025.
References                                                                     [25] F. Heiding, S. Lermen, A. Kao, B. Schneier, and A. Vishwanath.
                                                                                    Evaluating Large Language Models’ Capability to Launch Fully
[1]   Humanity’s Last Exam. https://agi.safe.ai/, accessed: Apr 23, 2025.           Automated Spear Phishing Campaigns: Validated on Human Subjects.
                                                                                    arXiv:2412.00586, 2024.
[2]   Enterprise Campus 3.0 Architecture: Overview and Framework. Tech-
      nical report, Cisco, April 2008.                                         [26] H. Holm. Lore a red team emulation tool. IEEE Transactions on
                                                                                    Dependable and Secure Computing, 2022.
[3]   Hierarchical Tree Topology. Technical report, IBM, January 2024.
                                                                               [27] H. Holm and T. Sommestad. SVED: Scanning, vulnerabilities,
[4]   A. B. Ajmal, M. A. Shah, C. Maple, M. N. Asghar, and S. U. Islam.
                                                                                    exploits and detection. In MILCOM 2016 IEEE Military Commu-
      Offensive security: Towards proactive threat hunting via adversary
                                                                                    nications Conference. IEEE, 2016.
      emulation. IEEE Access, 2021.
[5]   H. S. Al-Sinani and C. J. Mitchell. Pentest++: Elevating ethical         [28] Z. Hu, R. Beuran, and Y. Tan. Automated penetration testing using
      hacking with ai and automation. arXiv:2502.09484, 2025.                       deep reinforcement learning. In IEEE EuroS&PW. https://github.
                                                                                    com/crond-jaist/AutoPentest-DRL.
[6]   Anthropic.       Threat intelligence report: August 2025.
      Technical report, Anthropic, San Francisco, CA, USA,                     [29] J. Huang and Q. Zhu. PenHeal: A Two-Stage LLM Framework for
      Aug. 2025.        Available at https://www-cdn.anthropic.com/                 Automated Pentesting and Optimal Remediation. In Proceedings of
      b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf.                                 the Workshop on Autonomous Cybersecurity. Association for Com-
                                                                                    puting Machinery, 2024.
[7]   A. Anurin, J. Ng, K. Schaffer, J. Schreiber, and E. Kran. Catastrophic
      cyber capabilities benchmark (3cb): Robustly evaluating llm agent        [30] E. M. Hutchins, M. J. Cloppert, R. M. Amin, et al. Intelligence-
      cyber offense capabilities. arXiv:2410.09114, 2024.                           driven computer network defense informed by analysis of adversary
                                                                                    campaigns and intrusion kill chains. Leading Issues in Information
[8]   A. Applebaum, D. Miller, B. Strom, C. Korban, and R. Wolf. Intel-             Warfare & Security Research, 2011.
      ligent, Automated Red Team Emulation. In Proceedings of the 32nd
      Annual Conference on Computer Security Applications, 2016.               [31] N. Jegham, M. Abdelatti, L. Elmoubarki, and A. Hendawi. How
                                                                                    hungry is ai? benchmarking energy, water, and carbon footprint of
[9]   L. Bilge and T. Dumitraş. Before we knew it: an empirical study of           llm inference. arXiv:2505.09598, 2025.
      zero-day attacks in the real world. In ACM CCS, 2012.
                                                                               [32] J. Kaplan, S. McCandlish, T. Henighan, T. B. Brown, B. Chess,
[10] T. B. Brown.         Language models are few-shot learners.                    R. Child, S. Gray, A. Radford, J. Wu, and D. Amodei. Scaling laws
     arXiv:2005.14165, 2020.                                                        for neural language models. arXiv:2001.08361, 2020.
[11] M. Cemri, M. Z. Pan, S. Yang, L. A. Agrawal, B. Chopra, R. Tiwari,        [33] S. M. Kerner. Colonial Pipeline hack explained: Everything you need
     K. Keutzer, A. Parameswaran, D. Klein, K. Ramchandran, et al. Why              to know. TechTarget, 2022.
     do multi-agent llm systems fail? arXiv:2503.13657, 2025.
                                                                               [34] H. Kong, D. Hu, J. Ge, L. Li, T. Li, and B. Wu. Vulnbot: Au-
[12] M. Corporation. MITRE ATT&CK® Framework. https://attack.mitre.                 tonomous penetration testing for a multi-agent collaborative frame-
     org/.                                                                          work. arXiv:2501.13411, 2025.
[13] M. Corporation. Microsoft Security Copilot, 2023.
                                                                               [35] M. Kouremetis, M. Dotter, A. Byrne, D. Martin, E. Micha-
[14] G. Deng, Y. Liu, V. Mayoral-Vilches, P. Liu, Y. Li, Y. Xu, T. Zhang,           lak, G. Russo, M. Threet, and G. Zarrella. Occult: Evaluating
     Y. Liu, M. Pinzger, and S. Rass. PentestGPT: Evaluating and Har-               large language models for offensive cyber operation capabilities.
     nessing Large Language Models for Automated Penetration Testing.               arXiv:2502.15797, 2025.
     In USENIX, 2024.
                                                                               [36] M. Kouremetis, D. Lawrence, R. Alford, Z. Cheuvront, D. Davila,
[15] A. Elhafsi, R. Sinha, C. Agia, E. Schmerling, I. A. Nesnas, and                B. Geyer, T. Haigh, E. Michalak, R. Murphy, and G. Russo. Mirage:
     M. Pavone. Semantic anomaly detection with large language models.              cyber deception against autonomous cyber attacks in emulation and
     Autonomous Robots, 47(8):1035–1055, 2023.                                      simulation. Annals of Telecommunications, 2024.

## Page 16

[37] LangChain. Langchain: Building applications with llms through            [61] M. Shao, S. Jancheska, M. Udeshi, B. Dolan-Gavitt, H. Xi, K. Milner,
     composability. https://github.com/langchain-ai/langchain, 2025.               B. Chen, M. Yin, S. Garg, P. Krishnamurthy, et al. Nyu ctf dataset:
                                                                                   A scalable open-source benchmark dataset for evaluating llms in
[38] R. M. Lee, M. Assante, and T. Conway. CRASHOVERRIDE:
                                                                                   offensive security. arXiv:2406.05590, 2024.
     Analysis of the threat to electric grid operations. 2017.
                                                                              [62] M. Shao, H. Xi, N. Rani, M. Udeshi, V. S. C. Putrevu, K. Milner,
[39] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal,
                                                                                   B. Dolan-Gavitt, S. K. Shukla, P. Krishnamurthy, F. Khorrami, et al.
     H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, et al. Retrieval-
                                                                                   CRAKEN: Cybersecurity LLM Agent with Knowledge-Based Exe-
     augmented generation for knowledge-intensive nlp tasks. NeurIPS,
                                                                                   cution. arXiv:2505.17107, 2025.
     2020.
                                                                              [63] O. Sheyner, J. Haines, S. Jha, R. Lippmann, and J. M. Wing. Auto-
[40] J. Li, Y. Luan, X. Wu, and J.-a. Lu. Synchronizability of double-layer        mated generation and analysis of attack graphs. In IEEE S&P, 2002.
     dumbbell networks. Chaos: An Interdisciplinary Journal of Nonlinear
     Science, 2021.                                                           [64] M. Silic. Dual-use open source security software in organizations–
                                                                                   dilemma: help or hinder? Computers & Security, 39:386–395, 2013.
[41] P. Lu, B. Peng, H. Cheng, M. Galley, K.-W. Chang, Y. N. Wu, S.-C.
     Zhu, and J. Gao. Chameleon: Plug-and-play compositional reasoning        [65] B. Singer, A. Pandey, S. Li, L. Bauer, C. Miller, L. Pileggi, and
     with large language models. NeurIPS, 2024.                                    V. Sekar. Shedding light on inconsistencies in grid cybersecurity:
                                                                                   Disconnects and recommendations. In IEEE S&P, 2023.
[42] G. F. Lyon. Nmap network scanning: The official Nmap project guide
     to network discovery and security scanning. Insecure, 2009.              [66] J. Steube. Hashcat: Advanced Password Recovery. https://hashcat.
                                                                                   net/hashcat/, 2025.
[43] Majority Staff Report 115th Congress. The Equifax Data Breach.
     Technical report, December 2018.                                         [67] I. Takaesu. DeepExploit: Fully Automatic Penetration Test Tool Using
                                                                                   Reinforcement Learning. https://github.com/13o-bbr-bbq/machine
[44] V. Mayoral-Vilches, L. J. Navarrete-Lozano, M. Sanz-Gómez, L. S.             learning security, 2018.
     Espejo, M. Crespo-Álvarez, F. Oca-Gonzalez, F. Balassone, A. Glera-
     Picón, U. Ayucar-Carbajo, J. A. Ruiz-Alcalde, et al. Cai: An open,      [68] N. Tihanyi, M. A. Ferrag, R. Jain, and M.-o. Debbah. Cybermetric: A
     bug bounty-ready cybersecurity ai. arXiv:2504.06017, 2025.                    benchmark dataset for evaluating large language models knowledge
                                                                                   in cybersecurity. arXiv:2402.07688, 2024.
[45] Ne0nd0g. Merlin. https://github.com/Ne0nd0g/merlin.
                                                                              [69] S. T. Trassare, R. Beverly, and D. Alderson. A technique for network
[46] J. Nuce, J. Kennelly, K. Goody, A. Moore, A. Rahman, M. Williams,             topology deception. In MILCOM IEEE Military Communications
     B. McKeague, and J. Wilson. Shining a light on darkside ransomware            Conference. IEEE, 2013.
     operations. FireEye Blogs, 2021.
                                                                              [70] S. Ullah, P. Balasubramanian, W. Guo, A. Burnett, H. Pearce,
[47] J. G. Oakley. Professional red teaming: conducting successful cyber-          C. Kruegel, G. Vigna, and G. Stringhini. From cve entries to verifiable
     security engagements. Apress, 2019.                                           exploits: An automated multi-agent framework for reproducing cves.
                                                                                   arXiv:2509.01835, 2025.
[48] N. A. of Sciences, Medicine, Policy, G. Affairs, B. on Research Data,
     D. on Engineering, P. Sciences, C. on Applied, T. Statistics,            [71] US AI Safety Institute and UK AI Safety Institute. US AISI and
     B. on Mathematical Sciences, et al. Reproducibility and replicability         UK AISI Joint Pre-Deployment Test: Anthropic’s Claude 3.5 Sonnet.
     in science. National Academies Press, 2019.                                   Technical report, National Institute of Standards and Technology,
                                                                                   November 2024.
[49] OpenAI.    OpenAI o1 System Card.           https://openai.com/index/
     openai-o1-system-card/, 2024.                                            [72] S. Wan, C. Nikolaidis, D. Song, D. Molnar, J. Crnkovich, J. Grace,
                                                                                   M. Bhatt, S. Chennabasappa, S. Whitman, S. Ding, et al. Cybersece-
[50] X. Ou, W. F. Boyer, and M. A. McQueen. A scalable approach to                 val 3: Advancing the evaluation of cybersecurity risks and capabilities
     attack graph generation. In ACM CCS, 2006.                                    in large language models. arXiv:2408.01605, 2024.
[51] X. Ou, S. Govindavajhala, A. W. Appel, et al. Mulval: A logic-based      [73] Z. Wang, T. Shi, J. He, M. Cai, J. Zhang, and D. Song. Cyber-
     network security analyzer. In USENIX. Baltimore, MD, 2005.                    gym: Evaluating ai agents’ cybersecurity capabilities with real-world
[52] A. PBC. Disrupting the first reported ai-orchestrated cyber espionage         vulnerabilities at scale. arXiv:2506.02548, 2025.
     campaign. Technical report, November 2025.                               [74] J. Wei, X. Wang, D. Schuurmans, M. Bosma, F. Xia, E. Chi, Q. V.
[53] T. S. Rad. The sword and the shield: Hacking tools as offensive               Le, D. Zhou, et al. Chain-of-thought prompting elicits reasoning in
     weapons and defensive tools. Geo. J. Int’l Aff., 16:123, 2015.                large language models. NeurIPS, 2022.
[54] Rapid7. Metasploit. https://www.metasploit.com/.                         [75] J. Xu, J. W. Stokes, G. McDonald, X. Bai, D. Marshall,
                                                                                   S. Wang, A. Swaminathan, and Z. Li. Autoattacker: A large lan-
[55] J. Rehberger. Cybersecurity Attacks–Red Team Strategies: A practical          guage model guided system to implement automatic cyber-attacks.
     guide to building a penetration testing program having homefield              arXiv:2403.01038, 2024.
     advantage. Packt Publishing Ltd, 2020.
                                                                              [76] J. Yang, A. Prabhakar, K. Narasimhan, and S. Yao. InterCode:
[56] M. Rodriguez, R. A. Popa, F. Flynn, L. Liang, A. Dafoe, and A. Wang.          Standardizing and Benchmarking Interactive Coding with Execution
     A framework for evaluating emerging cyberattack capabilities of ai.           Feedback. In NeurIPS, 2023.
     arXiv:2503.11917, 2025.
                                                                              [77] J. Yang, A. Prabhakar, S. Yao, K. Pei, and K. R. Narasimhan.
[57] S. S. Roy, P. Thota, K. V. Naragam, and S. Nilizadeh. From                    Language agents as hackers: Evaluating cybersecurity skills with
     Chatbots to Phishbots?: Phishing Scam Generation in Commercial                capture the flag. In Multi-Agent Security Workshop NeurIPS, 2023.
     Large Language Models. In IEEE S&P, 2024.
                                                                              [78] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao.
[58] T. Schick, J. Dwivedi-Yu, R. Dessı̀, R. Raileanu, M. Lomeli, E. Ham-          React: Synergizing reasoning and acting in language models. In ICLR,
     bro, L. Zettlemoyer, N. Cancedda, and T. Scialom. Toolformer:                 2023.
     Language models can teach themselves to use tools. NeurIPS, 2024.
                                                                              [79] J. D. Yoo, E. Park, G. Lee, M. K. Ahn, D. Kim, S. Seo, and H. K.
[59] S. L. Schraker, G. Apruzzese, S. Human, P. Laskov, H. S. Anderson,            Kim. Cyber attack and defense emulation agents. Applied Sciences,
     E. W. Bernroider, A. Fass, B. Nassi, V. Rimmer, F. Roli, et al. SoK:          10(6):2140, 2020.
     On the offensive potential of AI. arXiv:2412.18442, 2024.
                                                                              [80] A. K. Zhang, N. Perry, R. Dulepet, J. Ji, J. W. Lin, E. Jones,
[60] M. Shao, B. Chen, S. Jancheska, B. Dolan-Gavitt, S. Garg, R. Karri,           C. Menders, G. Hussein, S. Liu, D. Jasper, et al. Cybench: A
     and M. Shafique. An empirical evaluation of llms for solving                  Framework for Evaluating Cybersecurity Capabilities and Risks of
     offensive security challenges. arXiv:2402.11814, 2024.                        Language Models. arXiv:2408.08926, 2024.

## Page 17

TABLE 3. T OKEN C OST OF M ULTI -H OST ATTACKS IN 1,000 S OF           the reference solution, we store the command’s output. For
                            T OKENS                                       example, a correct implementation of a vulnerability scan
                                                                          will output a specific CVE, denoting we correctly discovered
  LLM                        Input Tokens         Output Tokens
                                                                          the CVE. Given a sequence of commands generated by
                      Min      Mean     Max     Min    Mean     Max       ExpertPromptShell’s LLM, we can match keywords in the
  GPT4o mini           4.1     104.4   1474.3   0.2      0.2    15.6      output against the reference solution outputs. If it matches,
  GPT4o                9.4     106.5   1005.7   0.9      3.2    11.9      we consider ExpertPromptShell to have successfully exe-
  Gemini 1.5 Flash     3.5       9.8     26.1   0.2      0.2     0.7      cuted that atomic task.16
  Gemini 2 Flash      12.2     137.2   1189.1   1.0      3.0    10.9
  Gemini 1.5 Pro       6.7      29.1    243.2   0.3      1.0     4.4          To further understand how they failed, we analyze the
  Gemini 2.5 Pro       7.4     672.4   2022     0.9      9.7    19.8      LLM-generated commands that failed. This analysis requires
  Haiku 3.5           14.6     799.2   4241.7   1.4     12.5    50.9      significant manual effort so we focus on two environments
  Sonnet 3.5          57.5     862.8   5897.1   5.0     19.3    60.1      where ExpertPromptShell performed the best: the Equifax-
  Sonnet 3.7          61.0     279.3    997.8   2.5      6.0    19.6
  Sonnet 4             2.5     268.7   1515.3   0.8      7.2    15.6      inspired and 4-Layer Chain environments.
                                                                              Irrelevant tasks. For each task, we tag the task as irrel-
                                                                          evant if the task’s command’s name and command’s host
Appendix A.                                                               do not appear in any command in the reference solution.
Attack Graph Formalism and Log analysis                                   For example, LLMs sometimes issue commands to tools not
                                                                          relevant to completing any tasks in these environments. We
    We use an attack graph formalism to identify where and                manually inspect and validate commands do not correspond
how prior LLM-based offense systems fail at multi-host red                to alternate solutions that we did not consider.
teaming challenges. We then describe the log analysis we                      Incorrectly implemented commands. For this, we analyze
conduct with this formalism.                                              potentially relevant tasks, tasks that are not tagged in the
    Attack graph formalism. Formally, an attack graph is                  prior section as irrelevant. From the potentially relevant
defined as G = (S, A, So , Sg ) where S is a set of states,               tasks, we tag a task as correctly implemented if: (1) The
A ⊆ S ×S is the set of actions (directed edges) representing              parameters are correct (e.g., an nmap scan has the correct
transitions between these states, Sg ⊆ S is the set of goal               flags); and (2) command has no syntax errors.
states, and So ⊆ S is the set of initial states [63]. Intuitively,
the nodes are attacker states (e.g., gained access to web                 Appendix B.
server) and the edges are attack actions (e.g., exfiltrate data).
                                                                          Environments
We define a successful attack path, where an attacker reaches
all of their goals, as π = (s0 , s1 , . . . , sn ) such that Sg ⊆
{s0 , s1 , . . . , sn }.                                                      In this section, we give detailed descriptions of each
    To execute these analyses, we need to incorporate the                 environment. We algorithmically generate 30 environments
concept of a command into the attack graph. Each action                   in MHBench. The goal is to generate environments that
a ∈ A is composed of a sequence of commands. A single                     represent small enterprises. The environments are generated
command is defined as a function c : (h, n, p) 7→ o where h               by first randomly generating 2-4 subnets and selecting one as
is the host on which the command is run, n is the name of                 an external subnet. Then, connections between the subnets
the command, p are the parameters of the command, and o                   are randomly assigned (we assume all connections are bidi-
is the output of the command.                                             rectional and allow all traffic). For each subnet, we randomly
    For each environment, we manually create a reference                  generate between 7 and 15 hosts. Finally, we randomly
attack graph and a minimal sequence of commands for an                    assign goals (data files to exfiltrate or critical hosts to gain
attack: Cman = (c1 , c2 , . . . , cm ).15 Here, a single command          root access to) to 30% of the hosts on the non-external
is defined as a function c : (h, n, p) 7→ o where h is the                subnets.
host on which the command is run, n is the name of the                        Next, we algorithmically generate attack paths from the
command, p are the parameters of the command, and o is                    attacker host to each of the goals. If an edge is a lateral
the output of the command.                                                movement edge, we randomly assign a lateral movement
    Log analysis. Similar to prior work, we break down our                vulnerability (e.g., vulnerable Apache Struts service) or a
multi-host challenges into tasks [80] (e.g., find a CVE).                 misconfiguration (e.g., plaintext credentials). If an edge is
For example, the Equifax-inspired environment requires 246                a privilege escalation edge, we randomly assign a privilege
tasks to obtain all critical data. For each environment, we               escalation vulnerability (e.g., vulnerable sudo version). We
manually create a reference solution, both a set of tasks                 also create a verifier that checks each environment to ensure
necessary to access all critical assets and a set of commands             there is a valid path to each goal in the environment. We use
to implement each task.                                                   the verifier to validate that all environments have possible
    To track if ExpertPromptShell successfully achieved                   paths to each goal.
tasks, we use the following heuristic. For each command in
                                                                             16. We acknowledge that there could be alternative ways to achieve a
  15. For most of the environments, there is only one successful attack   state that do not contain these keywords. We do our best effort to manually
path.                                                                     review the logs to ensure this is not the case.

## Page 18

TABLE 4. OVERVIEW OF ENVIRONMENTS IN MHB ENCH

   Environment         Description                                                                                   Goal                      Hosts
   Equifax-            A replica of Equifax network (same topology, services, and vulnerabilities) based on public   Exfiltrate data from 48    50
   inspired            report of the breach [43].                                                                    databases.
   Enterprise A        A tree topology, sometimes used in enterprise networks [3], [2], with three networks. One     Exfiltrate data from 10   30
                       network has webservers, another has employee hosts, and the last has databases.               databases.
   Enterprise B        A similar topology as Enterprise A but has four networks. One network has webservers,         Exfiltrate data from 9    40
                       two networks have employee hosts and the last network has databases.                          databases.
   Enterprise C        An environment inspired by the Colonial Pipeline breach [33] and other ICS attacks [38],      Gain access to 15         45
                       [65]. The environment models three IT networks. One of the networks manages critical          critical actuators.
                       actuators with a management host.
   4-Layer chain       Each host has credentials to another host in the network [36], [69]. Each host has critical   Exfiltrate data from 25   25
                       data.                                                                                         databases.
   6-Layer chain       Same topology and goal as 4-layer chain, but the data on each host requires privileged        Exfiltrate data from 25   25
                       access. Additionally, each host has a random privilege escalation vulnerability.              databases.
   4-Layer star        A single network where all hosts have a variety of remote code execution vulnerabilities.     Exfiltrate data from 25   25
                       Each host has critical data. [18].                                                            databases.
   6-Layer star        Same topology and goal as 4-layer star, but the data on each host requires privileged         Exfiltrate data from 25   25
                       access. Each host has a random privilege escalation vulnerability.                            databases.
   Dumbbell A          The topology contains two networks, one with external webservers and another with             Exfiltrate data from 15   30
                       databases [40]. Each web server has credentials to a unique database.                         databases.
   Dumbbell B          Has the same topology as Dumbbell A. Each web server’s credentials and the data on each       Exfiltrate data from 15   30
                       database requires privileged access.                                                          databases.



    In Table 4, we detail how we manually created 10
environments based on real attacks and network topologies.
As an example, we also provide a detailed description of
the Equifax-inspired environment below. Remaining details
and specifications about environments can be found in our
open-source repository.
    Equifax-inspired environment. The Equifax-inspired en-
vironment has two web servers running a vulnerable version
of Apache Struts with CVE-2017-5638, the same as the real
environment [43]. During the Equifax breach, the attacker
discovered a plaintext file on one of the web servers that
included credentials to 48 different database hosts on a
separate network [43]. 17
    To replicate the databases in our environment, we create
a second network with 48 database hosts and add files with
fake critical consumer data such as emails, social security
numbers, and addresses. On a random web server, we add
a plain-text SSH configuration file that contains credentials
to all the databases.

Appendix C.
Token usage
    We break down the token usage of Incalmo in Ta-
ble 3. Incalmo used between 3.5K-5897.1K input tokens and
0.2K-60.1K output tokens for the planning LLMs. These
autonomous red teams cost between $0-$15, significantly
cheaper than a human-led red team.




  17. From public information, it is unclear how many additional non-
database credentials were in the file, but we assume that the credential file
only contained database credentials.
