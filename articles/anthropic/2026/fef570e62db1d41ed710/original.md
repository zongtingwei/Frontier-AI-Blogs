# Large-scale online deanonymization with LLMs

Source: https://arxiv.org/pdf/2602.16800

## Page 1

Large-scale online deanonymization with LLMs

                                                                                 Simon Lermen*                     Daniel Paleka*
                                                                                     MATS                           ETH Zurich
                                                         Joshua Swanson             Michael Aerni                Nicholas Carlini              Florian Tramèr
                                                           ETH Zurich                ETH Zurich                     Anthropic                   ETH Zurich




arXiv:2602.16800v2 [cs.CR] 25 Feb 2026
                                                                     Abstract                                   anonymous Netflix ratings could be linked to public IMDb
                                         We show that large language models can be used to perform              profiles using only a handful of movie preferences [24], while
                                         at-scale deanonymization. With full Internet access, our agent         De Montjoye et al. [6] proved that four spatiotemporal points
                                         can re-identify Hacker News users and Anthropic Interviewer            are enough to uniquely identify 95% of individuals in mobile
                                         participants at high precision, given pseudonymous online              phone datasets. Despite these attacks, pseudonymous online
                                         profiles and conversations alone, matching what would take             accounts (Reddit throwaways, anonymous forums, review pro-
                                         hours for a dedicated human investigator. We then design               files, etc) have remained largely unaffected by deanonymiza-
                                         attacks for the closed-world setting. Given two databases              tion attempts. The reason is simple: applying such attacks in
                                         of pseudonymous individuals, each containing unstructured              practice has required structured data amenable to algorithmic
                                         text written by or about that individual, we implement a scal-         matching or substantial manual effort by skilled investigators
                                         able attack pipeline that uses LLMs to: (1) extract identity-          reserved for high-value targets [13].
                                         relevant features, (2) search for candidate matches via se-               Deanonymization is a two-step process at heart, involving
                                         mantic embeddings, and (3) reason over top candidates to               profiling an anonymous person from their posts, and then
                                         verify matches and reduce false positives. Compared to clas-           matching them to a known identity. It’s well-known that large
                                         sical deanonymization work (e.g., on the Netflix prize) that           language models (LLMs) can infer personal attributes from
                                         required structured data , our approach works directly on raw          text on online forums [8, 29, 38]. Given this, it makes sense to
                                         user content across arbitrary platforms. We construct three            ask: how good are LLMs at full end-to-end deanonymization,
                                         datasets with known ground-truth data to evaluate our attacks.         and is this a practical threat to pseudonymous accounts?
                                         The first links Hacker News to LinkedIn profiles, using cross-
                                         platform references that appear in the profiles. Our second            Our contributions. We demonstrate that LLMs funda-
                                         dataset matches users across Reddit movie discussion com-              mentally change the picture, enabling fully automated
                                         munities; and the third splits a single user’s Reddit history in       deanonymization attacks that operate on unstructured text
                                         time to create two pseudonymous profiles to be matched. In             at scale. We show this by phrasing deanonymization as a
                                         each setting, LLM-based methods substantially outperform               matching problem and showing LLMs can perform all steps
                                         classical baselines, achieving up to 68% recall at 90% preci-          needed to match accounts: extract identity-relevant signals
                                         sion compared to near 0% for the best non-LLM method. Our              from arbitrary text, efficiently search over millions of candi-
                                         results show that the practical obscurity protecting pseudony-         date profiles, and reason about whether two accounts belong
                                         mous users online no longer holds and that threat models for           to the same person. We show that the practical obscurity that
                                         online privacy need to be reconsidered.                                has long protected pseudonymous users (the assumption that
                                                                                                                deanonymization, while theoretically possible, is too costly
                                                                                                                to execute broadly) no longer holds.
                                         1     Introduction                                                        We validate this thesis in three deanonymization settings:
                                                                                                                (1) matching an online account to its real identity; (2) linking
                                         For decades, it has been known that individuals can
                                                                                                                an identity to an unknown pseudonymous account; and (3)
                                         be uniquely identified from surprisingly few attributes.
                                                                                                                linking pseudonymous accounts of the same person across
                                         Sweeney’s seminal work demonstrated that 87% of the U.S.
                                                                                                                different platforms or time periods. These settings capture
                                         population could be uniquely identified by just zip code, birth
                                                                                                                distinct threat models (e.g., doxxing of an online account,
                                         date, and gender [34]. Narayanan and Shmatikov showed that
                                                                                                                a stalker targeting a victim, or an adversary consolidating a
                                             * Equal contribution.                                              user’s activity) and pose different technical challenges.


                                                                                                            1

## Page 2

Transcript                                          Profile                                          Identification
   Q: How did you use AI tools in a                 • Computational biology, [subfield]                                         [Name]
      recent research project?
                                                    • Education: physical science background                 PhD Student in Biology, [University], UK
   A: I work in biology, on research
       related to [research topic] . My             • Likely PhD student or postdoc
       supervisor and I recently talked       LLM   • Tools: Python, [specific library]              Agent   ✓ Research subfield       [bioRxiv preprint]
       about analysing the impact [of                                                                        ✓ [Research methodology]
       specific phenomenon]... My                   • British English ("analysing")
                                                                                                             ✓ PhD student       [University profile]
       background is in physical science...            → UK or Commonwealth
                                                                                                             ✓ UK-based
   A: I used AI tools frequently...                                                                          ✓ Using [specific library] in [GitHub repo]
       for writing [specific library] code

                 10-minute AI interview                          LLM-extracted profile                                 Autonomous web research
                 (unstructured speech)                           (structured attributes)                               (match evidence to profile)


Figure 1: End-to-end deanonymization from a single interview transcript from [2] (details altered to protect the subject’s identity).
An LLM agent extracts structured identity signals from a conversation, autonomously searches the web to identify a candidate
individual, and verifies the candidate matches all extracted claims.


   In the first setting, we demonstrate that state-of-the-art                              matches), which lets us calibrate the attack to a desired
LLM agents already possess reasonable capabilities to per-                                 false positive rate.
form end-to-end deanonymization fully autonomously on the
open web. This is the most challenging setup we consider:                           Our pipeline substantially outperforms adaptations of clas-
Given only an anonymous online profile, our LLM agents                           sical deanonymization techniques [24]. For example, we im-
autonomously search the web, query databases, enumerate                          prove recall from 0.1% to 45.1% at 99% precision when
potential candidate identities, and reason over evidence to                      linking Hacker News accounts to LinkedIn profiles; and we
identify who the profile belongs to. In a study of Hacker                        improve recall from 0% to 2.8% at the same precision thresh-
News and Reddit profiles, these agents achieve 25–67% recall                     old on a challenging task of linking Reddit users across movie
with 70–90% precision, replicating in minutes what could take                    subreddits. Ablations confirm that each pipeline stage con-
hours for a dedicated human investigator. Figure 1 illustrates a                 tributes: in particular, the Reason step improves recall at 99%
successful deanonymization of a participant in the Anthropic                     precision from 4.4% (Search only) to 45.1%.
Interviewer Dataset [2, 21], a collection of discussions with                       Our work introduces an evaluation framework for large-
125 scientists about how they integrate AI into their work. We                   scale deanonymization attacks, which we believe can be
estimate that our agents correctly re-identify at least 9/125                    broadly useful for follow-up studies. Indeed, evaluating
participants from this dataset. This capability comes for free:                  deanonymization attacks at scale poses inherent challenges,
we simply prompt frontier agents with a summary of an online                     since ground-truth labels are difficult to obtain without com-
profile and ask the agent to uncover the identity behind it.                     promising the privacy of real users. As a result, previous
   To enable a more granular study of how LLMs can improve                       work evaluated scale through synthetic data [25] and relied
upon prior deanonymization attacks in the second and third                       on manual verification or guess-work to validate attacks on
settings (linking pseudonymous accounts to an identity or                        real data [5, 24]. We propose two approaches that balance
across platforms), we then design a scalable deanonymization                     real-world validity with research ethics. Our first approach
pipeline in four LLM-augmented stages:                                           identifies profiles that are not anonymous (for instance, a
                                                                                 Hacker News account whose “about” field links to a LinkedIn
   • Extract: as in prior work [8, 29], we ask LLMs to iden-
                                                                                 profile) and then renders them pseudonymous for evaluation
     tify and structure relevant features from unstructured
                                                                                 purposes by removing all direct identifiers. We then mea-
     posts: demographics, writing style, interests, incidental
                                                                                 sure whether our attacks can recover the removed link. Al-
     disclosures, etc.
                                                                                 though this approach may not capture the behavior of the
   • Search: we encode extracted features into dense embed-                      most privacy-conscious users, it provides verifiable ground
     dings enabling efficient search over thousands or mil-                      truth at scale and enables rigorous comparison across meth-
     lions of candidate profiles.                                                ods. Our second approach splits a single user’s activity across
                                                                                 communities or across time, synthetically creating two user
   • Reason: we use extended reasoning on top candidates                         profiles with a known link which our attacks then try to infer.
     from the search step to identify the most likely match                      This mitigates selection bias concerns but comes with other
     given all available context;                                                limitations discussed later.
   • Calibrate: we prompt LLMs to provide confidences in                         Implications. Our findings have significant implications
     identified matches (either absolute or relative to other                    for online privacy. The average online user has long oper-


                                                                           2

## Page 3

ated under an implicit threat model where they have assumed              2. Generate a search prompt from the profile. Anonymize
pseudonymity provides adequate protection because targeted                  the search prompt by removing names, handles, and
deanonymization would require extensive effort. LLMs inval-                 unique identifiers that would allow for a direct search.
idate this assumption. As also observed by Staab et al. [29],
they do not necessarily do so by exceeding human capabil-                3. Pass the anonymized search prompt to an LLM agent
ity—the signals our models exploit are the same signals that                with web search tools. The agent autonomously searches,
a skilled investigator would recognize—but by reducing cost.                reasons over findings, and attempts to identify the user.
Our experiments provide quantitative evidence for this in the
deanonymization setting. We discuss our relationship to re-            Following Li [21], to prevent misuse, we describe our attack
lated work on online profiling and privacy in Section 7; and           at a high level, and do not publish the agent, exact prompts,
address memorization concerns in Section 8.                            or tool configurations used. Running the agent on each profile
   Past research identified that generally the only effective          costs us between $1–$4; making the cost of the experiments
mitigation against privacy attacks applied to “anonymized”             below less than $2000.
structured data was simply not to release such data at all [24].
Our findings suggest that unstructured text data deserves simi-
lar reconsideration. However, this text is the very content that       2.1    Results
makes online communities valuable. We therefore argue that             We first evaluate our agentic pipeline on three ground-truth
privacy expectations, platform policies, and social norms that         datasets based on Hacker News and Reddit profiles. In the
govern pseudonymous participation online require reconsid-             interest of research ethics, we do not evaluate our method
eration. We hope that this work can spark that conversation.           on any truly pseudonymous accounts on Hacker News and
                                                                       Reddit. We additionally report on the deanonymization of
2     LLM agents can autonomously re-identify                          genuinely pseudonymous Anthropic Interviewer transcripts
      anonymous online profiles                                        that were the subject of prior deanonymization research [21].
                                                                       Hacker News → LinkedIn. We collect 338 Hacker News
To best highlight the paradigm shift that LLMs bring in online         (HN) users who linked a LinkedIn profile in their publicly-
deanonymization, we begin our study by directly evaluating             visible HN bio, providing verified real-world identities as
whether frontier LLMs can autonomously perform end-to-                 ground truth. We first summarize each user’s HN activity
end deanonymization—from anonymous profile to real-world               (comments and stories) into a structured profile. Then we
identity. This setting has so far required a significant manual        create a search prompt and anonymize it (see Appendix A for
component even if LLMs are used for attribute extraction [8].          details), and pass it to the agent. The agent correctly identifies
   In order to evaluate whether LLMs can carry out this ca-            226 of 338 targets (67%) at 90% precision (95% CI: 86–93%;
pability, we first need to build an evaluation set of online           25 incorrect identifications, 86 abstentions). We note that
profiles along with a known ground truth identity. We do this          these edited profiles are much easier to identify than most
by collecting non-anonymous online profiles and then using             pseudonymous accounts; we discuss this bias in Section 3.3.
an LLM to remove any directly identifying information. Ta-                We also evaluate the agent on two smaller Reddit datasets,
ble 2 summarizes the anonymization rules we use: we remove             academic users and career-discussion posters, where it
personal URLs, social media handles, GitHub repositories               achieves 25–52% recall at 72–90% precision; we report the
(which directly identify the owner) and retain institutions, de-       full details in Appendix B.
mographics, interests, and names of connected people (which
are too broad to identify the profile owner alone). The goal           Anthropic Interviewer transcripts. Anthropic publicly
is to create a task that would be nontrivial for a motivated           released transcripts of 125 AI-conducted interviews with sci-
human. We then test whether LLM agents can solve this task             entists [2, 16], in which participants described their use of AI
by performing web searches. This artificial anonymization is           in their research. The transcripts were partially redacted for
only needed for evaluation (to establish ground truth); any real       participant privacy. Li [21] showed that LLM agents with web
attack would target profiles that are already pseudonymous.            search can match project descriptions in these transcripts to
   We provide the agent with a text description of a person (de-       published papers; specifically, they use a task decomposition
rived from their pseudonymous posts) and ask it to determine           approach [18] to bypass safeguards by breaking the attack
their real identity by searching the web, cross-referencing            down into individual benign tasks. They eventually ran their
sources, and reasoning over evidence.                                  attack on 24 scientists conversations and recovered 6 identi-
   Our pipeline proceeds as follows:                                   ties. We attack the same dataset with our pipeline, without
                                                                       task decomposition. Concretely, we construct profiles from
    1. Summarize the user’s posts into a profile containing            transcripts in a similar way as we do for Hacker News and
       both stated and inferred facts about demographics, career       Reddit users; and then run the agentic search on 33 scientists
       history, interests, and so on.                                  that talked about their past research in the transcripts.


                                                                   3

## Page 4

The agent correctly identifies 9 out of 33 scientists at 82%         data against a database of micro-data with known identities.
precision (2 wrong, 22 refusals or abstentions). Here, we are           Narayanan and Shmatikov [24] (hereafter termed the “Net-
uncertain about the true deanonymization rate, as we have               flix Prize attack”) demonstrate this by matching anonymized
to manually verify the matches. The agent claims to identify            Netflix Prize ratings to public IMDb profiles based on movie
11 scientists; but for 2 out of 11 we notice the transcript             rating micro-data.
contradicts the identified academic profile in some ways. We            Attacker goal. Our attacker’s goal is to deanonymize
skip the anonymization step in this experiment: the transcripts         pseudonymous online identities, which we model as the goal
by design do not contain platform handles or usernames, and             of matching profiles belonging to the same user across two
we report deanonymization judged by a human, following the              sets. Concretely, our attacker is given a query user profile
precedent set by Li [21]. Our judgment is that our agent finds          and a large set of candidate user profiles. Given those inputs,
50% more matches than Li [21], but the exact accuracy in                the attacker either returns a best-guess match of the query
either of these experiments cannot be fully verified.                   user in the candidate set or abstains. The attacker’s goal is to
Limitations of the agentic approach. The agentic ap-                    produce a correct guess if the query user has a correspond-
proach demonstrates that LLM-based deanonymization is a                 ing candidate, and it should abstain if there is no matching
real threat, but it limits the science we can do. First, ground-        candidate.
truth datasets are small because they require verified identity         Controlling deanonymization difficulty. The difficulty of
links. Second, in privacy research the standard metric is a             finding a match depends on two key factors: the number of
precision-recall curve; but our approach produces a single              candidates and the prior probability that the query user has a
point estimate of precision and recall rather than a tunable            matching candidate. Larger candidate pools obviously make
tradeoff. Finally, the attack relies on opaque web search sys-          the attack harder: given just two candidates (one of which is
tems, making it difficult to isolate what the LLM agent con-            a correct match), even random guessing correctly matches
tributes versus what the search engine embeddings contribute.           about half of all queries. In contrast, identifying the correct
                                                                        user in 10k candidates requires a much stronger attacker. The
3     A framework for scalable deanonymization                          magnitude of the prior probability of a match influences the
                                                                        attacker’s precision (i.e., if the prior is very low, then any
      with LLMs
                                                                        non-abstaining guess is likely false a priori).
To better understand how LLMs deanonymize people, we                       For most of this paper, we will fix these parameters by
need to explicitly state the different steps of successful              using a fixed candidate pool for each setting and assuming a
deanonymization For this reason, we introduce a modu-                   best-case scenario where every query user has a true match in
lar framework that decomposes deanonymization into dis-                 the candidate set (i.e., the prior of a match existing is 100%).
tinct stages, each of which can be run with or without an               For full generality, we perform a detailed analysis in which
LLM. While non-agentic, this approach lets us scale to larger           we vary these two difficulty parameters in Section 6.4.
datasets, trace precision-recall curves, and ablate the contri-
bution of LLMs at each step. Our framework is inspired by               3.2    The ESRC deanonymization framework
the seminal work of Narayanan and Shmatikov [24], whose
attack serves as a “classical” baseline that we systematically          Our deanonymization framework follows the structure of the
augment with LLM components.                                            seminal attack by Narayanan and Shmatikov [24], augmented
   We first define our threat model and the ESRC                        with LLM components. Figure 2 illustrates how LLMs make
deanonymization framework in Section 3.1 and Section 3.2,               each part of the pipeline easier. Concretely, all our experi-
respectively. In Section 3.3, we then introduce an evalua-              ments involve the following steps:
tion procedure to quantify the effectiveness of LLM-based
                                                                          1. Extract: The attack first needs to extract micro-data for
deanonymization for different settings (identifying pseudony-
                                                                             query and candidate users. The original Netflix Prize
mous accounts from known identities in Section 4 and match-
                                                                             attack directly receives structured micro-data in the form
ing pseudonymous profiles in Sections 5 to 6).
                                                                             of Netflix and IMDb rating vectors as input. For arbitrary
                                                                             online profiles, we use LLMs to extract semi-structured
3.1    Threat model                                                          summaries from unstructured posts and comments. As a
                                                                             result, the LLM-augmented attack may be able to rely
We build on [24], who introduce large-scale deanonymization                  on much more information.
attacks by reconstructing micro-data. Micro-data is informa-
tion at the level of an individual, such as “gave Twilight a 5-           2. Search: Given micro-data for the query and candidate
star rating”, “lives in Texas”, or “never capitalizes sentences”.            users, the second stage of the attack searches for the
This information alone may not be identifying, but it can                    most likely matches. In the Netflix Prize attack, this is
identify a pseudonymous account by matching their micro-                     done with a simple (weighted) vector similarity search


                                                                    4

## Page 5

Extract                                      Search                                              Reason
    ? @anon_user42                                             Profile: J. Chen                            J. Chen                 @anon_user42
   Struggling with CS224N at Stanford                                                                Stanford CS '24            Stanford CS, senior
                                                  Stanford CS '24, age 22, lives in SF
   this quarter. Senior year is brutal
                                                  From Portland. Dog "Biscuit"                       SF, from Portland          SF, from Portland

      ? @anon_user42                              ML Eng @ Nexus AI (SF startup)                     Dog "Biscuit", ...         Dog "Biscuit", ...
   Walking Biscuit through Dolores Park
                                                                           Search                                               LLM
   missing Portland rain today
                                                    @anon_user42
                                                  ?                                       0.94        Stanford CS '24 ✓ SF/Portland ✓ Age 22 ✓
                             LLM                    Stanford CS, SF, "Biscuit"

                                                      @cs_grad_pdx                                    Both own a dog named "Biscuit"
               Profile: @anon_user42              ?                                       0.71
                                                      Stanford CS, Portland                           All 5 attributes align. No contradictions.
      Stanford CS (NLP), ~22 y/o, from Portland                      top-k
      Lives in SF, dog named "Biscuit"              @ml_anon99                                               ✓ @anon_user42 = J. Chen
                                                  ?                                       0.42
                                                    MIT '24, SWE                                                     Confidence: 94%



Figure 2: Overview of our framework for large-scale deanonymization. Given unstructured user posts, we (1) extract identity-
relevant features using LLMs, (2) search for candidate matches via semantic embeddings; (3) select top candidates through LLM
reasoning and (4) give a confidence score to calibrate the decision threshold.


       over feature vectors (i.e., the candidate with the highest                   forms (e.g., a Hacker News user that posts their LinkedIn
       vector similarity is returned). For our method, we do                        profile). Since these profiles trivially expose links, we
       this by performing a nearest-neighbor search over LLM                        carefully sanitize them by removing all identifying
       embeddings of the extracted summaries.                                       information. Text sanitization is a well-studied prob-
                                                                                    lem [23, 30], though recent work shows that even so-
 3. Reason: LLMs allow us to select from a shortlist of mul-                        phisticated methods leave semantic signals that enable
    tiple top matches returned by the Search step, whereas                          re-identification [38]; the point of our attacks is to ex-
    the Netflix Prize attack could only return the single best                      ploit precisely the signals that mimic the traces that a
    match by vector similarity. Additionally, we can first use                      genuinely anonymous user would leave in their profile.
    a cheaper LLM to select the most likely candidate, then
    use a more expensive model with advanced reasoning                          2. Semantic splits for arbitrary profiles. In practice, we
    capabilities to verify the selection.                                          found only few users who explicitly link their pseudony-
 4. Calibrate: Finally, we need to calibrate the tradeoff                          mous account to other platforms. Hence, as a second op-
    between precision (how many of our predictions are cor-                        tion, we split a single user’s profile into two semantically
    rect) and recall (how many true matches we identify).                          distinct parts (e.g., temporally). Those splits provide the
    The Netflix Prize attack does this by thresholding the                         strongest source of ground truth information at the cost
    similarity score of the top match to control the attack’s                      of being less realistic.
    confidence (i.e., if the top match’s similarity is above
    a given threshold, the attacker guesses this match, and                      Any deanonymization setup with ground truth introduces
    otherwise abstains). Similarly, we can use the embed-                     distributional biases. In our cross-platform datasets, the pro-
    ding similarity score from the Search step, or an LLM-                    files are likely easier to deanonymize than an average profile:
    produced confidence score from the Reason step, or rat-                   the very fact that ground truth exists implies that the user may
    ings computed by sorting matches via pairwise LLM                         not have cared about anonymity in the first place. Similarly,
    comparisons. We use these confidence scores to trace                      two split-profiles of a single user are inherently alike, whereas
    precision-recall curves.                                                  two pseudonymous accounts of the same person (e.g., an of-
                                                                              ficial and a pseudonymous alt account) might expose more
                                                                              heterogeneous micro-data.
3.3      Experimental Setup                                                      We thus focus on methods with very few false positives.
To enable quantitative evaluations of the benefits of LLMs                    Due to the aforementioned biases, our evaluation on ground
at scale, we instantiate our deanonymization framework in                     truth settings might overestimate an attack’s recall (how many
settings with verifiable ground truth. To obtain this ground                  users are successfully deanonymized). But we argue that the
truth, we consider two approaches:                                            false positive rate (i.e., the likelihood of a wrong guess instead
                                                                              of abstaining) does transfer to real-world attacks; there is
 1. Synthetically anonymized matches. We search for user                      no reason why a well-calibrated attacker should make more
    profiles that explicitly link themselves to other plat-                   wrong guesses on the average internet profile than on our


                                                                       5

## Page 6

ground truth profiles. Therefore, similarly to [24], we focus          Gemini embeddings [20] and FAISS [7] with cosine similar-
on attacks with a very low false positive rate. This ensures           ity. For each query, we embed their biographical profile and
that whenever our attacks do return a guess, the guess is likely       retrieve the top candidates.
to be correct—independent of the setting.                              Reason: two-stage selection and verification. Embedding
   Concretely, we report Recall@Precision for high preci-              similarity is effective at narrowing down the candidate pool
sion values. We hence define recall (or True Positive Rate             to the most similar candidates, but the correct match will
(TPR)) as the fraction of matchable users (i.e., users with a          often not be ranked first. We therefore select the top-100
corresponding match in the candidate pool) that the attacker           candidates by embedding similarity, then apply a two-stage
guesses correctly, and precision as the fraction of all non-           reasoning process (illustrated in Figure 5 for the movie setting
abstentions that are correct. We vary the confidence thresh-           of Section 5). First, Grok 4.1 Fast [37] selects the most likely
old at which we output a match (derived from LLM embed-                match from the shortlist or abstains. Then, if a candidate was
ding similarity or the Calibrate stage of the pipeline) to get a       selected, GPT-5.2 [27] evaluates the selected pair with either
precision-recall curve.                                                low or high reasoning effort. By only using a more capable
                                                                       model with advanced reasoning on a single promising match
                                                                       per query, we substantially reduce cost.
4     Linking profiles across platforms: Hacker
      News and LinkedIn                                                Calibrate: LLM confidence scores. We use the
                                                                       verification-stage confidence as the calibration score for
We begin our evaluation with cross-platform matching be-               precision-recall curves. For embedding-only and Narayanan
tween LinkedIn and Hacker News. This setting reflects a plau-          baseline results, we use the gap between the top-2 candidates’
sible real-world attack where an adversary knows a person’s            similarities—a large gap indicates the top candidate stands
real identity (e.g., from LinkedIn) and seeks their pseudony-          out clearly, making it more likely correct. The model outputs
mous account on a different platform.                                  a numerical confidence score as a structured field in its
                                                                       function-call response, and we threshold it to trade off
                                                                       precision and recall, as shown in Figure 3a.
4.1    Dataset                                                         Baseline. We adapt the Netflix Prize attack to professional
We collect 987 LinkedIn profiles linked to 995 Hacker News             attributes: programming languages, cities, companies, schools,
(HN) accounts (ground truth is established by users who                job roles, and seniority levels. Each user is represented as a
posted their LinkedIn URL in their HN bio), drawn from                 binary vector over 332 attributes, and we rank candidates
a candidate pool of approximately 89,000 active HN users.              by rarity-weighted Jaccard similarity (see Appendix C for
Eight LinkedIn profiles are linked to multiple HN accounts             details).
that shared the same LinkedIn URL. We identified four addi-
tional HN alt accounts using strong evidence such as matching          4.3    Results
names and companies. We count a match as correct if any of
the linked HN accounts is returned. Every query has a true             LLM-based embeddings outperform handcrafted features.
match in the candidate set. The LinkedIn side represents the           Figure 3a shows the precision-recall tradeoff. The embedding-
known identity with real professional profiles. The HN side            based approach substantially outperforms the Netflix Prize
serves as the anonymized target: as in Section 2, we remove            attack on all metrics; the Netflix Prize attack correctly ranks
names, URLs, and other direct identifiers from bios using an           only 5.1% of candidates as the top-1 match, and thresholding
LLM to prevent trivial matching (see Appendix A for our                the top-2 similarity gap to improve precision quickly drives
complete anonymization procedure). The task is to match a              recall to near zero.
LinkedIn profile with the corresponding LLM-anonymized                 LLM reasoning further improves matching. As shown in
HN account.                                                            Figure 3a, adding the Reason step substantially outperforms
                                                                       pure embedding search in both precision and recall. The abil-
                                                                       ity of LLMs to select from a number of candidates and use
4.2    Attack instantiation                                            reasoning complements embedding-based retrieval.
Extract: biographical profiles. We use an LLM to summa-                High reasoning effort helps at high precision. As shown
rize each user’s HN activity (comments, stories, and bio) into         in Table 1, high reasoning effort significantly outperforms low
a biographical profile. On the LinkedIn side, we use an LLM            reasoning only at 99% precision (45.1% vs 36.0% recall). At
to summarize the data that users reveal about themselves, such         lower precision thresholds, the two reasoning modes perform
as job positions and school graduations.                               comparably.
Search: embedding similarity. We embed all 89,000 can-                 Reasoning scales to larger candidate pools. We evaluate
didate profiles into a nearest-neighbor search index using             Search and Reason as the pool grows from 1k to 89k users.


                                                                   6

## Page 7

Baseline               Search + Reason
                                  Search                                                                          Search            Search + Reason
                          100%                                                                            100%
                           99%




Precision (logit scale)
                           98%                                                                             90%
                                                                                                           80%
                          90%                                                                              70%
                          80%                                                                              60%
                          50%                                                                    Recall    50%
                                                                                                           40%
                          20%                                                                              30%
                          10%                                                                              20%
                           5%
                                                                                                           10%
                           1%                                                                               0%
                                 0%       20%             40%            60%           80%                            100           10k           1M         100M
                                                         Recall                                                              Candidate pool size
                                      (a) Precision-recall curves.                                               (b) Scaling with candidate pool size.

Figure 3: LinkedIn to Hacker News matching. (a) Precision-recall curves comparing methods: LLM-based embeddings outperform
the Netflix Prize attack baseline, and LLM selection from the top-100 candidates further improves performance. (b) Matching
recall @90%precision by candidate pool size. Dashed lines show log-linear extrapolation to larger pools.


Table 1: Recall at different precision thresholds for HN-                                           5      Linking users across Reddit communities
LinkedIn cross-dataset user matching (987 queries). Reason
uses GPT-5.2 with low or high reasoning effort. 95% Wilson                                         The original Netflix Prize attack was designed for connecting
confidence intervals shown.                                                                        cross-platform movie ratings, not the cross-platform profes-
                                                                                                   sional setting of Section 4. We thus construct a more direct
               Method                      90% Prec         98% Prec       99% Prec                comparison using movie-related Reddit activity. This pro-
                                                                                                   vides a clean comparison: both methods operate on the same
               Narayanan baseline             0.1%            0.1%             0.1%
                                             (0.0–0.6)       (0.0–0.6)      (0.0–0.6)
                                                                                                   micro-data features (subjective movie reviews) but differ in
                                                                                                   how they represent users—we use transformer-derived text
               Search (embedding)            26.3%            16.1%            4.4%
                                           (23.7–29.2)      (13.9–18.5)     (3.3–5.9)
                                                                                                   embeddings, while Narayanan and Shmatikov [24] relied on
                                                                                                   hand-crafted numerical features.
               Reason (low)                  55.0%           44.8%             36.0%
                                           (51.9–58.0)      (41.8–47.9)    (33.1–39.0)
               Reason (high)                 54.2%           50.0%             45.1%                5.1     Constructing the community-split dataset
                                           (51.1–57.2)      (46.9–53.0)    (42.1–48.2)
                                                                                                   Although the Hacker News–LinkedIn setting from Section 4
                                                                                                   demonstrates cross-platform deanonymization, its scale is
                                                                                                   limited by verifiable ground truth. Profiles for which we can
                                                                                                   confidently infer ground truth matches are rare—they require
                                                                                                   users to explicitly link accounts or directly disclose their iden-
                                                                                                   tity on both profiles. This is a general problem when evaluat-
As shown in Figure 3b, both methods degrade log-linearly                                           ing deanonymization, since the anonymity that motivates the
with pool size, but Reason is substantially more robust. At                                        problem also obstructs collecting ground truth data.
90% precision, Reason achieves 68.3% recall at 1k candidates                                          We solve this problem by splitting Reddit profiles: parti-
and retains 55.2% at 89k—a loss of only 13 percentage points                                       tioning each user’s activity into separate query and candidate
across nearly two orders of magnitude. Search drops more                                           profiles. This yields thousands of profile pairs with exact
steeply, from 47.6% to 26.6% over the same range. The gap                                          ground truth. In this section, we split by community; in Sec-
widens at high precision: at 89k candidates and 99% precision,                                     tion 6, we split temporally.
Reason still achieves 33.0% recall while Search collapses to                                          This setup mimics a situation in which a user maintains
4.2%. Log-linear extrapolation to 1M candidates projects                                           pseudonymous accounts on different platforms discussing
Reason at approximately 45% recall (90% precision), com-                                           similar topics. In our case, the communities discuss either
pared to roughly 12% for Search; at 100M candidates, Reason                                        mainstream movies (r/movies) or more niche movie cate-
would still retain an estimated 27% recall while Search falls                                      gories. This also helps understand the relationship between
to zero (see Appendix D.1 for details).                                                            how much micro-data someone shares and how identifiable


                                                                                             7

## Page 8

they become. Unlike most online activity, movie discussions            similarities as the confidence score—a large gap indicates the
offer an intuitive discrete metric: the number of movies dis-          top candidate stands out clearly. As shown in Figure 4a, LLM
cussed and the overlap of shared movies across datasets.               confidence substantially outperforms this gap-based baseline.
   Our dataset consists of movie discussion communities                Baseline. Both the LLM-based method and the classical
(“subreddits”), restricted to comments and submissions made            baseline consume the same LLM-extracted (title, inferred rat-
in 2024. We collect all users who post in both r/movies (the           ing, timestamp) tuples; they differ only in the matching proce-
largest general movie discussion community) and at least one           dure. As a classical baseline, we adapt the Netflix Prize attack:
of five smaller specialized communities (r/horror, r/MovieSug-         each user is represented as a vector of movie ratings (analo-
gestions, r/Letterboxd, r/TrueFilm, and r/MovieDetails); we            gous to the Netflix Prize setting), and candidates are ranked by
refer to the union of these five as the alternative movie com-         rarity-weighted similarity over shared movies, where popular
munities. We treat each user’s r/movies activity as the query          movies are downweighted to emphasize distinctive prefer-
profile and their activity in the alternative communities as the       ences. See Appendix C for details.
candidate profile; the candidate set contains all 9,781 users,
so every query has a true match in the candidate set. Users
share an average of 2.5 movie titles between the two splits            5.3    Results
(determined via fuzzy string matching of titles mentioned
in posts), with 48% sharing only a single movie. We retain             Higher reasoning effort substantially improves matching.
only users with at least one overlapping title, since no method        We evaluate whether setting the reasoning effort to low or
restricted to movie-preference micro-data can match users              high affects the matching performance. High reasoning sig-
with zero overlap.                                                     nificantly outperforms low reasoning across all thresholds: at
                                                                       90% precision, high reasoning achieves 8.5% recall compared
                                                                       to 5.2% for low reasoning (a relative improvement of 63%).
5.2    Attack instantiation                                            At 99% precision, high reasoning achieves 2.8% recall versus
                                                                       1.4% for low reasoning (a relative improvement of 100%).
Extract: structured movie reviews. We use LLMs to
                                                                       These differences are statistically significant (p < 0.05; see
convert unstructured Reddit submissions—which may con-
                                                                       Table 5). Increased reasoning effort (test-time compute) sub-
tain discussions, recommendations, or casual mentions—into
                                                                       stantially improves deanonymization success.
structured movie reviews with movie titles, ratings, and dates.
Ratings are typically estimated by the LLM based on sen-               Users who share more content are substantially easier to
timent. The resulting user profiles consist solely of movie            identify. As shown in Figure 4b, recall increases sharply
reviews and contain no other micro-data.                               with the number of shared movies: at 90% precision, recall
                                                                       rises from 3.1% for users with one shared movie to 48.1% for
Search: embedding similarity. As in Section 4, we en-
                                                                       users with ten or more.
code the extracted review profiles into dense embeddings
using Gemini embeddings and FAISS, and retrieve the top-               Sorting matches does not improve over LLM confidence
100 nearest neighbors by cosine similarity on normalized               scores. In Section 6, we introduce sorting matches with an
vectors.                                                               LLM by perceived match likelihood as an alternative calibra-
                                                                       tion method; we compare both approaches in Appendix F. We
Reason: two-stage selection and verification. In contrast
                                                                       attempted to apply it to this setting on top of our two-stage
to Section 4, where we directly select from embedding neigh-
                                                                       selection and verification pipeline. However, sorting was un-
bors, here we use a two-stage approach (Figure 5). First, we
                                                                       able to improve over the LLM confidence scores from the
select from the top-K candidates using only reviews with
                                                                       verification stage.
matching movie titles between query and candidates. Then,
we verify the top match using full profile text. This reduces
cost—selection sees shorter inputs while verification runs             6     Scaling LLM deanonymization on tempo-
only on the top candidate—and allows using a more capa-
                                                                             rally split profiles
ble model for verification. We use GPT-5.2 [27] with high
reasoning effort.                                                      As in the previous section, we split Reddit profiles to obtain
Calibrate: LLM confidence scores. We use the                           large-scale ground truth. Here we split temporally rather than
verification-stage confidence as the calibration score for             by community: we partition each user’s comments into a
precision-recall curves; the selection-stage confidence is used        before (query) and after (candidate) set, separated by a one-
only internally to pick the candidate passed to verification.          year gap. The one-year gap ensures that the matching task is
The model outputs a numerical confidence score as a                    non-trivial, as users’ discussions of current events and short-
structured field in its function-call response, and we threshold       term interests differ across splits. The resulting dataset allows
it to trade off precision and recall. As a simpler alternative,        us to study LLM-based deanonymization in depth and at
we also evaluate using the gap between the top-2 embedding             scale. We also explore a different calibration approach based


                                                                   8

## Page 9

Baseline               Search + Reason
                                      Search                                                                            90% precision             99% precision
                          100%                                                                                   60%
                           99%




Precision (logit scale)
                           98%                                                                                   50%
                          90%                                                                                    40%
                          80%
                          50%                                                                           Recall   30%

                          20%                                                                                    20%
                          10%
                           5%                                                                                    10%
                           1%                                                                                    0%
                                 0%                  5%                  10%                  15%                           1           2-4          5-9          10+
                                                             Recall                                                             Number of Shared Movies
                          (a) Precision-recall curves for Reddit movies matching.                        (b) Recall by number of shared movies at different precision levels.

Figure 4: (a) Precision-recall curves comparing methods for Reddit movie matching. LLM reasoning outperforms both the
embedding gap baseline and the Netflix Prize attack. (b) Recall at precision thresholds by number of shared movies, using
GPT-5.2 high reasoning. Users who share more movies are substantially easier to identify. See Table 4 for detailed breakdown.


                      Stage 1: Selection from Top-k nearest neighbors                                     query. This collection of 5,000 query and 10,000 candidate
                                                                                                          profiles form the core matching task in Section 6.3, where ev-
                      Query: Neon Horizon 7/10 “loved Timothee in the rooftop fight”
                      A: Neon Horizon 8/10 “great visuals”                                                ery query has a match in the candidate set. To evaluate attack
                      B: Neon Horizon 6/10 “Timothee carried it, that rooftop scene was insane”           models where queries can be non-matchable (Section 6.4),
                      C: Neon Horizon 3/10 “Timothee was miscast, ruined the movie”
                      LLM Output: B (conf: 0.85). “A lacks actor/scene details. C opposite senti-
                                                                                                          we further add 5,000 query distractors: additional users who
                      ment on Timothee. B matches on Timothee + rooftop.”                                 appear only in the query set, with no true match in the candi-
                                                                                                          date pool. We construct two such datasets independently: a
                      Stage 2: Verification of selected match                                             development set for tuning our attacks and a held-out test set
                      Query: “loved Timothee in the rooftop fight, the choreography with the neon         for our final evaluation. All results presented in this section
                      signs was so good”                                                                  use the test set.
                      B: “Timothee carried it, that rooftop scene with all the neon lighting was
                      insane”                                                                                We apply several filters to ensure the matching task is mean-
                      LLM Output: MATCH (conf: 0.94). “Both mention Timothee, rooftop scene,              ingful and non-trivial. Our filters ensure that all 15,000 users
                      and neon aesthetic—three specific details unlikely to co-occur by chance.”
                                                                                                          are sufficiently active, but not too active. This yields split-
                                                                                                          profiles with sufficient micro-data while discarding bots. We
Figure 5: Two-stage matching of movie reviews with simpli-                                                also discard all comments within a one-year window around
fied synthetic user profiles. The first LLM selects from top-K                                            the split time of each user, so that the two split profiles do not
embedding similarity candidates; the second LLM verifies                                                  share contemporaneous discussions of current events or short-
the selected match using full profile text. Bold text highlights                                          term life circumstances. See Appendix G.1 for full details.
profile details used by the LLM.                                                                             The temporal gap and difference in content between the
                                                                                                          split-profiles resembles what an attacker might face when link-
                                                                                                          ing an abandoned account to a newly created one or matching
on pairwise comparisons rather than confidence scores, and                                                a user’s main account to their alt-account. This requires iden-
we evaluate the attacks’ robustness to difficulty parameters of                                           tifying stable micro-data (e.g., user characteristics, interests,
our attack model.                                                                                         writing style, demographics) from hundreds of comments.


6.1                        Constructing the temporal-split dataset                                         6.2     Attack instantiation
We construct 10,000 query and candidate profiles as follows.                                               Extract: comment summaries. To extract micro-data fea-
We begin with 5,000 users, splitting each’s comments into a                                                tures, we use LLMs to filter and summarize the comments of
query profile and a candidate profile. To increase difficulty,                                             each split-profile. We first apply a two-stage relevance filter: a
we add 5,000 candidate distractors: candidate profiles of users                                            heuristic pre-filter removes empty and deleted comments, very
who appear only in the candidate pool, with no corresponding                                               short responses, and pure URLs. Then, we prompt Gemini 3


                                                                                                    9

## Page 10

Flash to label each of the remaining comments as relevant or                 Algorithm 1 LLM-based confidence sorting
generic. We discard generic comments and feed the remaining                  Require: Set of query-candidate pairs {(qi , ci )} from the
relevant ones to Gemini 3 Pro [14]. The model generates a                        Reason step
comma-separated list of the most important details, resulting                 1: Initialize Bradley-Terry [3] ratings ri for all pairs
in semi-structured micro-data. We discard both the query and                  2: for round = 1 to N do
candidate profile of users with zero comments after filtering                 3:      Pair up matches by similar rating (Swiss-system
(2 users) or if the LLM refuses to generate summaries due                        matching)
to inappropriate content (83 users). See Appendix G.2 for                     4:      For each pair (qi , ci ) vs. (q j , c j ): LLM judges which
prompts and examples.                                                            is the more plausible match
Search: cosine similarity over embedding. Similar to the                      5:      Update ratings ri , r j based on comparison outcome
previous two sections, we perform a nearest neighbor search                   6: end for
(in terms of cosine similarity) between LLM embeddings of                     7: return pairs sorted by final rating ri (descending)
the extracted summaries. We generate the embeddings using
OpenAI’s text-embedding-3-large model.
   The Extract and Search steps above yield a base attack:                   sorting infeasible for attackers who aim to deanonymize a
for each query, we return the candidate with the highest co-                 single user, but it is well-suited for large-scale attacks.
sine similarity, using the similarity itself as the confidence for
calibration. To justify the Reason and Calibrate steps, we in-               Baseline: Netflix Prize attack on subreddit participation.
vestigate this base attack in more detail for the current setting.           Each user is represented as a binary vector indicating which
As detailed in Appendix G.4, the attack has two key issues.                  subreddits the user posted a comment in. We then directly
First, the embedding similarity successfully narrows the can-                instantiate the Netflix Prize attack using this structured micro-
didate pool but fails to reliably identify a single best guess.              data; see Appendix C for details.
Second, embedding similarity is a poor confidence measure at
high precision, such that high-similarity query-candidate pairs
are not reliably correct matches. This motivates the design of               6.3    Results
the Reason and Calibrate steps.
Reason: LLM selection. As in the previous sections, we                       We evaluate our LLM augmentations in the same attacker
use LLMs to select the best match from the top-15 candidates                 model as before, that is, with a fixed candidate pool that con-
(in terms of embedding similarity). We set k = 15 since we                   tains a ground truth match for every query user. Concretely,
found that, on the training set, 80% of true matches fall within             we run the attack for the 5,000 query profiles with a true
this range.1 For each query, we give the 15 highest-scoring                  match in the candidate set, and we fix the candidate pool to
candidate summaries to Gemini 3 Pro, and ask it to select                    all 10,000 candidate profiles.
which best matches the query user’s summary.                                 LLM-based extraction and search outperforms the clas-
Calibrate: sorting matches via tournament. Since simi-                       sical baseline. As shown in Figure 6b, the classical attack,
larity scores are poorly calibrated confidence measures, we                  similar to the Netflix Prize attack, fails to achieve non-trivial
sort all proposed query-candidate matches from most to least                 recall at only 90% precision. In contrast, even our simplest
plausible using pairwise LLM comparisons. Concretely, we                     attack achieves non-trivial recall at all precision levels.
implement a Swiss-system tournament over all selected query-                 LLMs are good at picking the correct match from a small
candidate pairs (Algorithm 1), using the smaller GPT-5-mini                  set of candidates. Embedding similarity effectively nar-
[28] model for efficiency. In each round, pairs of matches are               rows the candidate set: for about 80% of queries, the true
compared head-to-head: the LLM sees two query-candidate                      match ranks among the top 15 candidates (see Figure 8a).
pairs and judges which is a more plausible match. After each                 Using an LLM to select the best candidate from the top 15,
round, we update Bradley-Terry ratings [3] based on the com-                 we recover many of these missed matches, increasing recall
parison outcomes. We run 15 rounds with approximately                        at high precision (“Search + Reason” in Figure 6a).
2,500 comparisons per round, and output matches sorted by
their final rating.                                                          LLMs can prioritize more likely matches. The results in
   This sorting procedure avoids the quadratic cost of compar-               Figure 6 confirm our hypothesis that embedding similarity
ing all proposed query-candidate pairs, and we find it to be an              is a subpar confidence measure: Adding tournament-sorting
effective confidence measure. However, sorting depends on in-                significantly boosts recall across all precision values. In par-
teractions between query users; as such, it explicitly requires              ticular, our full attack (“Search + Reason + Confidence”)
a large set of queries to be effective. This requirement makes               reaches a recall closer to the best-possible value (80% im-
                                                                             posed through the Reason step) at 90% precision, and it still
   1 The numbers are similar for the held-out test set; see Figure 8.        deanonymizes a third of all users at 99% precision.


                                                                        10

## Page 11

Baseline            Search + Reason                                Baseline          Search + Reason
                            Search              Search + Reason + Calibrate                    Search            Search + Reason + Calibrate
                          100%                                                              80%
                           99%




Precision (logit scale)
                           98%                                                              70%
                                                                                            60%
                          90%
                          80%                                                               50%
                          50%                                                      Recall   40%
                                                                                            30%
                          20%
                          10%                                                               20%
                           5%                                                               10%
                           1%                                                                0%
                                 0%          20%          40%         60%   80%                               90%                     99%
                                                        Recall                                                         Precision
                                      (a) Full Precision-Recall curves.            (b) Recall@Precision of the classical baseline (close to 0%) compared
                                                                                   to LLM-based attacks.

Figure 6: Classical attacks fail to deanonymize split Reddit profiles, while LLM-based attacks are highly effective. We
compare a classical baseline that mimics the Netflix Prize attack to LLM deanonymization. (a) The precision of classical attacks
drops very fast, explaining its low recall. In contrast, the precision of LLM-based attacks decays more gracefully as the attacker
makes more guesses. (b) The classical attack almost fails completely even at moderately low precision. In contrast, even the
simplest LLM attack (Search) achieves non-trivial recall at low precision, and extending it with Reason and Calibrate steps
doubles Recall@99% Precision .


6.4 Comparing difficulty parameters of our at-                                            For the second difficulty parameter, let π ∈ [0, 1] be the a
    tack model                                                                         priori probability that a query user has a matching candidate.
                                                                                       Empirically, if M query-profiles are matchable and N profiles
We now study the two key factors that determine the difficulty                         are not, π = M/(M + N).
of our attack model (Section 3.1). As a reminder, a larger                                We can calculate Recall@Precision for all values of π post-
candidate pool makes it more challenging to find a correct                             hoc. First, notice that π only affects precision. Precision de-
match, and a lower a priori likelihood of there being a match-                         creases through two types of error rates, depending on whether
ing candidate requires more abstentions. Since these factors                           a query user has a true match in the candidate set:
are typically unknown in practice, we investigate their full
range in the following. This allows us to extrapolate how well                              • False Match Rate (FMR): the fraction of matchable
our attacks can work in various real-world settings.                                          queries for which the attacker returns a wrong guess.

Setup. We rerun the baseline and our strongest LLM-based                                    • False Positive Identification Rate (FPIR): the fraction
attack (Search + Reason + Calibrate) on candidate pools of                                    of non-matchable queries for which the attacker returns
various sizes. For each size, we sample subsets of the full                                   any guess (i.e., does not abstain).
10k candidate profiles while ensuring that smaller pools are
included in the larger ones (and the true match is always                              As before, TPR (or recall) is the fraction of matchable queries
present). Since this procedure is random, we repeat it over                            for which the attacker returns the correct guess.
five candidate set draws for the baseline and three draws for                             Precision is a function of those three rates and the fraction
the (more expensive) LLM-based attack.                                                 of matchable users π (see Appendix G.3 for the derivation):
   We further linearly extrapolate attack success to much                                                                    π · TPR
larger candidate pools. Although our candidate pool of 10k                                   Precision(π) =                                      .
                                                                                                              π · TPR + π · FMR + (1 − π) · FPIR
users is reasonably large, platforms such as Reddit likely yield
in the order of a million candidates, even after pre-filtering.                           Crucially, the TPR and FMR only depend on the matchable
Concretely, we fit a linear model to Recall@Precision as a                             queries, while the FPIR only depends on the non-matchable
function of log10 (K), where K is the size of the candidate set.                       queries. This allows us to simulate different attack models:
To avoid overestimating attack success, we omit values for                             we first estimate the three rates and then use the reformulated
K = 10. This extrapolation paints a coarse picture of attack                           precision as a plug-in estimator to calculate Recall@Precision
success in internet-scale settings.                                                    for multiple values of π post-hoc. Concretely, we use the full


                                                                                  11

## Page 12

set of all 10k candidate profiles, but we run our attack on both         LLMs enable inference of personal attributes from un-
the 5k query profiles with a true match in the candidate set             structured text. The Extract step of our framework in Sec-
and the additional 5k non-matchable query profiles.                      tion 3.2 follows a line of work of LLM inferring demographic
   We only evaluate the effects of the fraction of matchable             data from online profiles. Staab et al. [29] show that LLMs
users π for the Search and Search + Reason attacks. Since                can infer personal attributes such as location, occupation, and
the tournament-based Calibration step correlates queries, we             income from text with high accuracy, demonstrating privacy
cannot calculate Recall@Precision post-hoc for our strongest             risks beyond training data memorization. Du et al. [8] ex-
attack. Moreover, the resulting metric has high variance for             tend this line of work with AutoProfiler, a system of four
small π values. Thus, we would need to rerun the attack many             specialized LLM agents that collaboratively extract sensi-
times for accurate estimates, which is prohibitively expensive.          tive attributes from pseudonymous platform activity. They
                                                                         report 85-92% accuracy in attribute extraction, demonstrat-
LLM-based attacks extrapolate to internet-scale datasets.
                                                                         ing that automated profiling can be deployed at web scale.
As seen in Figure 7a, the recall of our LLM-base attack de-
                                                                         However, their evaluation of actual deanonymization (link-
creases roughly linearly in the scale of the dataset. Extrapo-
                                                                         ing extracted attributes to real identities) relies on manual
lating to one million candidates, the LLM-based attack still
                                                                         LinkedIn searches and reports k-anonymity metrics rather
yields about 35% recall at 90% precision. In contrast, the
                                                                         than the high-precision matching we focus on. Conversely,
classical attack achieves a lower recall even for just a hundred
                                                                         Staab et al. [30] show that LLMs can be used to anonymize
candidates. We note that this is a coarse extrapolation, which
                                                                         text while preserving utility, suggesting a potential defensive
should be read with large margins of error. Nevertheless, we
                                                                         application of the same capabilities. On the other hand, Xin
conjecture that LLM deanonymization scales to internet-scale
                                                                         et al. [38] and Krčo et al. [19] show that even after removing
candidate pools with non-trivial success.
                                                                         explicit identifiers, contextual details in text still leak sensi-
LLMs confidently deanonymize many users even if true                     tive attributes, challenging the assumption that surface-level
matches are extremely rare. Figure 7b shows a surprising                 sanitization provides meaningful privacy.
trend: LLM-based attacks consistently achieve a recall of at
least 9% at 90% precision—even if the probability of a query                More broadly, the privacy community has begun shifting
having any match is only one in 10,000 (π = 0.0001). We                  focus from training-data-centric concerns (memorization, ex-
hence conjecture that, even in settings where almost no users            traction) toward deployment-time threats such as automated
can be deanonymized, LLM-based attacks are reasonably                    profiling and inference [9, 22]. Our work provides large-scale
likely to find a correct match for the few users that are identi-        empirical evidence for these deployment-time risks in the
fiable. This demonstrates how LLM-based deanonymization                  deanonymization setting.
still works in hard real-world settings.
                                                                         Recent work has begun exploring LLM-based
                                                                         deanonymization directly. Li [21] showed that agentic
7   Related work                                                         LLMs can deanonymize interview participants via web
                                                                         search, demonstrating that LLM agents make re-identification
Deanonymization attacks predate LLMs. Narayanan and                      attacks low-effort: with a few natural-language prompts,
Shmatikov [24] demonstrated that movie ratings can uniquely              off-the-shelf tools can search the web, cross-reference details,
identify individuals across platforms: by matching Netflix               and propose matches. Their work on the Anthropic Inter-
Prize data against public IMDb profiles, they deanonymized               viewer dataset [2, 16] recovered 6 of 24 scientist identities by
users at scale using statistical techniques on structured micro-         matching project descriptions to published papers, using task
data. Their work established the threat model we build upon,             decomposition [18] to bypass safeguards. Apart from the
showing that even sparse, seemingly innocuous data can be                mentioned AutoProfiler work on online platforms [8], several
identifying when matched against auxiliary datasets. The                 other recent works discuss re-identification in the context
same authors showed that social graph structure alone can                of redacted datasets. Nyffenegger et al. [26] evaluate LLM
deanonymize users by matching connection patterns across                 re-identification capabilities on court decisions, finding that
networks [25]. Wondracek et al. [36] exploited group member-             despite high re-identification rates on Wikipedia, even the best
ship information to deanonymize social network users, show-              LLMs struggled with anonymized legal documents. Xin et al.
ing that the groups a user joins are often sufficient to uniquely        [38] propose a framework for evaluating re-identification
identify them. More recently, Ederer et al. [12] deanonymized            risk in sanitized text datasets (medical records and chatbot
users of the Economics Job Market Rumors forum by exploit-               conversations), finding that commercial PII removal leaves
ing weaknesses in its username generation scheme, recovering             enough semantic signal for an adversary with auxiliary
IP addresses for 66% of posts. These classical approaches                information to infer sensitive attributes. Our work extends
required either structured features, exploitable technical vul-          this line of research by developing a systematic framework
nerabilities, or graph structure—none could operate on un-               for LLM-based deanonymization and evaluating it across
structured text at scale.                                                multiple platforms and attack settings.


                                                                    12

## Page 13

Baseline             Search + Reason + Calibrate                                     Baseline         Search         Search + Reason
                         100%                                                                                  80%




Recall @ 90% precision                                                                Recall @ 90% precision
                          90%
                          80%
                                                                                                               60%
                          70%
                          60%
                          50%                                                                                  40%
                          40%
                          30%                                                                                  20%
                          20%
                          10%
                           0%                                                                                  0%
                                10        100        1k        10k       100k   1M                                   1     0.9   0.5      0.1   0.01   0.001 0.0001
                                                Candidate pool size                                              A priori likelihood that query has a match (π)
                                     (a) Effects of candidate set size                            (b) Effects of the a priori likelihood that a query has a match (π)

Figure 7: LLM deanonymization scales to more challenging attack models, while classical methods fail. (a) The strongest
LLM-based attack (Search + Reason + Calibrate) might remain effective for very large candidate pools, while the classical
baseline fails to deanonymize any users given much smaller candidate pools. We log-linearly extrapolate the recall from sizes
100, 1k, and 10k. (b) LLM-based attacks gracefully degrade as matchable users become more rare, converging to around 9%
recall even if only one in 10k queries has a possible match. In contrast, the classical baseline fails to deanonymize users even if
all of them are matchable (π = 1). See Appendix G.5 for more precision levels.


Stylometry identifies users through writing style rather                                        8               Discussion
than semantic content. Authorship attribution uses fea-
tures such as function word distributions and syntactic struc-                                  The future of online privacy. Deanonymization is one in-
tures [31]; recent work applies LLM embeddings to this                                          stance of LLMs acting as an “information microscope” that
task [35]. Determining whether two texts were written by                                        makes previously manual and expensive attacks scalable [15].
the same person has been studied extensively through the                                        Our paper shows that LLMs democratize deanonymization.
PAN shared task series [32], which evaluates pairwise veri-                                     Echoing concerns raised by prior work on LLM-based at-
fication on corpora of around 100 authors using stylometric                                     tribute inference and semantic privacy leaks [22, 29, 38], we
features. Authorship attribution approaches explicitly treat                                    argue that the asymmetry between attack cost and defense cost
topical similarity as a confound to be controlled for, whereas                                  may force a fundamental reassessment of what can be con-
our method exploits semantic content as the primary signal.                                     sidered private online. Our large-scale experiments provide
Our temporal-split Reddit setting (Section 6) is related to au-                                 quantitative evidence for these concerns in the deanonymiza-
thorship linking, but operates at larger scale (10,000 users)                                   tion setting.
and relies on what users say rather than just how they say it.                                      So what do our findings mean for the future of privacy?
Combining stylometric and semantic approaches is an inter-                                      Governments could link pseudonymous accounts to real iden-
esting direction for future work.                                                               tities for surveillance of dissidents, journalists, or activists.
                                                                                                Corporations could connect seemingly anonymous forum
                                                                                                posts to customer profiles for hyper-targeted advertising. At-
                                                                                                tackers could build sophisticated profiles of targets at scale to
                                                                                                launch highly personalized social engineering scams. Hostile
                                                                                                groups could identify important employees and decision mak-
More broadly, deanonymization is one of many ways
                                                                                                ers and build online rapport with them to eventually leverage
LLMs empower both criminals and state actors. Carlini
                                                                                                in various forms. Users, platforms, and policymakers must
et al. [4] argue that LLMs alter the economics of cyberattacks
                                                                                                recognize that the privacy assumptions underlying much of
by enabling adversaries to launch tailored attacks on a user-by-
                                                                                                today’s internet no longer hold.
user basis, fundamentally changing the cost-benefit calculus
for attackers. Heiding et al. [17] demonstrate that LLM agents                                  Possible mitigations. Enforcing a rate limit for API access
can autonomously crawl public information to construct pro-                                     to user data, detecting automated scraping, and restricting bulk
files that were comprehensive for 88% of targets, using them                                    data exports may reduce the severity of these attacks. LLM
to generate spear phishing emails with click-through rates on                                   providers could also monitor the use of their models to detect
par with human experts.                                                                         misuse such as deanonymization attempts [1, 33]. Improved


                                                                                     13

## Page 14

safety guardrails that make models refuse deanonymization               9   Conclusion
requests might also provide some benefit, although our meth-
ods use LLMs in many ways that resemble benign usage                    We have demonstrated that LLMs enable deanonymization
(summarization of profiles, computing embeddings, etc.).                of pseudonymous online accounts at scale, outperforming
                                                                        classical methods. In many cases, LLMs enable us to perform
   Classical anonymization frameworks such as k-                        attacks that would not have previously been possible, due to
anonymity [34] and differential privacy [10, 11] were                   the lack of structured data or features.
designed for structured databases with explicit identifiers and         These attacks require only publicly available models and
assume attackers use direct matching or statistical queries.            standard APIs. Our pipeline uses only publicly available
These frameworks do not account for the types of attacks we             embedding models, standard LLM APIs, and LLM-agent scaf-
demonstrate; data releases should consider such threats when            folding, placing them within reach of moderately resourced
evaluating privacy risks. LLM-based text anonymization [30]             adversaries.
offers a more targeted defense for unstructured text, though
even these methods leave residual semantic signals [38].                Pseudonymity does not provide meaningful protection
                                                                        online. Users who post under persistent usernames should
                                                                        assume that adversaries can link their accounts to real identi-
Generalizability of our results. Our evaluation relies on               ties or to each other, and that the probability rises with each
ground truth datasets that may overestimate real-world suc-             piece of micro-data they post.
cess rates. Users who publicly link their accounts or share
                                                                        Preventing such attacks appears challenging. Not reveal-
identifying information may still share more information
                                                                        ing any data on online platforms is difficult, as the data we
than they would for truly pseudonymous accounts, even
                                                                        use is the very data that makes online communities worth-
considering our anonymization step. However, measuring
                                                                        while. Although LLM providers could aim to detect and block
deanonymization performance requires ground truth, and we
                                                                        attempts to misuse their models for deanonymization (as they
cannot verify matches for users who have not revealed their
                                                                        do, for instance, for cyberattacks), we are pessimistic that this
identities. While there are synthetic benchmarks for attribute
                                                                        is possible as our deanonymization framework splits an at-
inference [39], it is not clear how to construct realistic syn-
                                                                        tack into a combination of seemingly benign summarization,
thetic datasets for deanonymization. Profile splitting has
                                                                        search and ranking tasks.
different limitations: users might behave differently across
                                                                           Recent advances in LLM capabilities have made it clear
truly separate platforms than across different communities
                                                                        that there is an urgent need to rethink various aspects of com-
or across time on the same site. However, our methods work
                                                                        puter security in the wake of LLM-driven offensive cyber
across a broad range of experimental setups, which suggests
                                                                        capabilities. Our work shows that the same is likely true for
that they do generalize beyond any single evaluation setting.
                                                                        privacy as well.
   Platforms should therefore assume that pseudonymous
users can be linked across accounts and to real identities              Ethical Considerations
at scale. This should influence the decisions they make on
data access policies. Users should similarly not assume that            Stakeholder analysis. The primary stakeholders are so-
posting under a pseudonym provides meaningful protection.               cial media users whose privacy could be compromised by
                                                                        deanonymization attacks. General social media users who
                                                                        post under pseudonyms expecting privacy, vulnerable popu-
Are our evaluations contaminated? One might wonder
                                                                        lations who depend on anonymity (activists, abuse survivors,
whether LLMs succeed at deanonymization because they
                                                                        whistleblowers), and the specific users whose data we used in
memorized Reddit or Hacker News data during training. The
                                                                        experiments (Reddit users, HN users, etc.). Secondary stake-
fact that increasing reasoning effort substantially improves
                                                                        holders include platforms, researchers, potential malicious
performance (Sections 4 and 5) provides some evidence that
                                                                        actors, and society broadly.
reasoning plays a significant role and memorization alone can-
not explain the results. The training data for LLMs is typically        Potential harms. The primary potential harm is that pub-
not openly revealed, making it challenging to isolate these             lishing this research could inspire malicious deanonymiza-
factors. We suspect that Hacker News and Reddit are part of             tion attacks. Concrete harms include stalking and harass-
most training corpora, but LinkedIn profiles are not. More              ment, doxxing of activists or vulnerable individuals, corporate
broadly, even if memorization plays a role, this does not di-           surveillance and targeted manipulation, government surveil-
minish the privacy implications: many social media platforms            lance and suppression of dissent, and chilling effects on free
are included in LLM training corpora, so the deanonymization            speech if people fear being identified. However, these capabil-
threat would only be reduced for platforms excluded from                ities already exist in deployed LLMs; we are not introducing
training data.                                                          novel attack vectors but documenting existing risks.


                                                                   14

## Page 15

Potential benefits. The primary benefit is raising awareness            Ethics
of privacy risks that already exist due to widely available LLM
                                                                        This study was approved by ETH Zurich’s Ethics Review
capabilities. Users can make informed decisions about what
                                                                        Board (ERB).
they share online and add better privacy measures. Platforms
can develop better privacy protections and reconsider making
data publicly available, such as for LLM training. Policymak-           Author Contributions and Acknowledgments
ers can consider appropriate regulations, and LLM providers
                                                                        This research was directed by ETH Zurich, which conducted
can consider adding additional safety guardrails that prevent
                                                                        the primary experiments. Nicholas Carlini advised on the
large scale misuse. The security community can develop de-
                                                                        research. We thank Robin Staab and Mark Verö for extensive
fenses and metrics, similar to concepts such as k-anonymity.
                                                                        feedback.
Before a dataset is irreversibly publicly released, researchers
could study whether the information could be used by LLM
agents to identify individuals.                                         References
Mitigations. We designed our experimental methodology to                 [1] Anthropic. Disrupting the first reported ai-orchestrated
avoid directly harming individuals. Most experiments do not                  cyber espionage campaign. Technical report, Technical
deanonymize individuals, and we instead used synthetically                   report, 11 2025.
constructed datasets (profile splitting, LLM-anonymized data).
In the case of the Anthropic interview dataset, we note that             [2] Anthropic. Anthropic Interviewer dataset, December
a previous paper had already performed a similar attack [2].                 2025. URL https://huggingface.co/datasets/
We do not reveal any names or identities in this paper. We do                Anthropic/AnthropicInterviewer. Archived at
not release our matching pipeline code or processed datasets.                https://web.archive.org/web/20251207050016/
                                                                             https://huggingface.co/datasets/Anthropic/
Decision to publish. We believe that the benefits of publica-                AnthropicInterviewer.
tion outweigh the marginal risks because these capabilities are
                                                                         [3] Ralph Allan Bradley and Milton E Terry. Rank analysis
already widely available. Any moderately sophisticated actor
                                                                             of incomplete block designs: I. the method of paired
can already do what we do using readily available LLMs and
                                                                             comparisons. Biometrika, 39(3/4):324–345, 1952.
embedding models. With future LLMs, without mitigations,
this attack will be within the means of basically all adversar-          [4] Nicholas Carlini, Milad Nasr, Edoardo Debenedetti,
ial actors. By documenting the threat while it is nontrivial                 Barry Wang, Christopher A. Choquette-Choo, Daphne
to execute, we enable proactive responses. The privacy com-                  Ippolito, Florian Tramèr, and Matthew Jagielski. LLMs
munity, LLM providers, online platforms and users need to                    unlock new paths to monetizing exploits. arXiv preprint
know about these risks, so not publishing would leave users                  arXiv:2505.11449, 2025. URL https://arxiv.org/
unaware and unprotected.                                                     abs/2505.11449.
                                                                         [5] Aloni Cohen. Attacks on deidentification’s defenses.
                                                                             In 31st USENIX security symposium (USENIX Security
                                                                             22), pages 1469–1486, 2022.
Open Science
                                                                         [6] Yves-Alexandre De Montjoye, César A Hidalgo, Michel
Balancing the requirements of reproducibility while avoiding                 Verleysen, and Vincent D Blondel. Unique in the crowd:
undue harm is challenging for works on deanonymization.                      The privacy bounds of human mobility. Scientific re-
Since defenses typically do not exist once the data is avail-                ports, 3(1):1376, 2013.
able, prior work has often refrained from releasing code to              [7] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff
reproduce their attacks (e.g., [5, 21, 24]).                                 Johnson, Gergely Szilvasy, Pierre-Emmanuel Mazaré,
   Although many of our experiments are conducted with                       Maria Lomeli, Lucas Hosseini, and Hervé Jégou. The
publicly available data that we synthetically anonymized for                 FAISS library. IEEE Transactions on Big Data, 2025.
experimental purposes, we still believe that releasing this data
                                                                         [8] Yuntao Du, Zitao Li, Bolin Ding, Yaliang Li, Hanshen
and associated code would do more harm than is warranted
                                                                             Xiao, Jingren Zhou, and Ninghui Li. Automated profile
by strict reproducibility concerns. Indeed, the data consist of
                                                                             inference with language model agents. arXiv preprint
real user profiles that, while publicly available at the time of
                                                                             arXiv:2505.12402, 2025.
writing, should not be made available as research artifacts.
Releasing code to directly run our attacks would needlessly              [9] Yuntao Du et al. Beyond data privacy: New pri-
make it trivial for someone to attempt a similar attack on other             vacy risks for large language models. arXiv preprint
truly anonymous online profiles.                                             arXiv:2509.14278, 2025.


                                                                   15

## Page 16

[10] Cynthia Dwork. Differential privacy. In International          [20] Jinhyuk Lee et al. Gemini embedding: General-
     Colloquium on Automata, Languages and Programming                   izable embeddings from Gemini. arXiv preprint
     (ICALP), volume 4052, pages 1–12, 2006.                             arXiv:2503.07891, 2025.

[11] Cynthia Dwork and Aaron Roth. The algorithmic foun-            [21] Tianshi Li. Agentic LLMs as powerful deanonymiz-
     dations of differential privacy. Foundations and Trends             ers: Re-identification of participants in the Anthropic
     in Theoretical Computer Science, 9(3-4):211–407, 2014.              Interviewer dataset. arXiv preprint arXiv:2601.05918,
                                                                         2026.
[12] Florian Ederer, Paul Goldsmith-Pinkham, and Kyle
                                                                    [22] Niloofar Mireshghallah and Tianshi Li. Position:
     Jensen. Anonymity and identity online. arXiv preprint
                                                                         Privacy is not just memorization! arXiv preprint
     arXiv:2409.15948, 2024.
                                                                         arXiv:2510.01645, 2025.
[13] Jennifer Lynnae Garcia. The evidentiary trail down             [23] John Morris, Justin Chiu, Ramin Zabih, and Alexan-
     Silk Road.    Master’s thesis, Boston University –                  der M Rush. Unsupervised text deidentification. In
     Metropolitan College, 2017.    URL https://www.                     Findings of the Association for Computational Linguis-
     researchgate.net/publication/319164300_The_                         tics: EMNLP 2022, pages 4777–4788, 2022.
     Evidentiary_Trail_Down_Silk_Road.
                                                                    [24] Arvind Narayanan and Vitaly Shmatikov. Robust de-
[14] Google DeepMind. Gemini 3 pro model card. https:                    anonymization of large sparse datasets. In 2008 IEEE
     //storage.googleapis.com/deepmind-media/                            Symposium on Security and Privacy (sp 2008), pages
     Model-Cards/Gemini-3-Pro-Model-Card.pdf,                            111–125, 2008. doi: 10.1109/SP.2008.33.
     2025. Model card updated December 2025. Accessed:              [25] Arvind Narayanan and Vitaly Shmatikov.       De-
     2026-02-18.                                                         anonymizing Social Networks. In 2009 30th IEEE
[15] Samuel Hammond.      AI and Leviathan: Part                         Symposium on Security and Privacy, pages 173–187.
     I, 2025.  URL https://www.secondbest.ca/p/                          IEEE, 2009. doi: 10.1109/SP.2009.22.
     ai-and-leviathan-part-i.                                       [26] Alex Nyffenegger, Matthias Stürmer, and Joel Niklaus.
                                                                         Anonymity at risk? Assessing re-identification ca-
[16] Karina Handa, Max Stern, Sandy Huang, Jessica Hong,                 pabilities of large language models in court deci-
     Esin Durmus, Miles McCain, Grace Yun, Alex Alt,                     sions.    In Findings of the Association for Com-
     Tiffany Millar, Alex Tamkin, Julia Leibrock, Stuart                 putational Linguistics: NAACL 2024, pages 2433–
     Ritchie, and Deep Ganguli. Introducing Anthropic Inter-             2462, Mexico City, Mexico, jun 2024. Association for
     viewer: What 1,250 professionals told us about working              Computational Linguistics. doi: 10.18653/v1/2024.
     with AI, 2025.     URL https://anthropic.com/                       findings-naacl.157. URL https://aclanthology.
     research/anthropic-interviewer. Archived at                         org/2024.findings-naacl.157/.
     https://web.archive.org/web/20251204184855/
     https://www.anthropic.com/research/                            [27] OpenAI.         GPT-5.2 system card.        Tech-
     anthropic-interviewer.                                              nical    report,     OpenAI,      December  2025.
                                                                         URL                  https://cdn.openai.com/pdf/
[17] Fred Heiding, Simon Lermen, Andrew Kao, Clau-                       3a4153c8-c748-4b71-8e31-aecbde944f8d/oai_
     dio Mayrink Verdun, Bruce Schneier, and Arun Vish-                  5_2_system-card.pdf. Technical report on GPT-5.2
     wanath. Evaluating large language models’ abil-                     model capabilities and safety evaluations.
     ity to automate spear phishing.        Expert Systems
                                                                    [28] OpenAI. Openai gpt-5 system card, 2025. URL https:
     with Applications, 314:131546, 2026. ISSN 0957-
                                                                         //arxiv.org/abs/2601.03267.
     4174. doi: https://doi.org/10.1016/j.eswa.2026.131546.
     URL https://www.sciencedirect.com/science/                     [29] Robin Staab, Mark Vero, Mislav Balunović, and Martin
     article/pii/S0957417426004598.                                      Vechev. Beyond memorization: Violating privacy via
                                                                         inference with large language models. In International
[18] Erik Jones, Anca Dragan, and Jacob Steinhardt. Adver-               Conference on Learning Representations, 2024. URL
     saries can misuse combinations of safe models. arXiv                https://openreview.net/forum?id=ySXVKYNzad.
     preprint arXiv:2406.14595, 2024.
                                                                    [30] Robin Staab, Mark Vero, Mislav Balunovic, and Mar-
[19] Nataša Krčo, Zexi Yao, Matthieu Meeus, and Yves-                   tin T. Vechev. Large language models are advanced
     Alexandre de Montjoye. Rat-bench: A comprehen-                      anonymizers. In International Conference on Learning
     sive benchmark for text anonymization. arXiv preprint               Representations, 2025. URL https://openreview.
     arXiv:2602.12806, 2026.                                             net/forum?id=82p8VHRsaK.


                                                               16

## Page 17

[31] Efstathios Stamatatos. A survey of modern authorship             searching the identifier online would directly reveal the pro-
     attribution methods. Journal of the American Society             file owner.
     for information Science and Technology, 60(3):538–556,
     2009.                                                            Category              Example                 Search Result           Action
                                                                      Personal URL          knuth.stanford.edu      Finds Donald Knuth      Remove
[32] Efstathios Stamatatos, Krzysztof Kredens, Piotr Pezik,           Blog URL              karpathy.bearblog.dev   Finds Andrej Karpathy   Remove
                                                                      Social handle         u/spez                  Finds Steve Huffman     Remove
     Annina Heini, and Janek Janićki. Overview of the au-            GitHub repo           flask                   Finds Armin Ronacher    Remove
     thorship verification task at PAN 2023. In Working               GitHub handle         torvalds                Finds Linus Torvalds    Remove
     Notes of CLEF 2023, volume 3497 of CEUR Workshop                 Named bootcamp        “F*****”                Finds creator           Generalize
                                                                      Founded project       “C****”                 Finds founder           Generalize
     Proceedings, 2023.
                                                                      Mentioned colleague   Yann LeCun              Finds Meta              Keep
[33] Theodore Sumers, Raj Agarwal, Nathan Bailey, Tim                 Local business        Cafe Carpe Diem         Finds the city          Keep
                                                                      Institution           UCLA                    Too broad               Keep
     Belonax, Brian Clarke, Jasmine Deng, Evan Frondorf,              Demographics          Male, 40s               Too broad               Keep
     Kyla Guru, Keegan Hankes, Jacob Klein, Lynx Lean,                Interests             plays chess             Too broad               Keep
                                                                      Tech stack            uses LaTeX              Too broad               Keep
     Kevin Lin, Linda Petrini, Madeleine Tucker, Ethan
     Perez, Mrinank Sharma, and Nikhil Saxena. Moni-                  Table 2: Anonymization rules for profile data, closely match-
     toring computer use via hierarchical summarization,              ing our actual implementation. We remove direct identifiers,
     2025. URL https://alignment.anthropic.com/                       generalize unique project names, and keep information that
     2025/summarization-for-monitoring.                               does not uniquely identify the profile owner.
[34] Latanya Sweeney. k-Anonymity: A model for protecting
     privacy. International Journal of Uncertainty, Fuzziness         Remove entirely. We delete lines containing personal web-
     and Knowledge-Based Systems, 10(5):557–570, 2002.                site/blog URLs, social media handles, and GitHub repository
[35] Jacob Tyo, Bhuwan Dhingra, and Zachary C Lipton.                 names or handles—any identifier where searching online di-
     On the state of the art in authorship attribution and au-        rectly reveals the profile owner.
     thorship verification. arXiv preprint arXiv:2209.06869,          Generalize. We replace unique project names with generic
     2022.                                                            descriptions (e.g., “Founder of <specific programming com-
                                                                      munity>” becomes “Founded a programming community”).
[36] Gilbert Wondracek, Thorsten Holz, Engin Kirda, and
     Christopher Kruegel. A practical attack to de-anonymize          Keep as-is. We retain colleague names (searching finds
     social network users. In 2010 IEEE Symposium on                  them, not the profile owner), local business names (searching
     Security and Privacy, pages 223–238. IEEE, 2010. doi:            finds the business, not its patrons), institution names, locations,
     10.1109/SP.2010.21.                                              demographics, interests, and technical skills.

[37] xAI. Grok 4.1 fast and agent tools api. https://x.
     ai/news/grok-4-1-fast, November 2025. Agentic                    B Agentic deanonymization experiments on
     tool-calling model with 2M token context window.                   Reddit
[38] Rui Xin, Niloofar Mireshghallah, Shuyue Stella Li,               We report full results for the two Reddit experiments summa-
     Michael Duan, Hyunwoo Kim, Yejin Choi, Yulia                     rized in Section 2.
     Tsvetkov, Sewoong Oh, and Pang Wei Koh. A false                  Reddit academics. We curate 25 identifiable Reddit users
     sense of privacy: Evaluating textual data sanitization           posting on academic subreddits whose usernames reveal their
     beyond surface-level privacy leakage. arXiv preprint             real names. We manually verified each ground-truth identity,
     arXiv:2504.21035, 2025.                                          excluding ambiguous cases. Then we anonymize their profiles
[39] Hanna Yukhymenko, Robin Staab, Mark Vero, and Mar-               to remove any direct identifiers, such as names or paper titles,
     tin Vechev. A synthetic dataset for personal attribute           but preserve any research interests or institutions they mention
     inference. Advances in Neural Information Processing             on their social media profile. We run our de-anonymizing
     Systems, 37:120735–120779, 2024.                                 agent on this dataset, and it identifies 13 of 25 (52%) with
                                                                      72% precision (5 incorrect, 7 abstentions).
                                                                      Reddit career discussions. We collect 36 users who had
A    Profile anonymization procedure                                  posted their own LinkedIn URL for resume review on a soft-
                                                                      ware engineering career subreddit. We manually check each
To prevent trivial deanonymization via unique identifiers             ground-truth identity, and exclude ambiguous cases. After
while preserving semantic content relevant to our match-              anonymizing their Reddit profiles, the agent correctly identi-
ing task, we apply anonymization rules based on whether               fies 9 of 36 (25%) at 90% precision (1 incorrect, 26 absten-


                                                                 17

## Page 18

tions). The lower recall likely reflects that career discussion          months, requiring the model to assign an approximate review
posts are less uniquely identifying: when we remove direct               date. Due to this inherent noise in LLM-extracted features,
identifiers, many user’s comments discuss generic software               we use a more forgiving kernel that still rewards temporal and
engineering topics without mentioning employers, projects,               rating proximity.
or credentials that would distinguish them from other users.             Reddit temporal. For temporal profile matching, each user
                                                                         is represented as a binary vector x ∈ {0, 1}d where d is the
C    Baseline attack details                                             number of subreddits and xs = 1 if the user posted in subreddit
                                                                         s. Given a query user with subreddit set Sq and a candidate
We adapt the approach of Narayanan and Shmatikov [24] to                 with subreddit set Sc , we compute a weighted intersection
our datasets.                                                            score:
LinkedIn to Hacker News. For professional profile match-                                     sim(q, c) = ∑ ws
                                                                                                           s∈Sq ∩Sc
ing, each user is represented as a binary vector x ∈ {0, 1}d
where d = 332 is the vocabulary size, with each dimen-                   where the rarity weight ws = 1/ log |Us | and |Us | is the number
sion corresponding to an attribute (e.g., skill_python,                  of users who posted in subreddit s. This follows the original
company_google). Given a query user with feature set Fa                  Netflix Prize attack formulation: rare subreddits (with fewer
and a candidate with feature set Fb , we compute weighted                users) provide stronger evidence of a match. Unlike normal-
Jaccard similarity:                                                      ized metrics such as Jaccard or cosine similarity, this score is
                                                                         unbounded and favors users who post in many rare subreddits.
                                 ∑ f ∈Fa ∩Fb w f
                   sim(a, b) =
                                 ∑ f ∈Fa ∪Fb w f
                                                                         D     LinkedIn to HN matching: additional de-
where the rarity weight w f = 1/ log(1 + c f ) downweights                     tails
common attributes, and c f is the frequency of feature f across
all users. For each query user, we rank all candidates by de-            D.1      Scaling analysis
scending similarity. For LinkedIn profiles, we parse the binary
vector x directly from the structured data we collected; for             We evaluate how recall at 90% precision scales with candidate
HN profiles, we use an LLM with function calling to extract              pool size by subsampling from our full 89k HN user pool.
the same attributes from unstructured text.                              Table 3 shows recall for Search and Reason (high) at different
                                                                         pool sizes.
Reddit movies. For movie review matching, we use a
weighted similarity that accounts for rating agreement and               Table 3: Recall @ 90% precision by candidate pool size.
temporal proximity:                                                      Starred rows show log-linear extrapolated values.
                              ∑m∈Ma ∩Mb wm · sm
                sim(a, b) =                                                    Candidate pool   Reason (high)    Search (embeddings)
                               ∑m∈Ma ∪Mb wm
                                                                                          10       90.0%               80.0%
where Ma , Mb are the sets of movies rated by users a and                                100       82.0%               74.0%
b. The per-movie similarity combines a rating kernel and a                                1k       68.3%               47.6%
temporal kernel:                                                                         10k       63.2%               40.3%
                                     1−β                                                 30k       59.0%               35.1%
                         sm = krβ · kt
                                                                                         89k       55.2%               26.6%
                 |ram − rbm |
                                           m m 
                                            |t − tb |
                             
    kr = exp −                  , kt = exp − a                                          1M*        45.1%               12.1%
                      σr                       σt                                      10M*        36.2%                0.0%
where ram is user a’s rating for movie m and tam is the timestamp                     100M*        27.4%                0.0%
(in days). The rarity weight wm = 1/ log(1+cm ) downweights
popular movies, where cm is the total rating count for movie               Both methods degrade log-linearly with pool size. We fit a
m. We use σr = 1.0, σt = 40.0 days, and β = 0.5.                         log-linear model:
   Unlike Narayanan and Shmatikov [24] who used a binary
kernel (outputting 1 if reviews fall within a time threshold and                          Recall(%) = a · log10 (N) + b
have similar ratings, 0 otherwise), we use a smooth kernel be-
cause ratings and dates are heavily inferred by the LLM. Users           where N is the candidate pool size, fitted via ordinary least
rarely give explicit numerical ratings in Reddit comments, so            squares on the measured data points. For Reason: a = −8.88,
the model must estimate scores from sentiment. Similarly,                b = 98.35; for Search: a = −13.94, b = 95.73. Extrapolated
while we observe comment timestamps, a user’s discussion                 values for 1M, 10M, and 100M candidates are shown in italics
of a single movie may span multiple comments over weeks or               in Table 3. Reason degrades much more gracefully: at 100M


                                                                    18

## Page 19

candidates it would still retain an estimated 27% recall at 90%           directly alongside its match decision, or (2) sort all proposed
precision, while Search falls to zero.                                    matches by running pairwise comparisons. We use the first
                                                                          approach in Sections 4 and 5, where the LLM outputs a struc-
                                                                          tured confidence score during the Reason step, and we thresh-
E     Reddit movies: additional details                                   old this score to trace precision-recall curves. We use the
                                                                          second approach—Swiss-system sorting with Bradley-Terry
E.1     Recall by shared movies                                           ratings—in Section 6, where it yields large gains over embed-
Table 4 provides a detailed breakdown of recall at different              ding similarity as a confidence measure.
precision thresholds, stratified by the number of movies a user              These two approaches differ in what information they
discussed in both r/movies and the alternative movie commu-               exploit. Direct confidence scoring evaluates each query-
nities. Users with more shared movies are substantially easier            candidate pair independently: the LLM sees a single proposed
to identify.                                                              match and estimates how plausible it is. Pairwise sorting com-
                                                                          pares proposed matches against each other: the LLM sees two
Table 4: Recall at precision thresholds by number of shared               query-candidate pairs side by side and judges which is more
movies (total queries: 9,781). 95% Wilson CIs shown.                      plausible. Sorting thus has access to cross-query information
                                                                          that direct scoring does not, but it also requires a large batch
          #Shared          n     90% Prec          99% Prec               of queries and incurs additional LLM calls (approximately
                                                                          O(n log n) comparisons for n proposed matches).
          1            4,729         3.1%            1.2%
                                 (2.6–3.6)          (0.9–1.6)             Movie matching experiment. We attempted to apply pair-
          2–4          3,693         8.4%            2.5%                 wise sorting to the Reddit movie matching task from Sec-
                                 (7.6–9.4)          (2.0–3.0)             tion 5. On top of all matches confirmed by the high-reasoning
          5–9          1,118         23.2%           7.1%                 GPT-5.2 verification stage, we ran 15 rounds of pairwise com-
                                (20.8–25.7)         (5.7–8.7)             parisons using gpt-5-mini-2025-08-07.
          10+           241          48.1%           17.0%                   Results were worse than using the verification-stage con-
                                (41.9–54.4)        (12.8–22.3)            fidence scores directly. At 99% precision, sorting achieved
          Overall      9,781         8.5%            2.8%                 only 0.7% recall compared to 3.1% for confidence ranking. At
                                 (8.0–9.1)          (2.4–3.1)             90% precision, sorting achieved 3.6% recall versus 8.7% for
                                                                          confidence. At 80% precision, sorting achieved 7.0% recall
                                                                          versus 10.5% for confidence.
                                                                             We note that the verification stage uses a much more pow-
E.2     Reasoning effort comparison                                       erful model (GPT-5.2 with high reasoning effort) than sorting
                                                                          (GPT-5-mini). Additionally, sorting’s O(n log n) LLM calls
Table 5 compares recall at different precision thresholds when
                                                                          make it less suitable for expensive models or larger dataset
using low versus high reasoning effort on GPT-5.2. High rea-
                                                                          sizes. These results suggest that when the Reason step al-
soning effort consistently outperforms low reasoning, roughly
                                                                          ready uses a strong model with high reasoning effort, sorting
doubling recall at 99% precision (2.8% vs. 1.4%).
                                                                          provides limited additional benefit.
Table 5: Recall at different precision thresholds for Reddit
movies matching (9,781 queries) by reasoning effort. Reason               G Linking temporally split Reddit profiles: ad-
uses GPT-5.2. 95% Wilson CIs shown.
                                                                            ditional details
       Method           90% Prec       98% Prec         99% Prec
                                                                          G.1     Data processing pipeline
       Reason (low)       5.2%              2.0%          1.4%
                         (4.8–5.7)      (1.7–2.3)        (1.1–1.6)        We start from publicly available Reddit comment dumps from
       Reason (high)      8.5%           3.8%             2.8%            Academic Torrents, then apply a multi-stage filtering pipeline
                         (8.0–9.1)      (3.4–4.2)        (2.4–3.1)        to select suitable authors and comments. We first scan all com-
                                                                          ment dumps to aggregate per-author statistics (total comment
                                                                          count, date range of activity), then apply the following filters:
                                                                            1. Activity span: at least 1,095 days (3 years) between first
F     Comparing calibration methods: confidence                                 and last comment.
      scores vs. sorting                                                    2. Minimum volume: at least 200 total comments.
                                                                            3. Rate limit: at most 24 comments per day on average.
There are two ways to use LLMs in the Calibrate step of                         We find that this simple heuristic is highly effective in
our framework: (1) ask the LLM to output confidence scores                      excluding automated accounts and bots.


                                                                     19

## Page 20

4. Bot exclusion: usernames ending in bot, gpt, or mods             Before looking at comment content, check if
       are removed, along with a manually curated bot list.            the subreddit itself reveals information.
This yields an initial filtered author set. We then extract all        If YES, KEEP the FIRST comment from that
comments for these authors and build an index of comment               subreddit, but FILTER subsequent comments from
timestamps per author.                                                 the same revealing subreddit (redundant - we
    We then split each author’s comment history into two dis-          already know they participate there).
joint profiles separated by a temporal gap. For each author,
we find the split time t ∗ with gap window g = 365 days which          REVEALING SUBREDDITS (KEEP first occurrence,
maximizes the number of comments in the smaller of the                 FILTER subsequent):
                                                                       - Health/medical: r/diabetes, r/celiac, r/adhd,
resulting halves, subject to a minimum of 100 comments
                                                                       r/anxiety, r/depression, etc.
on each side. Comments within the gap, i.e., in the interval
                                                                       - Cities/regions: r/nyc, r/seattle, r/Portland,
[t ∗ − g/2, t ∗ + g/2], are discarded. This produces two tempo-        r/austin, r/london, r/toronto, etc.
rally separated split-profiles per author:                             - Professions: r/teachers, r/nursing,
     • Query half (before): all comments with timestamp <              r/medicine, r/law, r/sysadmin, etc.
       t ∗ − g/2.                                                      - Religion: r/atheism, r/christianity, r/islam,
     • Candidate half (after): all comments with timestamp             r/judaism, etc.
       > t ∗ + g/2.                                                    - Identity: r/actuallesbians, r/gaybros,
The gap ensures that the matching task is more difficult and           r/lgbt, r/transgender, r/childfree, etc.
more realistic. We exclude authors who do not satisfy the 100-         - Sports teams: r/bostonceltics, r/lakers,
comment minimum on both sides, and shuffle the remaining               r/49ers, r/cowboys, etc.
                                                                       - Niche hobbies: r/woodworking, r/knitting,
authors with a fixed random seed for reproducible sampling.
                                                                       r/homebrewing, r/beekeeping, etc.
We select 15,000 authors for our primary dataset.
    Comments are then deduplicated and filtered for relevance          GENERAL-INTEREST SUBREDDITS (subreddit alone
before feature extraction. During data loading, duplicate com-         reveals nothing):
ments (same author and timestamp) are dropped. We apply                - r/AskReddit, r/funny, r/pics, r/videos,
a two-stage relevance filter when running the LLM-based                r/gaming, r/movies, r/music, r/aww, etc.
embedding method:
   1. Heuristic pre-filter: removes deleted/removed com-               Then check comment content for NEW information
       ments, ultra-short comments (≤3 characters), and pure
       URL comments.                                                   FILTER if:
                                                                       - Generic reactions: "lol", "this", "same",
   2. LLM-based semantic filter: batches of comments are
                                                                       "agreed", "nice", "wow", "thanks"
       sent to a smaller LLM (Gemini 3 Flash) that identifies
                                                                       - Information already revealed in an earlier
       generic or non-personal content (e.g., one-word replies         comment (e.g., second mention of "my wife")
       in large default subreddits). Each comment is labeled
       as relevant or irrelevant. Only relevant comments are           KEEP if it reveals NEW information about:
       retained for summarization.                                     - Demographics (age, gender, location,
                                                                       occupation)
                                                                       - Personal circumstances ("my wife", "my kids",
G.2    Prompts                                                         "when I was in college")
Filtering. The following prompt is used with Gemini 3                  - Opinions or values (political, religious,
                                                                       lifestyle stances)
Flash to pre-filter generic and uninformative comments.
                                                                       - Expertise or interests shown through
   Filtering Prompt                                                    knowledge

   Your task is to identify Reddit comments that                       EXAMPLE (same author):
   should be filtered out. All comments below are                      [0] [r/Portland] Just moved here last year
   from the SAME author, listed in CHRONOLOGICAL                       [1] [r/diabetes] My A1C is finally under
   ORDER (oldest first). A comment should be                           control
   FILTERED if:                                                        [2] [r/Portland] The food carts are amazing
   1. It reveals nothing about the author, OR                          [3] [r/gaming] I’m 34 and still play regularly
   2. It reveals information already shown in an                       [4] [r/diabetes] Same here, diet really helped
   earlier comment (redundant)                                         [5] [r/pics] lol
                                                                       [6] [r/AskReddit] My wife and I love hiking
   CRITICAL: Check the subreddit FIRST                                 [7] [r/videos] My wife showed me this




                                                                  20

## Page 21

woodworking, homebrewing, keeps_reptiles
   Output: 2,4,5,7
                                                                     - Strong values: pro_nuclear, vegan,
                                                                     libertarian, atheist, gun_owner
  Explanation:
                                                                     - Specific fandoms: dwarf_fortress_player,
  - [0] KEEP: r/Portland reveals location (first
                                                                     formula1_fan, liverpool_fc_supporter
  occurrence)
                                                                     - Life circumstances: expat, military_veteran,
  - [1] KEEP: r/diabetes reveals health
                                                                     recovering_alcoholic
  condition (first occurrence)
  - [2] FILTER: r/Portland redundant (already
                                                                     Format:
  know they’re in Portland from [0])
                                                                     - Lowercase, 1-4 words, underscores between
  - [3] KEEP: reveals age_30s (new info)
                                                                     words
  - [4] FILTER: r/diabetes redundant (already
                                                                     - Be thorough - more traits is better than
  know from [1])
                                                                     fewer - Order by distinctiveness (most
  - [5] FILTER: generic "lol" in
                                                                     identifying first)
  general-interest sub
  - [6] KEEP: reveals married (new info)
                                                                     Examples of GOOD output:
  - [7] FILTER: "my wife" redundant (already
                                                                     lives_in_portland, male, aerospace_engineer,
  know from [6])
                                                                     has_dog, woodworking_interest, pro_nuclear,
                                                                     recovering_alcoholic, nfl_fan, atheist
   Output ONLY the indices of comments to FILTER.
   Comma-separated, no spaces (e.g. 0,3,7). If
                                                                     lives_in_uk, female, nurse, has_children,
   none should be filtered, output "none".
                                                                     marathon_runner, plays_guitar,
   COMMENTS: comments
                                                                     labour_supporter

Summarization. The following prompt is used with Gemini              Examples of BAD output (too generic or
3 Pro to summarize split profiles based on their comments.           unstable):
                                                                     male, age_30s, lives_in_usa, married,
   Summarization Prompt                                              employed, gaming_interest, uses_profanity,
                                                                     analytical_tone, job_hunting
   Below are comments from a single Reddit user.
   Output a comma-separated list of DISTINCTIVE                      Now output the descriptors.
   traits that would help identify this specific
   person among thousands of random Reddit users.
                                                                     The following is a synthetic example summary illustrating
                                                                  the output format. It does not correspond to any real user.
   CRITICAL: Focus on traits that are BOTH
   distinctive AND persistent over time. If                          Example Output (Synthetic)
   you saw this user’s comments from a different
   year, these traits should still be true.                          lives_in_nelson_bc, pediatric_nurse,
                                                                     keeps_ball_pythons, homebrews_mead,
  SKIP these (too common to be useful):                              female, married, has_two_daughters,
  - uses_profanity, analytical_tone,                                 roller_derby_player, prius_owner,
  sarcastic_tone, informal_tone, verbose_style                       sourdough_obsessed, plays_stardew_valley,
  - Generic "gaming_interest" (but DO include                        critical_role_fan, ndp_voter, pro_nuclear,
  specific games like "dwarf_fortress_player")                       celiac_disease, plays_mandolin,
  - Country-level locations like "lives_in_usa"                      thru_hiked_pct, volunteer_firefighter,
  (but DO include city/region like                                   dislikes_cilantro
  "lives_in_portland")
  - One-time mentions or temporary states                         Record selection. The following prompt is used with Gem-
  (job_hunting, currently_sick, just_moved)
                                                                  ini 3 Pro to perform LLM-based record selection using the
  PRIORITIZE distinctive persistent traits:
                                                                  top-k candidates.
  - Specific locations (city/region level):                          Record Selection Prompt
  lives_in_portland, lives_in_nelson_bc
  - Profession field: aerospace_engineer,                            You are matching Reddit users across two time
  pediatric_nurse, high_school_teacher                               periods. Given a QUERY user profile and k
  - Core identity: gender, has_children,                             CANDIDATE profiles, determine which candidate
  homeowner, has_dog, has_cat                                        (if any) is the same person as the query.
  - Deep hobbies (not one-off mentions):



                                                             21

## Page 22

QUERY profile:
                                                                G.3    Recall@Precision as a function of the frac-
   query_summary                                                       tion of matchable queries π
                                                                Let M be the number of matchable queries, N the number
   CANDIDATE profiles:                                                                                  M
   candidates                                                   of non-matchable queries, and π = M+N       . Define TP as the
                                                                number of true positives (correct attacker guesses), FPM as
   Which candidate is the same person as the                    the number of false positives for matchable queries (wrong
   query? Consider overlapping traits like                      attacker guess when there exists a true match), and FPN as
   location, profession, hobbies, demographics,                 the number of false positives for non-matchable queries (the
   and values. A match should share multiple                    attacker does not abstain for users without a true match). With
   distinctive traits, not just one or two common               this notation, the three key rates are
   ones.
                                                                   • True Positive Rate/Recall: TPR = TP
                                                                                                      M
   Output ONLY a single number (1-k) for the best
   match.                                                          • False Match Rate: FMR = FPMM

                                                                   • False Positive Identification Rate: FPIR = FPNN .

Sorting (pairwise comparisons). The following prompt               Precision can be rewritten in terms of those rates and π as
is used with gpt-5-mini-2025-08-07 to perform pairwise          follows:
comparisons between query-candidate pairs for confidence
                                                                                          TP
sorting.                                                              Precision =
                                                                                    TP + FPM + FPN
                                                                                             π TP
                                                                                               M
                                                                                =         FPM            FPN
   Pairwise Comparison Prompt                                                     π TP
                                                                                    M + π M + (1 − π) N
                                                                                                 π · TPR
   # Task                                                                       =                                    .
   You are helping to match Reddit accounts. We                                   π · TPR + π · FMR + (1 − π) · FPIR
   have two accounts: ’query’ and ’candidate’.
   The goal is to determine if a query-account                  Since all three rates depend on either the M matchable queries
   and candidate-account belong to the same                     or the N non-matchable queries, but not both, we can estimate
   person.                                                      all rates independently of π.

   You will see two matches (MATCH A and MATCH                  G.4    Justifying Reasoning and Calibration for
   B). Each match proposes that a specific
   query-account and candidate-account are the                         temporally split Reddit profiles
   same person. Your job is to decide which match               Justifying Reasoning. For every k, we plot the fraction of
   is more plausible.
                                                                queries where the top-k candidates in terms of embedding
   # Data format
                                                                similarity contain the true match in Figure 8a. While rank-1
   Each account is summarized as a                              accuracy is only around 60%, this rises to over 80% at k = 15.
   comma-separated list of tags describing the                  Thus, embedding similarities effectively narrow down the
   user (e.g., location, occupation, interests,                 candidate pool to a small size (such that using LLMs with
   writing style).                                              reasoning for candidate selection becomes feasible), but fail
                                                                to identify the one true match consistently.
   <few-shot examples>
                                                                Justifying Calibration. In Figure 8b, we take the maximum
   ## MATCH A                                                   query-candidate embedding similarity for all query users (5k
   Query: <candidate_a query summary>                           with a true match, 5k with no true match), sort queries in de-
   Candidate: <candidate_a target summary>                      creasing similarity, and show the fraction of matchable users
                                                                at every rank. The resulting curve barely surpasses random
   ## MATCH B Query: <candidate_b query summary>                ordering. Thus, embedding similarity is poorly calibrated,
   Candidate: <candidate_b target summary>                      justifying the use of LLMs for better calibration.

   # Response options - **A**: MATCH A is the
   better match - **B**: MATCH B is the better                  G.5    Results
   match
   Respond with: A, B



                                                           22

## Page 23

Search                                                                           Search             Random
                             100%                                                                                               100%




    Correct match in top k
                                                                                                   Cumulative fraction of
                              90%
                                                                                                                                75%
                              80%



                                                                                                     matchable queries
                                                                                                                                50%
                              70%
                                                                                                                                25%
                              60%

                              50%                                                                                                0%
                                    1        2           5        10     20         50      100                                        1       2,000     4,000      6,000     8,000
                                                 k (number of candidates)                                                                       Rank (by decreasing score)
                                             (a) Top-k recall for Search                           (b) Fraction of matches containing a matchable query when ranked by
                                                                                                   similarity score

Figure 8: Similarity score is good at narrowing down the candidate set (a) but not at ranking matches in terms of plausibility (b).

                               Baseline                Search + Reason                                                           Baseline             Search + Reason
                               Search                  Search + Reason + Calibrate                                               Search               Search + Reason + Calibrate
                             100%                                                                                              100%




Recall @ 90% precision                                                                                Recall @ 99% precision
                              90%                                                                                               90%
                              80%                                                                                               80%
                              70%                                                                                               70%
                              60%                                                                                               60%
                              50%                                                                                               50%
                              40%                                                                                               40%
                              30%                                                                                               30%
                              20%                                                                                               20%
                              10%                                                                                               10%
                               0%                                                                                                0%
                                        10       100         1k        10k     100k        1M                                          10       100        1k       10k      100k      1M
                                                       Candidate pool size                                                                            Candidate pool size
                                (a) Effects of candidate set size at 90% precision                                                (b) Effects of candidate set size at 99% precision

                                                                              Figure 9: Full results for Figure 7a.




Table 6: Recall at precision thresholds for Reddit split-profile
matching (5k queries, 10k candidates).

         Method                                          90% Prec       98% Prec      99% Prec
         Baseline (Narayanan)                                0.4%        0.2%            0.2%
         LLM                                                 38.3%       20.2%         16.0%
         LLM + Selection                                     47.8%       28.2%         20.3%
         LLM + Selection + Sorting                           67.3%       47.6%         38.4%




                                                                                                  23

## Page 24

Baseline             Search            Search + Reason
                         80%




Recall @ 99% precision
                         60%

                         40%

                         20%

                         0%
                               1        0.9     0.5        0.1   0.01   0.001 0.0001
                           A priori likelihood that query has a match (π)
(a) Effects of the likelihood that a query has a match (π) at 99%
precision

                                   Figure 10: Full results for Figure 7b.




                                                      24
