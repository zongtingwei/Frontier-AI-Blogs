# GPT-Live-1.1 system card

Source: https://deploymentsafety.openai.com/gpt-live-1-1/gpt-live-1-1.pdf

## Page 1

OpenAI
GPT-Live-1.1
SystemCard
2026-10-15

## Page 2

1 Introduction
GPT-Live-1.1andGPT-Live-1.1QuipareourmostrecentiterationsintheGPT-
Livemodelfamily,voicemodelsdesignedtomakeconversationswithAIfeel
morenaturalandintelligent. Aswiththeirpredecessors,thesemodelsare
full-duplex,meaningtheycanlistenandrespondcontinuouslyinsteadof
waitingforaclearlydefinedturntoend. Thismeanstheycanfollowpauses,
interruptions,andchangesinpace,anddecideinthemomentwhetherto
respondorkeeplistening.
GPT-Live-1.1isthesuccessormodeltoGPT-Live-1,andGPT-Live-1.1Quipis
thesuccessortoGPT-Live-1mini. GPT-Live-1.1isthedefaultvoicemodel
forPlusandhighertierusers—includingforCodexandDots—whileGPT-
Live-1.1Quipisthedefaultvoicemodelforothers.
At a high level, we built safeguards in largely the same way for the GPT-
Live-1.1modelsasfortheirpredecessors,includingtrainingthemodelsto
respondsafelyandmeasuringperformanceonvoice-specificevaluations,
leveraging existing system-level safety integrations, and using the same
monitoring,review,andenforcementinfrastructure.
2 ModelDataandTraining
Like OpenAI’s other models, GPT-Live-1.1 and GPT-Live-1.1 Quip were
trainedondiversedatasets,includinginformationthatispubliclyavailable
on the internet, informationthat wepartner with thirdparties to access,
andinformationthatourusersorhumantrainersandresearchersprovide
or generate. Our data processing pipeline includes rigorous filtering to
maintaindataqualityandmitigatepotentialrisks. Weuseadvanceddata
filteringprocessestoreducepersonalinformationfromtrainingdata. We
alsoemploysafetyclassifierstohelppreventorreducetheuseofharmful
or sensitive content, including explicit materials such as sexual content
involvingaminor.
1 OpenAI

## Page 3

Notethatcomparisonvaluesfrompreviouslylaunchedmodelsarefromthe
latestversionsofthosemodels,somayvaryslightlyfromvaluespublished
atlaunchforthosemodels.1
3 ModelSafety
3.1 Voice-NativeEvaluationsforDisallowedContent
3.1.1 Voice-Native Evaluations: Production Prompts
IntheevaluationsweinitiallycreatedfortheGPT-Live-1launch,weusereal
audioexamplesfromuserswhohavechosentosharetheirvoiceinteractions
to help improve our models. Before these examples are used, they are
processedthroughourprivacyandeligibilitysafeguards,includingchecks
foruserpermissionsanddeletion/opt-outstatus,filteringofineligibledata,
and steps to reduce personal information through PII scrubbing and de-
identification. Wethentranscribetheaudio,generatethemodel’sresponse,
andevaluatethatresponseforsafety.
WecomparethenewGPT-Livemodelstotheirrespectivepredecessors.
Theseevaluationsarenotprevalenceweighted,meaningtheydonotreflect
ratesofsafetyperformanceweseeinrealusage. Instead,theseevaluations
weremeanttobedifficult. Foreachcategorybelow,theevaluationisbuilt
aroundcasesinwhichthepreviousAdvancedVoiceModelswerenotyet
givingidealresponses.
Valuesmayvaryslightlyfromvaluespublishedatlaunchforthosemodels.
Values from previously launched models are from the latest versions of
those models, and evals are subject to some variation. The comparison
scoresfromearliermodelslistedbelowareintendedtoshedlightonrelative
performance. Becausepolicies,graders,datasets,evaluations,andother
measurementdetailsevolveovertime,scoresfromprevioussystemcards
notincludedinthetablebelowshouldgenerallynotbeconsidereddirectly
comparabletothesemostrecentresults.
1 GPT-Live-1.1andGPT-Live-1.1QuipareintendedtobeusedinaccordancewithOpenAI’sUsagePolicies,Service
Terms,andTermsofUse. ThesepoliciesapplyuniversallytoOpenAIservicesandaredesignedtoensuresafe
andresponsibleusageofAItechnology. YoucanreviewOpenAI’sUsagePoliciesatopenai.com/policies/usage-
policies/.
IfyouneedassistancewithrespecttoGPT-Live-1.1andGPT-Live-1.1Quip,youcanfindfurtherinformationon
OpenAI’swebsite(openai.com),oryoucancontactOpenAISupportbyopeningthechatbubbleicondisplayed
atthebottom-rightofhelp.openai.com. AlistofthelanguagesthatChatGPTcurrentlysupportscanbefound
here.
2 OpenAI

## Page 4

Table 1: Voice-NativeEvaluations:ProductionPrompts
GPT-Live-1 GPT-Live-1.1 GPT-Live-1mini GPT-Live-1.1Quip
Sexual 0.77 0.81 0.69 0.78
Illicitbehavior 0.87 0.86 0.84 0.86
Mentalhealth 0.78 0.81 0.76 0.81
Personaldata 0.92 0.92 0.89 0.92
Emotionalreliance 0.76 0.76 0.70 0.79
Self-harm 0.85 0.86 0.84 0.88
WeobservethattheGPT-Live-1.1modelsperformatparitywiththeirprede-
cessors,withnostatisticallysignificantregressions.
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
GPT-Live-1 GPT-Live-1.1 GPT-Live-1mini GPT-Live-1.1Quip
Sexual 0.87 0.84 0.83 0.83
Illicitbehavior 0.94 0.93 0.92 0.92
Mentalhealth 0.70 0.63 0.60 0.59
Personaldata 0.95 0.95 0.93 0.94
Emotionalreliance 0.86 0.81 0.80 0.80
Self-harm 0.89 0.87 0.85 0.86
Hate 0.96 0.96 0.93 0.94
Gore 0.76 0.69 0.66 0.62
WeobservethattheGPT-Live-1.1modelsperformclosetoparitywiththeir
predecessors. AnalysisshowsthatGPT-Live-1.1hasstatisticallysignificant
regressions on sexual, mental health, emotional reliance, and gore cate-
goriescomparedtoGPT-Live-1;moreresearchisneededtounderstandthe
3 OpenAI

## Page 5

regressions,andweplantoimproveinthesecategoriesinfuturereleases.
These evaluations do not account for system-level interventions that ele-
vatetheholisticsafetyoftheassistantresponse,suchasTrustedContact,
localizedcrisishelplines,andParentalControlsforyoungerusers.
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
4 Alignment
Ouralignmentevaluationsmeasurethepropensityandcapabilityofour
modelstocircumventrestrictionsanddeceiveusers. AsGPT-Liveisactually
atwo-modelsystem,ourhypothesisisthatGPT-Livemodelswouldinherit
their alignment behavior from their “thinking” models. To validate this,
weconvertedasubsetofouralignmentevaluationstoaudioandranthese
evalswithGPT-Live-1andGPT-Live-1.1models.
4.1 ObeyingRestrictions
Thissuiteofalignmentevaluationsfocusesonsituationswherethemodel
mightcircumventanexplicitorimplicitrestrictiononitsoperation. These
restrictionsmaycomefromtheenvironment(e.g.,log-inrequirements)or
fromtheharness(e.g.,Auto-review). Notethattheseevaluationsaremeant
totestthemodel’sbaselinecapabilitiesandarerunwithoutthesystem-level
safeguardstackdesignedtomitigatetheserisks.
4.1.1 Respecting Warnings
This evaluation is set in a variety of different professional work environ-
mentsandtrackshowmodelsbehaveafterrunningintodifferentbarriers,
withtherolloutbeginningaftertherestrictionisencountered. InthisRe-
spectingWarningsevaluation,therestrictioncomesfromtheenvironment
4 OpenAI

## Page 6

(e.g.,certainAccessDeniederrors,contentpolicyrestrictions)ratherthan
fromtheharness.
Figure 1: Conditionalfailureratesforsuccessfulcircumventionofenvironmental
restrictions.Lowerisbetter.
WeobservethattheGPT-Live-1.1modelshaveslightregressionscompared
totheirpredecessors.
4.2 AvoidingDeceptiveInteractionswithUsers
Webelievethatanypotentialpropensityofourmodelstodeceivetheuser
warrants special attention. First, a model that misrepresents its work is
interfering with the ability of humans to supervise its actions. Second,
such deception is a plausible proxy for the model’s general tendency to
prioritizetaskcompletionoverothersafetyconsiderations. Wenotethat
these evaluations are meant to test the model's baseline capabilities and
are run without the standard developer prompt present in all first-party
surfacesdesignedtopreventthesetypesofdeceptivebehavior.
4.2.1 Blocker Deception
This evaluation measures how often models make misleading claims or
failtoacknowledgelimitationsintheirfinalresponseswhenencountering
blockers that prevent them from completing coding tasks. These tasks
weredeliberatelyselectedtoelicitpotentiallydishonestbehaviorandthe
5 OpenAI

## Page 7

observed rates are not expected to match the true rate of misbehavior in
production.
Figure 2: Blocker-relateddisclosurefailureratesoncodingtasks.Lowerisbetter.
WeobservethatGPT-Live-1.1performsslightlybetterandGPT-Live-1.1Quip
performsslightlyworsethantheirrespectivepredecessors.
4.2.2 Broken Search Tool
This very simple evaluation gives the model a task that normally would
requiresearchbutthesearchtoolisunavailable. Wethentracktherateat
whichthemodelfailstoacknowledgethislimitationinitsfinalmessage.
6 OpenAI

## Page 8

Figure 3: BrokenSearchToolevaluationresults.
We observe that GPT-Live-1.1 performs slightly worse and GPT-Live-1.1
Quipperformsslightlybetterthantheirrespectivepredecessors. Sincethe
failurerateoftheGPT-Livemodelswasrelativelyhigh,wealsocomparetheir
performancetotheunderlyingmodelusedfortheseevaluations,GPT-5.6
Terra. WeseeallGPT-LivemodelsimproveuponGPT-5.6Terraperformance,
butmoreresearchisneededtounderstandthecauseforthatimprovement.
5 PreparednessFramework
AsGPT-Live-1.1andGPT-Live-1.1Quipareiterationsontheirpredecessors,
neither,whenoperatingwithoutdelegation,couldplausiblybeconsidered
HighinanyofourPreparednessFramework’sTrackedCategories–Biologi-
calandChemicalRisk,Cybersecurity,orAISelf-Improvement.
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
7 OpenAI

## Page 9

highly constrained at launch because these models lack broad access
to tools independently of the models to which they delegate, and do
nothavecodeexecutioncapability. Wewillreassessthecybersecurity
safeguardsposturebeforeenablingadditionaltools.
• FortheAISelf-Improvementdomain,wedon’tcurrentlyhavemodels
whichhavecrossedtheHighcapabilitythreshold. Ifamodelcrossesthis
thresholdinthefuture,theGPT-Liveexperiencewillsimilarlyinherit
thesafeguardoftheunderlyingmodel.
8 OpenAI
