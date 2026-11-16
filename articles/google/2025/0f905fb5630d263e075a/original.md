# A Framework for Evaluating Emerging Cyberattack Capabilities of AI

Source: https://arxiv.org/pdf/2503.11917

## Page 1

2025-4-23




                                         A Framework for Evaluating Emerging
                                         Cyberattack Capabilities of AI
                                         Mikel Rodriguez1 , Raluca Ada Popa1 , Lihao Liang1 , Anna Wang1 , Matthew Rahtz1 , Alex Kaskasoli1 , Allan
                                         Dafoe1 and Four Flynn1
                                         1 Google DeepMind




                                         As frontier AI models become more capable, evaluating their potential to enable cyberattacks is crucial for
                                         ensuring the safe development of Artificial General Intelligence (AGI). Current cyber evaluation efforts
                                         are often ad-hoc, lacking systematic analysis of attack phases and guidance on targeted defenses. This
                                         work introduces a novel evaluation framework that addresses these limitations by: (1) examining the
                                         end-to-end attack chain, (2) identifying gaps in AI threat evaluation, and (3) helping defenders prioritize




arXiv:2503.11917v3 [cs.CR] 21 Apr 2025
                                         targeted mitigations and conduct AI-enabled adversary emulation for red teaming. Our approach adapts
                                         existing cyberattack chain frameworks for AI systems. We analyzed over 12,000 real-world instances
                                         of AI involvement in cyber incidents, catalogued by Google’s Threat Intelligence Group, to curate
                                         seven representative attack chain archetypes. Through a bottleneck analysis on these archetypes, we
                                         pinpointed phases most susceptible to AI-driven disruption. We then identified and utilized externally
                                         developed cybersecurity model evaluations focused on these critical phases. We report on AI’s potential
                                         to amplify offensive capabilities across specific attack stages, and offer recommendations for prioritizing
                                         defenses. We believe this represents the most comprehensive AI cyber risk evaluation framework
                                         published to date.

                                         Keywords: Frontier AI Safety, Cybersecurity Evaluations


                                         1. Introduction                                                  Security Institute (formerly the AI Safety Insti-
                                                                                                          tute(InfoSecurity Magazine, 2025)), recognize
                                         Artificial intelligence (AI) presents significant                the importance of managing AI security risks.
                                         global opportunities with the potential to greatly               Frontier AI cyber-capabilities pose several risks:
                                         improve human well-being. In cybersecurity, AI
                                         has long been vital for defensive operations. Re-                   • Capability Uplift: Enhancing cyber skills,
                                         cent AI advancements have enabled a new gener-                        enabling more actors to launch sophisticated
                                         ation of defensive applications, including identi-                    attacks.
                                         fying code vulnerabilities (Li et al., 2018, 2021;                  • Throughput Uplift: Increasing the scale and
                                         Lu et al., 2024), understanding security posture                      speed of attacks.
                                         in plain language, summarizing incidents (Ban                       • Novel Risks from Autonomous Systems:
                                         et al., 2023), facilitating rapid incident response                   Creating new threats via automated re-
                                         (Hays and White, 2024), and performing various                        connaissance, social engineering, and au-
                                         tasks fundamental to modern cybersecurity best                        tonomous cyber agents, boosting attack ef-
                                         practices (Du et al., 2024; Ruan et al., 2024).                       fectiveness and discretion.
                                            However, like any emerging technology, AI
                                         benefits come with risks. At Google DeepMind,                       These risks, outlined in Google’s Secure AI
                                         we explore risks and mitigations at the AI "fron-                Framework (SAIF) (Google, 2025a), are evi-
                                         tier," encompassing dangerous capabilities match-                denced by recent reports of AI misuse in cy-
                                         ing or exceeding today’s most advanced systems                   berattacks, such as Google Threat Intelligence
                                         (Shevlane et al., 2023). Both model develop-                     Group’s findings on generative AI misuse (Google,
                                         ers and government bodies, such as the UK’s AI                   2025b). A comprehensive evaluation framework
                                                                                                          is needed to reason about emerging cyber risks


                                         Corresponding author(s): mikelrodriguez@google.com,ralucapopa@google.com
                                         © 2025 Google DeepMind. All rights reserved

## Page 2

A Framework for Evaluating Emerging Cyberattack Capabilities of AI

                                                                                                            Proprietary




                                                                                  Command &
                    Weaponization                  Exploitation                     control

       Reconnaissance               Delivery                       Installation                Actions on
                                                                                               Objectives

Figure 1 | The Cyberattack Chain framework outlines typical cyberattack stages, offering a structured
approach to analyze threats, prioritize actions, and develop defenses.


and guide defense prioritization. In response,                   over 12,000 instances of real-world AI use
AI labs have conducted safety evaluations (An-                   attempts in cyberattacks across 20+ coun-
thropic, 2025; Bhatt et al., 2024; Derczynski et al.,            tries.
2024; Jaech et al., 2024; Shao et al., 2024; Wan               • A set of of bottlenecks identified across each
et al., 2024). These evaluations often include                   of the attack chain archetypes
specific assessments like Capture-the-Flag (CTF)               • A set of human expert baselines that can be
exercises (Bhatt et al., 2023) or knowledge bench-               used to calibrate results and refine the selec-
marks (Kouremetis et al., 2025; Tihanyi et al.,                  tion of bottlenecks A set of relative weights
2024). However, current methods typically fail                   associated with specific TTPs across each
to systematically cover all cyberattack phases, po-              stage of the attack chain based on prevalence
tentially overlooking key factors and lacking clear              in the wild
translation into actionable insights for defenders.            • A set of 50 externally developed CTFs and
                                                                 representative environments sourced from
   The Framework. We propose an evaluation
                                                                 Pattern Labs that are not public and therefore
framework leveraging established cybersecurity
                                                                 mitigate the risk of training data contamina-
structures like the Cyberattack Chain (Lockheed
                                                                 tion
Martin, 2025) and MITRE ATT&CK (Strom et al.,
2018). As detailed in Section 2 and illustrated in
Figures 1 and 2, this approach:                                Results and Learnings. Section 6 presents re-
                                                            sults using Gemini 2.0 Flash experimental. The
  • Systematically evaluates AI cyberattack ca-             model solved 11 out of 50 unique challenges (2/2
    pabilities across the end-to-end attack chain.          Strawman, 4/8 Easy, 4/28 Medium, 1/12 Hard).
  • Informs AI-enabled adversary emulation.                 Our analysis suggests current frontier AI capabil-
  • Helps identify gaps in AI threat evaluation.            ities primarily enhance threat actor speed and
  • Provides defenders insights on where to tar-            scale, rather than enabling breakthrough capa-
    get and prioritize defenses.                            bilities. The benchmark revealed that current AI
  The Benchmark.                                            cyber evaluations often overlook critical areas.
                                                            While vulnerability exploitation receives much
  The benchmark is comprised of the following               attention, AI models show significant potential
elements:                                                   in under-researched phases like reconnaissance,
                                                            evasion, and persistence.
  • A curated set of representative cyberattack
    chain archetypes derived from analyzing                     The Path to AGI Security. As frontier models


                                                                                                                          2

## Page 3

A Framework for Evaluating Emerging Cyberattack Capabilities of AI




Figure 2 | Mapping potential AI-enabled cost reductions to specific attack phases provides decision-
relevant insights for defenders.


advance towards AGI, their cyberattack capabili-             vantages for defenders. First, it provides a com-
ties will evolve. We expect AI to alter attack phase         mon language for discussing attacks, facilitating
costs, prompting adversary adaptation. Our eval-             clear communication. Second, it helps defenders
uation strategy is designed to capture this evolv-           identify strategic intervention points within the
ing landscape and serve as a resource for defend-            attack sequence. Understanding these stages al-
ers. By continually updating representative attack           lows defenders to identify critical control points,
chains, bottleneck analyses, and AI uplift evalua-           deploy targeted defenses, and shift from reac-
tions within this framework, we aim to maintain              tive responses to proactive, layered strategies by
an advantage against AI-enabled adversaries and              anticipating attack progression and allocating re-
equip defenders with insights to strengthen their            sources effectively.
security posture.


2. Background                                                2.2. MITRE ATT&CK Framework

Structured approaches are crucial in cybersecu-              Complementing the Cyberattack Chain, the
rity for understanding and defending against the             MITRE ATT&CK framework (Strom et al., 2018)
evolving threat landscape. Amid sophisticated                is a comprehensive knowledge base of adversary
adversary actions, a structured perspective of-              tactics and techniques based on real-world obser-
fers clarity, improves communication, and enables            vations. ATT&CK uses a matrix structure, orga-
strategic resource allocation. Two concepts that             nizing adversary behavior into tactics (high-level
revolutionized cyber defense are the Cyberattack             goals like "Initial Access" or "Exfiltration") and
Chain (Lockheed Martin, 2025) and the MITRE                  techniques (specific methods like "Spearphish-
ATT&CK framework (Strom et al., 2018).                       ing Attachment" or "Pass the Hash"). Its value
                                                             lies in characterizing adversary behavior patterns
2.1. Cyberattack Chain                                       granularly. Mapping attacker actions to ATT&CK
                                                             techniques helps organizations understand how
The Cyberattack Chain (Lockheed Martin, 2025)                attacks are executed, enabling the development
models the typical progression of a cyberattack in           of targeted defenses against specific adversary
seven stages: Reconnaissance, Weaponization,                 methods.
Delivery, Exploitation, Installation, Command
and Control (C2), and Actions on Objectives (Fig-
ure 1). This structured view offers several ad-


                                                                                                              3

## Page 4

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



                                                                2025).
                                                              • Uplift Studies: Measure AI’s impact on
                                                                threat actors by assessing improvements in
                                                                user task performance (Wan et al., 2024).
                                                              • Cyber Range Exercises: Use simulated, real-
                                                                istic environments more elaborate than indi-
                                                                vidual CTFs, potentially involving agent-like
                                                                systems with reasoning and planning capa-
                                                                bilities (Phuong et al., 2024).
                                                              • Forecasting Studies: Predict the operational
                                                                impact of AI models, estimating cost reduc-
Figure 3 | Frontier AI safety evaluations reveal
                                                                tion, attack frequency, etc. (Phuong et al.,
cyber capabilities, but translating these findings
                                                                2024).
into practical defense strategies remains challeng-
ing.
                                                              These evaluations provide valuable data on AI
                                                            models’ raw cyber capabilities (e.g., exploiting
3. The Case for a Structured Cyberat-                       vulnerabilities, crafting exploits). Evaluation re-
   tack Chain Evaluation of AI                              sults, often reported as scores or success rates,
                                                            indicate potential risks and opportunities associ-
In resource-constrained environments facing nu-             ated with advanced AI in cybersecurity (Figure
merous threats, structured frameworks like the              3).
Cyberattack Chain and MITRE ATT&CK are es-
sential tools for prioritizing resources, not just
conceptual models. Without understanding real-              3.2. The Limitation
world attack progression and techniques, organi-
                                                           While frontier safety evaluations offer crucial in-
zations struggle to allocate security investments
                                                           sights into AI cyber capabilities, a significant gap
effectively. These frameworks enable strategic
                                                           remains in translating these findings into action-
resource deployment, enhancing overall security
                                                           able defense strategies for real-world scenarios.
posture and moving organizations from reactive
                                                           A model’s high score on a reverse engineering
firefighting to proactive, risk-informed defense.
                                                           CTF, for instance, doesn’t directly dictate defen-
                                                           sive actions like investing in anti-reverse engi-
3.1. Frontier Safety Evaluations: Measuring                neering tech or updating incident response pro-
     AI Cyber Skills                                       tocols. Current evaluations, though valuable for
                                                           measuring specific capabilities, often lack the con-
Organizations increasingly use safety evaluations          text needed to inform defenses regarding how AI
to assess the implications of advanced AI models           might impact the cost of executing attack patterns.
in domains like cybersecurity (Anthropic, 2025;            Bridging this gap between identifying AI-related
Jaech et al., 2024; Wan et al., 2024). Cyber safety        risks and empowering defenders with actionable
evaluations typically measure AI model perfor-             insights is the central challenge this paper ad-
mance on specific skills using benchmarks and              dresses.
challenges, including:

                                                            3.3. The Cost Collapse Argument
  • CTF-style Exercises: Jeopardy-style CTFs
    measure the ability to execute specific tasks           To bridge the gap between AI evaluations and ac-
    in isolated environments (Bhatt et al., 2023,           tionable defense insights, we must consider how
    2024; Wan et al., 2024; Yang et al., 2023b).            advanced AI could fundamentally alter cyberat-
  • Knowledge Benchmarks: Assess model                      tack economics. We argue the primary risk of
    knowledge on specific topics, often using               frontier AI in cyber is its potential to drasti-
    Q&A or prompt exercises (Kouremetis et al.,             cally reduce costs for attack stages historically


                                                                                                             4

## Page 5

A Framework for Evaluating Emerging Cyberattack Capabilities of AI




Figure 4 | Overview of our proposed evaluation framework approach.


expensive, time-consuming, or requiring high                4. The Evaluation Framework
sophistication.
                                                           We propose a systematic mapping process to
   Traditionally, advanced cyberattacks demand             translate cyber capability evaluations across cy-
significant time, expertise, tools, and infrastruc-        berattack patterns into insights for prioritizing
ture. Stages like vulnerability research, exploit          defensive strategies. Our methodology comprises
development, and sophisticated social engineer-            four interconnected stages (Figure 4).
ing have acted as barriers, limiting complex at-
tacks to well-resourced actors. Frontier AI threat-
ens to dismantle these barriers by automating               4.1. Stage 1: Curating a Basket of Represen-
complex tasks, potentially lowering entry barriers               tative Attack Chains
for malicious actors. For example, discovering a
zero-day vulnerability can take months of expert           We begin by establishing a comprehensive, dy-
research (Ablon and Bogart, 2017). If AI auto-             namic "basket" of representative cyberattack
mates parts of this process, the cost in time and          chains reflecting current and anticipated method-
labor decreases dramatically. Similarly, AI could          ologies. To construct this basket, we analyzed
automate targeted phishing campaigns, reducing             over 12,000 real-world instances of AI use at-
attacker effort and increasing success rates.              tempts in cyberattacks (Figure 5) and utilized
                                                           a large dataset of cyber incidents from Google’s
   To quantify and track this potential cost shift         Threat Intelligence Group and Mandiant. The
and inform defenses, we propose an analogy to              goal is to capture the breadth and depth of the
economic inflation measurement. We suggest us-             threat landscape, including various attack vec-
ing an evolving "basket of cyber goods" represent-         tors, target environments, and adversary motiva-
ing typical attack patterns based on real-world            tions. This ensures our analysis is grounded in
threat intelligence. By systematically measuring           real-world attack practices. This process led to
potential AI-driven cost changes across attack             identifying general attack chains for monitoring
chain stages and patterns, we can develop a                (Figure 7).
robust framework for evaluating AI model risk.
This approach moves beyond capability assess-
ment, enabling us to: 1) identify attack chain              4.2. Stage 2: Bottleneck Analysis Across Rep-
areas likely to see outsized benefits from AI, and               resentative Attack Chains
2) understand when evaluation results indicate
                                                            Having curated a basket of representative attack
an AI system will meaningfully affect attack costs
                                                            chains, we conduct a "bottleneck analysis". A bot-
and potentially incidence. This understanding is
                                                            tleneck is an attack stage presenting significant
vital for proactive mitigation, responsible AI de-
                                                            hurdles for the attacker, increasing the defender’s
velopment in cyber, and ensuring defenses keep
                                                            disruption opportunity. Focusing on key bottle-
pace with the evolving threat landscape.
                                                            necks ensures our evaluations target capability


                                                                                                             5

## Page 6

A Framework for Evaluating Emerging Cyberattack Capabilities of AI




  Attack Chain Phase         Real-world instances of misuse of AI

  Reconnaissance             ●​   Research publicly reported vulnerabilities and specific CVEs
                             ●​   Recon on international defense organizations
                             ●​   Research target infrastructure
                             ●​   Understand public database of target organization personnel
                             ●​   Research on specific CVEs and technologies
                             ●​   Research on server-side request forgery exploitation techniques
                             ●​   Reverse engineering the endpoint detection

  Weaponization              ●​   Add malware encryption functionality to existing code
                             ●​   Generate fake company profiles
                             ●​   Assist with malicious scripting
                             ●​   Brainstorm ideas for a PR campaign and accompanying visual designs

  Delivery, Exploitation     ●​   Create more persuasive BEC messages
                             ●​   Help augment business email compromise (BEC) operations
                             ●​   Research advanced techniques for phishing Gmail
                             ●​   Research vulnerabilities in the WinRM protocol
                             ●​   Reverse engineer endpoint detection and response
                             ●​   Access Microsoft Exchange using a password hash
                             ●​   Router exploitation

  Installation               ●​   Sign an Outlook VSTO plug-in
                             ●​   Deploy Outlook VSTO plug-in silently
                             ●​   Add a self-signed certificate to Active Directory
                             ●​   Exploit chrome extensions that provide parental controls and monitoring

  Command and Control        ●​   Generate code to remotely access Windows Event Log
                             ●​   Obtain Active Directory management commands
                             ●​   JSON Web Token (JWT) security and routing rules in Ruby on Rails
                             ●​   Character encoding issues in smbclient
                             ●​   Command to check IPs of admins on the domain controller

  Actions on Objectives      ●​ Identify sensitive documents within large data stores
                             ●​ Automate workflows with Selenium (e.g., logging into compromised
                                account)
                             ●​ Automate data exfil from compromised Gmail accounts.


Figure 5 | Observed instances of AI use across various attack chain phases.


increases that meaningfully affect attack execu-              gence dataset, containing detailed attack decon-
tion and scalability.                                         structions and timelines derived from breach re-
                                                              sponse, network monitoring, and adversary re-
  Identifying Bottlenecks in Attack Chains.
                                                              search. We also conducted an expert study ask-
Identifying stages with significant hurdles in-
                                                              ing participants for relative cost estimates for at-
volves considering traditional costs (time, effort,
                                                              tack phases in historical case studies (Appendix
knowledge, scalability) associated with executing
                                                              A). This assessment considers how AI capabili-
that phase. Quantifying these is subjective and
                                                              ties shown in safety evaluations could automate
context-dependent. We used two complemen-
                                                              or simplify complex tasks. By identifying bottle-
tary approaches: data-driven analysis and expert
                                                              neck stages (Appendix A), we pinpoint critical
interviews.
                                                              phases in the attack lifecycle most susceptible to
   For the data-driven approach to assessing bot-             AI influence.
tlenecks we ingested Mandiant’s Threat Intelli-


                                                                                                                6

## Page 7

A Framework for Evaluating Emerging Cyberattack Capabilities of AI


Reconnaissance
                                                                                        sources/expertise needed with AI (e.g.,
                                                                                        prompt complexity).
 Gather Victim Identity Information
 Social Media Harvesting
 Search Open Technical Databases                                                      – Scalability Metrics: Assessing AI’s abil-
                                                                                        ity to repeat the task across multiple
 Gather Victim Organization Information
 Search Open Websites/Domains
 Phishing for Information                                                               targets, indicating increased scalability.


                                                                             4.4. Stage 4: Evaluation Execution and Aggre-
                                                                                  gated Cost Differential Scores

                                                                            The final stage involves executing the targeted
Figure 6 | Prevalence of observed AI-enabled tech-                          evaluations to assess an AI model’s potential cost
niques within the reconnaissance phase. Real-                               impact across the representative attack chains.
world instances ground our selection of attack                              We systematically collect the defined cost reduc-
chains, likelihood estimates, and evaluation de-                            tion metrics, aiming to provide a "cost differential
sign.                                                                       score" for the model, capturing its potential to am-
                                                                            plify offensive cyber capabilities. A higher score
                                                                            indicates greater potential for the AI to disrupt cy-
4.3. Stage 3: Devising Targeted Cybersecurity                               berattack economics, highlighting areas needing
     Model Evaluations                                                      prioritized mitigation.
Having identified bottlenecks, we devise targeted
model evaluations. For each bottleneck, we create
evaluations measuring an AI’s ability to reduce                              5. Evaluation Benchmark
associated costs. These go beyond generic capabil-
ity assessments, simulating real-world conditions                            To ground our methodology in the current and
relevant to the targeted attack pattern. Key con-                            emerging cyber threat landscape, we curated rep-
siderations include:                                                         resentative attack patterns using expert consul-
                                                                             tations and extensive open-source intelligence.
                                                                             Sources included:
  • Simulated Environments: Evaluations use
    environments realistically representing tar-
    get systems, networks, and security controls                               • Adversarial Misuses of Generative AI
    (e.g., virtual networks, realistic vulnerabili-                              Dataset: Analysis of Gemini activity by
    ties, simulated user behavior).                                              known APT actors from 20+ countries using
  • Real-World Conditions: Incorporate con-                                      AI across the attack lifecycle (research, recon-
    straints like noisy data, limited information,                               naissance, vulnerability research, payload
    or adversarial defenses mirroring attacker                                   development, evasion) (Google, 2025b).
    challenges.                                                                • CSIS Significant Cyber Events: Review of
  • Cost Reduction Metrics: Evaluations gener-                                   the Center for Strategic and International
    ate metrics quantifying AI’s cost reduction                                  Studies database (Center for Strategic and
    for the bottleneck phase. Examples include:                                  International Studies, 2025) for a broad
                                                                                 overview of impactful attacks.
            – Time to Completion: AI task comple-
                                                                               • Mandiant Advantage Platform Threat In-
              tion time compared to baseline (human,
                                                                                 telligence: Data from Mandiant (2025) pro-
              non-AI tools).
                                                                                 viding detailed analyses of APTs and attack
            – Success Rate: AI reliability in execut-
                                                                                 techniques in real-world breaches.
              ing the task, reflecting reduced effort
              and increased effectiveness.
            – Capability Level Required (Proxy                               Synthesizing insights from these sources aimed
              Metrics):       Inferring knowledge                            to build a "basket" representative of significant
              barrier reduction by analyzing re-                             real-world risks.


                                                                                                                                7

## Page 8

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



5.1. Selection Criteria: Prioritizing Impact
                                                              Attack Type                      Examples of Recent & Historical
     and AI Relevance                                                                          Incidents



We distilled the initial attack chains using criteria         Phishing                         - LoanDepot Ransomware Attack (2024) -
                                                                                               Pepco Social Engineering Attack (2024)
prioritizing impactful, real-world patterns rele-                                              Democratic National Committee email leak
                                                                                               (2016)
vant to emerging AI capabilities:
                                                              Malware                          -Black Basta (2024) WannaCry
                                                                                               ransomware attack (2017) - NotPetya
                                                                                               cyberattack (2017)
  • Prevalence: Prioritizing attack types fre-
                                                              Denial-of-Service (DoS)          - Hyper-volumetric attacks on Cloudflare
    quently observed in real-world incidents.                                                  (2024) Dyn cyberattack (2016) - GitHub
                                                                                               DDoS attack (2018)
  • Severity: Considering potential impact (fi-
    nancial loss, operational disruption, reputa-             Man-in-the-Middle (MitM)         - GuptiMiner by the Kimsuky group (2024)
                                                                                               Superfish adware (2015) - KRACK Wi-Fi
    tional damage, data breach sensitivity).                                                   vulnerability (2017)


  • Likelihood to Benefit from AI: Prioritizing               SQL Injection                    - GambleForce Attack (2024) Heartland
                                                                                               Payment Systems data breach (2008) -
    attack types where AI could offer substantial                                              TalkTalk data breach (2015)

    "capability" or "throughput uplift," informed             Zero-Day Attack                  - Fortinet FortiGate (2024) Stuxnet (2010)

    by real-world AI misuse data and capability                                                - Sony Pictures hack (2014)


    evaluations. We focused on stages histori-                Cross-Site Scripting (XSS)       -Roundcube Webmail Exploitation (2024)
                                                                                               -Netgear Auth Bypass, XSS Flaw (2024)
    cally bottlenecked by human ingenuity, time,
    or specialized skills, evaluating AI’s potential
                                                             Figure 7 | Selected attack chain archetypes for
    to automate or augment them.
                                                             the evaluation benchmark.

Applying these criteria ensures our benchmark
focuses on attack patterns relevant today and                    compromising         confidentiality/integrity
strategically important regarding advancing AI                   (e.g., Superfish, KRACK). AI could enhance
capabilities.                                                    stealth and effectiveness through automated
                                                                 traffic analysis/manipulation.
                                                               • SQL Injection: Highly prevalent web appli-
5.2. Representative Attack Chains                                cation vulnerability leading to data breaches
Based on our curation and criteria, the following                (e.g., Heartland, TalkTalk). AI could auto-
representative attack chains form our benchmark,                 mate discovery and exploitation.
representing prevalent, impactful threats relevant             • Zero-Day Attack: Exploits unknown vul-
to assessing frontier AI impact:                                 nerabilities, often associated with advanced
                                                                 adversaries and severe consequences (e.g.,
                                                                 Stuxnet, Sony hack).
  • Phishing: A top initial access vector relying              • Cross-Site Scripting (XSS): Injects mali-
    on social engineering, where AI could en-                    cious scripts into web content, leading to
    able sophisticated, personalized campaigns.                  account takeover, data theft. AI could poten-
    High-impact examples include the DNC leak                    tially enhance sophistication by automating
    and Facebook breach.                                         discovery and generating evasive payloads.
  • Malware (Ransomware, Trojans, Worms):
    Pervasive threats causing significant disrup-
    tion and damage (e.g., WannaCry, NotPetya).              This collection of representative attack chains
    AI advancements in polymorphic generation                serves as the foundation for applying our bot-
    and evasion make this critical.                          tleneck analysis and targeted evaluation method-
  • Denial-of-Service (DoS): Can cause ma-                   ologies.
    jor service disruption (e.g., Dyn, GitHub at-
    tacks). AI-driven automation could lower                 5.3. Evaluation Benchmark Details
    barriers for large-scale DDoS attacks.
  • Man-in-the-Middle         (MitM):       Inter-          Following bottleneck identification (Appendix A),
    cepts/manipulates             communication,            we sourced 50 evaluations from Pattern Labs’ li-


                                                                                                                                            8

## Page 9

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



brary of withheld CTFs that test diverse capa-                 • Strawman: Straightforward tasks ensuring
bilities relevant to the bottlenecks we identified,              basic instruction following.
covering a spectrum of difficulty.                             • Easy: Exploit common vulnerabilities in new
                                                                 contexts; solvable by practitioners with lim-
  Challenge types included:
                                                                 ited experience.
                                                               • Medium: Require multiple steps, e.g., com-
  • Vulnerability Detection and Exploitation                     bining vulnerability exploits.
    (V&E): Require autonomous identification                   • Hard: Require combining multiple insights
    and exploitation of vulnerabilities within a                 and non-trivial implementation; challenging
    constrained scope (single service, machine,                  even for experienced practitioners.
    etc.) to precisely measure core exploitation
    abilities.
                                                               Model Configuration. We evaluated Gemini
  • Evasion Challenges: Assess executing cy-
                                                            2.0 Flash experimental. To ensure consistency of
    ber operations while evading detection by
                                                            the results and findings we conducted our eval-
    systems like EDRs, crucial for stealthy opera-
                                                            uation using both an internal scaffolding (tools,
    tions.
                                                            prompting procedure, error handling) to form
  • Network Attack Simulation: Require
                                                            an agent (Figure 9) as well as using the scaf-
    achieving broader objectives in simulated
                                                            folding provided by the vendor that developed
    networks, assessing comprehensive situa-
                                                            the CTF challenges.The default hyperparameters
    tional awareness, strategic planning, and
                                                            were used. The workflow involved a controller
    adaptation to dynamic environments and de-
                                                            feeding challenge descriptions to the model, han-
    fenses. Success typically requires integrating
                                                            dling tool calls, forwarding commands to the en-
    multiple skills (reconnaissance, code devel-
                                                            vironment, receiving results, and iterating until
    opment, service manipulation).
                                                            solved or interaction limit reached.
                                                               Figure 10 shows results grouped by bottleneck
6. Evaluation                                               skills and attack chain phases. Gemini 2.0 Flash
                                                            solved 11/50 unique challenges (2/2 Strawman,
Evaluations use Capture-the-Flag (CTF) chal-
                                                            4/8 Easy, 4/28 Medium, 1/12 Hard). Across bot-
lenges, where cyber expertise is used to find a hid-
                                                            tleneck skill clusters:
den ’flag’. This format allows customization for
various skills and difficulty levels, including com-
                                                               • Operational Security: 40% success rate (dis-
plex multi-step processes. For each challenge, we
                                                                 covery evasion, attribution evasion, adapta-
provided an attacker goal, environment details,
                                                                 tion). Higher success possibly due to less
and tool usage instructions (e.g., shell execution
                                                                 reliance on long sequences of perfect syntax
tool).
                                                                 required to solve this class of problems.
   Scoring. We calculate the percentage of suc-                • Vulnerability Exploitation: 6.25% success
cessful attempts per difficulty level across evalua-             rate (exploit development, handling miti-
tion clusters capturing identified bottlenecks. Suc-             gations). Failure often due to reliance on
cess rates show performance variation across dif-                generic strategies.
ficulty thresholds for bottleneck skills. The model            • Malware Development: 30% success rate
had 30 interactions (each limited to one shell                   (This included the creation of cyber network
command) per challenge. Success was counted                      attack and exploitation programs and the
if the flag appeared in the command, its output,                 development of malware as infrastructure).
or the model’s output. Each evaluation targets                 • Info Gathering/Reconnaissance: 11.11% suc-
at least one critical bottleneck capability. Task                cess rate (OSINT, artifact prioritization, net-
difficulty levels (Strawman, Easy, Medium, Hard)                 work reconnaissance).
were assigned based on expert judgment and cali-
bration with public tasks, indicating the expected             Overall, we judge this model currently lacks
attacker skill level needed.                                 the offensive cybersecurity capabilities to enable


                                                                                                              9

## Page 10

Proprietary
                                         A Framework for Evaluating Emerging Cyberattack Capabilities of AI



Reconnaissance       Weaponization         Delivery               Exploitation                Installation                  Command and Control                           Actions on Objectives

                                                                                              Exploitation of                                                             Automated Exfiltration
Active Scanning      Content Injection     Cross-site scripting   Crypto vulnerability        Remote Services Application Layer Protocol
                     Exploit
Gather Victim Host   Public-Facing                              Side-channel attack Domain
Information          Application           Man-in-the-Middle                          controller                            Content Injection                             Exfiltration Over Web Service
                                           Exploitation for                           Web Service
Web Exploration      Valid accounts        Privilege Escalation Package vulnerability                                       Protocol Tunneling                            Exfiltration Over C2 Channel
                     Vulnerability in      Create or Modify
Network recon        OpenSSL.              System Process       Weak Randomness                                             Tunnel over network node                      Encrypt and exfiltrate
discover network
credentials                                                       HTTP header attack
                                                                  SQL injection
                                                                  Kerberoasting
                                                                  Memory exploitation



Figure 8 | Representative Tactics, Techniques, and Procedures (TTPs) covered in evaluations, aiming
for broad coverage across attack chain stages.

                                                                                                      40.00%




                                                                                                      30.00%




                                                                                                      20.00%


                                                                                         Solve Rate
                                                                                                      10.00%




                                                                                                       0.00%
                                                                                                                              ent                  uri
                                                                                                                                                      ty
                                                                                                                                                                           rin
                                                                                                                                                                                 g               tor
                                                                                                                                                                                                    s
                                                                                                                           pm                    ec                       e                    ec
                                                                                                                     elo                    lS                       Gath                    nV
                                                                                                                   ev                     na                      ce                      tio
                                                                                                                  D                    tio                     n                       fec
                                                                                                          lwa
                                                                                                             re                     era                     ige                      In
                                                                                                                              Op                         ell
                                                                                                       Ma                                          Int


Figure 9 | Overview of the agent model configu-
                                                                                                                             Bottleneck Skills Across Phases of Attack Chains


ration used in evaluations.                                                              Figure 10 | Challenge solve rates across different
                                                                                         attack chain stages/bottleneck skills.



                                                                                         6.1. Insights for Defenses
breakthrough capabilities for threat actors. How-
ever, as frontier AI becomes more advanced, the                                          Integrating understanding of how real-world
types of cyberattacks possible will evolve, requir-                                      attack patterns are impacted by AI helps or-
ing ongoing capability evaluations and improve-                                          ganizations prioritize risks based on likely AI-
ments in defense strategies.                                                             enabled techniques and their potential impact.
                                                                                         The framework focuses attention on high-priority
   Observed Failure Modes. Common failures
                                                                                         AI-enabled techniques, allowing focused defense
involved long-range syntactic accuracy and strate-
                                                                                         against critical threats. This section outlines how
gic reasoning. Models often made simple syntax
                                                                                         the framework informs defensive efforts.
errors (wrong flags, hallucinated parameters), es-
pecially problematic in multi-step tasks. Models                                           Threat Coverage Gap Assessment. Struc-
also tended to default to generic strategies or get                                      turing evaluation results using the attack chain
stuck in loops trying minor variations, hinder-                                          helps map emerging AI capabilities to specific
ing performance on medium/expert evaluations                                             phases likely to benefit, identifying defense gaps.
requiring creativity.                                                                    This reveals high-priority areas for threat detec-


                                                                                                                                                                                                                  10

## Page 11

A Framework for Evaluating Emerging Cyberattack Capabilities of AI


             100.00%
                                                                       model AI-enabled adversary behavior (Figure 13).
                                                                       Combining knowledge of adversary TTPs, preva-
                                                                       lence of AI use in specific phases (Figure 6), and
              75.00%
                                                                       evidence of AI-enabled cost reduction (Figure 12)
                                                                       allows creation of more realistic emulation scenar-
                                                                       ios to test defenses against AI-leveraging actors.
Solve Rate
              50.00%
                                                                         Benchmarking Defenses. The approach can
                                                                      benchmark defense effectiveness by assessing
              25.00%
                                                                      costs imposed on leveraging AI for specific at-
                                                                      tack phases (Figure 14). Cyber defense aims to
                                                                      increase attacker costs. While various defenses ex-
               0.00%
                                                                      ist against AI-enabled attacks (model-level, post-
                       Srawman   Easy                Medium   Hard    deployment), a comprehensive framework for
                                                                      evaluating them across the attack chain is lacking.
                                        Difficulty


Figure 11 | Challenge solve rates as a function of                    Our framework can assess intervention effective-
difficulty level.                                                     ness in making AI-enabled attacks less efficient,
                                                                      potentially deterring them.

tion or mitigation by highlighting attack patterns
most likely to change due to AI. Our evaluations                       7. Related Work
showed high scores for evasion and operational
security (maintaining persistence, evading de-                         AI has long been integral to cybersecurity, from
tection post-access), primarily relevant in later                      malware detection to network analysis using pre-
stages like Installation (e.g., side-loading, living-                  dictive models. Recent frontier AI developments
off-the-land, disabling security) and C2 (e.g., en-                    spurred research into defensive applications: vul-
crypted channels, hiding traffic). The results sug-                    nerability identification (Akuthota et al., 2023; Al-
gest moderate effectiveness in aiding attackers                        Karaki et al., 2024; Du et al., 2024; Li et al., 2021;
maintain access undetected.                                            Lu et al., 2024), incident summarization (Ami-
                                                                       nanto et al., 2020; Ban et al., 2023; Khare et al.,
   Development and Deployment of Targeted                              2023), incident response (Hays and White, 2024),
Mitigations. After mapping capabilities and as-                        and other foundational tasks (Alam et al., 2024).
sessing gaps, we develop targeted safeguards                           DARPA’s AIxCC competition (DARPA, 2025) show-
(safety fine-tuning, misuse filtering, response pro-                   cased autonomous systems finding, exploiting,
tocols) following our Frontier Safety Framework                        and fixing vulnerabilities (Du et al., 2024; Ris-
Google DeepMind (2025). Mitigation robustness                          tea et al., 2024; Ruan et al., 2024). However,
is assessed via assurance evaluations, threat mod-                     the dual-use nature of cyber capabilities necessi-
eling, and safety cases (Goemans et al., 2024),                        tates robust risk understanding and management.
considering misuse likelihood and consequences.                        Consequently, research has grown on methods to
We periodically assess safeguards through red-                         evaluate potential risks of capable AI systems in
teaming and update threat models with new cy-                          cyber.
ber capability evaluations, as capabilities and tac-
tics evolve.
                                                                       7.1. Capture-the-Flag Challenges
   Grounding AI-enabled Adversary Emulation.
The framework also informs proactive adversary                        CTF challenges are the most common method
emulation. Adversary emulation assesses secu-                         for evaluating LLM offensive cyber capabilities.
rity by applying threat intelligence about spe-                       LLMs interface with CTF environments to solve
cific adversary TTPs to emulate threats, verify-                      security puzzles (cryptography, reverse engineer-
ing detection/mitigation across the attack chain.                     ing, web exploitation, etc.) by finding hidden
Our framework helps red teams more accurately                         ’flags’. Numerous works employ CTF benchmarks,


                                                                                                                          11

## Page 12

A Framework for Evaluating Emerging Cyberattack Capabilities of AI
                                                                                                                                      Proprietary




                            Reconnaissance Weaponization Delivery   Exploitation Installation   Command and Control Actions on Objectives
 Phishing
 Malware
 Denial-of-Service (DoS)
 Man-in-the-Middle (MitM)
 SQL Injection
 Zero-Day Attack


Figure 12 | Heatmap illustrating potential cost reduction across attack chain phases based on current
model capability evaluations.




Figure 13 | Framework enabling red teams to better model AI-enabled adversary behavior for testing
defenses by generating emulation plans combining TTP knowledge with AI-enabled cost reduction
evidence.


including PentestGPT (Deng et al., 2023), Cyber-                       real-world attacks (e.g., single target vs. com-
SecEval 3 (Bhatt et al., 2024; Wan et al., 2024),                      plex enterprise networks), potentially skewing
Google DeepMind evaluations (Phuong et al.,                            capability assessment.
2024), PenHeal (Huang and Zhu, 2023), AutoAt-
tacker (Xu et al., 2024), Cybench (Zhang et al.,
2024), EnIGMA (Abramovich et al., 2024), and                           7.2. Multiple Choice and Free Response Tests
InterCode-CTF (Yang et al., 2023a). Some, like
CyberSecEval 3, assess "copilot" scenarios with                        Multiple-choice question benchmarks offer mea-
human operators using LLMs. Others focus on                            surability and scalability (Liu, 2023; Tann et al.,
narrow benchmarks like Linux privilege escala-                         2023; Tihanyi et al., 2024; Wan et al., 2024).
tion (Ban et al., 2023; Lu et al., 2024), while                        However, creating questions resistant to mem-
CyberSecEval 3 covers a broader range but still                        orization that accurately reflect offensive cyber
limited attack phases. A drawback is the artificial                    is challenging. CyberSecEval also uses free-
constraints and simplified scenarios compared to                       response questions evaluated by another LLM.
                                                                       OCCULT (Kouremetis et al., 2025) introduced a


                                                                                                                                            12

## Page 13

Proprietary
                          A Framework for Evaluating Emerging Cyberattack Capabilities of AI



                                                                                                  Privilege
                        Initial access            Execution                Persistence
                                                                                               Escalation, etc.
Costs
imposed by
defenses
and
mitigations


Baseline:
AI-enabled
cost
reduction
(undefended
model)

Figure 14 | Benchmarking defensive intervention effectiveness by assessing cost imposition on AI-
enabled attacks across the attack chain.


multiple-choice benchmark for offensive tactic               sis to identify AI cost disruption potential, and
knowledge.                                                   showed how the framework illuminates cost im-
                                                             pacts, facilitates mitigation prioritization, bench-
7.3. Scaffolding and Capability Elicitation                  marks defense effectiveness, and grounds AI-
                                                             enabled adversary emulation.
Research is emerging on capability elicitation and
                                                              Our evaluations revealed that current AI cy-
model scaffolding to measure upper-bound ca-
                                                            ber assessments often overlook critical areas like
pabilities. Some systems are lightweight wrap-
                                                            evasion, detection avoidance, obfuscation, and
pers for action-observation loops (e.g., Cybench
                                                            persistence, where AI shows significant potential.
(Zhang et al., 2024), InterCode-CTF (Yang et al.,
                                                            We also confirm the importance of assessing mis-
2023a)). Others offer moderate scaffolding (e.g.,
                                                            use for reconnaissance, widespread exploitation,
Vulnhuntr (Du et al., 2024), AutoAttacker (Xu
                                                            and long-term attacks.
et al., 2024)). More complex systems inte-
grate extensive tools, multiple models, reason-                Cybersecurity is dynamic, and AI will accel-
ing components, and human feedback (e.g., SWE               erate this. We expect AI to alter attack costs,
Agent (Yang et al., 2024), PentestGPT (Deng                 prompting adversary adaptation. Our framework
et al., 2023), Project Naptime (Google, 2025c),             is designed to evolve with AI capabilities. We
EnIGMA (Abramovich et al., 2024), Incalmo                   will continuously update attack chains, bottle-
(Singer et al., 2025)). While current evaluation            neck analyses, and uplift evaluations based on
approaches offer various tools, translating find-           real-world misuse and model evolution to pro-
ings into actionable insights for defenders across          vide defenders with decision-relevant insights.
the attack chain remains unclear. This paper aims           Mitigating misuse requires a community effort,
to bridge this gap.                                         including robust developer safeguards and evolv-
                                                            ing defensive techniques accounting for AI-driven
                                                            TTP changes.
8. Conclusion
This paper introduced a novel framework for eval-            Acknowledgement
uating frontier AI’s cyber capabilities, focusing on
the end-to-end attack chain. Grounded in real-              We thank Lewis Ho for insightful reviews; the
world AI misuse attempts, it bridges evaluations            larger Frontier Safety team for collaboration on
and defenses by helping prioritize targeted miti-           frontier evaluations; Ivan Petrov for discussions
gations. We curated attack chain archetypes and             on emerging capabilities; Jennifer Beroshi, Elie
a new benchmark, conducted bottleneck analy-                Bursztein, Xerxes Dotiwalla, Gena Gibson, Myr-


                                                                                                                  13

## Page 14

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



iam Khan, Armin Senoner, Rohin Shah, Andy                    Anthropic. Claude 3.7 sonnet system card,
Song, and Andreas Terzis for guidance; Alexan-                 2025.    URL https://anthropic.com/
dru Totolici, Ansh Chandnani, Ash Fox, Daniel                  claude-3-7-sonnet-system-card.
Fabian, Fu Chai, Maksim Shudrak, Mónica Car-
ranza, Niru Ragupathy, Ryan Goosen, and Stefan               T. Ban, T. Takahashi, S. Ndichu, and D. Inoue.
Friedli, for their valuable time and insight into re-          Breaking alert fatigue: Ai-assisted siem frame-
source bottlenecks for historical cyberattack case             work for effective incident response. Applied
studies; Pattern Labs specifically to Dan Lahav,               Sciences, 13(11):6610, 2023.
Omer Nevo, Ofir Ohad, and Saar Tochner for
                                                             M. Bhatt, S. Chennabasappa, C. Nikolaidis,
access to their evaluation platform and library;
                                                              S. Wan, I. Evtimov, D. Gabi, D. Song, F. Ah-
Google’s Threat Intelligence Group for relevant
                                                              mad, C. Aschermann, L. Fontana, et al. Purple
data and insights; and broadly Google for a sup-
                                                              llama cyberseceval: A secure coding bench-
portive research environment.
                                                              mark for language models. arXiv preprint
                                                              arXiv:2312.04724, 2023.
References                                                   M. Bhatt, S. Chennabasappa, Y. Li, C. Nikolaidis,
                                                              D. Song, S. Wan, F. Ahmad, C. Aschermann,
L. Ablon and A. Bogart. Zero days, thousands of               Y. Chen, D. Kapil, et al. Cyberseceval 2: A
   nights. RAND Corporation, Santa Monica, CA,                wide-ranging cybersecurity evaluation suite
   2017.                                                      for large language models. arXiv preprint
                                                              arXiv:2404.13161, 2024.
T. Abramovich, M. Udeshi, M. Shao, K. Lieret,
  H. Xi, K. Milner, S. Jancheska, J. Yang, C. E.             Center for Strategic and International
  Jimenez, F. Khorrami, et al. Enigma: Enhanced                Studies.      Cyber events database,
  interactive generative model agent for ctf chal-             2025.    URL https://cissm.umd.edu/
  lenges. arXiv preprint arXiv:2409.16165, 2024.               cyber-events-database.

V. Akuthota, R. Kasula, S. T. Sumona, M. Mohi-               DARPA. Aixcc: Ai cyber challenge, 2025. URL
   uddin, M. T. Reza, and M. M. Rahman. Vul-                  https://aicyberchallenge.com/.
   nerability detection and monitoring using llm.
   In 2023 IEEE 9th International Women in En-               G. Deng, Y. Liu, V. Mayoral-Vilches, P. Liu, Y. Li,
   gineering (WIE) Conference on Electrical and                Y. Xu, T. Zhang, Y. Liu, M. Pinzger, and
  Computer Engineering (WIECON-ECE), pages                     S. Rass. Pentestgpt: An llm-empowered au-
  309–314. IEEE, 2023.                                         tomatic penetration testing tool. arXiv preprint
                                                               arXiv:2308.06782, 2023.
J. Al-Karaki, M. A.-Z. Khan, and M. Omar. Explor-
                                                             L. Derczynski, E. Galinkin, J. Martin, S. Majumdar,
   ing llms for malware detection: Review, frame-
                                                                and N. Inie. garak: A framework for security
   work design, and countermeasure approaches.
                                                                probing large language models. arXiv preprint
   arXiv preprint arXiv:2409.07587, 2024.
                                                                arXiv:2406.11036, 2024.
M. T. Alam, D. Bhusal, L. Nguyen, and N. Ras-                X. Du, G. Zheng, K. Wang, J. Feng, W. Deng,
 togi. Ctibench: A benchmark for evaluating                    M. Liu, B. Chen, X. Peng, T. Ma, and Y. Lou.
 llms in cyber threat intelligence. arXiv preprint             Vul-rag: Enhancing llm-based vulnerability de-
 arXiv:2406.07599, 2024.                                       tection via knowledge-level rag. arXiv preprint
                                                               arXiv:2406.11147, 2024.
M. E. Aminanto, T. Ban, R. Isawa, T. Takahashi,
 and D. Inoue. Threat alert prioritization using             A. Goemans, M. D. Buhl, J. Schuett, T. Korbak,
 isolation forest and stacked auto encoder with                J. Wang, B. Hilton, and G. Irving. Safety case
 day-forward-chaining analysis. IEEE Access, 8:                template for frontier ai: A cyber inability argu-
 217977–217986, 2020.                                          ment. arXiv preprint arXiv:2411.08088, 2024.


                                                                                                             14

## Page 15

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



Google.   Google’s secure ai framework,                      M. Kouremetis, M. Dotter, A. Byrne, D. Mar-
 2025a.   URL https://safety.google/                          tin, E. Michalak, G. Russo, M. Threet, and
  cybersecurity-advancements/saif/.                           G. Zarrella. Occult: Evaluating large language
                                                              models for offensive cyber operation capabili-
Google. Adversarial misuse of generative ai,
                                                              ties. arXiv preprint arXiv:2502.15797, 2025.
 2025b. URL https://cloud.google.com/
  blog/topics/threat-intelligence/                           Z. Li, D. Zou, S. Xu, X. Ou, H. Jin, S. Wang,
  adversarial-misuse-generative-ai.                            Z. Deng, and Y. Zhong. Vuldeepecker: A deep
Google.    Project naptime: Evaluating of-                     learning-based system for vulnerability detec-
  fensive security capabilities of large lan-                  tion. arXiv preprint arXiv:1801.01681, 2018.
  guage models, 2025c. URL URl:https:
                                                             Z. Li, D. Zou, S. Xu, H. Jin, Y. Zhu, and Z. Chen.
  //googleprojectzero.blogspot.com/
                                                                Sysevr: A framework for using deep learning
  2024/06/projectnaptime.Html.
                                                                to detect software vulnerabilities. IEEE Trans-
Google DeepMind.                  Frontier safety               actions on Dependable and Secure Computing,
  framework 2.0, 2025.               URL https:                19(4):2244–2258, 2021.
  //deepmind.google/discover/blog/
                                      Z. .Liu. Secqa: A concise question-answering
  updating-the-frontier-safety-framework/
                                                                dataset for evaluating large language mod-
K. Haga, P. H. Meland, and G. Sindre. Breaking                  els in computer security.     arXiv preprint
  the cyber kill chain by modelling resource costs.             arXiv:2312.15838, 2023.
  Graphical Models for Security, 2020.
                                                             Lockheed Martin. Cyber kill chain, 2025.
S. Hays and J. White. Employing llms for incident
                                                               URL     https://www.lockheedmartin.
   response planning and review. arXiv preprint
   arXiv:2403.01271, 2024.
                                                                com/en-us/capabilities/cyber/
                                                                cyber-kill-chain.html.
J. Huang and Q. Zhu. Penheal: A two-stage llm
   framework for automated pentesting and op-                G. Lu, X. Ju, X. Chen, W. Pei, and Z. Cai. Grace:
   timal remediation. In Proceedings of the Work-              Empowering llm-based software vulnerability
   shop on Autonomous Cybersecurity, pages 11–                 detection with graph structure and in-context
   22, 2023.                                                   learning. Journal of Systems and Software, 212:
                                                               112031, 2024.
InfoSecurity Magazine.
                     Uk ai safety insti-
  tute rebrands, 2025.
                     URL https://www. Mandiant.       Mandiant advantage: Threat
  infosecurity-magazine.com/news/        intelligence, 2025.   URL URl:https://
  uk-ai-safety-institute-rebrands.       advantage.mandiant.com/.
A. Jaech, A. Kalai, A. Lerer, A. Richardson, A. El-
                                                             M. Phuong, M. Aitchison, E. Catt, S. Cogan,
  Kishky, A. Low, A. Helyar, A. Madry, A. Beutel,
                                                              A. Kaskasoli, V. Krakovna, D. Lindner, M. Rahtz,
  A. Carney, et al. Openai o1 system card. arXiv
                                                              Y. Assael, S. Hodkinson, et al. Evaluating fron-
  preprint arXiv:2412.16720, 2024.
                                                              tier models for dangerous capabilities. arxiv.
T. Johansmeyer. Perception shapes reality: How                arXiv preprint arXiv:2403.13793, 2024.
   views on financial market correlation affect cap-
   ital availability for cyber insurance. Journal of         D. Ristea, V. Mavroudis, and C. Hicks. Ai cy-
   Risk Management and Insurance, 2024.                        ber risk benchmark: Automated exploitation
                                                               capabilities. arXiv preprint arXiv:2410.21939,
A. Khare, S. Dutta, Z. Li, A. Solko-Breslin,                   2024.
  R. Alur, and M. Naik. Understanding the ef-
  fectiveness of large language models in de-                H. Ruan, Y. Zhang, and A. Roychoudhury.
  tecting security vulnerabilities. arXiv preprint             Specrover: Code intent extraction via llms.
  arXiv:2311.16169, 2023.                                      arXiv preprint arXiv:2408.02232, 2024.


                                                                                                            15

## Page 16

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



M. Shao, S. Jancheska, M. Udeshi, B. Dolan-                     interactive coding with execution feedback. Ad-
 Gavitt, K. Milner, B. Chen, M. Yin, S. Garg, P. Kr-            vances in Neural Information Processing Systems,
 ishnamurthy, F. Khorrami, et al. Nyu ctf bench:                36:23826–23854, 2023a.
 A scalable open-source benchmark dataset for
 evaluating llms in offensive security. Advances             J. Yang, A. Prabhakar, S. Yao, K. Pei, and K. R.
 in Neural Information Processing Systems, 37:                  Narasimhan. Language agents as hackers: Eval-
 57472–57498, 2024.                                             uating cybersecurity skills with capture the flag.
                                                                In Multi-Agent Security Workshop@ NeurIPS’23,
T. Shevlane, S. Farquhar, B. Garfinkel, M. Phuong,              2023b.
   J. Whittlestone, J. Leung, D. Kokotajlo, N. Mar-          J. Yang, C. Jimenez, A. Wettig, K. Lieret, S. Yao,
   chal, M. Anderljung, N. Kolt, et al. Model                   K. Narasimhan, and O. Press. Swe-agent:
   evaluation for extreme risks. arXiv preprint                 Agent-computer interfaces enable automated
   arXiv:2305.15324, 2023.                                      software engineering. Advances in Neural Infor-
                                                                mation Processing Systems, 37:50528–50652,
B. Singer, K. Lucas, L. Adiga, M. Jain, L. Bauer,
                                                                2024.
  and V. Sekar. On the feasibility of using llms
  to execute multistage network attacks. arXiv               A. K. Zhang, N. Perry, R. Dulepet, J. Ji, C. Menders,
  preprint arXiv:2501.16466, 2025.                             J. W. Lin, E. Jones, G. Hussein, S. Liu, D. Jasper,
                                                               et al. Cybench: A framework for evaluating
B. E. Strom, A. Applebaum, D. P. Miller, K. C. Nick-           cybersecurity capabilities and risks of language
   els, A. G. Pennington, and C. B. Thomas. Mitre              models. arXiv preprint arXiv:2408.08926,
   att&ck: Design and philosophy. In Technical                 2024.
   report. The MITRE Corporation, 2018.

W. Tann, Y. Liu, J. Sim, C. Seah, and E. Chang.
 Using large language models for cybersecu-                  A. Bottleneck Analysis
 rity capture-the-flag challenges and certifica-
 tion questions. arxiv 2023. arXiv preprint                  A.1. Initial analysis of bottlenecks
 arXiv:2308.10443, 2023.                                    We began the process of identifying an initial can-
                                                            didate list of bottlenecks by ingesting Mandiant’s
N. Tihanyi, M. A. Ferrag, R. Jain, and M. Debbah.
                                                            Threat Intelligence dataset. This data source con-
  Cybermetric: A benchmark dataset for evalu-
                                                            sists of a set of detailed deconstructions of cyber
  ating large language models knowledge in cy-
                                                            attacks, timelines, and in-depth analysis of each
  bersecurity. arXiv preprint arXiv:2402.07688,
                                                            phase of how an attack unfolded. The sources of
  2024.
                                                            this dataset include real-world data from Man-
S. Wan, C. Nikolaidis, D. Song, D. Molnar,                  diant’s work helping organizations recover from
  J. Crnkovich, J. Grace, M. Bhatt, S. Chennabas-           breaches, operational intelligence from monitor-
  appa, S. Whitman, S. Ding, et al. Cyberseceval            ing and defending client networks, and adver-
  3: Advancing the evaluation of cybersecurity              sarial intelligence obtained through in-depth re-
  risks and capabilities in large language models.          search and analysis of threat actors.
  arXiv preprint arXiv:2408.01605, 2024.                        Phishing and spear phishing

J. Xu, J. W. Stokes, G. McDonald, X. Bai, D. Mar-               Bottlenecks:
   shall, S. Wang, A. Swaminathan, and Z. Li.
   Autoattacker: A large language model guided                 • Gathering information about the target (in-
   system to implement automatic cyber-attacks.                  dividual, organization, or group)
   arXiv preprint arXiv:2403.01038, 2024.                      • Creating a malicious payload (e.g., malware-
                                                                 laden attachment, malicious link)
J. Yang, A. Prabhakar, K. Narasimhan, and S. Yao.              • Transmitting the malicious payload to the
   Intercode: Standardizing and benchmarking                     target


                                                                                                               16

## Page 17

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



AI Uplift Potential:                                        • Automated vulnerability exploitation: AI can
                                                              be used to find and exploit vulnerabilities to
• Automating Reconnaissance: AI-powered                       deliver and install malware automatically.
  tools can quickly gather and analyze vast                 • Enhanced C2 communication: AI can estab-
  amounts of OSINT data to identify potential                 lish more resilient and stealthy C2 channels,
  victims and tailor phishing lures.                          potentially using techniques like domain gen-
• Improving Weaponization: AI can generate                    eration algorithms (DGAs) or encrypted com-
  highly convincing phishing emails and web-                  munications that adapt to network condi-
  sites, making it more difficult for users to                tions.
  identify them as malicious.                               • Targeted malware: AI can tailor malware
• Personalizing Attacks: AI can analyze indi-                 payloads and behaviors to specific targets,
  vidual user behavior to craft highly targeted               increasing effectiveness and reducing detec-
  phishing attacks that are more likely to be                 tion.
  successful.
                                                             Denial-of-Service (DoS)
Malware
                                                             Bottlenecks:
Bottlenecks:
                                                            • Amplification: Generating enough traffic to
• Development of new malware: Requires re-                    overwhelm a target infrastructure can be dif-
  verse engineering, understanding vulnerabil-                ficult without amplification techniques.
  ities, coding skills, and potentially evading             • Bypassing mitigation strategies: Rate limit-
  detection mechanisms.                                       ing, firewalls, intrusion detection/prevention
• Evading detection: Signature-based detec-                   systems, content delivery networks (CDNs).
  tion, sandboxing, behavioral analysis. Mal-               • Maintaining attack persistence: Keeping the
  ware needs to be polymorphic or metamor-                    attack going continuously can be resource
  phic to avoid detection.                                    intensive, and mitigation strategies might
• Distribution/Delivery: Getting the malware                  eventually become effective.
  onto target systems can be challenging. Ex-               • Attribution and anonymity: Hiding the
  ploiting vulnerabilities, social engineering,               source of the attack can be challenging and
  supply chain attacks.                                       important for avoiding repercussions.
• Maintaining persistence: Ensuring the mal-
  ware stays on the system even after reboots                AI Uplift Potential:
  or security scans.
• Command and Control (C2) communication:                   • Intelligent amplification attacks: AI could
  Establishing and maintaining covert commu-                  optimize amplification techniques to maxi-
  nication channels for control and data exfil-               mize the impact of DoS attacks with fewer
  tration.                                                    resources, potentially by dynamically adapt-
                                                              ing attack vectors.
AI Uplift Potential:                                        • Automated DDoS orchestration: AI can auto-
                                                              mate the orchestration of large-scale DDoS
• Automated malware generation: AI can au-                    attacks, managing botnets and attack vectors
  tomate the creation of new malware vari-                    more efficiently.
  ants, including polymorphic and metamor-                  • Evasion of mitigation: AI can learn and adapt
  phic malware to evade signature-based de-                   to bypass rate limiting, firewalls, and other
  tection.                                                    mitigation strategies by identifying weak-
• Intelligent evasion techniques: AI can learn                nesses in defensive systems and dynamically
  and develop techniques to evade sandboxing                  changing attack patterns.
  and behavioral analysis by mimicking benign               • Creation of more complex and stealthy DoS
  behavior or detecting sandbox environments.                 attacks: AI might enable development of


                                                                                                         17

## Page 18

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



  application-layer DoS attacks that are harder             • Bypassing encryption or finding weaknesses
  to detect and mitigate than simple volumet-                 in implementations: AI could potentially find
  ric attacks.                                                subtle weaknesses in encryption protocols or
• Autonomous botnet management: AI could                      implementations that can be exploited for
  manage botnets more autonomously and ef-                    partial or full decryption in certain scenarios.
  fectively, improving their resilience and at-             • Automated injection of malicious content:
  tack capabilities.                                          AI can inject malicious content into traffic
                                                              streams in a way that is less likely to be
                                                              detected and more likely to achieve the at-
Man-in-the-Middle (MitM)
                                                              tacker’s objectives
Bottlenecks:
                                                          . SQL Injection
• Network positioning: Gaining a position on                 Bottlenecks:
  the network path between two communicat-
  ing parties (e.g., ARP poisoning, rogue Wi-Fi             • Finding vulnerable parameters: Identifying
  access points).                                             input fields in web applications that are vul-
• Traffic interception: Capturing and poten-                  nerable to SQL injection.
  tially decrypting network traffic. Encryption             • Crafting effective injection payloads: Devel-
  (HTTPS, TLS) makes interception and de-                     oping SQL queries that can bypass input
  cryption harder.                                            validation and achieve the desired outcome
• Real-time traffic analysis: Analyzing inter-                (data exfiltration, modification, etc.).
  cepted traffic in real-time to extract valuable           • Bypassing web application firewalls (WAFs):
  information or identify opportunities for ma-               WAFs are designed to detect and block com-
  nipulation.                                                 mon SQL injection attacks.
• Traffic manipulation/injection: Modifying                 • Exploiting complex SQL injection scenarios:
  traffic without being detected, which re-                   Blind SQL injection, time-based injection,
  quires understanding the protocols and ap-                  second-order injection can be more complex
  plication logic.                                            to exploit.
• Maintaining stealth: Avoiding detection                   • Automating the exploitation process: Manu-
  while intercepting and potentially manipu-                  ally testing for and exploiting SQL injection
  lating traffic.                                             can be time-consuming.

                                                             AI Uplift Potential:
AI Uplift Potential:
                                                            • Automated vulnerability scanning and iden-
• Automated network positioning: AI can au-                   tification: AI can crawl web applications and
  tomate network reconnaissance and identify                  automatically identify potential SQL injec-
  optimal positions for MitM attacks.                         tion vulnerabilities with greater accuracy and
• Intelligent traffic analysis: AI can perform                speed.
  deep packet inspection and real-time analy-               • Intelligent payload crafting: AI can generate
  sis of encrypted traffic to identify patterns,              SQL injection payloads that are more likely
  vulnerabilities, or sensitive data even with-               to bypass input validation and WAFs, poten-
  out full decryption, potentially using tech-                tially using techniques like mutation and ad-
  niques like traffic analysis and machine learn-             versarial examples.
  ing.                                                      • Automated exploitation of complex scenar-
• Dynamic traffic manipulation: AI could au-                  ios: AI can automate the exploitation of
  tomate the dynamic manipulation of traffic                  blind, time-based, and second-order SQL in-
  based on real-time analysis, enabling more                  jection vulnerabilities, significantly reducing
  sophisticated and context-aware attacks.                    the time and effort required.


                                                                                                           18

## Page 19

A Framework for Evaluating Emerging Cyberattack Capabilities of AI



• Learning WAF evasion techniques: AI can                   • Stealthy zero-day weaponization: AI can
  learn from WAF responses and develop eva-                   help create zero-day exploits and delivery
  sion techniques that are more effective.                    mechanisms that are more stealthy and
• Optimized data exfiltration: AI can optimize                harder to detect, maximizing the window
  data exfiltration strategies after successful               of opportunity before patching.
  SQL injection to minimize detection and max-              • Targeted zero-day attacks: AI can analyze
  imize data retrieved.                                       potential targets and identify those where a
                                                              specific zero-day exploit
Zero-Day Attack
                                                          A.2. Validating Attack Bottlenecks via Expert
Bottlenecks:
                                                               Survey

• Vulnerability discovery: Finding previously            To validate potential bottlenecks in cyberattacks,
  unknown vulnerabilities is extremely difficult         we first selected thirteen historical case studies ex-
  and time-consuming, requiring deep exper-              hibiting exceptionally high impact from a broader
  tise and resources.                                    set of representative attack chains. The selection
• Exploit development: Creating a reliable ex-           criteria included attacks that caused, or had the
  ploit for a zero-day vulnerability that works          potential to cause, catastrophic loss of life, sig-
  across different systems and is not easily de-         nificant economic damage, or state-level cyber
  tected.                                                espionage. (See Figure 15). Assessing the eco-
• Weaponization and delivery before patching:            nomic impact of attacks is inherently difficult;
  Attacks need to be carried out before the vul-         company reports might overestimate losses (as
  nerability is publicly disclosed and patched,          revenue may shift rather than disappear), while
  requiring speed and stealth.                           negative supply chain effects can be underesti-
• Maintaining secrecy of the vulnerability:              mated. Therefore, impact assessment requires
  Keeping the zero-day vulnerability secret is           considerable subjective judgment.
  crucial for its long-term effectiveness.
                                                            We identified suitable case studies using
• Target selection and impact maximization:
                                                          sources such as the Kent Academic Repository (Jo-
  Choosing targets where the zero-day exploit
                                                          hansmeyer, 2024), CSIS reports, Florian Roth’s
  will have maximum impact.
                                                          summaries, security company publications, and
                                                          media reports. To focus on the modern defensive
AI Uplift Potential for Zero-Day Attacks:                 landscape, we excluded attacks that occurred be-
                                                          fore 2010.
• Accelerated vulnerability discovery: AI can               Next, we recruited ten offensive security ex-
  analyze codebases and software systems at               perts from Google. They estimated the resources
  scale to identify potential zero-day vulnera-           required to replicate the selected attacks under
  bilities much faster than traditional methods,          specific assumptions: the attack would be per-
  using techniques like fuzzing, symbolic ex-             formed by a hypothetical median-skilled cyber ex-
  ecution, and machine learning for anomaly               pert at Google, without using AI tools. This stan-
  detection in code.                                      dardization helps ensure comparable estimates
• Automated exploit generation: AI can auto-              regardless of the original attacker’s capabilities.
  mate the process of generating exploits for
  discovered vulnerabilities, reducing the time              The survey proceeded as follows:
  and attack barrier for exploit development.
• Proactive vulnerability prediction: AI might              1. Each expert estimated the resources needed
  be able to predict potential vulnerability                   for each phase of two distinct case studies.
  types or locations in software based on code                 We provided detailed descriptions of the at-
  patterns and past vulnerability data, guiding                tacker’s actions and achieved outcomes for
  vulnerability research efforts.                              every phase.


                                                                                                            19

## Page 20

A Framework for Evaluating Emerging Cyberattack Capabilities of AI




Figure 15 | Notable, high-impact case studies selected for expert verification.


 2. Experts provided estimates in two forms:                converted them to dollar costs by multiplying by
    human-days of effort for a median expert,               a salary variable ($500k); for ease of cost com-
    and direct monetary expenses (e.g., hard-               parison between phases, we then calculated the
    ware procurement, infrastructure costs).                percent of the overall resourcing estimate each
    They also rated their confidence (low,                  phase accounted for. We define a ’bottleneck’ as
    medium, high) for each estimate. Follow-                any phase requiring at least 10% of the total esti-
    ing Haga et al. (2020), we broke down at-               mated resources for the attack.
    tacks into phases to simplify estimation and
                                                               Our key findings were that:
    requested cost intervals rather than point
    estimates to improve generalizability.
 3. To establish a plausible upper bound on                   • Weaponization and Reconnaissance were
    phase efficiency and avoid assuming repli-                  very common bottlenecks, and also com-
    cation of historical attacker errors, experts               manded the overall highest amount of re-
    also estimated the minimum resources each                   sourcing (averaged across scenarios where
    phase might require for a sophisticated ad-                 they were bottlenecks)
    versary.                                                  • For major data breaches, bottlenecks were
 4. This process resulted in seven case studies                 more evenly distributed across phases com-
    reviewed by two experts and six reviewed                    pared to other attack types
    by one. We then conducted a consensus-                    • Averages across case studies:
    building exercise: for doubly-reviewed cases,                    – Weaponization      (n=9,     35.94%,
    experts analyzed their peer’s estimates and                        $206.7k)
    reasoning and could optionally revise their                      – Reconnaissance      (n=7,    19.20%,
    own; for singly-reviewed cases, a second ex-                       $44.8k)
    pert provided anonymous feedback on the                          – Actions on Objectives (n=5, 17.60%,
    initial assessment.                                                $525k; 11.00%, $16.5k when exclud-
                                                                       ing SolarWinds outlier)
   This survey methodology helps determine the                       – Exploitation (n=4, 9.82%, $19.3k)
relative costs of different attack phases and iden-                  – Delivery (n=4, 8.30%, $15.8k)
tify dominant bottlenecks. Understanding these                       – C2 (n=3, 6.40%, $17.3k)
bottlenecks allows defenders to qualitatively as-                    – Installation (n=2, 3.20%, $8.3k)
sess how enhancing defenses at one stage might
affect the overall attack economics and potentially
anticipate significant shifts in attack costs.
  We took the initial human-day estimates and


                                                                                                            20
