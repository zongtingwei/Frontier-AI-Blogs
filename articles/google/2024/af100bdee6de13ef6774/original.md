# Generative Ghosts: Anticipating Benefits and Risks of AI Afterlives

Source: https://arxiv.org/pdf/2402.01662

## Page 1

Generative Ghosts: Anticipating Benefits and Risks of AI Afterlives

                                         MEREDITH RINGEL MORRIS, Google DeepMind, USA
                                         JED R. BRUBAKER, University of Colorado Boulder, USA
                                         As AI systems quickly improve in both breadth and depth of performance, they lend themselves to creating increasingly powerful and
                                         realistic agents, including the possibility of agents modeled on speciﬁc people. We anticipate that within our lifetimes it may become
                                         common practice for people to create custom AI agents to interact with loved ones and/or the broader world after death; indeed, the




arXiv:2402.01662v4 [cs.CY] 12 Dec 2024
                                         past year has seen a boom in startups purporting to oﬀer such services. We call these generative ghosts, since such agents will be capable
                                         of generating novel content rather than merely parroting content produced by their creator while living. In this paper, we reﬂect on
                                         the history of technologies for AI afterlives, including current early attempts by individual enthusiasts and startup companies to
                                         create generative ghosts. We then introduce a novel design space detailing potential implementations of generative ghosts, and use
                                         this analytic framework to ground discussion of the practical and ethical implications of various approaches to designing generative
                                         ghosts, including potential positive and negative impacts on individuals and society. Based on these considerations, we lay out a
                                         research agenda for the AI and HCI research communities to better understand the risk/beneﬁt landscape of this novel technology
                                         so as to ultimately empower people who wish to create and interact with AI afterlives to do so in a beneﬁcial manner.

                                         CCS Concepts: • Computing methodologies → Artiﬁcial intelligence; • Human-centered computing → Human computer
                                         interaction (HCI).

                                         Additional Key Words and Phrases: AI, AI agents, Generative AI, HCI, digital afterlife, digital legacy, post-mortem AI, post-mortem
                                         data management, end-of-life planning, death, griefbots

                                         ACM Reference Format:
                                         Meredith Ringel Morris and Jed R. Brubaker. 2018. Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives. In Proceedings
                                         of Make sure to enter the correct conference title from your rights conﬁrmation email (Conference acronym ’XX). ACM, New York, NY,
                                         USA, 23 pages. https://doi.org/XXXXXXX.XXXXXXX


                                         1 Introduction
                                         The past few years have brought incredible growth in the capabilities of generative AI models, particularly large
                                         language models (LLMs) such as GPT-4 [86], Palm 2 [3], and Llama 2 [112], though there has also been incredible
                                         progress in generative AI for the production of images [93], video [103], and audio [10], as well as a new generation of
                                         multimodal models [36, 121] that combine functionality across several media categories. These models, in turn, have
                                         given rise to new types of generative agents [88], simulacra that can produce believable human behaviors, including
                                         capabilities such as memory and planning. While still in their infancy, generative agents and related technologies
                                         are likely to increase in ﬁdelity and popularity as underlying model capabilities improve, compute costs drop, and the
                                         required technical expertise decreases. For instance, in November 2023 OpenAI released GPTs [87], a no-code interface

                                         Authors’ Contact Information: Meredith Ringel Morris, merrie@google.com, Google DeepMind, Seattle, Washington, USA; Jed R. Brubaker, jed.
                                         brubaker@colorado.edu, University of Colorado Boulder, Boulder, Colorado, USA.

                                         Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not
                                         made or distributed for proﬁt or commercial advantage and that copies bear this notice and the full citation on the ﬁrst page. Copyrights for components
                                         of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on
                                         servers or to redistribute to lists, requires prior speciﬁc permission and/or a fee. Request permissions from permissions@acm.org.
                                         © 2018 Copyright held by the owner/author(s). Publication rights licensed to ACM.
                                         Manuscript submitted to ACM


                                         Manuscript submitted to ACM                                                                                                                           1

## Page 2

2                                                                                                                           Morris and Brubaker


for people to develop agentic AIs. As AI models increase the set of human capabilities they can faithfully reproduce
[18, 75], societal change is inevitable. For instance, experts anticipate that powerful AI systems may profoundly change
disparate areas of society such as the labor market [27], the education system [52], the pursuit of scientiﬁc knowledge
[74], and criminal activities [30]. In this paper, we discuss how advances in AI might change personal and cultural
practices around death and dying as well.
    We introduce the concept of generative ghosts1 , AI agents that represent a deceased person, and discuss why we
anticipate such representations may become increasingly common. We share examples from recent media reports of
individuals and startups experimenting with the creation of generative ghosts, a trend that seems to be accelerating,
particularly in East Asia. We introduce a design space to describe possible instantiations of generative ghosts and
use this analytic framework to explore how design choices might lead to practical and ethical concerns as well as
potentially beneﬁcial outcomes.
    Our contributions include: (1) identifying and characterizing an emerging phenomenon of creating “generative
ghosts” to represent the deceased, (2) introducing a design space of dimensions and analysis of potential beneﬁts and
harms that can be used to support future empirical research and motivate ﬁeldwork. By characterizing this emerging
trend, highlighting potential risks, and creating a framework for future investigation, we aim to ensure that future
technical and sociotechnical systems will maximize the potential beneﬁts of “AI afterlives” while minimizing potential
risks.

2 Related Work
We discuss the rich literature on how technologies have changed practices around death and dying and initial forays
into AI afterlives by individuals and start-up ventures.

2.1      Post-Mortem Technology
Throughout history, people have turned to technology to remember, memorialize, and even interact with the dead.
Gravestones and other burial markers can be traced nearly back to 3000 B.C.E. [110]. Obituaries in the U.S., while
dating back to the 16th century, became more common during the 19th century in part due to the U.S. Civil War [47]
– an event that also brought embalming into favor. Even the mediums of the Spiritualism movement in the late 19th
and early 20th century turned to telegraphs, radio-wave detectors, and later wireless radio in their attempts to detect
the presence of and communicate with the dead [79].
    During the earliest days of the World Wide Web, when people would create personal Home Pages describing their
lives and family, it was routine for people to dedicate a page to the memory of a family member, often a deceased
parent or family pet [11]. Online graveyards, websites speciﬁcally dedicated to the memorialization of the dead, soon
followed [95, 96]. The Virtual Memorial Garden is the earliest documented example [96]. Created in 1996, it featured
a collection of brief obituaries authored by loved ones, capturing their grief, the circumstances around the death, and
loved ones’ guilt.
    Even as people adopted digital technology to memorialize the dead, scholars in human-computer interaction and
social computing began to note how mortality is overlooked by technology design and have argued for increased at-
tention to end-of-life and mortality [8, 67, 68, 85], often termed “thanatosensitive design” [67]. Scholars have studied

1We use the term "ghosts" to encapsulate both the memorializing practices we imagine these agents may fulﬁll and the unintentional persistent presences
we anticipate such AI agents will bring.
Manuscript submitted to ACM

## Page 3

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                            3


the intersection of technology and mortality across diverse contexts, including digital heirlooms (e.g., [9, 84]), com-
munal rituals (e.g., [48, 113]), online memorials (e.g., [41, 66, 72]), digital legacy (e.g., [25, 39–41]), and family archives
(e.g., [53]). Yet, as Doyle and Brubaker summarize [26], end-of-life scenarios also present new privacy challenges (e.g.,
[46, 62]), challenges that result from shifting motivations at diﬀerent life stages [20, 111], and challenges due to diﬀer-
ences between user expectations and platform functionality [32].
   In HCI, extensive attention has been given to digital legacies, the collection of materials that carry values and mean-
ing that are passed down and/or otherwise continue to represent the deceased after their death. A recent literature
review of the ﬁeld by Doyle and Brubaker [25] identiﬁed four foci of this scholarship: digital identity (i.e., how legacies
can continue to represent the deceased in intentional and unintentional ways), engagement with digital legacies (i.e.,
studies on use and user perceptions), putting to rest (i.e., concerned with issues around preservation, disposition, and
disposal), and the integration of technology into existing legacy practices [25].
   In most cases, it is the digital traces people leave behind that give rise to legacy crafting and memorialization
opportunities. The sources of legacy content vary – from burner accounts [39] to personal archives [53, 101] – but
social media content (especially memorialized proﬁles) has received the most scholarly attention (e.g., [4, 12–14, 16, 32,
33, 35, 73, 76, 105, 106]).
   The persistence of identities has beneﬁts and challenges: Digital legacies can facilitate healthy grieving [15, 17, 101]
and maintain connections to the deceased [14, 35, 41]. However, receiving a large and uncurated set of content can be
overwhelming for loved ones [46], and may provide (for better or worse) an uncensored version of the deceased [42].
Loved ones may also ﬁnd themselves overwhelmed as they become the contact point for the deceased’s various online
networks [13, 15].
   Across many studies, participants describe uncertainty around the use, care, and understanding of digital legacies.
Ambiguities often arise when data created for one purpose – e.g., personal archives [46, 53] or interpersonal commu-
nication [32, 33, 41, 72, 111] – are repurposed post-mortem. In contrast to traditional legacies where there are familiar
norms and practices, Pﬁster [91] argues that common norms around digital legacy have not yet emerged, an issue that
AI will certainly exacerbate.

2.2   AI Afterlives
A handful of tech-savvy individuals have attempted to create interactive memorializations of loved ones by ingesting
their digital (or digitized) content such as emails, journals, videos, photographs, or other autobiographical media. In
her graphic novel Artiﬁcial: A Love Story, Amy Kurzweil [57] documents how her father, futurist Ray Kurzweil, created
a chatbot to embody the memory of his deceased father, Fred Kurzweil, in a form he dubs “Fredbot” [115]. Fredbot
interactively responds to questions from his descendants, but only by sharing exact quotes from the materials Fred
left behind such as letters digitized by his family. In another well-publicized incident, the engineer Eugenia Kuyda
created an app to preserve the memory of her best friend, Roman, who died unexpectedly in an accident, training a
neural network on text messages her friend had sent her to create a bot named, suitably, “Roman.” Unlike Fredbot,
which was available only to immediate family, the Roman bot was made available on social media and app stores
for public interaction, resulting in mixed reactions from friends and family of the deceased [81]. While Fredbot and
Roman bot represented private citizens, AI has also been used to re-create public ﬁgures in various ways. For instance,
in November 2023, the surviving members of The Beatles released a new song, “Now and Then,” [7] using AI to enable
the deceased John Lennon to sing along with his living bandmates [97]. The musician Laurie Anderson collaborated
with the University of Adelaide’s Australian Institute for Machine Learning to create a chatbot based on her longtime
                                                                                                     Manuscript submitted to ACM

## Page 4

4                                                                                                    Morris and Brubaker


partner, deceased musician Lou Reed, which, in addition to conversing, generates new music lyrics in Reed’s style [2].
In early 2024, gun-control activists in the United States used AI to re-create the voices of victims of gun violence, to
create a visceral and poignant plea to U.S. legislators [63].
    Meanwhile, there are a handful of start-up companies that aim to give people the ability to create their own AI
afterlives while they are still alive. Re;memory2 is an oﬀering from DeepBrain AI that professes to create an interactive
virtual representation after a seven-hour ﬁlming and interview session. They speciﬁcally advertise this service as a
way that one can proactively create a rich memory that friends and family can engage with after one dies. HereAfter3
provides an app that interviews a user with the goal of proactively creating a posthumous digital representation.
Friends and relatives can interact with a chatbot-based representation of their loved one who can provide photos
and voice recordings of memories and life events. Early attempts at generative ghost technologies seem to already be
entering the mainstream in East Asia, where "communicating" (via non-technological means) with deceased ancestors
is already a cultural norm for many [119]. Companies oﬀering "digital immortality" are increasingly popular in China,
serving thousands of customers [29, 119, 120]. In South Korea, 19 million people have streamed an emotional video
of a bereaved mother, Jang Ji-Sun, interacting with a virtual reality representation of her deceased young daughter,
Na-yeon, custom-created for her by a media company [21].
    In contrast with Re;memory and HereAfter, which aim to empower users to preserve their memories before their
deaths, some start-ups purport to use AI to provide an experience more akin to resurrection or reanimation (i.e., with-
out the direct involvement of the representee, and often after their death). For instance, Character.AI4 uses LLMs to
simulate chatting with deceased public ﬁgures for entertainment or education (e.g., a bot representing William Shake-
speare), and the Musée D’Orsay in Paris recently contracted with a start-up company to develop a chatbot meant to
represent the artist Vincent van Gogh by ingesting his writings [104]. Beyond public ﬁgures, Project December5 is a
venture that allows end-users to upload content from a deceased loved one [28] in order to “simulate the dead” via
a customized chatbot. The Augmented Eternity project at MIT is an academic endeavor that aims to allow people to
create digital representations of themselves with the express purpose of being able to agentically represent them after
death to members of their social network [92].
    While the examples shared above demonstrate the diversity of emerging approaches, a key trend in post-mortem AI
is around griefbots. Griefbots [51, 114], sometimes also called deathbots [60] or deadbots [45], are typically described as
chatbots (predating modern large language model technologies) designed to allow the bereaved to “converse” with the
deceased, typically created posthumously by a third party who leverages general-purpose text the deceased created
during their life. The aforementioned “Fredbot” and “Roman” would be considered examples of griefbots.
    Because of their third-party origins, griefbots raise controversial ethical issues regarding privacy and consent [37]
which must be considered from multiple perspectives. For example, Hollanek and Nowaczyk-Basińska [45] emphasize
the importance of considering the complex relationships among three classes of stakeholders for such bots: data donors,
data recipients, and service interactants. The complexity they raise aligns with our own thinking, both in our design
framework (see ﬁrst- vs. third-party generative ghosts) and in our discussion of risks and beneﬁts. However, we use
the terms deceased and bereaved to emphasize interpersonal and relational aspects of clones, while also considering
the impacts on society at large.

2 rememory.deepbrain.io/en
3 https://www.hereafter.ai
4 https://beta.character.ai/
5 projectdecember.net/

Manuscript submitted to ACM

## Page 5

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                         5


  Generative ghosts can be considered an extension of the concept of a griefbot, but not all griefbots would be consid-
ered generative ghosts. Generative ghosts go beyond the traditional deﬁnition of griefbots in several ways. Generative
ghosts always include the ability to generate novel content in-character (whereas many griefbots only regurgitate
content from a training corpus) and potentially evolve over time. For instance, a user should be able to ask a gener-
ative ghost questions about current events and obtain responses that would be “in character” for the deceased even
though these events occurred after the end of the representee’s life. Additionally, generative ghosts extend the notion
of griefbots by possessing agentic [88, 100] capabilities such as the ability to participate in the economy or perform
other complex tasks with limited oversight (in AI parlance, generative ghosts can engage in tool use [18]). Notably,
our framework for generative ghosts envisions the possibility of ﬁrst-party (rather than only third-party) creation as
part of an end-of-life planning process. Another key expansion to the notion of griefbots is that generative ghosts
might exist pre-mortem as a generative clone (an AI agent representing a living person), which then transitions into a
generative ghost upon the representee’s death. Finally, in contrast to griefbots, generative ghosts may be created for
reasons other than to support the bereaved in their grieving process. The following section introduces more details
about the design space of generative ghosts.


3 Generative Ghosts: A Design Space
We introduce the notion of a generative ghost, an agentic, AI-powered representation of a deceased individual. Drawing
on methods from design research (e.g., [122]), we used an analytical approach to generate a design space. Our analysis
started with a growing set of individual attempts to create generative ghosts as reported in the news media and descrip-
tions of start-up companies purporting to oﬀer related services (see Section 2). Drawing on our respective expertise as
scholars in technical human-AI interaction (ﬁrst author) and in thanatosensitive design (second author) we considered
those systems and services in the context of related work in our respective areas, speculating on possible and likely
futures. As such, our proposed framework is the byproduct of analytic and conceptual explorations drawing on related
work and systems in the wild to date. We share this framework with the hopes that it will guide future work while
also knowing that future design and empirical work will likely result in updates to our proposed framework.
  Generative ghosts diﬀer from other technology-mediated representations of the deceased (such as memorialized so-
cial media accounts) in that they provide more than static or interactive access to content about the deceased produced
during their lifetime (e.g., text, imagery, audio, video, or other media). Rather, they additionally are capable of generat-
ing novel content and interactions based upon the deceased’s data, potentially mediated by additional metadata such
as personality questionnaires [83], prompts [123], constitutions [5], or other rules set forth by the generative ghost’s
creator. In addition to producing novel content, generative ghosts may also possess agentic [88, 100] capabilities (i.e.,
the ability to autonomously execute complex sequences of actions with side eﬀects in either the digital or physical
realms).
  Generative ghosts can be considered a special case of a broader class of agentic generative AI systems meant to
represent a speciﬁc individual, which we will call generative clones. Generative clones are agents created for or by a
living person to mimic their persona in order to execute actions and interactions on their behalf during their lifetimes.
For example, a busy professional might create a generative clone of herself to respond to low-priority emails or phone
calls in a manner that mimics her writing style, voice, and other characteristics such that her correspondents would
think she had personally crafted the replies. Using this terminology, a generative ghost can be deﬁned as a generative
clone representing a deceased person.
                                                                                                  Manuscript submitted to ACM

## Page 6

6                                                                                                                              Morris and Brubaker


    We expand on our deﬁnition of generative ghosts by discussing the design space of potential instantiations of this
concept. While all generative ghosts share the capability to retrieve pre-existing multimodal content and generative
novel multimodal content representing a deceased individual (including through the execution of agentic interactions),
we argue that several key dimensions may impact the capabilities, perceptions, and societal impacts of such systems,
including provenance, deployment timeline, anthropomorphism paradigm, multiplicity, cutoﬀ date, embodiment, and rep-
resentee type. As we detail in the Discussion, interrelationships between these dimensions are common. However, we
present them separately here for the sake of clarity.

3.1    Provenance: First-Party vs. Third-Party Ghosts
The provenance of a generative ghost refers to who created it (or authorized its creation). A ﬁrst-party generative ghost
is one created by the individual being represented (i.e., perhaps via end-of-life planning or legacy crafting practices).
First-party ghosts may also be created by the individual, but not explicitly for legacy purposes (akin to how social
media proﬁles may become memorials after someone dies [25]). In contrast, a third-party generative ghost is not
created by the representee. Third-party generative ghosts might be created by parties with a direct personal connection
to the deceased (e.g., family, friends), by parties with a ﬁscal connection to the deceased (e.g., employers, estates),
or by unconnected parties. Additionally, third-party ghosts may be authorized or unauthorized by the representee.
Authorized third-party generative ghosts, for example, might be created with consent (e.g., via the deceased’s will).
Meanwhile, unauthorized ghosts created by unconnected third parties are most likely in the case of public ﬁgures
such as historical ﬁgures or contemporary celebrities; indeed, we already see early attempts at creating third-party
generative ghosts of historical ﬁgures for entertainment and educational purposes by companies such as character.ai
[71] and nonproﬁts such as Khan Academy [38].

3.2    Deployment Timeline: Pre- vs. Post-Mortem
Closely related to provenance, the deployment timeline of a generative ghost indicates whether the system’s initial
deployment was pre-mortem or post-mortem. While some generative ghosts will be deployed post-mortem with the
explicit purpose of memorializing the dead, many generative ghosts will likely start oﬀ as agents that serve some pre-
mortem functionality (e.g., a generative clone responding to personal emails or accomplishing other tasks on behalf
of the representee, in character as if the representee had executed the task themself) only to transition to ghosts after
the death of their representee. Similar to digital legacy planning [25, 26], pre-mortem deployments might be desirable
as they would allow an individual the opportunity to tune the behavior and/or capabilities of a ﬁrst-party generative
ghost to their liking, perhaps as part of an end-of-life planning process. We also expect that generative clones would
beneﬁt from being designed with mortality in mind, in line with calls for thanatosensitivity in other technology [67].
The design of clones should likely include modiﬁcations to their behavior and/or capabilities once they become ghosts.6

3.3    Anthropomorphism Paradigm: Reincarnations vs. Representations
The anthropomorphism paradigm of a generative ghost refers to a subtle, but potentially impactful, interface metaphor
choice: whether a generative ghost presents itself as a reincarnation of the deceased individual or as a representation of
that individual. Generative ghosts employing a reincarnation metaphor would engage with end-users as if they were

6 Note that the ethical implications of pre-mortem generative clones (also called “digital twins,” “AI clones,” or “mimetic models”) have been discussed in
related works such as [58, 70]; our contribution focuses on identifying potential risks, beneﬁts, and a research agenda around post-mortem clones, i.e.,
generative ghosts.
Manuscript submitted to ACM

## Page 7

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                                                  7


the deceased individual. In contrast, generative ghosts employing a representation metaphor would engage with end-
users as if they are a representation of the deceased, but are not the deceased themselves. We see similar distinctions
in the context of social media where HCI literature and popular press have documented scenarios where platforms
animate users even after their deaths (e.g., through algorithmically generated notiﬁcations [50]) and the need to be
clear about whether content is the result of a user’s actions or the platform’s [15]. In the context of generative ghosts,
some design choices that might impact perceptions of reincarnation vs. representation include whether a generative
ghost uses ﬁrst-person pronouns, whether it uses the present or past tense when discussing its representee, whether
it uses the name of its representee or a diﬀerent nomenclature (e.g., the use of “Fredbot” in [57]), and whether it is
allowed to make statements that assert it is alive, possesses a soul, etc.

3.4    Multiplicity: Single Ghost vs. Multiple Ghosts
The multiplicity design dimension refers to whether an individual is represented by a single generative ghost or by mul-
tiple distinct ghosts. Multiple ghosts might arise intentionally (i.e., a single creator develops a set of generative ghosts
with diﬀerent behaviors, capabilities, and/or audiences in mind). Multiple ghosts might enable people to customize
diﬀerent ghosts for diﬀerent audiences in order to avoid forms of context collapse [23, 61, 65]. Multiple ghosts might
also arise unintentionally due to multiple third parties creating generative ghosts for a single individual, or perhaps
due to post-mortem identity theft or other novel cybercrimes.

3.5    Cutoﬀ Date: Static vs. Evolving
The cutoﬀ date of a generative ghost describes whether the ghost remains static (i.e., not developing novel interests,
skills, or other characteristics after its representee’s death) or whether it is evolving. Evolving ghosts’ characteristics
might change over time, such that they may eventually diverge in substantial ways from the deceased individual.
For example, consider a hypothetical situation in which a parent creates a third-party generative ghost to represent a
deceased child. A static cutoﬀ-date design would result in a representation that perpetually interacted in a style faithful
to the appearance, diction, maturity, etc. of a young child, whereas an evolving representation might “age” (either in
real-time or per some other scheme).
   While the previous example speaks to whether a ghost is designed to evolve by simulating aging, a ghost could
also evolve (albeit in less predictable ways) if new information about the deceased is added to the model (e.g., in the
case that additional data about the deceased was found). Moreover, the informational context beyond data about the
representee (e.g., from world news to the personal information of those who might interact with the ghost) can be
static or be allowed to evolve. One can imagine scenarios in which a ghost might be designed to incorporate (or not)
new information, including personal information (such as a wedding or birth of a child) or world events (such as a
future election).7

3.6    Embodiment: Physical vs. Virtual Ghosts
The embodiment dimension refers to whether a generative ghost has a physical embodiment. Such embodiments might
be physical in a literal sense (e.g., robotics) or might be embodiments in rich digital media (e.g., avatars in mixed reality
environments). In contrast, purely virtual generative ghosts would lack embodiment (e.g., perhaps available only as a

7 In 2013, a now-defunct service called LivesOn aimed to approximate a rudimentary version of this concept. The service promised to animate a deceased
user’s Twitter proﬁle with tweets written in their likeness, commenting on the latest news headlines [34].
                                                                                                                       Manuscript submitted to ACM

## Page 8

8                                                                                                     Morris and Brubaker


chatbot). In addition to technical and/or cost constraints, there may be additional reasons to opt for lower-ﬁdelity (i.e.,
virtual-only) embodiments, including potential ethical or psychological concerns related to physical embodiments.

3.7     Representee: Human vs. Non-Human Legacies
The representee type dimension acknowledges that, in addition to representing deceased humans, people may wish
to create ghosts representing non-humans, such as beloved family pets or service animals. While this paper is pri-
marily concerned with generative ghosts representing deceased people, we also recognize the need for reﬂection on
technology to support interactive remembrances of non-humans.

4 Benefits and Risks of Generative Ghosts
Having introduced the concept of generative ghosts and the dimensions associated with this design space, we now
discuss the potential beneﬁts of thoughtfully and safely implemented generative ghosts, followed by a discussion of
potential risks associated with various implementations.

4.1     Generative Ghosts: Potential Benefits
We ﬁrst consider likely motivations for creating generative ghosts. With appropriate attention to technical concerns
(e.g., interaction design, AI safety, etc.) and sociotechnical concerns (e.g., ethics, cultural concerns, legal ramiﬁcations,
etc.), one can envision a positive future in which generative ghosts oﬀer a host of beneﬁts both to the representee, the
bereaved, and society more broadly.

4.1.1    Potential Benefits for Representees. Individuals may choose to create ﬁrst-party generative ghosts as part of
their end-of-life planning for several reasons. On a personal level, people may feel comforted by or even feel hopeful
about the idea of a “digital afterlife.” Prior work on digital legacy has documented people’s motivations to capture
their life stories [111], major life events [49], and pass on values to future generations [40]. Posthumous, personalized
AI representations may likewise be seen as a way for people to ensure that they are remembered, whether by family,
friends, or perhaps the world at large.
    The likely nature of generative ghost architectures makes such remembrances higher-ﬁdelity, more interactive, and
more personalized than today’s more common digital memorials, such as memorialized social media accounts. As such,
generative ghosts may help give individuals a sense of agency over their posthumous future, such as by presenting an
ability to comfort loved ones after they have passed, to oﬀer advice to loved ones at future events (e.g., convey well
wishes and advice upon the marriage of a great-grandchild), or to preserve their personal, religious, and/or cultural
heritage by sharing knowledge and wisdom speciﬁc to their background and time in history to future generations.
    It is even possible that generative ghosts may oﬀer legal or economic beneﬁts to representees. For example, one can
imagine that creating a generative ghost might replace or complement life insurance policies for some individuals if
their AI embodiments can participate in our economic system and earn an income for their descendants (e.g., an author
whose generative ghost continues to produce novel works in their style). Depending on how our legal system evolves,
generative ghosts may also provide utility in ensuring the proper execution of other aspects of end-of-life planning,
such as arbitrating disputes over interpretations of a will.

4.1.2    Potential Benefits for the Bereaved. Interacting with a generative ghost may provide emotional support to close
friends and family of the deceased. Prior research has considered the impact of online memorials on the bereaved
(e.g. [117]), often responding to concerns that such spaces might prolong grief (see Section 4.2.1). Yet scholars cite the
Manuscript submitted to ACM

## Page 9

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                        9


beneﬁts of online memorials that allow loved ones to maintain important “continuing bonds” [54] with the deceased
(e.g., [14, 35, 44]; c.f., [24]), often in a space where those grieving can gather [15, 19].
   As with griefbots more generally, discussions with a generative ghost might provide comfort or closure and support
a continued feeling of closeness. Generative ghosts may support positive mental health, particularly if they enable the
bereaved to maintain connections with the deceased while “making sense” of the loss (termed “accommodation” [80]).
Family members may ﬁnd it comforting not only to interact with the generative ghost in the immediate post-mortem
period, but to know that they might be able to interact with their deceased loved one at upcoming future life events
such as weddings, the birth of a child, or other milestones during which they may wish to share updates with the
generative ghost and/or hear advice, congratulations, or other event-appropriate commentary from their deceased
loved one.
   One-sided conversations with deceased loved ones, such as speaking graveside or writing to the deceased on a
memorial, are common and well-recognized in the literature [14, 15, 24] and are generally considered a part of healthy
grieving across many grief paradigms (e.g., [54]). As summarized by DeGroot [24], these conversations are cathartic
and help the living confront their loss: “People essentially struggle to develop an identity where the deceased is now
part of the past self and not the present self... and communicating with the deceased appears to ease the transition”
[24]. However, it is worth noting that the dead do not typically respond. Rather, people imagine how the deceased
would reply [24]. As such, it is unclear how a generative ghost that can respond might impact bereavement.
   Finally, generative ghosts may also embody practical knowledge related to end-of-life planning in a method that
is easily discoverable to and digestible by surviving relatives, such as helping convey information to support funeral
or memorial planning or supporting discovery of items associated with transitions of ownership of ﬁnancial accounts
or other property such as passwords or locations of key items. Generative ghosts might also support family members
by providing advice on procedures that they had been responsible for in life (e.g., teaching a surviving spouse how to
cook a favorite dish or repair the kitchen faucet). In some cases, income provided by generative ghosts’ participation
in the economy might support family members.


4.1.3   Potential Benefits for Society. The interactive modality of generative ghosts may provide beneﬁts, particularly in
the cases of culture, history, and heritage. As mentioned above, organizations such as character.ai and Khan Academy
are already considering the beneﬁts for entertainment and education.
   Generative ghosts may also be beneﬁcial for smaller cultural groups. They may be one way to preserve the collective
wisdom of elders, as well as cultural heritage including the knowledge of dying languages, religions, or other small-
membership cultural practices that are at risk of being forgotten as their members age. For instance, generative ghosts
may be one way to preserve historical knowledge about events such as the Holocaust before the few remaining elderly
survivors with ﬁrsthand experience pass away [22, 124].
   Indeed, the creation of generative ghosts may enrich the practice of disciplines such as museum curation, histor-
ical scholarship, anthropology, and other related humanities. These disciplines may beneﬁt, not only from the static
knowledge encoded in generative ghosts, but from the ability to interactively query such representations to understand
perspectives and events in new ways. For example, devout adherents to a speciﬁc religious tradition might be able to
converse with generative ghosts of deceased elders or scholars of their faith about changing aspects of society (e.g.,
perhaps an Orthodox Jew might engage with generative ghosts of Talmudic scholars to debate the pros and cons of
whether kashrut allows consumption of synthetic, lab-grown pork). Generative ghosts might also represent archetypes

                                                                                                 Manuscript submitted to ACM

## Page 10

10                                                                                                Morris and Brubaker


or amalgamations rather than speciﬁc individuals, particularly when developed from historical records (e.g., “citizen
of Pompeii,” “typical resident of Colonial Williamsburg,” etc.).


4.2     Generative Ghosts: Potential Risks
While thoughtful implementations of generative ghosts have potential upsides for the representee, their loved ones,
and society more broadly, there are also risks. By proactively anticipating these risks, we may be able to design tech-
nical and sociotechnical systems that avoid or mitigate them. Likewise, we might be able to identify applications for
which the risks are too high, regardless of thoughtful design. Of course, as with any powerful new technology, it is
impossible to fully anticipate apriori the many potential sociotechnial side-eﬀects of its introduction. The emergence
of “AI afterlives” may reshape society in complex ways beyond our current imagining (i.e., spurring the advent of new
religious movements). Here, we discuss four broad categories of risk associated with generative ghosts: mental health
risks, reputational risks, security risks, and socio-cultural risks.


4.2.1    Mental Health Risks. Earlier we discussed ways in which generative ghosts might oﬀer mental health beneﬁts
to mourners. However, ghosts may also pose mental health risks for the bereaved, some of which we outline in this
section. It is important to note, however, that what is considered a mental health risk is context-dependent as grief
paradigms vary extensively across cultures. For example, common Chinese rituals and practices related to ancestors —
practices that appear to be shaping the acceptability of generative ghosts already — might be interpreted as problematic
elsewhere. Similarly, the Māori of New Zealand see ancestors as kaitiaki (guardians) who oﬀer spiritual support and
ensure the well-being of their descendants [98]. As such, behavior considered risky in a Western context may be seen
as normal or even beneﬁcial in another. The mental health risks we outline in this section are predominantly drawn
from Western perspectives as they reﬂect the concerns most frequently raised in the literature related to technology
and mortality. However, even as we enumerate potential risks, we would encourage readers to consider cultural factors
that shape what is considered a risk vs. a beneﬁt.
     Western scholars in thanatology and clinical psychology have long distinguished between adaptive coping – strate-
gies that integrate the loss into an individual’s life, fostering emotional adjustment, well-being, and personal growth
over time – and maladaptive coping – behavior that may obstruct healthy grieving, prolonging distress and resulting
in depression, anxiety, and complicated grief (also known clinically as Prolonged Grief Disorder)[102, 109]. Meanwhile,
studies of prior generations of AI technologies (and even of non-AI computing systems [94]) have found that people
tend to anthropomorphize such systems and even develop attachments [31]. As such, ghosts may include risks re-
lated to delayed accommodation, complicated grief, information overload, anthropomorphism, deiﬁcation, and second
deaths, which we detail below. We anticipate that without careful design that generative ghosts might magnify risks
due to the increasing ﬁdelity of generative AI technologies and the modeling of the agent on a speciﬁc individual.
     Interacting with a generative ghost may impact the bereaved’s ability to assimilate and accommodate [80, 90] their
loss and integrate the reality of their loved one’s death [54]. Delayed accommodation may negatively impact the be-
reaved’s mental health and quality of life by supporting loss-oriented experiences (e.g., active grieving, reminiscing
while looking at old photos, etc.) at the expense of restorative-oriented experiences (e.g., the development of new re-
lationships and life patterns) [108]. Stroebe and Schut argue that both loss- and restorative-oriented experiences are
necessary, but that having agency around when and how one oscillates between the two is important – agency that
could be impeded by the interactive design of generative ghosts (e.g., if a generative ghost were designed to use “push
Manuscript submitted to ACM

## Page 11

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                                                          11


notiﬁcations” that might pull a mourner into an interaction rather than letting the mourner decide when and how they
want to engage in remembrance and other grief-related activities).
   A related concern is the possibility of complicated grief, i.e., developing an overly strong reliance on generative ghosts
as indicated by spending a disproportionate amount of time engaging with representations of the deceased rather than
interacting with the living. Already, there are indications that some individuals ﬁnd AI-powered companions, such as
those from Replika (replika.ai), to be highly compelling [59]; generative ghosts’ basis in real, beloved individuals rather
than in ﬁctional personas or historical ﬁgures may amplify addictive risks of interacting with AI agents [64].
   People may also overly rely on a generative ghost’s advice for momentous or even mundane life decisions. While
soliciting input from ghosts might be positive or harmless in some circumstances, one can imagine how the use of
ghosts could result in information overload, lead to choice paralysis, or create tensions over how to weigh competing
recommendations from a generative ghost vs. living friends and relatives.
   Anthropomorphism of generative ghosts is a potential risk for mourners, if they become convinced that a generative
ghost truly is the deceased (rather than a computer program representing them). Anthropomorphism might increase
the likelihood of other mental health risks such as complicated grief or delayed accommodation [102]. Some design
choices we discussed earlier may increase anthropomorphism risk, particularly the use of reincarnation metaphors,
evolving representations, and physical embodiments.
   Deiﬁcation is a more extreme version of the anthropomorphism risk, in which a mourner might develop religious or
supernatural beliefs about a generative ghost that are culturally atypical. Such beliefs may carry risks such as alienating
the mourner from living companions, delayed accommodation, over-reliance on the generative ghost for life advice
(i.e., treating it as an oracle), and/or a propensity to unquestioningly carry out actions suggested by the generative
ghost (potentially including actions detrimental to themselves or others).
   An additional mental health risk is that of second deaths or second losses, the experience of grieving a loved one
again.8 In digital contexts, second deaths occur when data becomes unavailable either through technical obsolescence,
deletion, or lack of access [6], such as the sudden deprecation of MySpace features that eﬀectively eliminated memorial
messages from proﬁles [11]. In the case of generative ghosts, second death refers to the emotional harm that may
result if a ghost ceases to exist. Second deaths may occur for myriad reasons, including economic (i.e., the company
that maintains the generative ghost service goes out of business; survivors’ or the deceased’s estate can no longer
aﬀord maintenance fees), regulatory (i.e., a government outlaws generative ghosts, which may be particularly likely
in theocracies where AI afterlives threaten established belief systems), technological (i.e., obsolete generative ghosts
no longer run on future infrastructure), or security reasons (i.e., a hacker disables a generative ghost). While second
loss is not unique to AI systems, the potential intensity of engagement that generative ghosts can support means that
the loss experienced at the disabling of a generative ghost might be especially profound.

4.2.2    Reputational Risks. By reputational risks of generative ghosts, we refer to situations in which the generative
ghost’s interactions might tarnish the memory of the deceased. In addition to altering people’s perceptions of the
deceased in a manner they would not have desired, reputational risks may also harm the living, either via association
with (the now tarnished) deceased (e.g., “your grandfather was racist”) or through harming their mental health (e.g., a
son learning from a generative ghost that his father strongly preferred his sibling over him). We identify three classes
of reputational risk: privacy risks, hallucination risks, and ﬁdelity risks.

8 Grief scholarship sometimes uses “secondary loss” to refer to experiences of grief that follow the “primary loss” of a loved one (e.g., loss of relationships,
home, shared activities). Here, however, we focus on circumstances that might result in people engaging with their primary loss and grief a second time.
                                                                                                                               Manuscript submitted to ACM

## Page 12

12                                                                                                   Morris and Brubaker


     Privacy Risks refer to scenarios where a generative ghost exposes true information that the deceased would not
have wanted to be revealed (e.g., because the information is embarrassing, criminal, hurtful to loved ones, etc.). While
some privacy risks may be anticipated and prevented via rules when creating a ghost (i.e., “don’t tell my spouse about
my aﬀair”), revelations that arise from generated content may be more diﬃcult to prevent (e.g., if the AI correctly
infers and reveals the deceased’s sexual orientation based on patterns in their data, even though they were closeted
while alive). Likewise, what constitutes a privacy risk changes over time. Aspects of the deceased’s life or beliefs that
were socially acceptable during their lifetime may come to be frowned upon by future societies (e.g., perhaps in an
environmentally conscious future, people who consumed certain kinds of meat or used certain levels of fossil fuels
might be retroactively viewed as immoral).
     Privacy risks are context-dependent [82]. For instance, it may be acceptable for a generative ghost to share sensi-
tive information with some audiences, but not with others (e.g., perhaps it is acceptable for the ghost to discuss the
deceased’s religious beliefs with their spouse, but not with their close work friend). The creation of multiple ghosts,
each with diﬀerent knowledge or abilities targeted toward diﬀerent audiences, might mitigate privacy risks related to
context collapse [23, 61, 65].
     Hallucination risks arise when a generative ghost reveals false (but plausible-sounding) information about the de-
ceased. As with privacy risks, such information may tarnish the memory of the deceased (in this case, without true
cause), as well as harm the mental well-being of loved ones who believe the falsehoods. Hallucination risks might arise
unintentionally (i.e., due to a failure of the underlying AI technology) or might occur due to malicious activity, such
as the hacking or hijacking of a generative ghost in order to harm the represented individual or their survivors.
     Fidelity risks refer to challenges that might arise from both accurate and inaccurate information. Related to halluci-
nation risks, ghosts providing inaccurate information can be a problem, particularly in historical, legal, and economic
applications. Yet accurate information also comes with risks. As with human memories, personal and family stories
change over the years, and most forms of media decay over time. However, digital media defaults towards persistence,
which can impede the important roles that forgetting [69] and evolving memories can play [89]. Generative ghosts
might disrupt the natural tendency for loved ones to recall the deceased through “rose-colored glasses” (i.e., the ten-
dency to focus on positive memories and attributes) by persistently reminding mourners of particular negative events
or character traits.

4.2.3    Security Risks. Generative ghosts introduce several security risks, including post-mortem identity theft, hijack-
ing, and malicious ghosts.
     Generative ghosts may inspire new twists on crime, such as variants of identity theft. Ghosts present more than
previously documented security concerns with online data after we die [62]. Identity thieves may be able to interact
with generative ghosts and use innocuous or jailbreak prompts to cause the ghost to reveal sensitive information and
even raw data [78] that might be used for direct ﬁnancial gain (e.g., passwords, ﬁnancial information, the location of
valuables) or for indirect ﬁnancial gain (e.g., sensitive personal information about the deceased or the living that might
be used in blackmail schemes, phishing attacks, etc.).
     While thieves might only aim to extract useful information, some criminals may engage in hijacking attacks, wherein
they take control of a generative ghost. Hijacking attacks might take several forms. One possibility is a ransomware-
style attack in which hijackers disable access to a generative ghost until mourners pay them a bounty. Hijackers may
also surreptitiously change the functionality of a generative ghost in order to manipulate or harass mourners; this
might be accomplished through a variety of methods including modifying source code, prompt injection attacks via
Manuscript submitted to ACM

## Page 13

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                          13


the conversational interface, and/or puppetry attacks in which people believe they are chatting with the ghost but are
instead chatting with a hijacker posing as the ghost or with a distinct bot the hijacker has substituted for the original
generative ghost.
   While identity theft and hijacking represent attacks by nefarious third parties, a ﬁrst-party security risk is the
creation of a malicious ghost. Malicious ghosts are ﬁrst-party generative ghosts whose creators explicitly design them
to engage in unpleasant or criminal activities. For example, an abusive spouse might develop a generative ghost that
continues to verbally and emotionally abuse their surviving family members. In addition to ghosts that might engage
in post-mortem harassment, stalking, trolling, or other forms of abuse of the living, malicious ghosts might be designed
to engage in illicit economic activities as a way to earn income for the deceased’s estate or to support various causes
including potentially criminal ones.


4.2.4   Socio-cultural Risks. Finally, we note that generative ghosts may introduce socio-cultural risks. While extremely
important, this category of risk is also particularly speculative as it is diﬃcult to anticipate how novel technologies may
impact society at scale. For example, the widespread adoption of generative ghosts might cause profound changes to
cornerstones of modern society such as the labor market, interpersonal relationships, or religious institutions. While
it is diﬃcult to anticipate such societal impacts, even recognizing the possibility of systemic societal change without
being conﬁdent of its precise direction can help us to be more thoughtful in the design of novel technologies.
   A property of generative ghosts (vs. other types of griefbots that might be limited to simple chat functionalities)
is their agentic nature, including the ability to execute actions on behalf of the deceased. For example, while on an
individual scale we might view the ability of a generative ghost to earn an income that supports surviving family
members (or other causes important to the deceased) as beneﬁcial, at a societal scale this may impact the economy in
complex ways that are diﬃcult to anticipate. Widespread economic activity by generative ghosts might impact wages
and employment opportunities for the living. Reliance on generative ghosts in some sectors of the economy might
result in cultural and economic stagnation if such agents are not capable of developing creative ideas in the same
manner as the living or remain anchored to ideas or values from the past.
   Another example of how generative ghosts may impact socio-cultural practices is in how they may alter inter-
personal relationships and attendant social structures. For example, in the past two decades, we have seen profound
changes in social practices resulting from the widespread adoption of novel technologies such as smartphones and
social media. The age of AI agents is likely to result in similar disruptions of status quo socialization and relationship
patterns [100], and generative ghosts may be more disruptive to existing relationship patterns than general-purpose
agents because they are modeled on speciﬁc loved ones rather than ﬁctional characters or archetypes, possibly making
them more compelling and potentially more likely to substitute for traditional relationships.
   Because rituals and beliefs around death are often intertwined with religion [116], we anticipate that the widespread
adoption of generative ghosts might change religious practices, potentially in profound ways. Possible impacts might
include the evolution of practices within a particular religion (i.e., updated rituals), the dissolution of existing religions
(i.e., if the existence of AI afterlives alters people’s faith in a particular dogma), or the creation of novel religions
(i.e., particularly religions that might deify generative ghosts and/or religions that might confer special status upon
people with the technical skills to create AI afterlives). We anticipate that major world religions might issue guidance
regarding the use of generative ghosts, and perhaps even oﬀer customized versions of such technologies that are
modiﬁed to support interaction styles and interface metaphors aligned with particular belief systems.

                                                                                                    Manuscript submitted to ACM

## Page 14

14                                                                                                    Morris and Brubaker


5 Discussion
In this paper, we deﬁned the concept of generative ghosts, agentic griefbots that may execute a variety of behaviors and
actions on behalf of a deceased individual, including a design space of the many design dimensions such technologies
may entail. Although digital memorials and simple griefbots have existed for years, generative AI is fundamentally
changing the nature and scale of postmortem representations, making generative ghosts a distinct and novel source
of AI ethics concerns and a likely cause of social change. As documented in the Related Work section, the recent
availability of powerful generative AI models has led to an increase in tech-savvy individuals creating generative-
ghost-like systems and startup companies purporting to oﬀer such services; the accelerating interest in post-mortem
agents suggests this is an important area for technologists, ethicists, and policymakers to anticipate, monitor, and
address. We contributed a design space of key design dimensions of generative ghosts and used this analytic framework
to systematically identify potential beneﬁts and risks of this new paradigm of post-mortem representation. Here, we
reﬂect on the importance of careful partnership between the AI and HCI communities to design generative ghosts
in a manner that mitigates risk, discuss the need to develop policies that protect values around privacy, consent, and
safety, discuss the complexities of foreseeing the societal impacts of “AI Afterlives,” and identify key avenues for future
research.


5.1    Interfaces to Mitigate Risk
Choices regarding the design dimensions we outline in this paper may inﬂuence the beneﬁt/risk landscape of this
emerging design space. Careful attention to the interaction design and interfaces of generative ghosts is vital for
ensuring that these systems empower representees and the bereaved, and maximize the likelihood of socially bene-
ﬁcial outcomes over risky ones. This includes investing in user studies and social science research to more carefully
understand aspects of the design space, such as what interfaces and interactions increase anthropomorphism risks
[1, 31, 58, 70, 99], and what factors (i.e., features of generative ghosts, contexts of loss, attributes of the bereaved) may
contribute to mental health risks from engaging with such technologies.
     Whether a ghost is designed to act as a “reincarnation” of or “represents” the deceased is a particularly important
feature of the design space to consider. Designers will have to make choices about whether a ghost speaks as the
representee, assuming their voice (which some prior work [15] and case studies [81] suggest can be unsettling to
some) vs. speaking about the representee (ostensibly from the point of view of the system or bot). Embodiment can
present similar issues, particularly if the ghost’s physical design resembles the representee.
     Yet we do not mean to suggest that there are clear right and wrong approaches for each dimension of our design
space. After all, a ghost that reincarnates a spouse is likely experienced quite diﬀerently than one that reincarnates a
historical and/or public ﬁgure such as Abraham Lincoln. We suspect that reincarnation-style and embodied interfaces
for historical ﬁgures carry less risk than for personal friends and family. Characteristics of the representee, the user,
and the relationship between the two, will ultimately have profound impacts on how users experience ghosts. However,
interaction design can play an important role in framing these experiences.
     Given the sensitive nature of generative ghosts, it is particularly important to be vigilant against the use of dark
patterns [77] in the design of these technologies, to minimize the risk of, for instance, the formation of addictive paraso-
cial relationships that might harm mental health. For instance, one might consider what the equivalent of undesirable
“push notiﬁcations” might be for a generative ghost. Perhaps ghosts should only respond to interactions initiated by
the living rather than initiating interactions.
Manuscript submitted to ACM

## Page 15

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                          15


   Generative ghosts might even include interface designs to proactively guard against likely harms. For instance,
ghosts might monitor the patterns of interaction with the bereaved and analyze these interactions for patterns of
overuse or other types of harm. One could imagine scenarios where a system might initiate interventions such as
oﬀering referrals to mental health professionals, reducing its own ﬁdelity, or reducing the hours during which it is
available. The types of usage patterns that might prompt concern and the appropriate system responses are important
areas for future study.
   Another consideration for interface and interaction design is around transparency (i.e., whether and how to clearly
signal to end-users that the agent is representing someone who is deceased rather than someone who is still living
[12]). Concerns about transparency are already surfacing in adjacent spaces. For example, in 2024 a Polish Radio station
broadcasted an interview with Nobel laureate Wislawa Szymborska without revealing that it was a simulated interview
with an AI representation of Szymborska, who had died more than a decade earlier [43]. In China, a company called
Super Brain provides a service in which AI replicas of deceased people can make phone or video calls to family members.
According to one report, some customers use this service to avoid having to tell an older relative the distressing news
that someone has died [120]. Perhaps AI agents based on real people (e.g., "generative clones") should utilize digital
watermarking or ﬁngerprinting capabilities that enable interaction partners to verify whether a representee is alive or
deceased. Similar technology might also be used to verify whether an agent is or is not authorized by the representee.
   In addition to the interfaces and interactions for the agents themselves, carefully designed interfaces for creation and
ongoing management of generative ghosts are vital for mitigating risk. For example, such interfaces may be part of end-
of-life or estate planning processes, and need to clearly convey to representees and their survivors policies around data
governance, under what conditions a generative ghost should be terminated (and what happens to the associated data
and model), and actions a ghost can and cannot take on behalf of the deceased (i.e., Can a generative ghost continue
to perform paid labor on behalf of the deceased in their chosen profession? Can it represent the deceased in legal
disputes, such as about estate handling? Can it participate in managing trusts or donor-advised-funds on behalf of the
deceased? Can it be consulted regarding end-of-life decisions if the representee is medically incapacitated?). Similarly,
interfaces to support data capture and curation are vital both for privacy considerations (i.e., the ability to review and
delete sensitive data so that it is not part of a ghost’s model) as well as to improve the ﬁdelity of generative ghosts (i.e.,
by supporting the capture of latent data that exists only in the representee’s knowledge rather than in existing media).
   Finally, as with any new media or technology, our experience of generative ghosts may change over time as we
gain “literacy” in this new medium. For instance, we may ﬁnd that anthropomorphic ghost designs will be less likely
to cause harm over time as end-users become more savvy about understanding this interaction metaphor.

5.2    Policies to Mitigate Risk
Third-party generative ghosts may introduce complex ethical and legal concerns regarding privacy and consent. In
addition to potentially violating the desires and privacy of the deceased individual, some classes of third-party ghosts
(i.e., those developed by ﬁscal connections or unconnected entities) may oﬀend or distress surviving family and friends
of the deceased. For example, the concern that Hollywood studios might use hypothetical future AI resembling our
concept of generative ghosts was among the causes of the 2023 SAG-AFTRA strikes.9 Policy and governance around
third-party ghosts may be prudent, speciﬁcally when it comes to who is allowed to create ghosts, who is allowed
to be represented, and for what purposes. For example, it might make sense to adopt diﬀerent policies for private

9 sagaftrastrike.org

                                                                                                    Manuscript submitted to ACM

## Page 16

16                                                                                                   Morris and Brubaker


individuals vs. public ﬁgures. Distinctions between policies regarding generative ghosts of distant historical ﬁgures
and public ﬁgures whose deaths are more recent may be important as well, particularly since the latter may have
living relatives who may be distressed by unauthorized third-party ghosts. For instance, in January 2024 a fan of the
late comedian George Carlin (who died in 2008) created an unauthorized comedy special called “I’m Glad I’m Dead”
using AI technology to mimic Carlin’s voice and persona. Carlin’s surviving daughter was highly distressed by this
incident [107], raising a host of complex ethical and legal issues.
     Of course, status-quo mortality technologies already raise many concerns regarding consent, privacy, and data
governance [56]. However, these issues are likely to be ampliﬁed by the rapid pace at which generative AI technologies
are progressing (which makes it diﬃcult for policymakers to keep up with, much less proactively anticipate, risks).
These issues are also likely to be exacerbated by the large amount of highly personal data such models will by necessity
access in order to create high-ﬁdelity agentic representations of deceased individuals. Policymakers may need to create
frameworks that address questions such as under what (if any) circumstances third-party ghosts are permitted (e.g., for
public ﬁgures), if and how representees or their survivors can terminate a generative ghost (should they change their
mind), and what, if any, obligations hosting services have to provide models or data to representees or their survivors
in the event of service termination (i.e., due to discontinued products [55], failure of an estate to pay for ongoing
services, etc.).
     It may be important to have an emergency override – i.e., a secure and reliable override for temporary or perma-
nently disabling them in the event of malicious third-party events such as hacking or ﬁrst-party events such as a
generative ghost that has been programmed to harass the living.
     Finally, many of these policy considerations point to the importance of considering the lifespans of generative ghosts.
Short-term representations might be appropriate for supporting immediate grieving practices or managing an estate
and personal aﬀairs. In contrast, longer-term (or indeﬁnite) lifespans are likely important for archival or educational
purposes, such as preserving the legacy of a cultural ﬁgure for future generations. Policy will necessarily need to vary
depending on purpose and lifespan, balancing preferences of the representee, users, societal values, and considerations
around data privacy and maintenance responsibilities.

5.3    Societal Impacts
It is diﬃcult to anticipate the complex societal changes that may result from technologically and psychologically pow-
erful innovations such as generative ghosts. It is unclear, for instance, what the adoption curve of generative ghosts
may be, and what factors might inﬂuence this adoption curve; in addition to typical factors inﬂuencing technological
adoption, such as features and costs, social factors such as network eﬀects are likely important, as well as factors such
as changing legal frameworks, religious edicts, and other considerations that are diﬃcult to predict. Generative ghosts
exemplify why research must consider more than just the capabilities of novel AI systems. Studying their eﬀects in
the context of individual human-AI interactions and their potential systemic, societal-level eﬀects are necessary for
robust safety evaluations [118].
     The design choices of early or popular generative ghost services may inﬂuence their adoption (or rejection) by
segments of society. For instance, third-party generative ghosts might be viewed more negatively than tools that
support ﬁrst-party creation, due to the privacy and consent concerns surrounding the former.
     Other technological trends and developments may also inﬂuence likely adoption. For instance, if advances in ma-
chine learning improve factuality (i.e., reducing hallucination), thus reducing some reputational risks of generative
ghosts, that may encourage adoption. If personal AI agents such as generative clones become commonplace, then
Manuscript submitted to ACM

## Page 17

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                       17


transitions from pre-mortem to post-mortem agents may become appealing to a larger audience. If augmented real-
ity or other metaverse technologies see widespread adoption for social and entertainment purposes, then embodied
generative ghosts may be more widely accepted.
  If generative ghosts become popular, their associated costs may have signiﬁcant societal impacts. The economic
costs of maintaining an increasing number of high-ﬁdelity generative ghosts may become prohibitive, and the asso-
ciated computational resources (and associated energy consumption) may also be cause for concern at scale, though
such economic, storage, and environmental costs might be mitigated by future advances in technology. In addition to
considering the cumulative costs at scale, the costs of such services for any given individual may also create new types
of digital divides – it may be prohibitive for families of lower socioeconomic status to aﬀord to create and/or maintain
generative ghosts of their loved ones (or they may go into debt to do so if generative ghosts attain important cultural
or religious signiﬁcance).

5.4   Future Work
This conceptual paper takes an analytical approach toward identifying the design space of generative ghosts and the
associated beneﬁts and risks of this paradigm. As generative AI technologies progress (i.e., improvements in model
capabilities, reductions in cost), it will become increasingly feasible to prototype high-quality generative ghosts, which
will enable user studies with various stakeholders (e.g., potential representees, their loved ones, clergy, legal experts,
etc.) to gain insight into user responses to particular implementations, and to understand patterns of use. In advance
of building prototype systems, we recommend investment in research that gathers additional reactions to and re-
quirements for generative ghosts from key stakeholder groups via interviews, surveys, and/or participatory design
techniques. Because practices around death and dying are highly culturally dependent, there is a strong need for in-
vestigations of generative ghosts to engage with diverse user populations beyond the traditional “WEIRD” (Western,
Educated, Industrialized, Rich, and Democratic) demographic. Including samples that vary along dimensions such as
age, religion, and nationality is particularly important.
  This paper identiﬁes an emerging trend (creation of generative ghosts) that is likely to scale quickly due to (1) the
fast pace of advances and availability of powerful generative AI models that will empower tech-savvy individuals
to create generative ghosts and (2) the emergence of start-ups that will provide ghost-creation services to a broader
consumer market. In addition to describing an emerging phenomenon, this paper is a call-to-action to scholars to
collect empirical data that can be used to understand more deeply how choices in the design of generative ghosts (i.e.,
our framework of design dimensions) might impact outcomes (i.e., our risk/beneﬁt analysis). The beneﬁts and risks
of generative ghosts will likely arise from the intersection of these design dimensions and contextual factors (such as
personal characteristics of the bereaved, length of time since the deceased has passed, and culture). As such, contextual
factors are also an important aspect of future experimental designs. The ﬁndings of such studies can then be used to
provide design guidelines that can steer such technologies in beneﬁcial directions, as well as provide information that
can support policymakers and other stakeholders in understanding what societal frameworks may be needed to adapt
to this phenomenon.

6 Conclusion
We introduced the concept of generative ghosts — agentic, AI-powered representations of deceased individuals. Using
an analytical approach, we proposed a set of design dimensions of generative ghosts (provenance, deployment time-
line, anthropomorphism paradigm, multiplicity, cutoﬀ date, embodiment, and representee type), and reﬂected on how
                                                                                                 Manuscript submitted to ACM

## Page 18

18                                                                                                                       Morris and Brubaker


combinations of these choices might introduce both beneﬁts and risks for the representee, their loved ones, and society
at large. Our paper highlights a growing trend of using AI systems to represent the deceased; our design space can help
scholars and policymakers understand how this trend may evolve, and our analysis of potential beneﬁts and risks pro-
vides an agenda for researchers and policymakers to conduct studies and collect data that will oﬀer empirical evidence
to understand how these design dimensions (as well as other contextual considerations) might relate to risk/beneﬁt
trade-oﬀs. This paper sets the stage for a future research agenda bringing together interdisciplinary experts in AI
ethics, ML models, Human-AI Interaction, Policy, and other cultural and religious institutions to study and design AI
afterlives that balance the beneﬁts and risks of this emerging sociotechnical paradigm.


References
  [1] Gavin Abercrombie, Amanda Cercas Curry, Tanvi Dinkar, Verena Rieser, and Zeerak Talat. 2023. Mirages: On Anthropomorphism in Dialogue
      Systems. arXiv:2305.09800 [cs.CL]
  [2] Laurie Andereson. 2024.               Laurie Anderson on making an AI chatbot of Lou Reed.                             The Guardian (2024).
      https://www.theguardian.com/music/2024/feb/28/laurie-anderson-ai-chatbot-lou-reed-ill-be-your-mirror-exhibition-adelaide-festival
      https://www.theguardian.com/music/2024/feb/28/laurie-anderson-ai-chatbot-lou-reed-ill-be-your-mirror-exhibition-adelaide-festival.
  [3] Rohan Anil, Andrew M. Dai, Orhan Firat, Melvin Johnson, Dmitry Lepikhin, Alexandre Passos, Siamak Shakeri, Emanuel Taropa, Paige Bailey,
      Zhifeng Chen, Eric Chu, Jonathan H. Clark, Laurent El Shafey, Yanping Huang, Kathy Meier-Hellstern, Gaurav Mishra, Erica Moreira, Mark
      Omernick, Kevin Robinson, Sebastian Ruder, Yi Tay, Kefan Xiao, Yuanzhong Xu, Yujing Zhang, Gustavo Hernandez Abrego, Junwhan Ahn, Jacob
      Austin, Paul Barham, Jan Botha, James Bradbury, Siddhartha Brahma, Kevin Brooks, Michele Catasta, Yong Cheng, Colin Cherry, Christopher A.
      Choquette-Choo, Aakanksha Chowdhery, Clément Crepy, Shachi Dave, Mostafa Dehghani, Sunipa Dev, Jacob Devlin, Mark Díaz, Nan Du, Ethan
      Dyer, Vlad Feinberg, Fangxiaoyu Feng, Vlad Fienber, Markus Freitag, Xavier Garcia, Sebastian Gehrmann, Lucas Gonzalez, Guy Gur-Ari, Steven
      Hand, Hadi Hashemi, Le Hou, Joshua Howland, Andrea Hu, Jeﬀrey Hui, Jeremy Hurwitz, Michael Isard, Abe Ittycheriah, Matthew Jagielski,
      Wenhao Jia, Kathleen Kenealy, Maxim Krikun, Sneha Kudugunta, Chang Lan, Katherine Lee, Benjamin Lee, Eric Li, Music Li, Wei Li, YaGuang Li,
      Jian Li, Hyeontaek Lim, Hanzhao Lin, Zhongtao Liu, Frederick Liu, Marcello Maggioni, Aroma Mahendru, Joshua Maynez, Vedant Misra, Maysam
      Moussalem, Zachary Nado, John Nham, Eric Ni, Andrew Nystrom, Alicia Parrish, Marie Pellat, Martin Polacek, Alex Polozov, Reiner Pope, Siyuan
      Qiao, Emily Reif, Bryan Richter, Parker Riley, Alex Castro Ros, Aurko Roy, Brennan Saeta, Rajkumar Samuel, Renee Shelby, Ambrose Slone, Daniel
      Smilkov, David R. So, Daniel Sohn, Simon Tokumine, Dasha Valter, Vijay Vasudevan, Kiran Vodrahalli, Xuezhi Wang, Pidong Wang, Zirui Wang,
      Tao Wang, John Wieting, Yuhuai Wu, Kelvin Xu, Yunhan Xu, Linting Xue, Pengcheng Yin, Jiahui Yu, Qiao Zhang, Steven Zheng, Ce Zheng,
      Weikang Zhou, Denny Zhou, Slav Petrov, and Yonghui Wu. 2023. PaLM 2 Technical Report. arXiv:2305.10403 [cs.CL]
  [4] Michael Arnold, Martin Gibbs, Tamara Kohn, James Meese, and Bjorn Nansen. 2017. Death and Digital Media. Routledge, London.
      https://doi.org/10.4324/9781315688749
  [5] Yuntao Bai, Saurav Kadavath, Sandipan Kundu, Amanda Askell, Jackson Kernion, Andy Jones, Anna Chen, Anna Goldie, Azalia Mirhoseini,
      Cameron McKinnon, Carol Chen, Catherine Olsson, Christopher Olah, Danny Hernandez, Dawn Drain, Deep Ganguli, Dustin Li, Eli Tran-Johnson,
      Ethan Perez, Jamie Kerr, Jared Mueller, Jeﬀrey Ladish, Joshua Landau, Kamal Ndousse, Kamile Lukosuite, Liane Lovitt, Michael Sellitto, Nelson
      Elhage, Nicholas Schiefer, Noemi Mercado, Nova DasSarma, Robert Lasenby, Robin Larson, Sam Ringer, Scott Johnston, Shauna Kravec, Sheer El
      Showk, Stanislav Fort, Tamera Lanham, Timothy Telleen-Lawton, Tom Conerly, Tom Henighan, Tristan Hume, Samuel R. Bowman, Zac Hatﬁeld-
      Dodds, Ben Mann, Dario Amodei, Nicholas Joseph, Sam McCandlish, Tom Brown, and Jared Kaplan. 2022. Constitutional AI: Harmlessness from
      AI Feedback. arXiv:2212.08073 [cs.CL]
  [6] Debra J. Bassett. 2022. The Creation and Inheritance of Digital Afterlives: You Only Live Twice. Springer International Publishing, Cham.
      https://doi.org/10.1007/978-3-030-91684-8
  [7] The Beatles. 2023. Now and Then.
  [8] G. Bell. 2006. No more SMS from Jesus: Ubicomp, religion and techno-spiritual practices. Lecture Notes in Computer Science 4206 (2006), 141.
  [9] Janne Mascha Beuthel and Verena Fuchsberger. 2022. Exploring Bodily Heirlooms: Material Ways to Prolong Closeness Beyond Death. In Creativity
      and Cognition. 135–145. https://doi.org/10.1145/3527927.3532788
 [10] Zalán Borsos, Raphaël Marinier, Damien Vincent, Eugene Kharitonov, Olivier Pietquin, Matt Shariﬁ, Dominik Roblek, Olivier Teboul, David
      Grangier, Marco Tagliasacchi, and Neil Zeghidour. 2023. AudioLM: a Language Modeling Approach to Audio Generation. arXiv:2209.03143 [cs.SD]
 [11] Jed R. Brubaker. 2015. Death, Identity, and the Social Network. Ph. D. Dissertation. University of California, Irvine.
 [12] Jed R. Brubaker and Vanessa Callison-Burch. 2016. Legacy Contact: Designing and Implementing Post-mortem Stewardship at Facebook. In
      Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems. 2908–2919. https://doi.org/10.1145/2858036.2858254
 [13] Jed R. Brubaker, Lynn S. Dombrowski, Anita M. Gilbert, Naﬁri Kusumakaulika, and Gillian R. Hayes. 2014. Stewarding a legacy: responsibilities
      and relationships in the management of post-mortem data. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems.
      4157–4166. https://doi.org/10.1145/2556288.2557059

Manuscript submitted to ACM

## Page 19

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                                        19


[14] Jed R Brubaker and Gillian R Hayes. 2011. " We will never forget you [online]" an empirical investigation of post-mortem myspace comments. In
     Proceedings of the ACM 2011 Conference on Computer Supported Cooperative Work. 123–132.
[15] Jed R. Brubaker, Gillian R. Hayes, and Paul Dourish. 2013. Beyond the Grave: Facebook as a Site for the Expansion of Death and Mourning. The
     Information Society 29, 3 (2013), 152–163. https://doi.org/10.1080/01972243.2013.777300
[16] Jed R Brubaker, Gillian R Hayes, and Melissa Mazmanian. 2019. Orienting to networked grief: situated perspectives of communal mourning on
     Facebook. Proceedings of the ACM on Human-Computer Interaction 3, CSCW (2019), 1–19.
[17] Jed R. Brubaker, Funda Kivran-Swaine, Lee Taber, and Gillian R. Hayes. 2012. Grief-Stricken in a Crowd: The Language of Bereavement and
     Distress in Social Media. In ICWSM 2012 - Proceedings of the 6th International AAAI Conference on Weblogs and Social Media. 42–49.
[18] Sébastien Bubeck, Varun Chandrasekaran, Ronen Eldan, Johannes Gehrke, Eric Horvitz, Ece Kamar, Peter Lee, Yin Tat Lee, Yuanzhi Li, Scott
     Lundberg, Harsha Nori, Hamid Palangi, Marco Tulio Ribeiro, and Yi Zhang. 2023. Sparks of Artiﬁcial General Intelligence: Early experiments
     with GPT-4. arXiv:2303.12712 [cs.CL]
[19] Brian Carroll and Katie Landry. 2010. Logging on and letting out: Using online social networks to grieve and to mourn. Bulletin of Science,
     Technology & Society 30, 5 (2010), 341–349. https://doi.org/10.1177/0270467610380006 arXiv:https://doi.org/10.1177/0270467610380006
[20] Janet X. Chen, Francesco Vitale, and Joanna McGrenere. 2021. What Happens After Death? Using a Design Workbook to Understand
     User Expectations for Preparing their Data. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems. 1–13.
     https://doi.org/10.1145/3411764.3445359
[21] Caren Chesler. 2022.               AI’s new frontier: Connecting grieving loved ones with the deceased.                      (November 2022).
     https://www.washingtonpost.com/health/2022/11/12/artiﬁcial-intelligence-grief/
[22] Giovanni Colavizza, Tobias Blanke, Charles Jeurgens, and Julia Noordegraaf. [n. d.]. Archives and AI: An Overview of Current Debates and Future
     Perspectives. 15, 1 ([n. d.]), 4:1–4:15. https://doi.org/10.1145/3479010
[23] Jenny L Davis and Nathan Jurgenson. 2014. Context collapse: theorizing context collusions and collisions. Information, Communication & Society
     17, 4 (April 2014), 476–485. https://doi.org/10.1080/1369118X.2014.888458
[24] Jocelyn M. DeGroot. 2018. A Model of Transcorporeal Communication: Communication Toward/With/to the Deceased. OMEGA - Journal of
     Death and Dying 78, 1 (Nov. 2018), 43–66. https://doi.org/10.1177/0030222816683195
[25] Dylan Thomas Doyle and Jed R. Brubaker. 2023. Digital Legacy: A Systematic Literature Review. Proc. ACM Hum.-Comput. Interact. 7, CSCW2
     (oct 2023), 26 pages. https://doi.org/10.1145/3610059
[26] Dylan Thomas Doyle and Jed R. Brubaker. 2024. "I Am So Overwhelmed I Don’t Know Where to Begin!" Towards Developing Relationship-Based
     and Values-Based End-of-Life Data Planning Approaches. In Proceedings of the SIGCHI conference on human factors in computing systems.
[27] Tyna Eloundou, Sam Manning, Pamela Mishkin, and Daniel Rock. 2023. GPTs are GPTs: An Early Look at the Labor Market Impact Potential of
     Large Language Models. arXiv:2303.10130 [econ.GN]
[28] Jason Fagone. 2021.            The Jessica Simulation: Love and loss in the age of A.I.              The San Francisco Chronicle (July 2021).
     https://www.sfchronicle.com/projects/2021/jessica-simulation-artiﬁcial-intelligence/           https://www.sfchronicle.com/projects/2021/jessica-
     simulation-artiﬁcial-intelligence/.
[29] Emily Feng. 2024.                Chinese companies oﬀer to ’resurrect’ deceased loved ones with AI avatars.                        (July 2024).
     https://www.npr.org/2024/07/18/nx-s1-5040583/china-ai-artiﬁcial-intelligence-dead-avatars
[30] Emilio Ferrara. 2023. GenAI Against Humanity: Nefarious Applications of Generative Artiﬁcial Intelligence and Large Language Models.
     arXiv:2310.00737 [cs.CY]
[31] Iason Gabriel, Arianna Manzini, Geoﬀ Keeling, Lisa Anne Hendricks, Verena Rieser, Hasan Iqbal, Nenad Tomašev,
     Ira Ktena, Zachary Kenton, Mikel Rodriguez, et al. 2024.                      The Ethics of Advanced AI Assistants.               (April 2024).
     https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/ethics-of-advanced-ai-assistants/the-ethics-of-advanced-ai-assistants-2024-i.pdf
     https://storage.googleapis.com/deepmind-media/deepmind.com/blog/ethics-of-advanced-ai-assistants/the-ethics-of-advanced-ai-assistants-
     2024-i.pdf.
[32] Katie Z. Gach and Jed R. Brubaker. 2020. Experiences of Trust in Postmortem Proﬁle Management. ACM Transactions on Social Computing 3, 1
     (Feb. 2020), 1–26. https://doi.org/10.1145/3365525
[33] Katie Z. Gach and Jed R. Brubaker. 2021. Getting Your Facebook Aﬀairs in Order: User Expectations in Post-mortem Proﬁle Management. Pro-
     ceedings of the ACM on Human-Computer Interaction 5, CSCW1 (April 2021), 1–29. https://doi.org/10.1145/3449248
[34] Damien Gayle. 2013. ’When your heart stops beating, you’ll keep tweeting’: Controversial app that updates your Twitter feed from beyond the
     grave. Daily Mail (2013). httDps://www.dailymail.co.uk/sciencetech/article-2281603/When-heart-stops-beating-youll-tweeting-The-app-updates-Twitter-feed-grave.html
[35] Emily Getty, Jessica Cobb, Meryl Gabeler, Christine Nelson, Ellis Weng, and Jeﬀrey Hancock. 2011. I said your name in an empty room: Grieving
     and continuing bonds on Facebook. In Proceedings of the SIGCHI Conference on human factors in computing systems. 997–1000.
[36] Google DeepMind. 2023. Gemini. https://deepmind.google/technologies/gemini/ https://deepmind.google/technologies/gemini/.
[37] Justin Grandinetti, Tyler DeAtley, and Jeﬀery Bruinsma. 2020. The Dead Speak: Big Data and Digitally Mediated Death. AoIR Selected Papers of
     Internet Research 2020 (Oct. 2020). https://doi.org/10.5210/spir.v2020i0.11122
[38] Adam Grant. 2023.               Khan Academy founder Sal Khan on AI and the future of education.                          TED (August 2023).
     https://www.ted.com/podcasts/rethinking-with-adam-grant/khan-academy-founder-sal-khan-on-ai-and-the-future-of-education-transcript
     https://www.ted.com/podcasts/rethinking-with-adam-grant/khan-academy-founder-sal-khan-on-ai-and-the-future-of-education-transcript.
                                                                                                                Manuscript submitted to ACM

## Page 20

20                                                                                                                          Morris and Brubaker


 [39] Rebecca Gulotta, David B Gerritsen, Aisling Kelliher, and Jodi Forlizzi. 2016. Engaging with death online: An analysis of systems that support
      legacy-making, bereavement, and remembrance. In Proceedings of the 2016 ACM Conference on Designing Interactive Systems. 736–748.
 [40] Rebecca Gulotta, Aisling Kelliher, and Jodi Forlizzi. 2017. Digital systems and the experience of legacy. In Proceedings of the 2017 Conference on
      Designing Interactive Systems. 663–674.
 [41] Rebecca Gulotta, William Odom, Haakon Faste, and Jodi Forlizzi. 2014. Legacy in the age of the internet: reﬂections on how inter-
      active systems shape how we are remembered. In Proceedings of the 2014 conference on Designing interactive systems (DIS ’14). 975–984.
      https://doi.org/10.1145/2598510.2598579
 [42] Rebecca Gulotta, William Odom, Jodi Forlizzi, and Haakon Faste. 2013. Digital Artifacts as Legacy: Exploring the Lifespan and Value of Digital
      Data. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems. 1813–1822. https://doi.org/10.1145/2470654.2466240
 [43] Andrew Higgens. 2024.                An ‘Interview’ With a Dead Luminary Exposes the Pitfalls of A.I.                            (November 2024).
      https://www.nytimes.com/2024/11/03/world/europe/poland-radio-station-ai.html
 [44] Larissa Hjorth. 2021. The place of data: Mobile media, loss and data in life, death and afterlife. Memory Studies 14, 3 (2021), 592–605.
 [45] Tomasz Hollanek and Katarzyna Nowaczyk-Basińska. 2024. Griefbots, Deadbots, Postmortem Avatars: On Responsible Applications of Generative
      AI in the Digital Afterlife Industry. Philosophy & Technology 37, 2 (May 2024), 63. https://doi.org/10.1007/s13347-024-00744-w
 [46] Jack Holt, James Nicholson, and Jan David Smeddinck. 2021. From Personal Data to Digital Legacy: Exploring Conﬂicts in the Sharing, Security
      and Privacy of Post-mortem Data. In Proceedings of the Web Conference 2021 (WWW ’21). 2745–2756. https://doi.org/10.1145/3442381.3450030
 [47] Janice Hume. 2000. Obituaries in American Culture. Univ. Press of Mississippi.
 [48] Jonna Häkkilä, Ashley Colley, and Matilda Kalving. 2019. Designing an interactive gravestone display. In Proceedings of the 8th ACM International
      Symposium on Pervasive Displays (PerDis ’19). 1–7. https://doi.org/10.1145/3321335.3324952
 [49] Sue Jamison-Powell, Pam Briggs, Shaun Lawson, Conor Linehan, Karen Windle, and Harriet Gross. 2016. "PS. I Love You": Understanding the
      Impact of Posthumous Digital Messages. In Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems (CHI ’16). 2920–2932.
      https://doi.org/10.1145/2858036.2858504
 [50] Jialun "Aaron" Jiang and Jed R. Brubaker. 2018. Tending Unmarked Graves: Classiﬁcation of Post-mortem Content on Social Media. Proc. ACM
      Hum.-Comput. Interact. 2, CSCW (2018), Article 81. https://doi.org/10.1145/3274350
 [51] Belén Jiménez-Alonso and Ignacio Brescó de Luna. 2022. Griefbots. A New Way of Communicating With The Dead? Integrative Psychological
      and Behavioral Science 57 (March 2022), 466–481.
 [52] Enkelejda Kasneci, Kathrin Sessler, Stefan Küchemann, Maria Bannert, Daryna Dementieva, Frank Fischer, Urs Gasser, Georg Groh, Stephan
      Günnemann, Eyke Hüllermeier, Stephan Krusche, Gitta Kutyniok, Tilman Michaeli, Claudia Nerdel, Jürgen Pfeﬀer, Oleksandra Poquet,
      Michael Sailer, Albrecht Schmidt, Tina Seidel, Matthias Stadler, Jochen Weller, Jochen Kuhn, and Gjergji Kasneci. 2023. ChatGPT for
      good? On opportunities and challenges of large language models for education. Learning and Individual Diﬀerences 103 (2023), 102274.
      https://doi.org/10.1016/j.lindif.2023.102274
 [53] Joseph ’Joﬁsh’ Kaye, Janet Vertesi, Shari Avery, Allan Dafoe, Shay David, Lisa Onaga, Ivan Rosero, and Trevor Pinch. 2006. To have and
      to hold: exploring the personal archive. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI ’06). 275–284.
      https://doi.org/10.1145/1124772.1124814
 [54] Dennis Klass, Phyllis R. Silverman, and Steven L. Nickman. 1996. Continuing Bonds: New Understandings of Grief. Taylor & Francis.
 [55] Tamara Kneese. 2019. Networked heirlooms: the aﬀective and ﬁnancial logics of digital estate planning. Cultural Studies 33, 2 (2019), 297–324.
      https://doi.org/10.1080/09502386.2018.1466904 arXiv:https://doi.org/10.1080/09502386.2018.1466904
 [56] Tamara Kneese. 2023. Death Glitch: How Techno-Solutionism Fails Us in This Life and Beyond. Yale University Press.
 [57] Amy Kurzweil. 2023. Artiﬁcial: A Love Story. Catapult.
 [58] Patrick Yung Kang Lee, Ning F. Ma, Ig-Jae Kim, and Dongwook Yoon. 2023. Speculating on Risks of AI Clones to Selfhood and Relationships:
      Doppelganger-phobia, Identity Fragmentation, and Living Memories. Proc. ACM Hum.-Comput. Interact. 7, CSCW1, Article 91 (apr 2023), 28 pages.
      https://doi.org/10.1145/3579524
 [59] Chouwa Liang. 2023. My A.I. Lover. The New York Times (May 2023). https://www.nytimes.com/2023/05/23/opinion/ai-chatbot-relationships.html
      https://www.nytimes.com/2023/05/23/opinion/ai-chatbot-relationships.html.
 [60] Nora Freya Lindemann. 2022. The Ethics of Deathbots. Science and Engineering Ethics 28 (November 2022).
 [61] Eden Litt. 2012. Knock, Knock . Who’s There? The Imagined Audience. Journal of Broadcasting & Electronic Media 56, 3 (July 2012), 330–345.
      https://doi.org/10.1080/08838151.2012.705195
 [62] Michael E. Locasto, Michael Massimi, and Peter J. DePasquale. 2011. Security and privacy considerations in digital death. In Proceedings of the
      2011 New Security Paradigms Workshop (NSPW ’11). 1–10. https://doi.org/10.1145/2073276.2073278
 [63] Richard Luscombe. 2024.           Voices of the dead: shooting victims plead for gun reform with AI-voice messages.                  The Guardian
      (2024).        https://www.theguardian.com/us-news/2024/feb/14/ai-shooting-victims-calls-gun-reform              https://www.theguardian.com/us-
      news/2024/feb/14/ai-shooting-victims-calls-gun-reform.
 [64] Robert Mahariarchive and Pat Pataranutaporn. 2024.                   We need to prepare for ‘addictive intelligence’.               (August 2024).
      https://www.technologyreview.com/2024/08/05/1095600/we-need-to-prepare-for-addictive-intelligence/
 [65] Alice E. Marwick and Danah Boyd. 2011. I tweet honestly, I tweet passionately: Twitter users, context collapse, and the imagined audience. New
      Media & Society 13, 1 (Feb. 2011), 114–133. https://doi.org/10.1177/1461444810365313
Manuscript submitted to ACM

## Page 21

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                                                 21


[66] Michael Massimi. 2013. Exploring remembrance and social support behavior in an online bereavement support group. In Proceedings of the 2013
     conference on Computer supported cooperative work - CSCW ’13. 1169. https://doi.org/10.1145/2441776.2441908
[67] Michael Massimi and Andrea Charise. 2009. Dying, death, and mortality: towards thanatosensitivity in HCI. In Proceedings of the 27th international
     conference extended abstracts on Human factors in computing systems. 2459–2468.
[68] Michael Massimi, Will Odom, David Kirk, and Richard Banks. 2010. HCI at the End of Life: Understanding Death, Dying, and the Digital. In CHI
     ’10 Extended Abstracts on Human Factors in Computing Systems (CHI EA ’10). 4477–4480. https://doi.org/10.1145/1753846.1754178
[69] Viktor Mayer-Schonberger. 2009. Delete: The Virtue of Forgetting in the Digital Age. Princeton University Press.
[70] Reid McIlroy-Young, Jon Kleinberg, Siddhartha Sen, Solon Barocas, and Ashton Anderson. 2022. Mimetic Models: Ethical Implications of AI that
     Acts Like You. In Proceedings of the 2022 AAAI/ACM Conference on AI, Ethics, and Society (AIES ’22). ACM. https://doi.org/10.1145/3514094.3534177
[71] Cade Metz. 2023.        A.I. Is Becoming More Conversational. But Will It Get More Honest?                 The New York Times (January 2023).
     https://www.nytimes.com/2023/01/10/science/character-ai-chatbot-intelligence.html https://www.nytimes.com/2023/01/10/science/character-ai-
     chatbot-intelligence.html.
[72] Wendy Moncur and David Kirk. 2014. An emergent framework for digital memorials. In Proceedings of the 2014 conference on Designing interactive
     systems (DIS ’14). 965–974. https://doi.org/10.1145/2598510.2598516
[73] Joji Mori, Martin Gibbs, Michael Arnold, Bjorn Nansen, and Tamara Kohn. 2012. Design considerations for after death: comparing the aﬀordances
     of three online platforms. In Proceedings of the 24th Australian Computer-Human Interaction Conference. 395–404.
[74] Meredith Ringel Morris. 2023. Scientists’ Perspectives on the Potential for Generative AI in their Fields. arXiv:2304.01420 [cs.CY]
[75] Meredith Ringel Morris, Jascha Sohl-dickstein, Noah Fiedel, Tris Warkentin, Allan Dafoe, Aleksandra Faust, Clement Farabet, and Shane Legg.
     2023. Levels of AGI: Operationalizing Progress on the Path to AGI. arXiv:2311.02462 [cs.AI]
[76] Bjorn Nansen, Dominic O’Donnell, Michael Arnold, Tamara Kohn, and Martin Gibbs. 2019. ‘Death by Twitter’: Understanding false death an-
     nouncements on social media and the performance of platform cultural capital. First Monday (Dec. 2019). https://doi.org/10.5210/fm.v24i12.10106
[77] Arvind Narayanan, Arunesh Mathur, Marshini Chetty, and Mihir Kshirsagar. 2020. Dark Patterns: Past, Present, and Future: The Evolution of
     Tricky User Interfaces. Queue 18, 2 (may 2020), 67–92. https://doi.org/10.1145/3400899.3400901
[78] Milad Nasr, Nicholas Carlini, Jonathan Hayase, Matthew Jagielski, A. Feder Cooper, Daphne Ippolito, Christopher A. Choquette-Choo, Eric Wal-
     lace, Florian Tramèr, and Katherine Lee. 2023. Scalable Extraction of Training Data from (Production) Language Models. arXiv:2311.17035 [cs.LG]
[79] National Science and Media Museum. 2022. Telecommunications and the occult. https://www.scienceandmediamuseum.org.uk/objects-and-
     stories/telecommunications-and-occult.
[80] Robert A. Neimeyer and Barbara E. Thompson. 2014. Meaning making and the art of grief therapy. In Grief and the expressive arts: Practices for
     creating meaning, Barbara E. Thompson and Robert A. Neimeyer (Eds.). 3–13.
[81] Casey Newton. 2016. Speak, Memory. The Verge (2016). https://www.theverge.com/a/luka-artiﬁcial-intelligence-memorial-roman-mazurenko-bot
     https://www.theverge.com/a/luka-artiﬁcial-intelligence-memorial-roman-mazurenko-bot.
[82] Helen Nissenbaum. 2009. Privacy in Context: Technology, Policy, and the Integrity of Social Life. Stanford University Press, Stanford.
[83] NORC at the University of Chicago. n.d.. GSS General Social Survey. https://gss.norc.org/ https://gss.norc.org/.
[84] William Odom, Richard Banks, David Kirk, Richard Harper, Siân Lindley, and Abigail Sellen. 2012. Technology heirlooms? considerations for
     passing down and inheriting digital materials. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI ’12). 337–346.
     https://doi.org/10.1145/2207676.2207723
[85] William Odom, Richard Harper, Abigail Sellen, David Kirk, and Richard Banks. 2010. Passing on &amp; putting to rest: Understanding bereavement
     in the context of interactive technologies. In Proceedings of the SIGCHI conference on human factors in computing systems (CHI ’10). 1831–1840.
     https://doi.org/10.1145/1753326.1753601
[86] OpenAI. 2023. GPT-4 Technical Report. arXiv:2303.08774 [cs.CL]
[87] OpenAI. 2023. Introducing GPTs. OpenAI Blog (November 2023). https://openai.com/blog/introducing-gpts https://openai.com/blog/introducing-
     gpts.
[88] Joon Sung Park, Joseph O’Brien, Carrie Jun Cai, Meredith Ringel Morris, Percy Liang, and Michael S. Bernstein. 2023. Generative Agents: Interac-
     tive Simulacra of Human Behavior. In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology (UIST ’23). Article
     2, 22 pages. https://doi.org/10.1145/3586183.3606763
[89] M. Pasupathi. 2001. The social construction of the personal past and its implications for adult development. Psychological bulletin 127, 5 (2001),
     651–672.
[90] A.J. Payne, Stephen Joseph, and Jeremy Tudway. 2007. Assimilation and accommodation following traumatic events. Journal of Traumatic Stress
     12 (01 2007), 75–91.
[91] Joachim Pﬁster. 2017. "This Will Cause a Lot of Work.": Coping with Transferring Files and Passwords as Part of a Personal Digital Legacy. In
     Proceedings of the 2017 ACM Conference on Computer Supported Cooperative Work and Social Computing. ACM, Portland Oregon USA, 1123–1138.
     https://doi.org/10.1145/2998181.2998262
[92] H. Rahnama, M. Alirezaie, and A. Pentalnd. 2021. A Neural-Symbolic Approach for User Mental Modeling: A Step Towards Building Exchangeable
     Identities. AAAI 2021 Spring Symposium on Combininb Machine Learning and Knowledge Engineering (2021).
[93] Aditya Ramesh, Prafulla Dhariwal, Alex Nichol, Casey Chu, and Mark Chen. 2022. Hierarchical Text-Conditional Image Generation with CLIP
     Latents. arXiv:2204.06125 [cs.CV]
                                                                                                                       Manuscript submitted to ACM

## Page 22

22                                                                                                                           Morris and Brubaker


 [94] Byron Reeves and Cliﬀord I. Nass. 1996. The media equation: How people treat computers, television, and new media like real people and places.
      Cambridge University Press.
 [95] Pamela Roberts. 2004. The Living and the Dead: Community in the Virtual Cemetery. OMEGA: The Journal of Death and Dying 49, 1 (May 2004),
      57–76. https://doi.org/10.2190/D41T-YFNN-109K-WR4C
 [96] Pamela Roberts and Lourdes A. Vidal. 2000. Perpetual Care in Cyberspace: A Portrait of Memorials on the Web. OMEGA: The Journal of Death
      and Dying 40, 4 (April 2000), 521–545. https://doi.org/10.2190/3BPT-UYJR-192R-U969
 [97] Mark Savage. 2023.           Sir Paul McCartney says artiﬁcial intelligence has enabled a ’ﬁnal’ Beatles song.                 BBC (June 2023).
      https://www.bbc.co.uk/news/entertainment-arts-65881813 https://www.bbc.co.uk/news/entertainment-arts-65881813.
 [98] M. Schwass and Funeral Directors Association of New Zealand. [n. d.]. Last words: Approaches to death in new zealand’s cultures and faiths. Bridget
      Williams Books. https://books.google.com/books?id=Iq1s0rxLS-cC tex.lccn: 2006365712.
 [99] Murray Shanahan. 2023. Talking About Large Language Models. arXiv:2212.03551 [cs.CL]
[100] Yonadav Shavit, Sandhini Agarwal, Miles Brundage, Steven Adlera, Cullen O’Keefe, Rosie Campbell, Teddy Lee, Pamela Mishkin, Tyna Eloun-
      dou, Alan Hickey, Katarina Slama, Lama Ahmad, Paul McMillan, Alex Beutel, Alexandre Passos, and David G. Robinson. 2023. Practices for
      Governing Agentic AI Systems. OpenAI Technical Report. https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf
      https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf.
[101] Wan-Jou She, Panote Siriaraya, Chee Siang Ang, and Holly Gwen Prigerson. 2021. Living Memory Home: Understanding Continuing Bond in
      the Digital Age through Backstage Grieving. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems (CHI ’21). 1–14.
      https://doi.org/10.1145/3411764.3445336
[102] M Katherine Shear. 2015. Complicated grief. New England Journal of Medicine 372, 2 (2015), 153–160.
[103] Uriel Singer, Adam Polyak, Thomas Hayes, Xi Yin, Jie An, Songyang Zhang, Qiyuan Hu, Harry Yang, Oron Ashual, Oran Gafni, Devi Parikh, Sonal
      Gupta, and Yaniv Taigman. 2022. Make-A-Video: Text-to-Video Generation without Text-Video Data. arXiv:2209.14792 [cs.CV]
[104] Zachary Small. 2023. Dream of Talking to Vincent van Gogh? A.I. Tries to Resurrect the Artist. The New York Times (December 2023).
      https://www.nytimes.com/2023/12/12/arts/design/van-gogh-artiﬁcial-intelligence.html https://www.nytimes.com/2023/12/12/arts/design/van-
      gogh-artiﬁcial-intelligence.html.
[105] Carla Sofka. 2017. Grief, adolescents, and social media. In Understanding Child and Adolescent Grief. Routledge, 163–178.
[106] Carla J. Sofka. 2009. Adolescents, technology, and the internet: Coping with loss in the digital world. In Adolescent encounters with death,
      bereavement, and coping. Springer New York, NY, 155–173.
[107] Emily St. Martin. 2024. George Carlin’s daughter slams AI-generated comedy special: No machine will ever replace his genius. The L.A. Times
      (January 2024).      https://www.latimes.com/entertainment-arts/story/2024-01-11/george-carlin-daughter-slams-ai-generated-comedy-special
      https://www.latimes.com/entertainment-arts/story/2024-01-11/george-carlin-daughter-slams-ai-generated-comedy-special.
[108] M. Stroebe and H. Schut. 1999. The dual process model of coping with bereavement: rationale and description. Death Studies 23, 3 (1999), 197–224.
      https://doi.org/10.1080/074811899201046
[109] Margaret Stroebe, Henk Schut, and Jan Van den Bout. 2013. Complicated grief: Scientiﬁc foundations for health care professionals. Routledge.
[110] John H. Taylor. 2001. Death and the Afterlife in Ancient Egypt. University of Chicago Press.
[111] Lisa Thomas and Pam Briggs. 2014. An older adult perspective on digital legacy. In Proceedings of the 8th Nordic Conference on Human-Computer
      Interaction: Fun, Fast, Foundational (NordiCHI ’14). 237–246. https://doi.org/10.1145/2639189.2639485
[112] Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava,
      Shruti Bhosale, Dan Bikel, Lukas Blecher, Cristian Canton Ferrer, Moya Chen, Guillem Cucurull, David Esiobu, Jude Fernandes, Jeremy Fu, Wenyin
      Fu, Brian Fuller, Cynthia Gao, Vedanuj Goswami, Naman Goyal, Anthony Hartshorn, Saghar Hosseini, Rui Hou, Hakan Inan, Marcin Kardas, Viktor
      Kerkez, Madian Khabsa, Isabel Kloumann, Artem Korenev, Punit Singh Koura, Marie-Anne Lachaux, Thibaut Lavril, Jenya Lee, Diana Liskovich,
      Yinghai Lu, Yuning Mao, Xavier Martinet, Todor Mihaylov, Pushkar Mishra, Igor Molybog, Yixin Nie, Andrew Poulton, Jeremy Reizenstein, Rashi
      Rungta, Kalyan Saladi, Alan Schelten, Ruan Silva, Eric Michael Smith, Ranjan Subramanian, Xiaoqing Ellen Tan, Binh Tang, Ross Taylor, Adina
      Williams, Jian Xiang Kuan, Puxin Xu, Zheng Yan, Iliyan Zarov, Yuchen Zhang, Angela Fan, Melanie Kambadur, Sharan Narang, Aurelien Rodriguez,
      Robert Stojnic, Sergey Edunov, and Thomas Scialom. 2023. Llama 2: Open Foundation and Fine-Tuned Chat Models. arXiv:2307.09288 [cs.CL]
[113] Daisuke Uriu, Noriyasu Obushi, Zendai Kashino, Atsushi Hiyama, and Masahiko Inami. 2021. Floral Tribute Ritual in Virtual Reality: Design and
      Validation of SenseVase with Virtual Memorial. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems (CHI ’21). 1–15.
      https://doi.org/10.1145/3411764.3445216
[114] Rens van der Vorst and Jo-An M. Kamp. 2022. Designing a Griefbot for Good. In Moral design and technology, Bart Wernaart (Ed.). Chapter 12.
[115] Chloe Veltman. 2023.        Using AI, cartoonist Amy Kurzweil connects with deceased grandfather in Artiﬁcial.              NPR (October 2023).
      https://www.wxxinews.org/npr-arts-life/2023-10-19/using-ai-cartoonist-amy-kurzweil-connects-with-deceased-grandfather-in-artiﬁcial
      https://www.wxxinews.org/npr-arts-life/2023-10-19/using-ai-cartoonist-amy-kurzweil-connects-with-deceased-grandfather-in-artiﬁcial.
[116] Tony Walter. 1994. The Revival of Death (1st ed.). Routledge. https://doi.org/10.4324/9780203220306
[117] Tony Walter, Rachid Hourizi, Wendy Moncur, and Stacey Pitsillides. 2012. Does the Internet Change How We Die and Mourn? Overview and
      Analysis. OMEGA - Journal of Death and Dying 64, 4 (June 2012), 275–302. https://doi.org/10.2190/OM.64.4.a
[118] Laura Weidinger, Maribeth Rauh, Nahema Marchal, Arianna Manzini, Lisa Anne Hendricks, Juan Mateos-Garcia, Stevie Bergman, Jackie Kay,
      Conor Griﬃn, Ben Bariach, Iason Gabriel, Verena Rieser, and William Isaac. 2023. Sociotechnical Safety Evaluation of Generative AI Systems.
Manuscript submitted to ACM

## Page 23

Generative Ghosts: Anticipating Beneﬁts and Risks of AI Afterlives                                                                              23


      arXiv:2310.11986 [cs.AI]
[119] Zeyi Yang. 2024.               China has a ﬂourishing market for deepfakes that clone the dead.                                 (May 2024).
      https://www.technologyreview.com/2024/05/08/1092145/china-ﬂourishing-market-for-deepfakes/
[120] Zeyi Yang. 2024.              Deepfakes of your dead loved ones are a booming Chinese business.                                 (May 2024).
      https://www.technologyreview.com/2024/05/07/1092116/deepfakes-dead-chinese-business-grief/
[121] Zhengyuan Yang, Linjie Li, Kevin Lin, Jianfeng Wang, Chung-Ching Lin, Zicheng Liu, and Lijuan Wang. 2023. The Dawn of LMMs: Preliminary
      Explorations with GPT-4V(ision). arXiv:2309.17421 [cs.CV]
[122] Nur Yildirim, Changhoon Oh, Deniz Sayar, Kayla Brand, Supritha Challa, Violet Turri, Nina Crosby Walton, Anna Elise Wong, Jodi Forlizzi,
      James McCann, and John Zimmerman. 2023. Creating Design Resources to Scaﬀold the Ideation of AI Concepts. In Proceedings of the 2023 ACM
      Designing Interactive Systems Conference (Pittsburgh, PA, USA) (DIS ’23). Association for Computing Machinery, New York, NY, USA, 2326–2346.
      https://doi.org/10.1145/3563657.3596058
[123] J.D. Zamﬁrescu-Pereira, Richmond Y. Wong, Bjoern Hartmann, and Qian Yang. 2023. Why Johnny Can’t Prompt: How Non-AI Experts Try (and
      Fail) to Design LLM Prompts. In Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI ’23). Article 437, 21 pages.
      https://doi.org/10.1145/3544548.3581388
[124] Eve M. Zucker, Mykola Makhortykh, Roberto Ulloa, Daniel Bultmann, and David J. Simon. [n. d.]. AI and Archives: How Can Technology Help
      Preserve Holocaust Heritage Under the Risk of Disappearance? 1, 2 ([n. d.]), 357–363. https://doi.org/10.1515/eehs-2023-0052




                                                                                                                     Manuscript submitted to ACM
