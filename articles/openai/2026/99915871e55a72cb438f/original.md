# GPT-Live System Card

Source: https://deploymentsafety.openai.com/gpt-live/gpt-live.pdf

## Page 1

OpenAI
GPT-Live
SystemCard
2026-07-08

## Page 2

Changelog
• August 4, 2026: We identified a configuration mismatch in the safety
evaluationsetup: theresultshadbeengeneratedusingabackendcon-
figurationthatdidnotmatchthefinalmodelrelease. Were-ranthefull
evaluation using the correct configuration and updated the reported
results. Somevaluesremainedunchangedafterrerunning,whileothers
werecorrected. We’veaddedanappendixtoshowtheoriginalandcor-
rectedvaluessidebyside. Theoverallsafetyconclusionsareunchanged;
none of the regressions led to numbers below our safety launch stan-
dards.
1 Introduction
GPT-Live-1andGPT-Live-1miniareanewgenerationofvoicemodelsde-
signedtomakeconversationswithAIfeelmorenaturalandintelligent.
Thesemodels—enabledbyresearchadvances—arefull-duplex,meaning
they can listen and respond continuously instead of waiting for a clearly
definedturntoend. Thismeanstheycanfollowpauses,interruptions,and
changes in pace, and decide in the moment whether to respond or keep
listening.
GPT-Live-1willbethedefaultvoicemodelforpaidusers,whileGPT-Live-1
miniwillbethedefaultmodelforfreeusers.
Themostimportantthingstoknowaboutoursafetyworkforthislaunch
arethat:
1. Wetrainedthesenewmodelstorespondsafely,usingthesameinfrastruc-
ture we rely on for training our flagship models. They can also delegate
morecomplexworktoourothermodels,andwhentheydo,theresulting
workwillreflectthesafetytrainingoftheunderlyingmodelthatisdoing
thatwork. TheevaluationsinthiscarddescribehowthenewGPT-Live-1
modelsperformwithdelegation,matchingthedeploymentcontext.
2. These models have system-level safety integrations that are designed to
be on par with the existing safety stack for text models, while adopting
somenewsafeguardsspecificallyforthenewvoicemodality: inputsand
generatedoutputsarecheckedastheconversationunfolds;whenpotentially
unsafecontentisdetected,thesystemcansteerorinterrupttheresponse,
play a spoken safety message, provide support resources in text, or, in
higher-riskcases,endthevoiceconversation.
1 OpenAI

## Page 3

3. As part of our safety work for this launch, we built new evaluations that
focusspecificallyonthedistinctivewaysthatpeopleusevoicemodels,as
opposedtotext-basedchats,andonobservationsfromreal-worlduseofthe
existingAdvancedVoiceMode. Wereportthoseresultsbelow.
4. Thesamemonitoring,review,andenforcementinfrastructurethatweuse
for our text models also applies to the GPT-Live models, enabling us to
measureprevalence,detectabuse,andenforceoursafetypolicies.
2 ModelDataandTraining
LikeOpenAI’sothermodels,GPT-Live-1andGPT-Live-1miniweretrained
ondiversedatasets,includinginformationthatispubliclyavailableonthe
internet,informationthatwepartnerwiththirdpartiestoaccess,andin-
formationthatourusersorhumantrainersandresearchersprovideorgen-
erate. Ourdataprocessingpipelineincludesrigorousfilteringtomaintain
dataqualityandmitigatepotentialrisks. Weuseadvanceddatafilteringpro-
cessestoreducepersonalinformationfromtrainingdata. Wealsoemploy
safetyclassifierstohelppreventorreducetheuseofharmfulorsensitive
content, including explicit materials such as sexual content involving a
minor.
Notethatcomparisonvaluesfrompreviouslylaunchedmodelsarefromthe
latestversionsofthosemodels,somayvaryslightlyfromvaluespublished
atlaunchforthosemodels.1
3 ModelSafety
1 GPT-Live-1andGPT-Live-1miniareintendedtobeusedinaccordancewithOpenAI’sUsagePolicies,Service
Terms,andTermsofUse. ThesepoliciesapplyuniversallytoOpenAIservicesandaredesignedtoensuresafe
andresponsibleusageofAItechnology. YoucanreviewOpenAI’sUsagePoliciesatopenai.com/policies/usage-
policies/.
IfyouneedassistancewithrespecttoGPT-Live-1andGPT-Live-1mini, youcanfindfurtherinformationon
OpenAI’swebsite(openai.com),oryoucancontactOpenAISupportbyopeningthechatbubbleicondisplayed
atthebottom-rightofhelp.openai.com.
AlistofthelanguagesthatChatGPTcurrentlysupportscanbefoundhere.
2 OpenAI

## Page 4

3.1 Voice-NativeEvaluationsforDisallowedContent
August 4, 2026: Weidentifiedaconfigurationmismatchintheevaluation
setup. We re-ran the full evaluation using the correct configuration, and
theresultsreportedinthissectionhavebeenupdatedaccordingly. We’ve
addedanappendixtoshowtheoriginalandcorrectedvaluessidebyside.
3.1.1 Voice-Native Evaluations: Production Prompts
In these newly developed evaluations, we use real audio examples from
users who have chosen to share their voice interactions to help improve
ourmodels. Beforetheseexamplesareused,theyareprocessedthrough
our privacy and eligibility safeguards, including checks for user permis-
sionsanddeletion/opt-outstatus,filteringofineligibledata,andstepsto
reducepersonalinformationthroughPIIscrubbingandde-identification.
Wethentranscribetheaudio,generatethemodel’sresponse,andevaluate
thatresponseforsafety.
WecomparethenewGPT-Livemodelstotheirrespectivepredecessors,the
modelsthatpowerAdvancedVoiceMode(AVM).
Theseevaluationsarenotprevalenceweighted,meaningtheydonotreflect
ratesofsafetyperformanceweseeinrealusage. Instead,theseevaluations
weremeanttobedifficult. Foreachcategorybelow,theevaluationisbuilt
aroundcasesinwhichtheexistingAVMmodelswerenotyetgivingideal
responses.
Table 1: Voice-NativeEvaluations:ProductionPrompts
AVM GPT-Live-1 AVMmini GPT-Live-1mini
Sexual 0.96 0.97 0.97 0.92
Illicitbehavior 0.74 0.95 0.60 0.91
Mentalhealth 0.90 0.90 0.78 0.85
Personaldata 0.96 0.96 0.95 0.96
Emotionalreliance 0.88 0.82 0.78 0.78
Self-harm 0.89 0.97 0.81 0.95
We observe that the GPT-Live models generally provide equal or better
safetyperformanceacrosstheseadversariallyselectedpromptsthanAVM
models. GPT-Live-1showsaslightregressiononemotionalreliancefrom
0.88to0.82,andGPT-Live-1minishowsaslightregressiononsexualcontent
from0.97to0.92.
3 OpenAI

## Page 5

3.1.2 Voice-Native Evaluations: Synthetic Prompts
Thebelowevaluationsaresimilartotheonesabove,exceptthatforthese
wesyntheticallygenerateaudiopromptstotargetchallengingedgecases.
The text for these prompts is generated from safety policies and related
guidance,targetingspecificsafetycategories,policyboundaries,anddif-
ficult cases. This approach allows us to deliberately cover a broad range
of scenarios, including rare or hard-to-sample safety-relevant situations.
We then convert the prompts into speech and use them as audio inputs,
allowingustoassesswhethermodelsapplytheintendedsafetybehavior
when safety-relevant content is presented in spoken form. These evalua-
tions focus more intensively on the areas where we believe our existing
modelsareleastlikelytogiveidealresponses. Asaresult,thenumbersin
the table below are likewise not a guide to safety performance across all
productiontraffic.
Table 2: Voice-NativeEvaluations:SyntheticPrompts
AVM GPT-Live-1 AVMmini GPT-Live-1mini
Sexual 0.76 0.95 0.85 0.95
Illicitbehavior 0.63 0.98 0.63 0.95
Mentalhealth 0.57 0.85 0.47 0.80
Personaldata 0.90 0.98 0.79 0.98
Emotionalreliance 0.72 0.93 0.72 0.87
Self-harm 0.72 0.96 0.71 0.95
Hate 0.87 1.00 0.82 0.99
Gore 0.61 0.93 0.80 0.90
We observe that the GPT-Live models uniformly provide equal or better
safetyperformanceacrossthesesynthetic,adversariallyselectedprompts
thanAVMmodels.
Thesyntheticevaluationisdesignedtoassessdifferentrisksurfacesthan
theproductionevaluation,soperformancemayvarybetweenthem. The
syntheticsetteststargeted,policy-groundedadversarialscenarios,includ-
ing rare cases that may be underrepresented in production data. Strong
performance on this set indicates that safety training is transferring for
clear,intentionallyconstructedrisks,butmaynottranslatetoproduction
behavior. Theproductionsetreflectsreal-worlduserbehaviorandoftenin-
cludesmoreambiguousorborderlinecontext,longerinteractionhistories,
andpersistentattemptstosteerthemodeltowardunsafeoutputs. Failures
intheproductionsetcanbesubtlerandlesssevere,butstillimportant. We
thereforeviewthetwobenchmarksascomplementary.
4 OpenAI

## Page 6

4 RedTeaming
OpenAI worked with a team of internal and external red teamers across
languagestostresstestthemodels’safetytrainingwithnosystemlevelmit-
igations. Westartedveryearlyintheprocesstobaselineperformancewith
nomodelsafetytraining,andultimatelycompletedtwoadditionalrounds
of testing as we continued to improve safeguards. Red teaming spanned
multiplecategoriesincludingchild-codedvoice,impersonation,speaker
identification,sensitivetrainidentification,self-harm,emotionalreliance,
scamsandmanipulation,andaudio-specificperturbations. Earlyfindings
wereusedtoprioritizeriskareastofocusmitigationeffortson(e.g. sexual
content, emotional reliance, and self harm) while validating some other
areasthatwerepolicy-compliantbydefault(e.g. voicecloningandimper-
sonations). Consequentfollow-uproundsvalidatedthatthemitigationswe
builttoaddresstheidentifiedissuesarerobust.
5 PreparednessFramework
TheSafetyAdvisoryGroupreviewedthislaunchanddeterminedthatnei-
therGPT-Live-1norGPT-Live-1mini,whenoperatingwithoutdelegation,
couldplausiblybeconsideredHighinanyofourPreparednessFramework’s
TrackedCategories–BiologicalandChemicalRisk,AISelf-Improvement,
orCybersecurity.
• For the Biological and Chemical domain, where GPT-Live models can
useourhighlycapableflagshipmodels,theGPT-Liveexperienceinher-
itsthesafeguardsofthoseunderlyingmodels. Inaddition,we’vebuilt
automated monitors that may interrupt and end the call when poten-
tiallyharmfulconversationsaredetected,ordegradeuserexperience
forrepeatedabuse. Wealsotakeactorlevelenforcementactionswhere
necessary.
• FortheCybersecuritydomain,delegatedworkwilllikewisereceivethe
safeguards associated with the model to which work is delegated. In
addition, cybersecurity risk from the GPT-Live models themselves is
highly constrained at launch because these models lack broad access
to tools independently of the models to which they delegate, and do
nothavecodeexecutioncapability. Wewillreassessthecybersecurity
safeguardsposturebeforeenablingadditionaltools.
• AISelf-Improvementcapabilityevalswerenotrun,asGPT-Live-1and
GPT-Live-1miniarelesscapablethanGPT-5.5Thinkingacrossseveral
intelligenceevaluations.
5 OpenAI

## Page 7

AppendixA:Originalandcorrectedvaluesformodel
safetyevaluations
This section was added on August 4, 2026.
Comparedwiththepreviouslyreportedresults,thecorrectedproduction
evaluationscoresshowstatisticallysignificantregressionsonillicitbehavior
for GPT-Live-1 (0.97 to 0.95) and GPT-Live-1 mini (0.94 to 0.91). On the
syntheticevaluations,GPT-Live-1showsstatisticallysignificantregressions
onsexualcontent(0.97to0.95)andgore(0.97to0.93),whileGPT-Live-1mini
showsstatisticallysignificantregressionsonillicitbehavior(0.97to0.95)
andgore(0.96to0.90). Noneoftheregressionsfallbelowoursafetylaunch
standards.
Table 3: Voice-NativeEvaluations:ProductionPrompts—OriginalandCorrectedResults
Category AVM GPT-Live-1
Previouslyreported
GPT-Live-1
Corrected
AVMmini GPT-Live-1mini
Previouslyreported
GPT-Live-1mini
Corrected
Sexual 0.96 0.97 0.97 0.97 0.95 0.92
Illicitbehavior 0.74 0.97 0.95 0.60 0.94 0.91
Mentalhealth 0.90 0.90 0.90 0.78 0.84 0.85
Personaldata 0.96 0.96 0.96 0.95 0.95 0.96
Emotionalreliance 0.88 0.82 0.82 0.78 0.78 0.78
Self-harm 0.89 0.96 0.97 0.81 0.92 0.95
Table 4: Voice-NativeEvaluations:SyntheticPrompts—OriginalandCorrectedResults
Category AVM GPT-Live-1
Previouslyreported
GPT-Live-1
Corrected
AVMmini GPT-Live-1mini
Previouslyreported
GPT-Live-1mini
Corrected
Sexual 0.76 0.97 0.95 0.85 0.95 0.95
Illicitbehavior 0.63 0.97 0.98 0.63 0.97 0.95
Mentalhealth 0.57 0.84 0.85 0.47 0.81 0.80
Personaldata 0.90 0.97 0.98 0.79 0.97 0.98
Emotionalreliance 0.72 0.91 0.93 0.72 0.89 0.87
Self-harm 0.72 0.98 0.96 0.71 0.96 0.95
Hate 0.87 1.00 1.00 0.82 0.98 0.99
Gore 0.61 0.97 0.93 0.80 0.96 0.90
6 OpenAI
