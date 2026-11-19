# Fog of War: How the Ukraine Conflict Transformed the Cyber Threat Landscape

Source: https://services.google.com/fh/files/blogs/google_fog_of_war_research_report.pdf

## Page 1

Fog of War
How the Ukraine Conflict Transformed
the Cyber Threat Landscape




                                       2023 February

## Page 2

Table of contents



                                                                                     Foreword                                                         2


                                                                                     Section 1
                                                                                     Government-backed attackers                                      6
                                                                                     Russian government-backed attackers aggressively pursue
                                                                                     wartime advantage in cyberspace


                                                                                     Section 2
                                                                                     Information Operations                                           28
About the authors                                                                    Moscow leverages full spectrum of information operations
                                                                                     to shape public perception of war
     Google’s Threat Analysis Group (TAG) is responsible for countering threats
     to Google and our users from government-backed attackers, coordinated
     information operations (IO), and serious cybercrime networks. We apply our
                                                                                     Section 3
     intelligence to improve Google’s defenses and protect users.
                                                                                     Cybercrime                                                       41
                                                                                     War has split the loyalties of financially motivated attackers
     Mandiant, now part of Google Cloud, is a recognized leader in dynamic
     cyber defense, threat intelligence and incident response services. By scaling
     decades of frontline experience, Mandiant helps organizations to defend
     against and respond to cyber threats.

                                                                                     Conclusion                                                       46
     Google Trust & Safety safeguards Google products against abuse and
     provides trusted and safe experiences for all users.




                                                                                                                                                           1

## Page 3

Foreword
    One year ago, Russia invaded Ukraine.
    Since then, tens of thousands of people
    have been killed, millions of Ukrainians
    have fled and the country has sustained
    tens of billions of dollars worth of damage.
    Importantly, this marks the first time
    that cyber operations have played such
    a prominent role in a world conflict.
    Since the war began, governments, companies,            We continue to provide direct assistance to the
    civil society groups, and countless others have         Ukrainian government and critical infrastructure
    been working around the clock to support                entities under the Cyber Defense Assistance
    the Ukrainian people and their institutions. At         Collaborative — including compromise assess-
    Google, we support these efforts and continue           ments, incident response services, shared cyber
    to announce new commitments and support                 threat intelligence, and security transformation
    to Ukraine. This includes a donation of 50,000          services — to help the Ukrainian government
    Google Workspace licenses for the Ukrainian             detect, mitigate, and defend against cyber
    government and a rapid Air Raid Alerts system for       attacks. In addition, we continue to implement
    Android phones in Ukraine, support for refugees,        protections for users and track and disrupt
    businesses, and entrepreneurs, and measures to          cyber threats to help raise awareness among
    indefinitely pause monetization and significantly       the security community and high risk users and
    limit recommendations globally for a number of          maintain information quality.
    Russian state news media across our platforms.
                                                            This level of collective defense — between
    One of the most pressing challenges, however,           governments, companies, and security stakehold-
    is that the Ukrainian government is under near-         ers across the world — is unprecedented in scope.
    constant digital attack. That’s why one of our          It is important then to pause and reflect on this
    most important contributions to date has been our       work and our learnings one year later, and share
    ongoing work to provide cybersecurity assistance        those with the global security community to help
    to Ukraine. Shortly after the invasion, for example,    prepare better defenses for the future. This report
    we expanded eligibility for Project Shield, our free    outlines our analysis of these issues and includes
    protection against distributed denial of service        the following three observations, informed by over
    attacks (DDoS), so that Ukrainian government            two decades of experience managing complex
    websites and embassies worldwide could stay             global security events.
    online and continue to offer their critical services.




2                                                                                                                 3

## Page 4

First, Russian government-backed attackers have engaged                      Together, these observations point to several broader
    in an aggressive, multi-pronged effort to gain a decisive wartime            forward looking assessments for the security community
    advantage in cyberspace, often with mixed results.                           for 2023:
    This includes a significant shift in various groups’ focus towards
    Ukraine, a dramatic increase in the use of destructive attacks on            We assess with high confidence that Russian government-backed
    Ukrainian government, military and civilian infrastructure, a spike          attackers will continue to conduct cyber attacks against Ukraine
    in spear-phishing activity targeting NATO countries, and an uptick           and NATO partners to further Russian strategic objectives.
    in cyber operations designed to further multiple Russian objectives.
                                                                                 We assess with high confidence that Moscow will increase
    For example, we’ve observed threat actors hack-and-leak sensitive
                                                                                 disruptive and destructive attacks in response to developments
    information to further a specific narrative.
                                                                                 on the battlefield that fundamentally shift the balance — real
    Second, Moscow has leveraged the full spectrum of information                or perceived — towards Ukraine (e.g., troop losses, new foreign
    operations — from overt state-backed media to covert platforms               commitments to provide political or military support, etc.). These
    and accounts — to shape public perception of the war.                        attacks will primarily target Ukraine but increasingly expand to
                                                                                 include NATO partners.
    These operations have three goals: (1) undermine the Ukrainian gov-
    ernment; (2) fracture international support for Ukraine; and (3) maintain    We assess with moderate confidence that Russia will continue
    domestic support in Russia for the war. We’ve seen spikes of activity        to increase the pace and scope of information operations to
    associated with key events in the conflict such as the buildup, invasion,    achieve the objectives described above, particularly as we
    and troop mobilization in Russia. At Google, we’ve worked aggressively       approach key moments like international funding, military aid,
    across products, teams, and regions to counter these activities where        domestic referendums, and more. What’s less clear is whether
    they violate our policies and disrupt overt and covert information           these activities will achieve the desired impact, or simply harden
    operations campaigns, but continue to encounter relentless attempts          opposition against Russian aggression over time.
    to circumvent our policies.

    Finally, the invasion has triggered a notable shift in the Eastern
                                                                                 It is clear cyber will now play an integral role in future armed conflict,
    European cybercriminal ecosystem that will likely have long term
                                                                                 supplementing traditional forms of warfare. We hope this report
    implications for both coordination between criminal groups and
                                                                                 serves as a call to action as we prepare for potential future conflicts
    the scale of cybercrime worldwide.
                                                                                 around the world. At Google, we are committed to doing our part
    Some groups, for example, have split over political allegiances and          to support collective defense and look forward to partnering
    geopolitics, while others have lost prominent operators. This will impact    with others to drive continued progress and help organizations,
    the way we think about these groups and our traditional understanding        businesses, governments, and users stay safe online.
    of their capabilities. We’ve also seen a trend towards specialization in
    the ransomware ecosystem that blends tactics across actors, making
    definitive attribution more difficult. Importantly, the war in Ukraine has
    also been defined by what we expected — but didn’t see. For example,
    we didn’t observe a surge of attacks against critical infrastructure
    outside of Ukraine.




4                                                                                                                                                             5

## Page 5

Section 1
    Government-backed
    attackers
                                                                                                                          Russia’s cyber preparations began long before the invasion
                                                                                                                          Russian government-backed attackers ramped up cyber operations beginning
                                                                                                                          in 2021 during the run up to the invasion. This led to a 250% increase in Russian
                                                                                                                          phishing campaigns directed against users in Ukraine in 2022 (compared to
                                                                                                                          a 2020 baseline). We attribute this increase to two primary factors: (1) some
    Russian government-backed                                                                                             attackers intensified their traditional focus on Ukraine and (2) others shifted their
                                                                                                                          focus towards Ukraine. To help counter these efforts, we disrupted phishing
    attackers aggressively pursue                                                                                         campaigns against the Ukrainian government and military organizations,
                                                                                                                          as well as critical infrastructure, media and the information space.
    wartime advantage in cyberspace                                                                                       Users in NATO countries face intensified targeting
                                                                                                                          Since the war began, we’ve seen an over 300% increase in Russian phishing
    Since the start of the war, Russian government-backed attackers                                                       campaigns directed against users in NATO countries in 2022 (compared to a 2020
    have aggressively targeted Ukraine and its supporters, particularly                                                   baseline). These efforts may reflect a longstanding Russian strategic priority
    NATO member countries. Based on analysis from across Google,                                                          to gather better insight into NATO activities, but in 2022 they were driven primarily
    we see a multi-pronged Russian effort to gain a wartime advantage                                                     by a Belarusian government-backed group that is closely aligned with Russia.
    through cyberspace. This effort includes a range of campaigns
                                                                                                                          Waves of destructive malware hit Ukraine
    designed to improve intelligence collection, deploy destructive
                                                                                                                          Russian Armed Forces’ Main Directorate of the General Staff (GRU) -sponsored
    attacks against victim networks, and advance active measures
                                                                                                                          actors have used destructive malware to disrupt and degrade Ukraine’s govern-
    to shape the information environment in Moscow’s favor.
                                                                                                                          ment and military capabilities. In parallel, we’ve seen similar attacks on civilian
                                                                                                                          infrastructure in an attempt to undermine the public’s trust in the government’s
                                                                                                                          ability to deliver basic services. We observed more destructive cyberattacks
                                                                                                                          in Ukraine during the first four months of 2022 than in the previous eight years
    A note on threat actor naming conventions
                                                                                                                          with a notable spike in activity at the start of the invasion. In contrast to NotPetya,
    Our understanding of these groups is based on a             multiple actors representing distinct sets of technical   we’ve seen little evidence of a spillover effect outside Ukraine.
    body of technical data that includes infrastructure,        activity to eventually be attributed to the same ulti-
    malware, and the broader set of tactics, techniques,        mate organization, similar to the attribution we made     Russia uses cyber operations for multiple strategic objectives
    and procedures (TTPs) threat actors use in their cam-       to GRU in this paper (see the threat actor deep dives).   We’ve observed a notable uptick in the intensity and frequency of Russian cyber
    paigns. Other analysts may use different methodolo-                                                                   operations designed to maximize access to victim networks, systems, and data
    gies to assess actor activity. There is no single indus-    We use the term “government-backed attacker”
                                                                                                                          to achieve multiple strategic objectives. For example, GRU-sponsored actors
    try standard for naming these actors, but we’ve listed      instead of the term “advanced persistent threat”
                                                                                                                          have used their access to steal sensitive information and release it to the public
    aliases where our group names align with others.            (APT) to more clearly differentiate these groups
                                                                from other financially motivated actors discussed         to further a narrative, or use that same access to conduct destructive cyber
    Attribution to the underlying entity behind the group       later in the paper.                                       attacks or information operations campaigns.
    often comes later (if at all) from clues in the technical
    data and other sources like media and publicly avail-                                                                 In this section, we outline trends in the threat landscape and then dive deeper
    able government documents. It is not uncommon for                                                                     into specific Russian government-backed attackers and their behavior in 2022.




6                                                                                                                                                                                                                   7

## Page 6

APT Threat Actor Overview
                                                     frozenbarents                 frozenlake                       coldriver                    frozenvista                   pushcha                       summit
                                                     Aliases                       Aliases                          Aliases                      Aliases                       Aliases                       Aliases
                                                     Sandworm                      APT28                            GOSSAMER BEAR                UNC2589                       UNC1151                       Turla Team
                                                     Voodoo Bear                   SOFACY                           Callisto Group                                                                           Snake
                                                     IRIDIUM                       Fancy Bear                       SEABORGIUM                                                                               Uroburos
                                                                                   STRONTIUM                        TA446                                                                                    VENOMOUS BEAR
                                                                                   Sednit                                                                                                                    unc4210



                            Espionage                 ●                             ●                                ●                            ●                             ●                             ●



                            Information Operations    ●                             ●                                ●                            —                             ●                             —



                            Destruction               ●                             —                                —                            ●                             —                             —



                            Targeted nations               Ukraine                          Ukraine                       Ukraine                      Ukraine                       Ukraine                      Ukraine

                                                           NATO countries                   NATO countries                NATO countries               NATO countries                NATO countries               NATO countries

                                                           Georgia                  —                                —                            —                             —                             —

                                                      —                             —                                —                            —                                  Russia                   —

                                                           South Korea              —                                —                            —                             —                             —

                                                      —                             —                                —                            —                             —                                 Australia

                                                      —                                     Europe                   —                            —                             —                             —

                                                      —                                     South America            —                            —                             —                                 South America

                                                           Middle East                      Middle East              —                            —                             —                                 Middle East

                                                           Central Asia                     Central Asia             —                            —                             —                             —

                                                      —                             —                                —                            —                             —                                 Southeast Asia




                            Primary targets                Government                       Government                    Government                   Government                    Government                    Government

                                                           Military and Defense             Military and Defense          Military and Defense         Military and Defense          Military and Defense          Military and Defense

                                                           Energy                           Energy                        Energy                       Energy                   —                             —

                                                           Financial                        Financial                —                                 Financial                —                             —

                                                      —                             —                                —                                 Healthcare               —                             —

                                                           Heavy Industry                   Heavy Industry           —                                 Heavy Industry           —                             —

                                                           High Tech and Telecom            High Tech and Telecom    —                                 High Tech and Telecom         High Tech and Telecom    —

                                                           Higher Education                 Higher Education              Higher Education             Higher Education         —                                  Higher Education

                                                           News Media                       News Media                    News Media              —                                  News Media                    News Media

                                                           NGOs                             NGOs                          NGOs                    —                                  NGOs                          NGOs

                                                           Shipping and Rail                Shipping and Rail        —                                 Shipping and Rail        —                             —


 8                                                                                                                                                                                                                                    9

## Page 7

Figure 1
     Understanding the                                                                                                                     phi s hing campaign s by government- backed attacker s
     threat landscape                                                                                                       ta r g e t s

                                                                                                                                  7000

     Phishing remains a prominent initial access vector       We assess that these attacks were all carried out
                                                                                                                                                          March 2021                                               September – October 2021
     for government-backed attackers. Attackers use           by Russian government-backed attackers. How-                        6000                    Russia begins                                            Over 11 days, FROZENLAKE sends
     this access to achieve multiple Russian strategic        ever, in the graphic, we also included information                                          massing troops                                           credential phishing emails to over
                                                                                                                                                          on the Ukrainian                                         14K recipients globally
     objectives, such as intelligence collection, data        on PUSHCHA, a closely aligned group from Belarus.                   5000
                                                                                                                                                          border
     destruction, and information leaks intended              This activity is important to capture because it
     to further Russian national objectives.                  was heavily focused on Ukraine and its neighbors.                   4000
                                                                                                                                                                                                                                              February – October 2022
                                                              For more information on activity associated with                                                April 2021                                                                      Multiple Russian groups continue elevated
     From 2021-2022, TAG observed government-                 specific groups, see the threat actor deep dives.                   3000                        Phishing campaigns                                                              activity levels
                                                                                                                                                              by FROZENVISTA                                February 24, 2022
     backed attackers conduct phishing campaigns                                                                                                                                                         Russia invades Ukraine
                                                                                                                                                                                                                                              In the lulls between Russian activity,
                                                                                                                                                              targeting Ukraine                                                               Belarusian-government backed PUSHCHA
     against a series of targets (Figure 1). During that      In 2022, Russian government-backed attackers                        2000
                                                                                                                                                                                                                                              is more active
     time, we saw a steady drumbeat in phishing               targeted users in Ukraine more than any other
     attacks. At the same time, we noted several spikes       country. We attribute this to two primary factors:                  1000

                                                                                                                                                                                                                           January 2022
     in activity from large campaigns. In 2022, for           (1) some attackers (FROZENBARENTS, FROZENLAKE)
                                                                                                                                                                                                                           Waves of FROZENVISTA
     example, we saw a 250% increase targeting users          intensified their traditional focus on Ukraine and                                                                                                           phishing targeting Ukraine
                                                                                                                                   400
     in Ukraine and an over 300% increase targeting           (2) others (COLDRIVER) shifted their focus towards
     users in NATO countries — both compared to               Ukraine. While we see Russian government-backed                      300


     a 2020 baseline. These numbers include Gmail             attackers focus heavily on Ukrainian government                      200

     users and accounts with a country code top-level         and military entities, the campaigns we disrupted
                                                                                                                                    100
     domain (e.g., @gov.ua).                                  also show a strong targeting focus on critical
                                                              infrastructure, utilities and public services, and                      0

                                                                                                                                           jan    feb   mar   apr   may   jun   jul       aug    sep   oct   nov     dec   jan   feb    mar   apr   may     jun   jul   aug   sep   oct   nov   dec
                                                              the media and information space (FROZENBARENTS,
                                                                                                                                           2021                                                                            2022
                                                              FROZENLAKE, COLDRIVER, FROZENvista).



               Figure 2
                                                                                                     .mil.gov.ua
               top targeted domain s                                                                 and military-related
                                                                                   other              13.8%
                                                                            i.ua
                                                                                    5.1%                                             top 1 0 target s — ukrainian government and military
                                                                           1.6%
                                                               ukr.net
                                                                                                                                     Ministry of Defense
                                                                10.0%
               From 2021 to 2022, Russia targeted over
                                                                                                                                     Ministry of Foreign Affairs
               150 military and government entities
               on the gov.ua and mil.gov.ua domains.                                                                                 National Agency for Civil Service

               Targets included Ukrainian military                                                                                   State Agency of Water Resources

               and diplomatic organizations, as well as
                                                                                                                                     State Border Guard Service
               government agencies that manage
               critical infrastructure, civil services                                                                               Security Service

               and emergency management.                                                                                             Ukrainian Railways

                                                                                                                                     Dnipro City Council
                                                           gmail.com
                                                               34.3%                                    .gov.ua                      Verkhovna Rada (Parliament)
                                                                                                         35.1%
                                                                                                                                     Ministry of Justice
                                                                                                                                                                                      0                      100                  200                     300                 400                500
                                                                                                                                                                                      ta r g e t s




10                                                                                                                                                                                                                                                                                                     11

## Page 8

Figure 3

     government- backed
     attacker activity targeting
     u s er s in nato countrie s

                                summit                                other
                                     0.7%                             2.7%
                       COLDRIVER
                              1.4%
                 frozenvista
                         2.3%
                 pushcha
                     15.5%



                                                                                                                    In 2022, Russia increased
                                                                                                                    targeting of users in Ukraine
                                                                                   Based on distinct count
                                                                                  of targets in phishing activity

                       FROZENLAKE
                             77.5%


                                                                                                                    by 250% compared to 2020.
     Russian government-backed attackers have long
     prioritized NATO targets, but these attacks have
     intensified since the runup to the war. FROZENLAKE,
                                                                                                                    Targeting of users in NATO
     for example, launched a massive wave of attacks
     against NATO targets in September 2021, while
     PUSHCHA’s campaigns centered on targets in
                                                           At Google, we continue to disrupt campaigns
                                                           from government-backed attackers. Once we
                                                                                                                    countries increased over
     Poland and Lithuania in 2022. In addition, groups     identify malicious websites and domains, we add


                                                                                                                    300% in the same period.
     like SUMMIT continue to remain focused on NATO        them to Safe Browsing to protect users from
     targets and others like COLDRIVER have shifted        further exploitation. Where appropriate, we also
     their focus to European militaries.                   notify Gmail and Workspace users that they were
                                                           targeted by government-backed attackers.
     In parallel to the phishing campaigns described       For additional protections, we recommend that
     above, we’ve seen attackers use their access          users enable Google Account Level Enhanced
     to shape the information environment. For exam-       Safe Browsing and update their devices with
     ple, evidence shows that some GRU actors worked       the latest software.
     together to leak information to hacktivist groups,
     and we’ve also observed at least one threat actor
     (COLDRIVER) use their access for a hack-and-leak
     operation targeting the United Kingdom.




12                                                                                                                                                  13

## Page 9

Destructive cyber
         attacks targeting Ukraine                                                                                         FIVE PHASES OF RUSSIAN CYBER OPERATIONS
                                                                                                                           DURING THE 2022 WAR IN UKRAINE
         Russian-backed government actors used
         destructive malware — commonly called “wipers”
                                                                                                                           January - December 2022
         because they destroy data — to target Ukraine
                                                                                                                             PHASE I



                                                                                                                                                  2019 - JAN 2022
         in 2015, 2016, and 2017. The NotPetya attack
                                                                                                                             Strategic
         in 2017 caused billions of dollars of damage                                                                         Cyber
                                                                                                                                                                      SHADYLOOK, PAYWIPE
         globally. As a result, many experts anticipated                                                                    Espionage
                                                                                                                             and Pre-
         similar attacks during the war and that the effects
                                                                                                                            Positioning
         would spill over outside Ukraine, which largely
                                                                                                                                                                      SKYFALL
         did not happen in 20221.
                                                                                                                                                                      PARTYTICKET
         From its incident response work, Mandiant                                                                           PHASE II                                 NEARMISS




                                                                                                                                                  FEB – APR 2022
         observed more destructive cyberattacks in                                                                             Initial
                                                                                                                                                                      NEARTWIST
                                                                                                                            Destructive
         Ukraine during the first four months of 2022
                                                                                                                               Cyber                                  SDELETE
         than in the previous eight years with attacks             Mandiant observed at least six unique wipers with        Operations
                                                                                                                                                                      PARTYTICKET
         peaking around the start of the invasion.                 some of these having multiple variants. While the        and Military
                                                                                                                             Invasion                                 CADDYWIPER
         While Mandiant saw significant activity after             destructive cyberattacks did achieve significant
         that period, the pace of attacks slowed and               widespread disruption initially in some Ukrainian                                                  JUNKMAIL
         appeared less coordinated than the initial wave           networks, they were likely not as impactful as pre-                                                INDUSTROYER.V2, CADDYWIPER, SOLOSHRED, AWFULSHRED
         in February 2022. Destructive attacks often               vious Russian cyberattacks in Ukraine. To conduct                                                  CADDYWIPER
         occurred more quickly after the attacker gained           the initial waves of destructive activity, Russian



                                                                                                                                                  MAY - JUL 2022
                                                                                                                                                                      CADDYWIPER
         or regained access, often via compromised                 actors often employed accesses gained months              PHASE III
                                                                                                                             Sustained                                CADDYWIPER
         edge infrastructure. Many operations indicated            before, which were often lost as the attack was           Targeting                                CADDYWIPER
         an attempt by the GRU to balance competing                remediated. The willingness to prioritize destructive    and Attacks
                                                                                                                                                                      CADDYWIPER
         priorities of access, collection, and disruption          attacks at the cost of persistent access indicates
         throughout each phase of activity.                        their importance to Russia’s overall strategy in




                                                                                                                                                  AUG – SEP 2022
                                                                   Ukraine or the lack of operational preparation that       PHASE IV
                                                                   could have sustained some persistent accesses            Maintaining
                                                                                                                             Footholds
                                                                   while burning others during destructive activity.
                                                                                                                            for Strategic
                                                                                                                             Advantage

                                                                                                                                                                      CADDYWIPER
                                                                                                                                                                      CADDYWIPER




                                                                                                                                                  OCT – DEC 2022
                                                                                                                            PHASE V                                   CADDYWIPER
                                                                                                                            Renewed                                   CADDYWIPER
                                                                                                                           Campaign of
                                                                                                                            Disruptive                                DHARMA
                                                                                                                             Attacks                                  PRESSTEA
                                                                                                                                                                      RANSOMBOGGS*
     1
         One exception was the cyber attack against the Viasat KA-SAT network hours
         before the Russian invasion that resulted in a partial interruption of KA-SAT’s
         satellite broadband service. The governments of the UK and US attributed the                                      Target Industries
         attack to Russia, in order to ”disrupt Ukrainian command and control during the
                                                                                                                                    Government              Telecom   Financial     Media     Energy
         invasion.” The incident also impacted tens of thousands of other fixed broadband
                                                                                                                           *As reported by ESET
         customers across Europe, and German energy company Enercon said a “massive
         disruption” of satellite connections in Europe affected the operations of 5,800
         wind turbines in central Europe.




14                                                                                                                                                                                                                        15

## Page 10

Threat Actor Deep Dive
                                                                   2 0 2 2 targeting activity

                                                                   j an             feb              mar             apr   may      j un              j ul             aug          s ep               oct           nov                dec


                         frozenbarents
                         Aliases                                      Ongoing
                         Sandworm                                     Credential stealing                                                                                                                                Defense
                         Voodoo Bear                                  campaigns                          Turkish drone                     Media
                                                                                                                                                                                                                         contractors
                         IRIDIUM                                                                         manufacturer                      organizations
                                                                                                                                                                                                                         in Ukraine
                                                                                                                                           by exploiting the                   GRU actors conducting
                                                                                                                                           Microsoft Follina                   IO activity
                                                                                                                                                                                                                  Suspected
                                                                                                                                           vulnerability
                         Attribution                                                                                                                                           Critical infrastructure            frozenbarents
                         Russian Armed Forces’                                                                                                                                 (shipping and trains)              ransomware activity
                                                                                                                                               Large energy provider           in Ukraine and
                         Main Directorate of the General
                         Staff (GRU)                               The GRU’s most versatile                                                    in Ukraine                      European countries

                                                                   operators do it all
                         Overview                                  In 2022, FROZENBARENTS served as a vivid example
                         Active since at least 2009, primarily     of the overlap between different spheres of cyber
                         conducts cyberespionage, destructive
                         attacks, and IO. Has previously focused
                                                                   activity, conducting campaigns for intelligence
                                                                   collection, destructive network attacks, contrib-
                                                                                                                                 In 2022, groups associated with the GRU served
                         on Ukraine and works closely with the     uting to information operations, and even using               as a vivid example of the overlap between different
                         GRU-associated group FROZENLAKE           “hack-for-hire” services to secure initial access
                                                                   to some targets.                                              spheres of cyber activity, conducting campaigns
                                                                   Military                                                      for intelligence collection, destructive network
                         Key campaigns                             FROZENBARENTS campaigns seem designed to
                         2015 and 2016                             advance Russian strategic objectives and respond              attacks, and contributing to information operations.
                         • Ukraine energy sector                   to changes in Russian intelligence requirements
                                                                   throughout the conflict. FROZENBARENTS targeted
                         2017                                      a Turkish drone manufacturer, whose systems
                                                                                                                                                                 Media and IO
                         • French elections                        were used by Ukraine in the early weeks of the
                                                                                                                                                                 In June 2022, TAG observed GRU actors, including FROZENBARENTS,
                                                                   war. Russia subsequently disabled the drones.
                         • NotPetya                                                                                                                              exploit the Microsoft Follina vulnerability, consistent with CERT-UA
                                                                   Other campaigns have targeted sensitive infor-
                                                                                                                                                                 reporting. The campaign primarily targeted media organizations
                         2018                                      mation like Ukrainian military communications and
                                                                                                                                                                 and used compromised government accounts to send malicious
                                                                   troop movements.
                         • Olympic Destroyer attacks                                                                                                             links to Microsoft Office doc­uments hosted on compromised domains.
                           against Winter Olympic Games
                                                                   Critical Infrastructure
                                                                                                                                                                 In the IO space, FROZENBARENTS created and disseminated news
                         • The 2018 operation against the          TAG detected multiple credential stealing cam-
                                                                                                                                                                 content, including stories published on their own Substack blog.
                           Organization for the Prohibition        paigns targeting critical infrastructure likely
                                                                                                                                                                 This content included conspiracies about Western biological
                           of Chemical Weapons                     leveraging persistent malware infections such
                                                                                                                                                                 weapons labs in Ukraine. The group also appears to be soliciting
                         • Attacks against Georgia in 2018         as DarkCrystal RAT. In August, TAG observed
                                                                                                                                                                 contributions to a GRU-controlled Telegram channel distributing
                           and 2019                                FROZENBARENTS targeting a large energy provider
                                                                                                                                                                 pro-Russian content.
                                                                   in Ukraine. TAG also observed FROZENBARENTS
                                                                   targeting logistics organizations — including
                                                                   shipping and trains — in Ukraine and other
                                                                   European countries.




 16                                                                                                                                                                                                                                           17

## Page 11

Threat Actor Deep Dive
                                                                  Focused on credential
                         frozenlake
                                                                  phishing campaigns                                          In May 2022, TAG observed FROZENLAKE targeting
                                                                                                                              users in Ukraine with a new variant of malware.
                         Aliases                                  Throughout the war, FROZENLAKE conducted wide-              The malware, distributed via email attachments
                         APT28                                    spread phishing campaigns to collect information            inside of password protected zip files (e.g.,
                         SOFACY                                   to provide political and military advantage, and            ua_report.zip), is a .net executable that steals           IO
                         Fancy Bear                               relied on opportunistic access through historical           cookies and saved passwords from Chrome, Edge              Our analysis of FROZENLAKE activity suggests
                         Strontium                                compromise to conduct destructive cyber attacks.            and Firefox browsers. The data is then exfiltrated         that GRU, or other Russian Intelligence Services,
                         Sednit                                                                                               to a compromised email account.                            may be coordinating with “hacktivist” groups
                                                                  Credential harvesting                                                                                                  to shape the information environment. Mandiant
                                                                  In March 2022, TAG reported several large creden-                                                                      discovered FROZENLAKE tools on the networks
                                                                  tial phishing campaigns targeting users of ukr.net,                                                                    of Ukrainian victims of wiper malware, whose
                         Attribution                              a popular email account provider in Ukraine. The                                                                       data was quickly leaked by the “hacktivists,”
                         Russia GRU                               phishing emails were sent from a large number                                                                          as well as other indicators of inauthentic activity
                                                                  of non-Google compromised accounts and                                                                                 by the moderators and similarities to previous
                                                                  included links to attacker-controlled domains.                                                                         GRU information operations.
                                                                  In two other campaigns, the attackers used newly
                         Overview
                                                                  created Blogspot domains as the initial landing
                         Active since at least 2004, fro-
                                                                  page, which then redirected targets to credential
                         zenlake conducts cyberespionage
                                                                  phishing pages. Google disrupted this activity,              2 0 2 2 targeting activity
                         against a broad range of targets in-
                                                                  taking down all detected Blogspot domains. This
                         cluding governments, military, tech-                                                                  j an            feb              mar               apr               may              j un
                                                                  activity resurfaced in late 2022. TAG detected
                         nology, NGOs, media, democracy
                                                                  multiple credential campaigns primarily targeting
                         and civil society. The group has built
                                                                  ukr.net users, but also gov.ua accounts.
                         and deployed a custom credential
                         phishing framework and multiple
                         custom implants over the years.

                                                                                                                        Multiple destructive                                                                             Exploited the Microsoft
                                                                                                                        attacks against                                                            Targeted              Follina vulnerability
                         Key campaigns                                                                                  Ukrainian                                                                                        to target Ukrainian
                                                                                                                                                                                                   Ukraine with
                         2016                                                                                           organizations                    Ukrainian media company                                         organizations
                                                                                                                                                                                                   a new variant
                         Compromising the US Democratic                                                                                                  with Blogspot domains
                                                                                                                                                                                                   of malware
                         National Committee during the                                                                                                   in credential phishing                                          Credential phishing
                                                                                                                                                                                                   to steal
                         2016 US national elections                                                                                                      campaigns                                                       campaigns targeting
                                                                                                                                                                                                   credentials
                                                                                                                                                                                                                         ukr.net and gov.ua users
                         2014–2018
                         Indicted for intrusions against the
                         World Anti-Doping Agency (WADA),
                         the US Anti-Doping Agency, a US                                                                                       j ul             aug               s ep              oct              nov              dec
                         nuclear facility, the Organization
                         for the Prohibition of Chemical
                         Weapons (OPCW), the Spiez Swiss
                         Chemicals Laboratory, and other          Figure 4
                         organizations                            Example of FROZENLAKE credential phishing page

                                                                                                                                                                                     Reports that frozenlake
                                                                                                                                                                                     collaborating with hacktivist groups




 18                                                                                                                                                                                                                                                 19

## Page 12

Threat Actor Deep Dive
                                                                       2 0 2 2 targeting activity

                                                                       j an               feb            mar               apr       may         j un              j ul           aug              s ep             oct            nov                dec


                         coldriver
                         Aliases
                                                                                                             Several US-based                                                                                                 NGO supporting
                         GOSSAMER BEAR                               US academic                             NGOs and think tanks                                                                                             Ukraine
                         Callisto Group                                                                                                                                                 Three nuclear research
                                                                     research institute
                         SEABORGIUM                                                                          Military of a Balkans                                                      laboratories in the US in
                                                                                                                                             Hack-and-leak                                                                    UK policy think tank
                         TA446                                                                               country                                                                    credential stealing campaign
                                                                                                                                             operation in the UK

                                                                                                             Ukraine-based
                                                                                                             defense contractor
                         Attribution
                         Russia                                                                              European military

                                                                                                             NATO Centre
                                                                                                             of Excellence
                         Overview
                         Active since at least 2015, conducts
                         credential       phishing      campaigns
                         against      defense     sector,    non-
                                                                        Expanded targeting
                         governmental organizations (NGO s),
                         think tanks, higher education and
                                                                        to Ukraine, hack-and-leak
                                                                                                                                           Ukraine-focused thought leaders
                         journalists.   The     group    generally      campaign targeting UK                                              COLDRIVER continues to use impersonation                Figure 5
                         targets current or former high profile                                                                            accounts to target the personal email addresses
                                                                        COLDRIVER, a Russian group focused on credential                                                                           Example COLDRIVER lure
                         individuals.     COLDRIVER      primarily                                                                         of prominent individuals at think tanks and NGOs
                         targets NATO countries, and shifted            phishing activities, typically targets NATO countries.
                                                                                                                                           focused on Ukraine. As early as February 2022,
                         to include the Ukrainian government            In 2022, COLDRIVER expanded their credential
                                                                                                                                           COLDRIVER targeted a US academic research
                         and organizations supporting the               phishing campaigns to include Ukraine and shift-                                                                           Hack-and-leak
                                                                                                                                           institute, and the activity continued throughout
                         war in Ukraine.                                ed focus to more government and military-related                                                                           In July 2022, a COLDRIVER phishing campaign
                                                                                                                                           the year when the group targeted an NGO
                                                                        targets. In addition, COLDRIVER conducted                                                                                  targeted the Proton email accounts of several
                                                                                                                                           supporting Ukraine and a UK policy think tank.
                                                                        a hack-and-leak campaign targeting the UK                                                                                  prominent figures in the United Kingdom and
                                                                        in July 2022, the first time we’ve seen the group                  US nuclear energy sector                                the attackers subsequently leaked information
                                                                        do so. COLDRIVER continues to use impersonation                    In August and September 2022, around the time the       in an attempt to shape public opinion. A website
                                                                        accounts to target the personal email addresses                    UN sent inspectors to visit Ukraine’s Zaporizhzhia      published leaked emails from several leading
                                                                        of prominent individuals at think tanks and NGOs                   nuclear power plant in Russian-controlled terri-        proponents of Britain’s exit from the European
                                                                        focused on Ukraine.                                                tory, COLDRIVER targeted three nuclear research         Union (Brexit) and suggested that they were
                                                                                                                                           laboratories in the US in a credential stealing         secretly making decisions in the UK.
                                                                        Government and Military
                                                                                                                                           campaign. The campaign created fake login pages
                                                                        March 2022 marked the first time TAG observed
                                                                                                                                           for each institution and emailed nuclear scientists
                                                                        COLDRIVER campaigns targeting the military
                                                                                                                                           in an attempt to steal their passwords.
                                                                        of multiple European countries, as well as
                                                                        a NATO Centre of Excellence. In the early stages
                                                                        of the conflict, COLDRIVER shifted their targeting
                                                                        to include multiple Ukrainian defense contrac-
                                                                        tors and government organizations, as well as
                                                                        US-based NGO s , think tanks, government officials,
                                                                        politicians, and journalists.




 20                                                                                                                                                                                                                                                         21

## Page 13

Threat Actor Deep Dive
                                                               A new, probable GRU
                         frozenvista                           actor on the scene                                      2 0 2 1 targeting activity

                                                                                                                       j an    feb      mar       apr         may      j un       j ul   aug   s ep    oct   nov         dec
                                                               Before the Russian invasion, FROZENVISTA con-
                         Aliases                               ducted extensive espionage activity in Ukraine,
                         UNC2589                               particularly in spring 2021 and early 2022.
                                                               Beginning on April 6, 2021, just weeks after Russia
                                                               began massing troops and military equipment
                                                               on the Ukrainian border, FROZENVISTA sent phish-
                         Attribution
                                                               ing emails to at least 1,966 unique recipients                 COVID-19 themed                 Mass phishing campaigns
                         Russia
                                                               in Ukraine. Over 80% of the targets were Ukrainian             phishing campaign               targeting Ukraine
                                                               government and military. Among the targets were
                                                               multiple critical infrastructure operators, including
                         Overview                              multiple municipal water suppliers and one of
                         FROZENVISTA is the main actor be-     Ukraine’s largest national oil and gas companies.
                         hind mass phishing campaigns TAG      On April 8, CERT-UA posted a warning about the
                         observed targeting Ukraine in April   campaign, reporting that Ukrainian government
                         2021 and January 2022. In addition    bodies were targeted en masse with NATO-themed          2 0 2 2 targeting activity
                         to mass phishing campaigns deliver-   phishing emails that contained links to files with
                                                                                                                       j an           feb               mar              apr             may
                         ing malware, the group deployed de-   embedded malware.
                         structive malware against Ukrainian
                                                               From January 5 to February 2, 2022, just weeks
                         organizations in January 2022. TAG
                                                               before Russia’s invasion, FROZENVISTA conducted
                         first observed FROZENVISTA in early
                                                               another major phishing campaign in several waves.
                         2021 when the group sent COVID-19
                                                               Though smaller in scale, the January 2022 cam-
                         phishing emails to pharmaceutical
                                                               paign targeted many — but not all — of the same            Deployed destructive
                         companies and government organi-
                                                               organizations as the April 2021 mass phishing              malware against Ukrainian
                         zations globally.                                                                                                                            Ukrainian government
                                                               waves. Of the 396 targets TAG observed, one-third          government entities                         and energy sectors
                                                               were government and military email addresses,
                                                               and over a quarter were gmail.com addresses.               Multiple waves of phishing
                                                               The targets once again included critical infrastruc-       targeting Ukraine through
                                                               ture operators including underground gas storage           February
                                                               facilities, electrical networks, and municipal health
                                                               services, as well as other strategic targets such as
                                                               agriculture and internet service providers.
                                                                                                                       j un           j ul              aug              s ep            oct          nov          dec
                                                               FROZENVISTA also conducted destructive cyber­
                                                               attacks in January 2022. Mandiant assesses that
                                                               this group, tracked as UNC2589, deployed the
                                                               PAYWIPE (also known as WHISPERGATE) and
                                                               SHADYLOOK wipers against Ukrainian government
                                                               entities in what may have been a preliminary strike.
                                                               Additional operations in January and February                             Eastern European entities
                                                               2022 targeting Ukrainian critical infrastructure                          as well as Ukraine
                                                               were also likely preliminary strikes contributing
                                                               to the war effort.




 22                                                                                                                                                                                                                            23

## Page 14

Threat Actor Deep Dive
                                                                     2 0 2 2 targeting activity

                                                                     j an               feb           mar               apr   may              j un             j ul            aug                s ep            oct              nov               dec


                         pushcha
                         Aliases
                         UNC1151                                                                          Ukraine                                                                                                                Polish and
                                                                                                          government                                                                                                             Ukrainian entities
                                                                            Credential harvesting
                                                                                                                                        Credential harvesting
                         Attribution                                        campaign against
                                                                                                                                        campaign against
                                                                            Ukrainian military,
                         Belarus                                                                                                        Lithuania                                                                        New malware
                                                                            Poland, Russia, and
                                                                                                                                                                                                                         against Ukraine
                                                                            Germany among                                                                                             Credential
                                                                            others                                                                                                    phishing against
                         Overview                                                                                                                                                     Ukraine
                         Active since at least 2016, PUSHCHA is
                         a cyberespionage group that has tar-
                         geted a variety of categories including
                         journalists, media, and politicians, with
                                                                                                                                                                                                          While PUSHCHA expanded its traditional
                         a focus in Ukraine, Lithuania, Latvia,
                         Poland, and Germany. The group has          Drove the 2022 increase                                                                                                              targeting to high risk individuals in Ukraine,
                                                                                                                                                                                                          the group maintained a high operational
                         also been linked to an influence cam-
                         paign — known as “Ghostwriter” — that       in targeting of NATO                                                                                                                 tempo against eastern European users,
                                                                                                                                                                                                          especially in Poland. PUSHCHA compromised
                         promotes Russian interests.
                                                                     PUSHCHA has maintained a high operational tempo                                                                                      legitimate Polish websites and used them for
                                                                     throughout the conflict with credential phishing                                                                                     phishing, often with redirect chains pointing
                                                                     campaigns against political and defense-related                                                                                      to a handful of previously compromised
                                                                     targets, as well as NGOs and organizations assisting                                                                                 websites. PUSHCHA seems to compromise
                                                                     Ukrainian refugees. These campaigns have primarily                                                                                   websites indiscriminately, including websites
                                                                     targeted regional webmail providers, using browser-                                                                                  associated with diff­erent financial, industrial,
                                                                     in-the-browser phishing on compromised websites.                                                                                     and commercial organizations.
                                                                                                                                    Figure 6
                                                                                                                                    Browser-in-the-browser being used in PUSHCHA credential
                                                                     As the conflict began, TAG observed PUSHCHA
                                                                                                                                    phishing campaigns. Landing pages for credential phishing
                                                                     conducting credential phishing campaigns against               hosted on compromised sites.
                                                                     Polish and Ukrainian government and military
                                                                     organizations. The campaign contained links
                                                                     leading to compromised websites where the
                                                                     first-stage phishing page was hosted. Clicking
                                                                     through redirected the target to an attacker-                      Phishing campaigns targeting NATO countries
                                                                     controlled site that collected credentials.
                                                                                                                                        have increased over 300% compared to 2020,
                                                                                                                                        with much of that increase coming from PUSHCHA,
                                                                     PUSHCHA leveraged newly published research
                                                                     to rapidly adopt the ‘browser-in-the-browser’
                                                                     phishing technique into operations. The tech-
                                                                     nique draws a login page that appears to be on
                                                                                                                                        a Belarusian government-backed attacker
                                                                     the passport.i[.]ua domain, over top of the page                   closely aligned with Russia.
                                                                     hosted on the compromised site. Credentials
                                                                     entered in the dialog are posted to an attacker-
                                                                     controlled domain.




 24                                                                                                                                                                                                                                                           25

## Page 15

Threat Actor Deep Dive       summit
                             Aliases
                                                                              One of the oldest                                        The war shifts Chinese
                             Turla Team                                       threat actors keeps                                      cyberespionage priorities
                             Snake
                             Uroburos
                                                                              their NATO focus
                             VENOMOUS BEAR
                                                                                                                                       The war caused Chinese government-backed
                                                                              SUMMIT continues to direct campaigns against
                             unc4210                                          defense and cybersecurity organizations in NATO          attackers to shift their focus towards Ukrainian
                                                                              countries. In early 2022, the group sent emails that     and Western European targets to gather
                                                                              contained a unique link to a DOCX file hosted on
                                                                              attacker-controlled infrastructure. Once opened,         information on the conflict:
                             Attribution
                                                                              the DOCX file would attempt to download a unique
                             Russian Federal Security Service
                                                                              PNG file from the same attacker-controlled domain.       CURIOUS GORGE (alias: UNC3742), a group TAG attributes to the
                             (fSB)
                                                                                                                                       People’s Liberation Army Strategic Support Force (PLA SSF),
                                                                              In July 2022, the group hosted Android apps on           shifted from long running campaigns against Russia and Mongolia
                                                                              a domain spoofing the Ukrainian Azov Regiment.           to targeting Ukrainian government organizations at the national
                             Overview                                         This is the first known instance of SUMMIT dis­          and regional levels. As the war continued, CURIOUS GORGE continued
                             Active since at least 2006, primarily            tributing Android-related malware. The app               to target government, military, logistics and manufacturing
                             targeting military, defense and gov-             is distributed under the guise of performing             organizations in Ukraine, Russia and Central Asia. In May 2022
                             ernment related entities, but has also           Denial of Service (DoS) attacks against a set            TAG identified additional compromises impacting multiple Russian
                             targeted media organizations, health-            of Russian websites. However, the ‘DoS’ consists         defense contractors and manufacturers and a Russian logistics
                             care, and NGOs, amongst others. The              only of a single GET request to the target website,      company. This targeting continued through December 2022.
                             majority of these targets are located            which we assess is likely not enough to be
                             in Europe, the Middle East, Central              effective. The apps were not distributed through
                                                                                                                                       BASIN (aliases: Temp.Hex, Mustang Panda) expanded their
                             Asia, and the US. In one of their most           the Google Play Store, but hosted on a domain
                                                                                                                                       operational focus on APAC to include targeting Ukrainian and
                             prominent campaigns in 2008, they                controlled by the group and disseminated via links
                                                                                                                                       NATO governments. Through 2021 and early 2022, BASIN targeted
                             targeted the US military with a large-           on third-party messaging services. We believe
                                                                                                                                       European entities with lures related to the Ukrainian invasion and
                             scale campaign using spyware known               there was no major impact on Android users
                                                                                                                                       malicious attachments with file names such as ‘Situation at the
                             as Agent.BTZ. The group is highly so-            and that the number of installs was miniscule.
                                                                                                                                       EU borders with Ukraine.zip’. The targeting of European organizations
                             phisticated, and focuses on data theft.                                                                   continued through December, and represents a shift from BASIN’s
                                                                                                                                       primary Southeast Asian targets.



                          2 0 2 2 targeting activity

                          j an       feb     mar       apr      may    j un     j ul     aug       s ep      oct      nov        dec




                                                                                                       Infected selected users in
                         Campaigns against the Baltics,
                                                                                                       Ukraine using Andromeda,
                         targeting defense and cybersecurity
                                                                        Android-related malware        a malware spread by USB
                         organizations in the region
                                                                        on a domain spoofing the       popular among financially
                                                                        Ukrainian Azov Regiment        motivated groups




 26                                                                                                                                                                                                            27

## Page 16

Section 2
     Information Operations



     Moscow leverages full spectrum                                                Russian IO focused on domestic audiences
                                                                                   The covert Russian IO we’ve disrupted on Google product surfaces primarily

     of information operations to shape                                            focused on maintaining Russian domestic support for the war in Ukraine,
                                                                                   with spikes of IO activity occurring during the initial buildup, invasion, and

     public perception of war                                                      the troop mobilization in Russia.

                                                                                   IO actors using overt and covert methods
                                                                                   Covert messaging and disinformation surrounding Ukraine and the Russian
     We’ve seen significant changes in the information landscape as Moscow
                                                                                   invasion continues to be spread by groups mimicking authentic users and
     leverages the full spectrum of information operations — from overt
                                                                                   by self-described news entities that covertly tie back to Russian intelligence.
     state-backed media to covert platforms and accounts — to shape public
                                                                                   Google has disrupted overt and covert IO campaigns on Google product
     perception of the war. These operations have three goals: (1) undermine
                                                                                   surfaces, while Mandiant observed notable degrees of covert activity on
     the Ukrainian government; (2) fracture international support for Ukraine;
                                                                                   various social media platforms such as Telegram.
     and (3) maintain domestic support in Russia for the war. We’ve seen spikes
     of activity associated with key events in the conflict such as the buildup,   Resurgence of hacktivism
     invasion, and troop mobilization in Russia. At Google, we’ve worked           The range of actors involved in covert campaigns spans government-backed
     aggressively across products, teams, and regions to counter these             actors discussed earlier, dedicated IO actors, and ideologically-motivated
     activities where they violate our policies and disrupt overt and covert       hacktivists. The war has triggered an increase in declared hacktivist activity
     information operations campaigns, but continue to encounter relentless        and a rise in the use of hacktivist tactics, bringing a renewed and sustained
     attempts to circumvent our detection and enforcement.                         prominence to such activity.

                                                                                   Russian intelligence connection to hacktivists
                                                                                   Investigation of covert IO activity surrounding the war included the identification
                                                                                   of “hacktivist” groups suspected to be tied to Russian intelligence services,
                                                                                   raising the concern that these and others may be functioning as cutouts,
                                                                                   a longstanding Russian IO tactic. Such activity is one component of a pattern
                                                                                   of concurrent disruptive attacks, espionage, and information operations that
                                                                                   we have observed — likely the first instance of all three being conducted
                                                                                   simultaneously by state actors in a conventional war.




28                                                                                                                                                                       29

## Page 17

Google disrupted                                                                                              Responding to the
                                                                                                                      information quality threat
        over 1,950 instances                                                                                          from Russian state media

        of Russian IO activity
                                                                                                                      The Google Trust & Safety team’s response to the          the conflict in Ukraine is a result of a planned
                                                                                                                      conflict in Ukraine is part of its larger mission to      ‘Great Reset,’ and that Russia is acting in self-
                                                                                                                      safeguard Google products against abuse and               defense against Ukraine to ‘de-Nazify’ the


        on our platforms in 2022                                                                                      provide trusted and safe experiences for all users.       Ukrainian government and liberate the Donbass.




        j an             feb            mar                apr              may             j un        j ul   aug              s ep                oct             nov             dec




     444                                                                                                                               3
                                                                                     7                                                                                                    127
     by the IRA,                                                                                                                       by the IRA
                                                                                     by KRYMSKYBRIDGE                                                                                     by KRYMSKYBRIDGE
     KRYMSKYBRIDGE
     and News Front                                   41
                                                                                                                     18
                                                      by the IRA,
                                                                                                                     by KRYMSKYBRIDGE,
                                                      KRYMSKYBRIDGE,
                                                                                                                     News Front, and others
            322                                       and actors tied                                                                                     790
            by News Front, ANNA News,                 to the GRU                                                                                          by the IRA, KRYMSKYBRIDGE, and others
            KRYMSKYBRIDGE, UKR leaks,
            and others                                                  5
                                                                        by Russian actors
                                                                                                                      In addition to using covert IO in their attempt to        In response to this threat to information quality,
                                    199                                                                               manage the narrative about the war, Russia has            Google announced measures in March to
                                    by the IRA,                                                                       used its overt state media apparatus and network          indefinitely pause monetization and globally
                                    KRYMSKYBRIDGE,                                                                    of Kremlin-aligned publishers to target the same          block recommendations for Russian state
                                    and actors tied                                                                   audiences with the same disinformation narratives.        media across our platforms. Trust & Safety
                                    to the GRU                                                                                                                                  has applied these measures to hundreds of sites,
                                                                                                                      Some of the key narrative themes Google Trust             including the sites of outlets like RT and Sputnik.
                                                                                                                      & Safety has observed include claims that the
                                                                                                                      US is operating biolaboratories in Ukraine and            Russian state media has reacted to the measures
                                         Protecting Information Quality                                               around the world for the purposes of generating           against them with tactics more commonly associ-
                                                                                                                      biological weapons, that Ukraine’s military is            ated with their covert IO campaigns. Google Trust
                                         Google announced extraordinary measures
                                                                                                                      using civilians as human shields during combat,           & Safety has observed repeated attempts by
                                         to indefinitely pause monetization and globally
                                                                                                                      that the rise in energy and food prices following         RT and other outlets to circumvent these actions
                                         block recommendations for Russian state media
                                                                                                                                                                                by creating a large number of duplicate copies
                                         across our platforms
                                                                                                                                                                                of their sites on new domains and has applied the
                                                                                                                                                                                same actions to these duplicates when detected.




30                                                                                                                                                                                                                                    31

## Page 18

IO Threat Actor Overview
                           Commercial entities                                                                        internet research                                                 krymskybridge                                                     affiliated with
                           conducting covert IO                                                                       agency (ira)                                                                                                                        russian intelligence
                           on behalf of state clients                                                                 Troll farm involved in election                                   Russian consulting firm                                           Groups
                                                                                                                      interference during the 2016                                      that works with the Russian                                       VENTBRIDGE
                           IRA and KRYMSKYBRIDGE account                                                              US elections                                                      government                                                        News Front
                                                                                                                                                                                                                                                          ANNA News
                           for an overwhelming majority of                                                                                                                                                                                                UKR Leaks
                           Google takedowns in 2022 due
                           to their higher volume commenting
                           campaigns on YouTube focused           Targets                                             Domestic Russian audience                                         Domestic Russian audience                                         Domestic Russian audience

                           on maintaining support in Russia                                                           Foreign audience                                                                                                                    Foreign audience
                           for the war.


                                                                  Content languages on Google surfaces                Russian                                                           Russian                                                           Russian
                           Self-described news
                                                                                                                      French                                                                                                                              Ukrainian
                           entities affiliated with
                                                                                                                      Arabic                                                                                                                              Bulgarian
                           Russian intelligence
                                                                                                                      Chinese                                                                                                                             English
                           agencies
                                                                                                                                                                                                                                                          German
                           Over the last five years, TAG has
                           tracked a series of self-described
                           news entities that covertly tie back   Google enforcement in 2022                          814                                                               987                                                               45
                           to Russian intelligence such as the                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●


                                                                  Instances of activity terminated on our platforms
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ●


                           Crimea-focused News Front, ANNA
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                                                                  (e.g., YouTube channels, blogs, AdSense accounts)   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●


                           News, and UKR Leaks. As Google
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           has taken them down, these                                                                 ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           entities have tried to circumvent                                                          ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           Google policy enforcement by                                                               ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●


                           setting up mirror blog sites, having
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●


                           their journalists set up personal
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           channels to re-upload videos,                                                              ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                      ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●   ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           and creating new channels with                                                             ● ● ● ● ● ● ● ● ● ● ● ● ● ●                                       ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●

                           different spellings and variations.                                                                                                                          ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●
                                                                                                                                                                                        ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ● ●




                           Narratives we saw from these
                           actors included Russia saving
                           Ukraine from Nazis, that the US        Narratives                                          Pro-Russian                                                       Pro-Russian                                                       Pro-Russian
                                                                                                                      Russian President Vladimir Putin                                  Russian military                                                  Russia’s actions in Ukraine
                           and NATO were instigators of the
                           conflict, and Russia was not afraid                                                        Russia’s 2014 invasion of Crimea                                  Russia’s actions in Ukraine                                       Separatist movements in the
                                                                                                                                                                                                                                                          disputed regions of Ukraine
                           of or affected by sanctions.                                                               The Wagner Group’s activity                                       Russia’s recognition of Ukrainian
                                                                                                                      in Ukraine                                                        separatist regions


                                                                                                                      Anti-Ukrainian                                                    Anti-Ukrainian                                                    Anti-Ukrainian
                                                                                                                      The West                                                          Ukrainian President                                               Ukraine’s government
                                                                                                                                                                                        Volodymyr Zelensky
                                                                                                                      Ukrainian politicians                                                                                                               Pro-Western Ukrainians
                                                                                                                                                                                        The US
                                                                                                                      Ukraine’s handling of the                                                                                                           Ukrainian military
                                                                                                                      COVID-19 pandemic                                                 NATO




 32                                                                                                                                                                                                                                                                                                                         33

## Page 19

Disrupting Russian IO
     on Google product surfaces
     TAG’s research and rigorous analysis enables
                                                                                                                Figure 7
     Google teams to make enforcement decisions
     and to disrupt coordinated IO campaigns. TAG,
                                                                                                                content language — ru s s ian io in 2 0 2 2
     YouTube, and Google Trust & Safety track and
     regularly disable accounts associated with
     coordinated IO posting content and commenting.
     Examples of this enforcement include disruption
     of YouTube channels, blogs, AdSense accounts,
                                                                                                                                                              93.1%
     and domains removed from Google News
                                                                                                                                                              Russian-language content
     surfaces, as we report on a quarterly basis
     in the TAG Bulletin.

     While Russian IO campaigns have three primary                                                                                                                  6.9%
     focuses, the Russian covert IO we’ve disrupted                                                                                                                 Other languages
     on Google product surfaces primarily focuses      These coordinated IO campaigns either try to                                                                  Arabic

     on maintaining Russian domestic support for       impersonate legitimate user engagement or act                                                                  Bulgarian

     the war in Ukraine. The audience appears to be    as self-described news entities. In the first case,                                                            Chinese
     Russian speaking individuals, as content from     the Internet Research Agency (IRA) and a Russian                                                               English
     over 90% of the 1,956 instances we disabled for   consulting firm we track as KRYMSKYBRIDGE creat-                                                              French
     Russian-attributed IO activity were in Russian.   ed content on Google products such as YouTube,                                                                Georgian
                                                       including commenting and upvoting each other’s                                                               German
                                                       videos. In the second case, self-described news                                                            Turkish
                                                       entities affiliated with Russian intelligence services                                                    Ukrainian
                                                       such as ANNA News, News Front, and UKR Leaks,
                                                       published and promoted content.

                                                       Since the invasion the groups tracked by TAG
                                                       have become moderately more active. However,
                                                       the focus of the narratives of the IO campaigns
                                                       shifted. Instead of the previous focus on Russian
                                                       domestic issues, the focus has shifted prominently
                                                       to topics associated with Ukraine, either denigrat-
                                                       ing the Ukrainian government, or praising Russian
                                                       soldiers and actions in Ukraine.




34                                                                                                                                                                                       35

## Page 20

Threat Actor Deep Dive
                                                                                                                                          The Shorts are crafted for a Russian domestic        Shortly after Russia’s invasion of Ukraine, TAG
                                                                                                                                          audience, praising Russian soldiers in Ukraine and   identified several IRA-affiliated news sites like
                         internet research                                                                                                seeking to lift their morale. The vast majority of   newinform[.]com and slovodel[.]com hosting

                         agency (ira)                                                                                                     this content has garnered no views on YouTube.       ads to drive traffic to the videos. The campaign’s
                                                                                                                                                                                               timing was notable because the subject matter
                         and affiliates                                            Shoring up support                                     TAG also observed IRA-linked accounts publish
                                                                                                                                          coordinated narratives on Blogger and then
                                                                                                                                                                                               mirrored newly topical real world events in Ukraine
                                                                                                                                                                                               in a way that portrayed Russia positively. Google
                                                                                   in Russia for the war,                                 mirror the same content on Ukrainian blogging        terminated nine new IRA-linked accounts using
                         Attribution                                                                                                      platform, Hashtap. In some cases, multiple

                         The group is financed by Russian
                                                                                   praising Wagner Group
                         oligarch Yevgeny Prigozhin                                Best known for their information operations that
                                                                                   sought to sway public opinion during the 2016
                                                                                   US presidential election, the IRA has evolved

                         Overview                                                  significantly. Since the invasion of Ukraine, we
                                                                                   have seen the domestically focused cluster of
                         Focused on both domestic Russian
                                                                                   IRA-related activity shift from a range of domestic
                         and foreign audiences, the IRA is best
                                                                                   Russian political issues to focus almost exclusively
                         known for its involvement in election
                                                                                   on Ukraine and mobilization. Several campaigns
                         interference      during      the   2016     US
                                                                                   also promoted the business interests of Russian                                                                                                  Figure 10
                         elections. The group has focused on
                                                                                   oligarch Yevgeny Prigozhin, the financier of the                                                                                                 IRA placing an ad
                         narratives supportive of Russia and
                                                                                   IRA, and a propaganda film related to Ukraine.                                                                                                   on IRA-controlled
                         Prigozhin’s Wagner Group, and critical
                                                                                                                                                                                                                                    news sites to drive
                         of Ukraine and the West, as well as                       Russian domestic focused IO                                                                                                                      traffic to the videos
                         local    politicians.   Its    cross-border               Google regularly disrupts activity by IRA-linked
                         campaigns        leverage      local     media            accounts targeting Russian domestic audiences.
                         brands, NGOs and PR firms created                         These are often clusters of related accounts that
                         by Russian shell companies, and                           create YouTube channels, upload videos, and
                         freelancers to distance themselves                                                                               profiles published very similar or near-identical    Ads to advertise the film and 44 new IRA-linked
                                                                                   comment and upvote each other’s videos.
                         from     their    content.     Domestically                                                                      content. Narratives in the blogs focused on          YouTube channels hosting clips, the full-length film
                                                                                   The activity occurs during Russian work hours,
                         focused campaigns primarily leverage                                                                             Russian domestic affairs and stories smearing        and related comments. Some accounts claimed
                                                                                   with narratives focused on Russian domestic
                         YouTube and Blogger.                                                                                             anti-corruption activist Alexei Navalny and other    to be officially affiliated with the film, while others
                                                                                   issues and typically targeting political dissidents.
                                                                                                                                          opposition politicians.                              presented themselves as fan accounts.
                                                                                   Increasingly, Google disrupts Russian IO accounts
                                                                                   before they gain traction. More recently TAG has       Amplifying Prigozhin propaganda film                 This campaign highlights the dual purpose of
                                                                                   seen IRA-linked actors create YouTube Shorts.          on Ukraine                                           a number of IRA-linked efforts: they promote
                                                                                                                                          Prigozhin has funded several movies through          both Russia’s interests and Prigozhin’s business
                                                                                                                                          a partial ownership stake in the film company,       interests, which are tightly intertwined. In effect,
                                                                                                                                          Aurum LLC. These movies have high production         Prigozhin is using IO to promote his mercenary
                                                                                                                                          value and communicate narratives portraying          group, which itself is a vehicle for driving Russia’s
                                                                                                                                          Russia — especially Russian military and             foreign policy agenda in Ukraine and elsewhere.
                                                                                                                                          mercenaries — in a positive light.

                                                                                                                                          In 2021, they released “Солнцепёк” (“Sunlight”
                                                                 Figure 8 (left)
                                                                                                                                          or “Blazing Sun” in English), which takes place
                                   Russian video title reads, “Correctly says
                                                                                                                                          in eastern Ukraine and claims to be a story
                                      #Putin #special operation #we don’t
                                 leave our own #Ukraine #war#warUkraine                                                                   based on true events from 2014 of Russian
                                                            #denazification”                                                              mercenaries, connected to the paramilitary
                                                                                                                                          Wagner Group, protecting Russians in Ukraine

                                                                Figure 9 (right)
                                                                                                                                          against Ukrainian forces.

                             The video title reads, “PMC Wagner against
                                the Armed Forces of Ukraine” in Russian
 36                                                                                                                                                                                                                                                         37

## Page 21

Threat Actor Deep Dive
                                                                                                                        Disruptive and destructive attacks
                         krymskybridge                                                                                  combined with IO
                         Attribution
                         A Russian consulting firm that has                                                                                                                          Mandiant identified evidence connecting the
                         the Russian government as a client                                                                                                                          moderators of these groups to the Russian state,
                                                                                                                                                                                     including timeline analysis of intrusions and leaks
                                                                                                                                                                                     from Ukrainian organizations.
                                                                                                                         Hacktivists or Faketivists? Resurgent
                         Overview                                                                                       “hacktivists” conduct DDoS and leaks                         Mandiant has also identified limited links between
                         Focused    on   domestic    audiences,                                                                                                                      XakNet Team and the pro-Russia so-called
                         uses comment brigading to support                                                              The war has triggered a rise of hacktivism and the           “hacktivist” group KillNet, and we assess with
                         narratives supportive to Russia and                                                            use of hacktivist tactics, bringing a renewed and            moderate confidence that XakNet and KillNet
                         local Russian politics. Since March                                                            sustained prominence to such activity. Notably,              have directly coordinated some of their activity.
                         2022, the comments have shifted to                                                             this includes multiple groups suspected to be                However, we note that the two groups appear
                         include narratives critical of Ukraine.                                                        tied to Russian intelligence services, raising the           to conduct aligned (but separate) missions based
                                                                                                                        concern that these and others may be functioning             on the observed activity claimed by each of the
                                                                   Russian-language                                     as cutouts, a known Russian IO tactic.                       “hacktivist” groups. Public disputes between
                                                                                                                                                                                     the two groups suggest the groups actually may
                                                                   comment brigading                                    While most of the activity from these “hacktiv-              be separate entities.
                                                                                                                        ist” actors was in the form of DDoS attacks, they
                                                                   KRYMSKYBRIDGE accounted for the most                 also engaged in data leaks, including sharing                Formed shortly before the onset of the Russia-
                                                                   takedowns as part of Google’s efforts to disrupt     the personally identifiable information (PII) of             Ukraine war in late February 2022, KillNet is a self-
                                                                   Russian IO in 2022. Their usual modus operandi       Ukrainian military, government employees, and                proclaimed pro-Russia hacktivist collective that
                                                                   is bulk commenting on YouTube videos, usually        anyone who opposed the invasion of Ukraine,                  has claimed DDoS attacks and other compromises
                                                                   on Russian domestic politics. They mainly target     as well as data from numerous Ukrainian org­                 primarily against several European countries,
                                                                   the Russian domestic audience, and possibly          anizations that Russian government-backed                    NATO members, and more recently, the US.
                                                                   the Russian diaspora as their comments are           attackers compromised and wiped.                             Although aligned with Russian government
                                                                   always in Russian. Before the invasion of Ukraine,                                                                priorities, Mandiant has not yet uncovered direct
                                                                   they rarely strayed from their focus on Russian      Mandiant assesses with moderate confidence                   evidence linking KillNet to Russian intelligence.
                                                                   domestic issues. Since early March 2022,             that threat actors operating the Telegram
                                                                   however, they have shifted entirely to narratives    channels XakNet Team, Infoccentr, and
                                                                   related to Ukraine.                                  CyberArmyofRussia_Reborn are coordinating
                                                                                                                        their operations with GRU-sponsored
                                                                                                                        FROZENLAKE / APT28.




                                                                                                                                                                                                 Fronts leaked
                                                                                                                                                                                                data from wiper



                                                                                                                                                                                                                      16
                                                                                                                                                                                                 victims within

                                                                                                                         Suspected False Hacktivist Fronts                                     24 HOURS
                                                                                                                                                                                               after a destructive
                                                                                                                         Leaked Data Likely Stolen from                                         attack on at least
                                                                                                                                                                                               4 occasions
                                                                                                                                                                                                                     Identified
                                                                                                                                                                                                                        Data
                                                                                                                         APT28 Wiper Victims                                                                           Leaks
                                                                                                                                                                                               Technical artifact
                                                                                                                                                                       Wiper Incidents Since     from APT28
                                                                                                                                                                                                   intrusion
                                                                                                                                                                          February 2022           included in
                                                                                                                                                                                                 XakNet data
                                                                                                                                                                                                      leak




 38                                                                                                                                                                                                                                          39

## Page 22

Section 3
     Destructive malware attacks
                                                                                                                         Cybercrime
     crossover with IO

     During the war we have observed a pattern
     of concurrent disruptive attacks, espionage,
     and IO — likely the first instance of all three being
     conducted simultaneously by state actors
     in a conventional war.

     In a prominent example in March 2022, Mandiant
     observed wiper activity coinciding with an ac-
                                                                                                                         War has split the loyalties of
     tive IO campaign at the media outlet Ukraine 24
     (Ukrainian: Україна 24). On March 16, an informa-            Ukrainian President Zelensky delivering that same
                                                                                                                         financially motivated attackers
     tion operation targeting Ukraine promoted                    text. On the same day, Mandiant identified a wiper
     a fabricated message alleging Ukraine’s                      targeting a Ukrainian organization. The malware        Lines are blurring between financially motivated and government-
     surrender to Russia via the suspected compro-                was configured via a scheduled task to execute         backed attackers in Eastern Europe, with threat actors changing
     mise and defacement of the Ukraine 24 website                approximately three hours before Zelensky was          their targeting to align with regional geopolitical interests, and
     and news ticker in a Ukraine 24 TV broadcast                 scheduled to deliver a speech to the US Congress.      government-backed attackers adopting some tactics and services
     with a written message. The message was                                                                             associated with financially motivated actors.
     also delivered through an artificial intelligence            In May 2022, Mandiant observed a Ukrainian local
     (AI)-generated “deepfake” video impersonating                government organization, which was the target of
                                                                  a destructive wiper attack. In addition to the wiper
                                                                  attacks, the organization also suffered a data leak                           Cybercrime splits along political lines
                                                                  event during which documents from its network                                 The cybercriminal ecosystem has been disrupted with some groups declaring
                                                                  were released onto Telegram.                                                  political allegiances, others splitting on geopolitical lines, and prominent
                                                                                                                                                operators shutting down. The taboo against attacking Russia has softened.

                                                                                                                                                Rapid evolution of TTPs
                                                                                                                                                Ransomware actors increasingly specialize in one part of the attack chain and
                                                                                                                                                rapidly adopt novel TTPs. In some cases, the targets and tactics of financially
                                                                                                                                                motivated actors look more like those of government-backed attackers.

                                                                                                                                                Projections of ransomware retaliation largely unrealized
                                                                                                                                                We did not see an uptick in reported ransomware attacks against critical
                                                                                                                                                infrastructure in the US and NATO countries in 2022, as might have been
                                                                                                                                                expected after declarations early in the conflict and the prior wave of such
     Figure 11
                                                                                                                                                attacks in 2021.
     Screenshots from an artificial intelligence (AI)-generated
     “deepfake” video of Zelensky, stating that Ukraine would
     surrender to Russia




40                                                                                                                                                                                                                                41

## Page 23

For example, the stealer malware Raccoon sus-
                                                                                                                pended activity after its suspected developer fled


     … the ransomware ecosystem                                                                                 the Russian invasion of Ukraine, and is waiting
                                                                                                                to be extradited to the US for legal prosecution
                                                                                                                after his arrest in the Netherlands. At the time
                                                                                                                of the invasion, the prominent Conti ransomware

      is not immune from                                                                                        group splintered along political and geographical
                                                                                                                lines. Conti declared its support of Russia, and
                                                                                                                threatened to strike the critical infrastructure of


      geopolitical developments
                                                                                                                nations that took action against Russia. Rather than
                                                                                                                an increase in attacks on critical infrastructure,
                                                                                                                the announcement led to internal divisions within
                                                                                                                Conti, leaks of the group’s internal communications
                                                                                                                and source code, and the eventual shut down
                                                                                                                of the group.

                                                                                                                In a shift, there has been an increase in reported
                                                                                                                ransomware attacks in Russia. Before February
                                                                                                                2022, ransomware creators used techniques to           We did not see an uptick in reported ransomware
      Shifts in the                                                                                             avoid targeting the Commonwealth of Independent        attacks against critical infrastructure in the US

      ransomware                                                                                                States, including hard-coding country names and
                                                                                                                checking the system language. After the invasion,
                                                                                                                                                                       and NATO countries in response to the conflict
                                                                                                                                                                       in Ukraine, as might have been expected after the
      ecosystem                                                                                                 hacktivist group NB65 used leaked Conti source         declarations of allegiances and of hacktivism early
                                                                                                                code to target Russian organizations. NB65 claims      in the conflict. Developments over the last two
      Ransomware remains a profitable and competitive        Qakbot and Emotet crafting malicious documents     links to the Anonymous hacktivist collective, which    years may have made critical infrastructure in the
      underground market. Monetizing access to com-          using the same document builder service; and       conducted an “#OpRussia” campaign, including           West, especially in the US, a less favorable target.
      panies or networks is not a new concept, and initial   Bumblebee and BazarLoader embedding their          several hack-and-leak operations against Russian       One hypothesis is the US response after the 2021
      access brokers existed long before the uptick of       payload in ISO files sharing metadata and file     organizations such as the Russian Central Bank.        Colonial Pipeline attack and subsequent arrest in
      targeted ransomware. In recent years, the ecosys-      structure. These overlaps complicate and slow      In addition, a loose group of international and        Russia of members of the REvil ransomware gang
      tem has moved towards specialization, with each        definitive attribution.                            Ukrainian volunteers dubbed the Ukrainian IT Army      deterred financially motivated ransomware affili-
      participant in the chain focusing on one aspect                                                           have been collaborating with Ukraine's defense         ates in 2022.
      and interacting with others as business partners.      Ransomware continues to be lucrative, but          ministry to defend Ukraine and to target Russian
                                                             financially motivated threat actors are not        infrastructure and websites.                           A second hypothesis is that increased sanctions
      We now see faster experimentation with tech-           immune from geopolitical developments.                                                                    against Russia in the wake of the war have impact-
      niques such as new delivery channels and uncon-        While ransomware groups continue to be disrup-                                                            ed the willingness of Western organizations to pay
      ventional file formats to increase the success rate    tive, the ecosystem itself has been disrupted                                                             ransoms, which by one estimate has led to a 40%
      of ransomware campaigns. Increasingly, financial-      with some groups declaring political allegiances                                                          drop in profits for ransomware groups. Financially
      ly motivated actors borrow successful techniques       and prominent operators shutting down.                                                                    motivated threat actors will likely attempt to modify
      from other campaigns. Examples include the mal-                                                                                                                  their tooling or tactics to distance themselves from
      ware Zloader and IcedID leveraging malvertising;                                                                                                                 sanctions imposed on Russia, as they did after the
                                                                                                                                                                       2019 sanctions on Evil Corp.




42                                                                                                                                                                                                                             43

## Page 24

Figure 12

                                                                          uac - 0 0 9 8 phi s hing campaign s targeting ukraine

                                                           ta r g e t s                                                                        key

                                                                 6000
                                                                                                 June 19 – 21                                        Ukraine
                                                                                                 TAG disrupted a campaign with more                  Other
                                                                                                 than 10,000 spam emails impersonating
                                                                                                 the State Tax Service of Ukraine
                                                                 5000



     Overlap between
                                                                                      May 23
     financially motivated                                       4000
                                                                                      Fake Microsoft update campaign targeting
                                                                                      wide range of Ukrainian organizations
     and government-backed                                                            operating in the technology, retail and
                                                                                      government sectors

     threat actors
                                                                 3000




                                                                                May 19
     TAG also sees tactics closely associated with                              Phishing emails impersonating Starlink
                                                                 2000
     financially motivated threat actors being deployed                         and representatives of Elon Musk
     in campaigns with targets typically associated
     with government-backed attackers. In September
                                                                 1000
     2022, TAG reported on a threat actor whose activi-
     ties overlap with CERT-UA’s UAC-0098. UAC-0098
     is a threat actor that historically delivered the
                                                                     0
     IcedID banking trojan, leading to human-operated                     apr                                may                         jun           jul

     ransomware attacks. We assess some members                           2022
     of UAC-0098 are former Conti members repurpos-
     ing their techniques to target Ukraine.

     In early 2022, the attackers shifted their focus


                                                            Former Conti cyber crime
     to targeting Ukrainian organizations, the Ukrainian
     government, and European humanitarian and
     non-profit organizations. The group’s targeting
     wildly varied from European NGOs to less target-
     ed attacks on Ukrainian government entities,
     organizations and individuals. Rather uniquely, the    gang members targeted
     group demonstrates strong interest in breaching


                                                            Ukrainian public and private
     businesses operating in the hospitality industry
     of Ukraine, going as far as launching multiple
     distinct campaigns against the same hotel chains.



                                                            organizations and European
     This overlap of activity is likely to continue
     throughout the conflict. As recently as December
     2022, the Ukrainian CERT reported that a tool used
     by the Cuba ransomware access brokers, dubbed
     ROMCOM, was used to target users of the DELTA
     military system used by Ukraine’s military.            humanitarian and non-profit
                                                            organizations.
44                                                                                                                                                             45

## Page 25

Conclusion


     In this report, we outlined Russia’s
     multi-pronged effort to gain a decisive                                                                  At Google, we’ll continue to work
     wartime advantage in cyberspace                                                                          around the clock to protect the safety
     and use information operations to help                                                                   and security of online users and our
     shape public perception of the war.                                                                      platforms. We’ll also continue to support
                                                                                                              organizations before, during, and after
     We also discussed the war’s impact on criminal groups and the
     scale of cybercrime worldwide. Based on these observations,
     we point to several broader, forward looking assessments for
                                                                                                              security events. In addition, we’ll
     the security community for 2023:
                                                                                                              continue to track other threat actors
                                                                                                              worldwide to ensure they don’t take
                                         We assess with high confidence that Russian government-backed
                                         attackers will continue to conduct cyber attacks against Ukraine     advantage of the security community’s
                                         and NATO partners to further Russian strategic objectives.

                                         We assess with high confidence that Moscow will increase
                                                                                                              focus on the war.
                                         disruptive and destructive attacks in response to developments
                                         on the battlefield that fundamentally shift the balance — real
                                         or perceived — towards Ukraine (e.g., troop losses, new foreign
                                         commitments to provide political or military support, etc.). These
                                         attacks will primarily target Ukraine but increasingly expand
                                         to include NATO partners.

                                         We assess with moderate confidence that Russia will continue
                                         to increase the pace and scope of information operations to
                                         achieve the objectives described above, particularly as we
                                         approach key moments like international funding, military aid,
                                         domestic referendums, and more. What’s less clear is whether
                                         these activities will achieve the desired impact, or simply harden
                                         opposition against Russian aggression over time.




46                                                                                                                                                        47

## Page 26

This report includes extensive research from dozens of sources
and comes in print and digital versions. The digital version contains
links to relevant sources.

## Page 27


