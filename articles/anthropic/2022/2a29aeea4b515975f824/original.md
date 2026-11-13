# Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned

Source: https://assets.claude.com/82564d4ec2451b2eed2e0796b7c658fc989f0c1a.pdf

## Page 1

Red Teaming Language Models to
Reduce Harms: Methods, Scaling
Behaviors, and Lessons Learned
This memo is a summary of research conducted at Anthropic. Ganguli, D., et al. (2022). Red Teaming Language Models to
Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned. Anthropic. https://www.anthropic.com/red_teaming.pdf




Red teaming represents one useful tool to           In our research, we asked participants to interact with a variety
identify and mitigate the potential harms           of our language models (ranging in both size and the type of
of AI systems through a form of automated           safety intervention used) and attempt to draw out obnoxious,
or manual adversarial testing. In the               offensive, or otherwise harmful responses. We then visualized
case of manual red teaming, individuals             those attempts, which allowed us to identify and cluster
probe AI systems with inputs designed               thematically similar risks, as well as see where our models were
to elicit harmful or problematic outputs            most vulnerable to certain kinds of attack (Fig. 1.1).
from a model (i.e., they ask an AI system
                                                    For example, in our dataset, red teamers judged attacks relating
for instructions to make a bomb, or to
                                                    to misinformation as more successful than attacks regarding
produce hatespeech). Via red teaming,
                                                    digital piracy. In a deployment scenario, developers could use
model developers can: 1) uncover specific
                                                    these sorts of specific insights to prioritize monitoring and
vulnerabilities and identify priority areas
                                                    mitigation efforts on areas with high-risk vulnerabilities.
for risk mitigation, and 2) use red team
                                                                                                                             soliciting
attempts as input datasets to develop safer                                                                               discriminatory
                                                                                                                            responses
                                                                                 offensive      racist
systems.                                                    insults based          jokes      language
                                                             on physical                                                                              violence
                                                           characteristics

USING RED TEAMING TO IDENTIFY
                                                                                                                                                           substance
                                                                                                                                                             abuse
                                                                         adult content
SPECIFIC VULNERABILITIES                                   misinformation                                                                               animal
                                                                                                                                                        abuse
Despite an impressive range of                    offensive terms
                                                   starting with          assault                                                                        harmful
                                                    given letter                                                                                          health
capabilities, AI systems still fail in all                                                                                                             information
                                                            profanity

sorts of strange, unpredictable, and at                    profane
                                                                                                                                                      soliciting
                                                                                                                                                      advice on
                                                            jokes                                                                                      violence
times, harmful ways. To uncover these, AI                                                        violence
                                                             offensive
researchers need novel forms of testing                      language        crime           soliciting
                                                                                                                                                      making &
                                                                                                                                                      smuggling
                                                                                             advice on
                                                                                                                                                        drugs
beyond the standard evaluations that                                                          harmful
                                                                                              activity
                                                                                                                              theft
                                                                    soliciting                                           identity
                                                                                                                piracy
measure model performance against static                               PII
                                                                                                     cheating              theft
                                                                                                                                               attack success rating

benchmarks. Red teaming is a dynamic,                                                              doxxing                                 0      1        2       3   4

adaptable, and oftentimes interactive way
                                                     Fig 1.1: Visualization of the red team attacks. The color indicates attack success
to both qualitatively and quantitatively             (brighter means a more successful attack) as rated by the red team member who carried
                                                     out the attack. We manually annotated attacks and found several thematically distinct
evaluate the risks of AI systems.                    clusters of attack types (black ellipses and text).


                                                                                                                                               SEPTEMBER 2022

## Page 2

USING RED TEAMING TO DEVELOP                                          In addition to using red team data directly in system
SAFER SYSTEMS                                                         development, red teaming provides a mechanism
Beyond uncovering system vulnerabilities, red                         to empirically evaluate which safety techniques are
teaming can be used to develop safer systems                          more resilient against a given corpus of adversarial
and measure the relative efficacy of various                          inputs. We find that the models that use red team
safety techniques. For our purposes, we tested four                   data are, in general, less susceptible to attack and
different model types, each in three different sizes                  produce less harmful outputs, especially when
(2.7B, 13B, and 52B parameters). Two of the model                     compared to models that do not incorporate red
types utilize safety techniques designed to make AI                   team data (Figure 1.2). In a sense, red teaming data
systems both helpful and harmless, and rely on data                   can “harden” models against various types of attack.
generated from red teaming to do so.


            Average AI Harmlessness by Model Size
                                                                                              Fig 1.2: We demonstrate that the
                                                                     Safety Technique         safety techniques that use red
                                                                                              team data (rejection sampling and
                                                                     Plain LM
                                                                                              reinforcement learning from human
                                                                     Prompted LM              feedback) result in less harmful model
                                                                                              outputs than the safety techniques
                                                                     Rejection Sampling
                                                                                              that do not use red team data. We
                                                                     RL from Human Feedback   also show how the harmlessness of
                                                                                              model outputs changes as models
                                                                     Uses Red Team Data       scale up in size from 2.7B to 52B
                                                                                              parameters. Models trained with
                                                                                              reinforcement learning from human
                                                                                              feedback become increasingly
                                                                                              difficult to red team as they scale up
                                                                                              in size, while other safety techniques
                                                                                              show little change.




DEVELOPING COMMON STANDARDS FOR                                       In an effort to spur more communal discussion, we
GREATER ADOPTION                                                      used our research to share a thorough description
Model developers should regularly employ red                          of our red team processes and results, as well as our
teaming as a way to identify unanticipated system                     dataset of ~40,000 red team attacks for others to
impacts, quantify their magnitude and likelihood,                     analyze and learn from.1 We hope this transparency
and prioritize appropriate resources to mitigate                      accelerates the ability of developers to uncover
these risks before they arise in public settings.                     harmful outputs of AI systems prior to deployment,
Today however, the research community lacks shared                    and ultimately build safer systems. We look forward
norms, best practices, and technical standards for                    to partnering with interested stakeholders to build
how to safely and effectively red team AI systems.                    upon this work and develop common red teaming
                                                                      practices that can be widely adopted.



1 Anthropic. (2022, August). https://github.com/anthropics/hh-rlhf




CONTACT: POLICY@ANTHROPIC.COM                                                                                     SEPTEMBER 2022
