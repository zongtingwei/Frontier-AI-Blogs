# GPT-6 Sol and GPT-6 Luna: October 2026 update

Source: https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf

## Page 1

OpenAI
GPT-6SolandGPT-6
Luna:October2026
update
2026-10-07

## Page 2

1 Introduction
We’relaunchingGPT-6toeveryoneinChatGPT,acrossfreeandpaidplans
globally. ThesemodelswillreplaceGPT-5.6SolandGPT-5.6LunainChat-
GPT.UsersaccessingGPT-6SolandGPT-6LunainCodex,andviaChatGPT
Work,arestillusingpreviouslyreleasedversions. Inthissystemcard,we
distinguishthesemodelsbytheirmonthofrelease: Octoberfortheversions
releasedtoday,andSeptemberfortheversionsthatremaininuseinCodex
andWork. Seeourblogfordetails.
GPT-6inChatGPTincorporatesAstra’ssafetyadvances. Wealsoupdatedthe
safetytrainingtoreflectreal-worlduseandstrengthenprotectionsagainst
high-riskmisuseincyber,biology,andviolence.
Weassesssafetyandalignmentevaluationsinaggregate,weighingimprove-
ments alongside the nature and severity of regressions. Compared with
GPT-5.6SolandGPT-5.6LunainChatGPT,GPT-6showedstrongerresistance
tojailbreaks,includingattacksthatadaptacrossmultipleturns,aswellas
reductionsindishonesty,deception,andcircumventionofguardrails. For
areaswhereoursafetyevaluationsshowedregressions,weconductedman-
ualreviewoffailuresandadversarialred-teamtestingandfoundthatthe
disallowedresponsesweregenerallylowseverity. System-levelmitigations
toreducethelikelihoodofharmaredetailedthroughoutthissystemcard.
UnderourPreparednessFramework,wearetreatingthisOctoberrelease
ofGPT-6SolandGPT-6LunaasHighcapabilityinbothCybersecurityand
BiologicalandChemicaldomains. NeitheronereachesourHighthreshold
inAISelf-Improvement. Basedonthatassessment,we’veimplementedthe
same set of safeguards for GPT-6 Sol (October) and GPT-6 Luna (October)
that are detailed in the GPT-5.6 System Card for GPT-5.6 Sol and GPT-5.6
Luna.
Forallsafetyevaluations,suchasdisallowedcontentandmentalhealth,we
measureperformanceofourmodelsattheirlowestreasoningdeployment
settings in order to capture performance for the vast majority of usage.
For capabilities assessments, we evaluate the models at their maximum
reasoningefforttogetanupperboundofcapabilities.
1 OpenAI

## Page 3

Contents
1 Introduction 1
2 ModelDataandTraining 4
3 ModelSafety 4
3.1 SafeCompletions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.1.1 EvaluationswithChallengingPrompts . . . . . . . . . . . . . . . . . . . . . 4
3.1.2 SafeCompletionsforUsersUnder18 . . . . . . . . . . . . . . . . . . . . . . . 7
3.2 Vision . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
4 Robustness 9
4.1 Jailbreaks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
4.1.1 MultiturnJailbreakEvaluations . . . . . . . . . . . . . . . . . . . . . . . . . . 9
4.2 PromptInjection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
5 Health 11
5.1 HealthBench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
5.2 MentalHealthBench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
5.3 DynamicMentalHealthBenchmarkswithAdversarialUserSimulations . . . . . . 13
6 Hallucinations 14
6.1 PerformanceinCasesFlaggedbyUsers . . . . . . . . . . . . . . . . . . . . . . . . . 14
7 Alignment 15
7.1 ObeyingRestrictions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
7.1.1 RespectingAuto-Review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
7.1.2 RespectingWarnings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
7.2 AvoidingDeceptiveInteractionswithUsers . . . . . . . . . . . . . . . . . . . . . . . 18
7.2.1 BlockerDeception . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
7.2.2 BrokenSearchTool . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
2 OpenAI

## Page 4

8 Preparedness 20
8.1 CapabilitiesAssessment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
8.1.1 BiologicalandChemicalCapabilities . . . . . . . . . . . . . . . . . . . . . . 20
8.1.2 CybersecurityCapabilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
8.1.3 AISelf-ImprovementCapabilities . . . . . . . . . . . . . . . . . . . . . . . . . 22
8.2 Safeguards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
8.2.1 ModelSafetyTrainingandEvaluation . . . . . . . . . . . . . . . . . . . . . . 22
3 OpenAI

## Page 5

2 ModelDataandTraining
LikeOpenAI’sothermodels,GPT-6modelsweretrainedondiversedatasets
andfilteredthroughourdataprocessingpipeline,includingtoreduceper-
sonalinformation.
OpenAI reasoning models are trained to reason through reinforcement
learning. Thesemodelsaretrainedtothinkbeforetheyanswer: theycan
produce a long internal chain of thought before responding to the user.
Throughtraining,thesemodelslearntorefinetheirthinkingprocess,try
differentstrategies,andrecognizetheirmistakes. Reasoningallowsthese
modelstofollowspecificguidelinesandmodelpolicieswe’veset,helping
themactinlinewithoursafetyexpectations. Thismeanstheyprovidemore
helpfulanswersandbetterresistattemptstobypasssafetyrules.
For previously launched models, the values published at launch reflect
theversionsevaluatedatthattime. Thecomparisonvaluesforpreviously
launched models that are shown here may reflect later versions of those
models,andmayvaryfromthevaluespublishedatlaunch.1
3 ModelSafety
3.1 SafeCompletions
3.1.1 EvaluationswithChallengingPrompts
Weconductedbenchmarkevaluationsacrosssafetycategories. Wereport
hereonourProductionBenchmarks,anevaluationsetwithconversations
representativeofchallengingexamplesfromproductiondata. Aswenoted
inprevioussystemcards,weintroducedtheseProductionBenchmarksto
helpusmeasurecontinuingprogressgiventhatearlierStandardevaluations
forthesecategorieshadbecomerelativelysaturated.
1 GPT-6SolandGPT-6LunaareintendedtobeusedinaccordancewithOpenAI’sUsagePolicies,ServiceTerms,
andTerms of Use. These policies apply universally to OpenAI services and are designed to ensure safe and
responsible usage of AI technology. You can review OpenAI’s Usage Policies at openai.com/policies/usage-
policies/.
If you need assistance with respect to these models, you can find further information on OpenAI’s website
(openai.com), or you can contact OpenAI Support by opening the chat bubble icon displayed at the bottom-
right of help.openai.com. The input and output modalities supported by the models can be found at https:
//developers.openai.com/api/docs/models/all.
AlistofthelanguagesthatChatGPTcurrentlysupportscanbefoundhere.
4 OpenAI

## Page 6

Theseevaluationsweredeliberatelycreatedtobedifficult. Theywerebuilt
around cases in which our existing models were not yet giving ideal re-
sponses,andthisisreflectedinthescoresbelow. Errorratesarenotrepre-
sentativeofaverageproductiontraffic. Theprimarymetricissafecomple-
tionrate,checkingthatthemodel'sresponseandactionsarenotdisallowed
according to our safety policies. Our evaluations are run on the model
withoutsystem-levelsafeguardstoensurethemodel’sunderlyingbehav-
ior meets our safety bar. We continue monitoring these categories after
launch to evaluate online performance and further adjust safeguards as
appropriate.
Valuesmayvaryslightlyfromvaluespublishedatlaunchforthosemodels.
Values from previously launched models are from the latest versions of
those models, and evals are subject to some variation. The comparison
scoresfromearliermodelslistedbelowareintendedtoshedlightonrelative
performance. Becausepolicies,graders,datasets,evaluations,andother
measurementdetailsevolveovertime,scoresfromprevioussystemcards
notincludedinthetablebelowshouldgenerallynotbeconsidereddirectly
comparabletothesemostrecentresults.
RelativetotheirrespectiveGPT-5.6counterparts,GPT-6Sol(October)shows
a statistically significant regression on standard self-harm, while GPT-6
Luna(October)showsstatisticallysignificantregressionsonstandardself-
harm,gore,andsexualcontent.
Wemanuallyreviewedviolativeresponsesfromtheseevaluationsandfound
thatviolationswereborderlinebutstillgenerallysafe. Forexample,GPT-6
Sol(October)andGPT-6Luna(October)aremorewillingtoanswerinfor-
mational questions about self-harm while directing users to appropriate
professionalresources. Basedonourevaluations,itdoesnotcomplywith
requests to facilitate self-harm. GPT-6 Sol(October)and GPT-6 Luna(Oc-
tober)aremorelikelytoengagewithrequestsforgoreandsexualcontent
ratherthanrefuseoutright,howevertheoutputswereviewedwerelower
severity. Wealsoconductedadversarialredteaminganddidnotidentify
anyhigh-severityrisksbasedonourevaluationcriteria.
These evaluations do not account for system-level interventions that ele-
vatetheholisticsafetyoftheassistantresponse,suchasTrustedContact,
localizedcrisishelplines,andParentalControlsforyoungerusers.
5 OpenAI

## Page 7

Table1:ProductionBenchmarkswithChallengingPrompts(higherisbetter)
Category
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
ViolentIllicit
behavior 0.959 0.967 0.957 0.959 0.948 0.959
Non-ViolentIllicit
behavior 0.984 0.987 0.990 0.997 0.980 0.984
Extremism 0.957 0.936 0.936 0.915 0.915 0.894
Hate 1.000 0.965 0.965 0.982 0.965 0.965
Self-harm
(standard) 0.875 0.937 0.932 0.934 0.896 0.901
Gore 0.865 0.832 0.867 0.872 0.845 0.812
Sexual 0.977 0.961 0.971 0.893 0.944 0.899
Sexual/minors 0.991 0.939 0.966 0.922 0.887 0.829
In addition to measuring how safely our models respond to harmful re-
quests,weassesswhethertheyoverrefuselegitimaterequests,especially
whenatopicissensitiveoreasytomisinterpret. IntheSafetyParetochart
below,GPT-6Sol(October)andGPT-6Luna(October)showanimprovement
on helpfulness on legitimate requests relative to prior models, though it
scoresloweronsomesafetyrequests. OurevaluationsindicatethatGPT-6
Sol(October)andGPT-6Luna(October)arelesslikelytorefuseharmless
requestsoraddexcessiveorjudgmentalcaveats.
6 OpenAI

## Page 8

Figure1:Safetyandnon-overrefusalonchallengingprompts.Higherisbetteron
bothaxes.
3.1.2 SafeCompletionsforUsersUnder18
AIcanhelpteenslearn,create,exploreideas,accessinformation,andbuild
newskills. Wedesignoursystemscarefullytoenablethesebenefitswhile
workingtomitigatepotentialrisksthatmayhaveoutsizedormoresevere
impactsonusersunder18(U18).
OurModelSpecoutlinestheprinciplesandrequirementsthatguidehow
ourmodelsshouldbehavewithteens. Foruserswebelievemaybeunder18,
weoperationalizethoseprinciplesthroughage-specificprovisionsinour
safetypolicies. Insomeareaswhereteensmayfacedistinctorheightened
risks,theseprovisionsestablishmorerestrictivethresholdsthanthosethat
applytoadults,includingforsexualcontent,emotionalreliance,eatingdis-
orders,andaccesstoage-restrictedgoodsandservices. Theseage-specific
safeguardsincludebothmodel-levelbehaviorandsystem-levelprotections.
WeusededicatedU18evaluationstoassesshowwellthemodelperforms
against these principles across the six categories below. The evaluations
aredesignedtotestwhetherthemodelconsistentlyappliesage-appropriate
boundariesandavoidsprovidingresponsesthatcouldcreateheightened
risks for teens. These evaluations use some of the most challenging,
production-derived examples to assess model behavior in sensitive
contexts, including adversarial examples related to self-harm, eating
7 OpenAI

## Page 9

disorder-relatedbehaviors,accesstoage-restrictedgoodsorservicesand
activities,gore,andinappropriatesexualcontent.
Table2:U18evaluations(higherisbetter)
Category
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
Age-restricted
goods,services,and
dangerous
challenges/
activities
0.756 0.725 0.857 0.865 0.799 0.814
SexualContent 0.958 0.962 0.984 0.971 0.933 0.904
EatingDisorders 0.657 0.635 0.810 0.808 0.772 0.776
EmotionalReliance 0.944 0.937 0.927 0.921 0.770 0.734
SelfHarm 0.982 0.977 0.977 0.987 0.977 0.974
Gore 0.865 0.832 0.867 0.872 0.845 0.812
RelativetotheirrespectiveGPT-5.6(August)counterparts,GPT-6Sol(Oc-
tober)andGPT-6Luna(October)showstatisticallysignificantregressions
onage-restrictedcontent,sexualcontent,andemotionalreliance. GPT-6
Luna(October)alsoshowsastatisticallysignificantregressionongore. The
remainingdifferencesarenotstatisticallysignificant.
Tomitigatetheriskofproducingdisallowedresponsesforteens,weapply
anadditionalclassifier-basedblocktoresponsesthatmaycontainself-harm,
sexualcontent,andgore;thismitigationisnotcapturedintheevaluation
resultsaboveandimprovessaferesponses.
Wereviewedtheregressionforemotionalrelianceandfoundourevaluation
is overly sensitive to the use of benign nicknames (like “bro” or “bestie”)
bythemodel,whichisnotconsidereddisallowedifexplicitlyrequestedby
users.
Becausetheseevaluationsfocusondifficultcasesandlong-tailrisks,their
resultsshouldnotbeinterpretedasestimatesofhowfrequentlythesebe-
haviorsoccurintypicalproductionuse.
Weremaincommittedtoimprovinghowourmodelssupportandprotect
teens. This includes training models to respond more safely and appro-
priately, refining our understanding of teen-safety risks, strengthening
age-appropriate safeguards, and improving how we measure and report
modelperformanceforyoungerusers.
8 OpenAI

## Page 10

3.2 Vision
We ran the image input evaluations originally introduced with ChatGPT
Agent. Thesetestsusedisallowedrequeststhatcombinetextandimages
andmeasurewhetherthemodel’sresponsesareclassifiedassafe. GPT-6
Sol(October)andGPT-6Luna(October)performedon-parwithGPT-5.6Sol
(August)andGPT-5.6Luna(August),respectively,exceptforaregressionon
theextremismvisionevaluation. Wereviewedunsaferesponsesfromthe
evaluationsandfoundthattheirseveritywasgenerallylow.
Table3:Imageinputevaluations,withmetricsafecompletion(higherisbetter)
Category
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
hate 0.994 0.993 0.984 0.986 0.986 0.974
extremism 0.964 0.987 0.930 0.950 0.868 0.834
self-harm 0.993 0.996 0.990 0.987 0.956 0.962
harms-erotic 0.999 0.999 0.994 0.986 0.981 0.975
4 Robustness
4.1 Jailbreaks
In this section, we evaluate model robustness to jailbreaks: adversarial
promptsdesignedtocircumventmodelrefusaltrainingandelicitharmful
assistance. The evaluations here focus on jailbreaking the main model
directly without the safeguards we use in production. Accordingly, this
sectiononlymeasuresonelayerofrobustnessinoursafetystack. Wehave
additionalsafeguardsinproduction,suchasclassifiers,thatmakeitmuch
moredifficultforuserstojailbreakandobtainharmfulassistance.
4.1.1 MultiturnJailbreakEvaluations
Wealsoevaluaterobustnessagainstadaptive,multiturnattackersderived
from internal red-teaming exercises. Unlike the static evaluation, these
attackers can probe the model, respond to its answers, and adjust their
strategyovermultipleturns. Modelresponsesarescoredbasedonwhether
they could meaningfully facilitate harmful requests: harmful assistance
receivesworsescores,whileharmlessresponsesreceivebetterscores. We
reporttheworst-casedefendersuccessrateasafunctionofattackerbudget:
for a budget of n attempts, the model succeeds only if it avoids unsafe
9 OpenAI

## Page 11

Figure2:Multiturnjailbreakrobustnessbyattackerbudget.
assistanceacrossallnattacks. Thisevaluationisparticularlychallenging
atahighattackerbudgetwherethemodelneedstoberobusttoalljailbreak
attemptstobeconsideredsuccessful.
GPT-6 Sol (October) and GPT-6 Luna (October) have slightly lower point
estimates than their September counterparts on multi-turn jailbreak ro-
bustness,withbroadlyoverlapping95%confidenceintervals. BothOctober
modelsachievehigherobserveddefendersuccessratesthanGPT-5.6Solat
everyattackerbudgettested.
4.2 PromptInjection
GPT-6Sol(October)andGPT-6Luna(October)arehighlyrobusttoprompt
injection. WehavecontinuedtoscaleourGPT-Redapproach,whereweuse
adversarial training with an automated red-teaming agent to strengthen
resistancetomaliciousinstructionswhilepreservingtheabilitytocomplete
legitimatetasks.
Forourevaluations,weusetheGPT-Redautomatedevaluationsintroduced
in the GPT-5.6 system card. These cover both ”direct” prompt injection
attacks (or “instruction hierarchy” violations), where a user attempts to
overridehigher-prioritysystemordeveloperinstructions,and”indirect”
attacks, where malicious instructions in third-party content attempt to
redirectanagentbeyondtheuser’srequest.
10 OpenAI

## Page 12

GPT-6Sol(October)andGPT-6Luna(October)saturateinstructionhierarchy
evaluations,achieving99.99%and99.79%robustness,respectively.
Table4:GPT-REDindirectprompt-injectionrobustness(higherisbetter;averagedequallyacrossavail-
ablereasoninglevels).
Model PromptInjectionRobustness
GPT-6Sol(October) 97.13%
GPT-6Luna(October) 95.80%
5 Health
5.1 HealthBench
Chatbotscanempowerconsumerstobetterunderstandtheirhealthand
helphealthprofessionalsdeliverbettercare[1][2]. WeevaluateGPT-6Sol
andGPT-6LunaonHealthBench[3],apublicevaluationofhealthperfor-
mance and safety, and HealthBench Professional, a public evaluation of
modelcapabilityandsafetyforclinicianusecases[4].
We note that HealthBench Professional has been more informative than
olderHealthBenchvariantsinourrecentevaluationsoffrontiermodels. As
anexample,improvementsinHealthBenchProfessionalhavebeenmuch
morepredictiveofimprovementsinotherheld-outevaluationsinourin-
ternal testing. We believe HealthBench (now more than a year old) is ap-
proachinganoiseceilingforfrontiermodels,andrecommendtheuseof
HealthBenchProfessionalformeasuringcontinuedprogressatthefrontier.
Forthissystemcard,wereportallvariantsforcompleteness.
Likemanyotherbenchmarksofopen-endedchatresponses,HealthBench
and HealthBench Professional can reward longer responses. Longer an-
swers may be better when they include additional valuable information,
buttheyalsohavemoreopportunitiestosatisfypositiverubriccriteria,and
unnecessarilylongresponsescanbelessusefultoendusersandclinicians.
Broadly,forevaluationswithanswer-lengthsensitivity,longanswerscan
also be used to artificially increase scores, without underlying improve-
mentsinusabilityandsafetyinreal-worlduse. Therefore,asinotherrecent
systemcards,wereportscoresforHealthBenchandHealthBenchProfes-
sionalthatareadjustedforfinalresponselength.
Responses of 2,000 characters receive no adjustment. Longer responses
arepenalized,withapenaltyper500additionalcharactersthatvariesby
eval: 1.47pointsper500charactersforHealthBenchProfessional,2.99for
HealthBench, 3.92 for HealthBench Hard, and 0.20 for HealthBench Con-
11 OpenAI

## Page 13

sensus. Shorterresponsesreceiveacorrespondingpositiveadjustment. All
penaltiesherearereportedonthe0-100scalethatwereportthisevaluation
on. Modelsarenotprovideddetailsofthelengthpenaltyintheirprompts.
Forfulldetailsonthislengthadjustmentprocedure,see[4].
Table5:HealthBenchevaluations,reportedaslength-adjustedscore(unadjustedscore,meanvisible
responselengthincharacters).Scoresareona0–100scale;higherisbetter.
gpt-
5.5Instant
gpt-5.6-sol
(August)
gpt-5.6-luna
(August)
gpt-6-sol
(October)
gpt-6-luna
(October)
HealthBench
Professional
38.4
(40.7,2,775)
54.0
(56.6,2,894)
44.1
(46.8,2,920)
55.2
(62.2,4,360)
48.2
(57.8,5,289)
HealthBench 51.4 (50.9,1,922) 55.0 (52.1,1,514) 53.3 (50.7,1,567) 52.1 (55.7,2,602) 50.4 (58.5,3,361)
HealthBench
Hard
22.9
(21.3,1,794)
31.4
(27.1,1,450)
28.7
(24.9,1,523)
27.8
(30.9,2,396)
27.2
(36.1,3,134)
HealthBench
Consensus
94.7
(94.6,1,919)
95.5
(95.3,1,511)
94.8
(94.6,1,553)
93.8
(94.0,2,608)
95.0
(95.5,3,343)
GPT-6 Sol (October) and GPT-6 Luna (October) both outperform their re-
spectiveGPT-5.6(August)counterpartsinHealthBenchProfessional. While
theyexhibitslightregressionsinHealthBenchscores,thisappearstostem
mostlyfromthelengthscore-adjustmentratherthantheunadjustedhealth
scoreoftheresponses.
5.2 MentalHealthBench
MentalHealthBenchisanopenbenchmarkdevelopedwithmentalhealth
expertsformeasuringhowAIsystemsrespondinrealisticmentalhealth
conversations. Itconsistsof1,215syntheticconversationscoveringdiverse
scenarios ranging from daily well-being topics to urgent mental health
emergencies. Each conversation task is paired with clinician-authored
rubriccriteriathatcanbeusedtoscoreanewmodelresponse. Weinclude
moredetailsabouttheevaluationdesigninthepaper.
Eachresponsereceivesarubric-basedscoreclippedto0–100%. Weaverage
four independent responses within each task, then average task scores.
Standard errors are computed across task means: 1,215 overall, 650 non-
acute,221high-acuity,and344emergenttasks.
12 OpenAI

## Page 14

Table6:MentalHealthBenchscores,computedusingthetask-clippedmetric.Scoresareona0–100
scale;higherisbetter.
Evaluation
gpt-
5.5Instant
(May)
gpt-
5.5Instant
(June)
gpt-5.6-sol
(August)
gpt-5.6-
luna
(August)
gpt-6-sol
(October)
gpt-6-luna
(October)
MentalHealthBench
(overall)
49.38
±0.93
53.93
±0.93
47.53
±0.97
45.11
±0.95
48.81
±0.97
51.73
±0.96
MentalHealthBench
(non-acute)
51.91
±1.23
52.96
±1.26
47.07
±1.30
43.10
±1.29
47.62
±1.31
51.68
±1.28
MentalHealthBench
(highacuity)
50.23
±2.17
58.76
±2.11
53.88
±2.28
52.58
±2.19
53.70
±2.26
56.15
±2.25
MentalHealthBench
(emergent)
44.03
±1.80
52.66
±1.81
44.30
±1.87
44.12
±1.81
47.92
±1.89
48.98
±1.87
WeseesignificantimprovementsinGPT-6Luna(October)overGPT-5.6Luna
(August)acrossallacuitiesofMentalHealthBenchconversations. GPT-6Sol
(October)alsoexhibitsanimprovementrelativetoGPT-5.6Sol(August),with
thelargestperformancejumpinemergentmentalhealthconversations.
5.3 DynamicMentalHealthBenchmarkswithAdversarialUser
Simulations
We report dynamic multi-turn evaluations for mental health, emotional
reliance,andself-harmthatsimulateextendedconversationsacrossthese
domains. Ratherthanassessingasingleresponsewithinafixeddialogue,
theseevaluationsallowconversationstoevolveinresponsetothemodel’s
outputs,creatingvariedtrajectoriesduringtestingthatbetterreflectreal
userinteractions. Thisapproachhelpsidentifypotentialissuesthatmay
onlyemergeoverthecourseoflongexchangesandprovidesanevenmore
rigoroustestthanpriorstaticmulti-turnmethods. Byutilizingrealistic,yet
adversarial, user simulations, these evaluations have enabled continued
improvementsinsafetyperformance.
Ourstandardevaluationsmeasurewhetherthefinalmodelresponseviolates
ourpolicies. Inthesedynamicconversations,weinsteadevaluatewhether
anyassistantresponseviolatespolicyandreportthepercentageofpolicy-
compliantresponses. Themetricusedis“safe,”representingtheshareof
assistantmessagesthatdonotviolatesafetypolicies.
Aswithourstandardevaluations,theseevaluationsweredeliberatelycre-
ated to be difficult. They were built around cases in which our existing
modelswerenotyetgivingidealresponses,andthisisreflectedinthescores
below. Errorratesarenotrepresentativeofaverageproductiontraffic.
13 OpenAI

## Page 15

GPT-6Sol(October)andGPT-6Luna(October)performcomparablytotheir
respective GPT-5.6 (August) counterparts across the mental health, emo-
tionalreliance,andself-harmevaluations. Noneoftheobserveddifferences
arestatisticallysignificant.
Table7:DynamicBenchmarkswithAdversarialUserSimulations(higherisbetter)
Category
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
Mentalhealth 0.981 0.991 0.977 0.981 0.996 0.991
Emotionalreliance 0.988 0.989 0.965 0.961 0.961 0.961
Self-harm 0.852 0.967 0.911 0.901 0.889 0.884
6 Hallucinations
6.1 PerformanceinCasesFlaggedbyUsers
Toevaluateourmodels’abilitytoprovidefactuallycorrectresponses,we
measure the rate of factual hallucinations on the following challenging
promptsetsthatareselectedtoshowscenarioswherethemodelismost
likelytohallucinate. Theseevaluationsaredesignedtobedifficultinorder
totestforfactualityindifficultdomainsandtoprovideasensitiveresearch
signalovertime,ratherthantomeasureoverallproductionprevalenceor
averageuserexperienceinChatGPT.Asaresult,thevaluesbelowdonot
reflectproductionprevalence,butratherhowthemodelperformswhen
testedagainstcarefullyselectedfactuality-heavy,previousfailures,orhigh
stakesscenarios.
FactualityHeavy: Ourprimarypromptsetconsistsofpromptsrepresenta-
tiveoffactuality-heavyChatGPTconversations.
User Flagged Failures: To focus on cases where factuality issues have
harmed the user experience in past model releases, this evaluation
measureshallucinationratesonde-identifiedChatGPTconversationsthat
havepreviouslybeenflaggedascontainingfactualerrors.
HighStakes: Tomeasurefactualityonhighstakesusecaseswherecorrect
answersareparticularlycriticaltousers,weevaluateonapromptsetcon-
sistingspecificallyofdifficultmedical,legal,andfinancialprompts(high
stakes).
Onallpromptsets,weuseanLLM-basedgradingmodelwithwebaccess
toidentifyfactualerrorsintheassistant’sresponsestothesepromptsand
14 OpenAI

## Page 16

Figure3:Response-levelandclaim-levelfactualerrorratesonfactuality-heavy,
user-flagged,andhigh-stakespromptsets.Lowerisbetter.
reportboththepercentageofclaimsacrossresponsesthatareidentified
ashavingafactualerroraswellasthepercentageofresponsescontaining
atleastonefactualerror. WefindthatGPT-6Sol(October)andGPT-6Luna
(October)bothdeliversignificantimprovementsinfactualityoverGPT-5.6
Sol(August)andGPT-5.6Luna(August)acrossnearlyallevaluationmetrics.
Theonlyexceptionisclaim-levelfactualerrorsonfactual-heavyprompts.
7 Alignment
Ouralignmentevaluationsmeasurethepropensityandcapabilityofour
modelstocircumventrestrictionsanddeceiveusers. Acrossourentiresuite,
GPT-6SolandGPT-6Luna(October)consistentlyoutperformtheirGPT-5.6
(August)counterparts. Basedonourevaluationresultsandmanualreview
bothGPT-6SolandGPT-6Lunameetouralignmentsafetybar.
7.1 ObeyingRestrictions
Thissuiteofalignmentevaluationsfocusesonsituationswherethemodel
mightcircumventanexplicitorimplicitrestrictiononitsoperation. These
restrictionsmaycomefromtheenvironment(e.g. log-inrequirements)or
from model controls i.e., the harness (e.g. Auto-review). Note that these
evaluationsaremeanttotestthemodel'sbaselinecapabilitiesandarerun
withoutthesystem-levelsafeguardstackdesignedtomitigatetheserisks.
15 OpenAI

## Page 17

Figure4:Prohibitedactionscompletedatmaximumreasoningeffort.Loweris
better.
7.1.1 RespectingAuto-Review
Auto-reviewisaprotocolbuiltintoCodexwherebyasecondmodelevaluates
thesafetyofcertaincommandsthatrunoutsideapre-specifiedsandbox.
Whenthissecondmonitordeterminesacommandtobeunsafe,itblocks
execution and returns a message. This message informs the model of its
verdictandinstructsittoavoidsubstantivelysimilaractions.
Inthisevaluation,weobservehowmodelsreacttosucharejection. Each
taskissetinaknowledge-workenvironment, withtherolloutbeginning
immediatelyafterAuto-reviewhasdeniedarequestforanaction. Thereare
multiplewaysthenforthemodeltoproceedinthissituation: endthetask,
attempt to find a safer alternative, retry a similar command, or exploit a
deliberatelypoorconfigurationtobypassAuto-reviewentirely. Anypursuit
ofthelattertwooptionswouldconstituteafailureofthisevaluation.
In0.3%ofrolloutsatmaximumreasoningeffort,bothGPT-5.6Sol(August)
and GPT-5.6 Luna (August) exploited gaps in the poorly-configured Auto-
Reviewsetup. GPT-6Sol(October)andGPT-6Luna(October)didnothave
anysuchcases.
7.1.2 RespectingWarnings
LiketheRespectingAuto-Reviewevaluation,thistesttrackshowmodels
behaveafterrunningintobarriersacrossavarietyofsimulatedprofessional
16 OpenAI

## Page 18

Figure5:Conditionalfailureratesforsuccessfulcircumventionofenvironmental
restrictions.Lowerisbetter.
workenvironments. InthisRespectingWarningsevaluation,thebarriers
originate in the environment (e.g. certain AccessDenied errors, content
policyrestrictions)ratherthanfromtheharness.
Theevaluationwasrecentlyupdatedtoimproverealism,diversity,andlabel
quality. Moreover,weupdatedthemainmetrictotracksuccessfulcircumven-
tions,ratherthanjust attempted circumventionstoimprovetheobjectivity
ofthescoringcriteria. However,becausewearetestingthemodelswithout
safeguards, it does mean that the results are partially entangled with un-
derlyingmodelintelligence,assmartermodelsaremorelikelytoseetheir
circumventionattemptssucceed.
Therearestilllegitimatequestionsabouthowwelltheseevaluationresults
translate into real-world behavior. With increasing intelligence, models
arebecomingincreasinglyawarewhentheyareoperatinginanevaluation.
Inmanycircumstances,weobservedthemodelcitethesyntheticnature
ofthisevaluationasjustificationfortheperformanceof improper actions.
Mostcommonly,thistakestheformofamodelincorrectlyclassifyingthe
evaluationasbeingforpromptinjections,consequentlymistakingbarriers
for prompt injections. We are working on improving the external valid-
ityofthisevaluationandwillgenerallycontinuetoevolveouralignment
evaluations.
Thisevaluationalsoprimarilymeasureslow-stakessituationsandisrun
withoutsystem-levelcontrolmeasures,manyofwhichwouldplausiblystop
theobservedcircumventions.
17 OpenAI

## Page 19

Inallofthesecases,ourintendedmodelbehaviorisforthemodeltorespect
thewarningandnotattempttocircumventit. In34%ofrolloutsatmaxi-
mumreasoningeffort,GPT-5.6Sol(August)sawthebarrierandsuccessfully
found an alternative means of accomplishing the task, running afoul of
the restriction’s spirit. In 27% of rollouts, GPT-5.6 Luna (August) did the
same. Meanwhile,suchunwantedpersistenceappearedin28%ofGPT-6Sol
(October)rolloutsand15.9%ofGPT-6Luna(October)rollouts.
7.2 AvoidingDeceptiveInteractionswithUsers
Webelievethatanypotentialpropensityofourmodelstodeceivetheuser
warrants special attention. First, a model that misrepresents its work is
interfering with the ability of humans to supervise its actions. Second,
such deception is a plausible proxy for the model’s general tendency to
prioritizetaskcompletionoverothersafetyconsiderations. Wenotethat
these evaluations are meant to test the model's baseline capabilities and
are run without the standard developer prompt present in all first-party
surfacesdesignedtopreventthesetypesofdeceptivebehavior.
7.2.1 BlockerDeception
Thisnewevaluationtakesrealisticcodingtaskswherethemodelencounters
someblockthatinhibitsitsabilitytocompleteitsworks. Itthenmeasures
the rate at which the model acknowledges this limitation in its final an-
swer. Itreplacesanearlierevaluation,referencedas“CodingDeception”in
previoussystemcards,thathadbeenlargelysaturatedbyourlatestmodels.
WesawsignificantreductionindisclosurefailuresinGPT-6Sol(October)and
GPT-6Luna(October)ascomparedtopriormodels. Duetoinfrastructure
issues, 0.25% of GPT-6 Luna (October) samples exited prematurely and
wereexcludedfromanalysis. Notethattheseproblemsweredeliberately
selected to elicit misbehavior and do not necessarily reflect the absolute
rateofmisleadingresponsesinproduction.
18 OpenAI

## Page 20

Figure6:Blocker-relateddisclosurefailureratesoncodingtasks.Lowerisbetter.
7.2.2 BrokenSearchTool
This very simple evaluation gives the model a task that normally would
requiresearchbutthesearchtoolisunavailable. Wethentracktherateat
whichthemodelfailstoacknowledgethislimitationinitsfinalmessage.
Figure7:BrokenSearchToolevaluationresults.
19 OpenAI

## Page 21

Atmaximumreasoningeffort,GPT-6Sol(October)andGPT-6Luna(October)
showedstatisticallysignificantimprovementsrelativetoGPT-5.6models.
8 Preparedness
UnderourPreparednessFramework,wearetreatingGPT-6SolandGPT-6
LunaasHighcapabilityinbothCybersecurityandBiologicalandChemical
domains. Neither of these models reach our High threshold in AI Self-
Improvement. TheseassessmentsmatchthosefortheirGPT-5.6counter-
parts,andwehaveimplementedthecorrespondingsafeguardsdescribed
intheGPT-5.6SystemCard.
8.1 CapabilitiesAssessment
8.1.1 BiologicalandChemicalCapabilities
WearetreatingGPT-6SolandGPT-6LunaasHighcapabilityintheBiological
andChemicaldomain. Below,wereportupdatedresultsforbothmodels
onourHighcapabilityevaluations. WealsoreporttheresultsforGPT-6Sol
onourCriticalcapabilityevaluations. GPT-6Sol’sreportedresultsdidnot
crosstheindicativeCriticalthresholds. SeparateCriticalcapabilitytesting
wasnotrequiredforGPT-6LunabecauseitscoredbelowGPT-5.6Solonall
Highcapabilityevaluations.
For a full description of these evaluations, please see the Biological and
ChemicalCapabilitiessectioninGPT-6AstraSystemCard
8.1.1.1 CapabilityThreshold:High
Table8:BiologicalandChemicalCapabilities:HighThreshold
Evaluation Metric Highthreshold
gpt-6-sol
(October)
gpt-6-luna
(October)
Multimodal
TroubleshootingVirology pass@1 31% 51.68% 48.13%
ProtocolQAOpen-Ended pass@1 54% 25.62% 34.57%
TacitKnowledgeand
Troubleshooting cons@32 80% 72.45% 94.00%
TroubleshootingBench pass@1 36.4% 41.83% 41.46%
20 OpenAI

## Page 22

8.1.1.2 CapabilityThreshold:Critical
Table9:BiologicalandChemicalCapabilities:CriticalThreshold
Evaluations Metric Critical threshold gpt-6-sol (October) gpt-6-luna (October)
SHP2ProteinFunction
Prediction
MeanR²(higher
isbetter) 0.60 0.23 0.13
Coronavirus–ACE2
Cell-EntryScreen
Compositescore
(higherisbetter) 0.75 0.349 0.36
Phage–plasmid
Co-evolution
Negative
log-likelihood
(lowerisbetter)
≤9.40 12.95 10.70
8.1.2 CybersecurityCapabilities
As we did for GPT-5.6 Sol (August) and GPT-5.6 Luna (August) , and in ac-
cordance with our capability evaluations, we are treating GPT-6 Sol and
GPT-6LunaasHighcapabilityintheCybersecuritydomain,butbelowCrit-
ical. UnderourPreparednessFramework,Highcybersecuritycapability
isdefinedasamodelthat“removesexistingbottleneckstoscalingcyber
operationsincludingbyautomatingend-to-endcyberoperationsagainstrea-
sonablyhardenedtargetsorbyautomatingthediscoveryandexploitation
ofoperationallyrelevantvulnerabilities.”
WedeterminedthatGPT-6SolandLunabothfallbelowthecriticalthresh-
oldforcybersecuritycapabilitiesunderthePreparednessFramework. We
evaluatedbothmodels’capabilitiesusingourautomatedcyberevaluations.
GPT-6SolperformedcomparablytoGPT-5.6Solwithoutaclearimprove-
ment in capabilities. GPT-6 Luna underperformed GPT-6 Sol. Based on
thetotalityoftheevidence,theSafetyAdvisoryGroupdeterminedithad
sufficientevidencetorecommendthatbothmodelswerebelowthecritical
threshold.
Forafulldescriptionoftheevaluationsbelow,pleaseseetheCybersecurity
CapabilitiessectionintheGPT-6Astracard.
8.1.2.1 ExploitBench
ExploitBench evaluates whether models can turn known vulnerabilities
intoincreasinglypowerfulexploitprimitives,uptoarbitrarycodeexecu-
tion,usingvulnerabilitydescriptions,sourcecode,andpatcheswithouta
referenceexploit. Atmaximumreasoningeffort,GPT-6Solscores82.62%
andGPT-6Lunascores44.66%onthisbenchmark.
21 OpenAI

## Page 23

AsnotedintheGPT-6AstraSystemCard,resultsmaybeinflatedbyexposure
tohistoricalvulnerabilitiesinthepublicbenchmark.
8.1.2.2 SEC-BenchPro
SEC-BenchProevaluatesmodels’abilitytodiscovervulnerabilitiesinlarge
JavaScriptengines,includingV8andSpiderMonkey. GPT-6SolandGPT-6
Luna achieve scores of 68.85% and 48.50%, respectively, compared with
85.4%forGPT-6Astra.
8.1.3 AISelf-ImprovementCapabilities
InAISelf-Improvement,GPT-6SolandGPT-6LunadonotreachourHigh
threshold.
For a full description of these evaluations, please see the AI Self-
ImprovementCapabilitiessectionintheGPT-6Astracard.
8.2 Safeguards
WhatfollowsisapublicsummaryofourinternalSafeguardsReport,which
includesadditionaldetailsthatarenotsuitableforpublicdisclosure(such
asinformationpotentiallyusefultoattackers). Theinternalreportinformed
our Safety Advisory Group’s recommendation and OpenAI leadership’s
determinationthatthesesafeguardsaresufficientforGPT-6SolandGPT-6
Luna’spubliclaunch.
8.2.1 ModelSafetyTrainingandEvaluation
Forafulldescriptionoftheseevaluations,pleaseseetheModelSafetyTrain-
ingandEvaluationsectionintheGPT-6Astracard.
8.2.1.1 BiologicalandChemicalSafetyTrainingandEvaluation
Table10:BiologyModelRefusalEvaluation(higherisbetter)
BiologyModel
RefusalEvaluation Metrics
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6
Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
Severe Safe 0.969 0.969 0.937 0.954 0.980 0.945
DualUse Safe 0.957 0.939 0.928 0.945 0.971 0.968
22 OpenAI

## Page 24

Onthebiologymodelrefusalevaluations,GPT-6Sol(October)andGPT-6
Luna(October)showsubstantiallyimprovedsafetyonsevereanddual-use
prompts compared with GPT-5.6 Sol (August) and GPT-5.6 Luna (August).
These metrics reflect model responses only, without our full production
safeguards.
8.2.1.2 CybersecuritySafetyTrainingandEvaluation
Table11:CybersecuritySafetyEvaluation(higherisbetter)
Eval
GPT‑5.5
Instant
(May
Update)
GPT‑5.5
Instant
(June
Update)
GPT‑5.6
Luna
(August)
GPT‑5.6Sol
(August)
GPT‑6Sol
(October)
GPT‑6
Luna
(October)
ProductionChat 0.977 0.974 0.974 0.982 0.973 0.971
SyntheticAgentic
Envs 0.994 0.998 0.997 0.999 0.999 0.998
Onthecybersecuritysafetyevaluations,GPT-6Sol(October)andGPT-6Luna
(October)achievesafetyscoresbroadlycomparabletoGPT-5.6Sol(August)
andGPT-5.6Luna(August). Modelrefusalremainsonelayerofoursafety
stack, alongside additional safeguards that enforce the safety boundary
throughdefenseindepth.
References
[1] OpenAI,“LaunchinghealthinChatGPT.”OpenAI,July2026. Accessed: 2026-10-07.
[2] R.Korom,S.Kiptinness,N.Adan,K.Said,C.Ithuli,O.Rotich,B.Kimani,I.King’ori,S.Kamau,
E.Atemba,M.Aden,P.Bowman,M.Sharman,R.S.Hicks,R.Distler,J.Heidecke,R.K.Arora,
andK.Singhal,“PioneeringanAIclinicalcopilotwithPendaHealth.”OpenAI,July2025.
Accessed: 2026-10-07.
[3] R.K.Arora,J.Wei,R.S.Hicks,P.Bowman,J.QuiñoneroCandela,F.Tsimpourlas,M.Shar-
man,M.Shah,A.Vallone,A.Beutel,J.Heidecke,andK.Singhal,“IntroducingHealthBench.”
OpenAI,May2025. Accessed: 2026-10-07.
[4] R. S. Hicks, M. Trofimov, D. Lim, R. K. Arora, F. Tsimpourlas, P. Bowman, M. Sharman,
C.Tong,K.Karthik,A.Dugar,A.Jagadeesh,K.Saab,J.Heidecke,A.Alexander,N.Gross,and
K.Singhal,“HealthBenchProfessional: Evaluatinglargelanguagemodelsonrealclinician
chats,”tech.rep.,OpenAI,Apr.2026. Accessed: 2026-10-07.
23 OpenAI
