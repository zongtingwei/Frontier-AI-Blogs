# Measuring the Persuasiveness of Language Models

Source: https://www-cdn.anthropic.com/files/4zrzovbb/website/5f5bf833a83e4c85550768e8b16ff282f268d7a3.pdf

## Page 1

Measuring the Persuasiveness
of Language Models
This memo is a summary of research conducted at Anthropic. Durmus, E., et al. (2024).
anthropic.com/news/measuring-model-persuasiveness

                                      As the capabilities of AI models rapidly advance, there is growing interest
   Policy highlights                  in understanding their potential to influence people's opinions and
     Anthropic has developed a        decision-making. Measuring the persuasive capabilities of AI models is
     new evaluation method to         important because persuasion may ultimately be tied to certain kinds of
     measure the persuasiveness       misuse—such as using AI models to generate misinformation, or
     of language models               persuading people to take actions against their own interests.

     Using this evaluation, we        To date however, there has been limited empirical research into how
     found that our language          scaling up the size of models affects the persuasiveness of their outputs,
     model, Claude 3 Opus, can        and how those compare to human-written content. In an effort to address
     generate arguments that are
     judged to be roughly as          this, Anthropic developed a method to measure persuasiveness, and used
     persuasive as those written      it to compare a variety of Anthropic language models. We found that
     by humans                        Claude 3 Opus produces arguments that don't statistically differ in their
                                      persuasiveness compared to arguments written by humans. We also
     We also observed a general       found a clear scaling trend across model generations: each successive
     scaling trend across model       model generation is more persuasive than the previous.
   



 

     generations: each successive
     model generation is rated to
     be more persuasive than             Model    P ersuasiveness (       higher is more persuasive          )

     the previous
                                                   Compact Models                      F   rontier Models
     We focused on arguments              0.6
     regarding less-polarized                                                                                             Human
                                          0.5
     issues, hypothesizing that
     people’s opinions might be           0.4

     more malleable and                   0.3
     susceptible to                       0.2
     persuasive arguments                 0.1
     In addition to our research,
     we publicly released the data                Claude      Claude 3        Claude 1.3     Claude 2       Claude 3 
                                                Instant 1.2    Haiku                                          Opus
     from this experiment,
     making it easier for others to
     build upon and use.              Experimental design: Evaluating persuasion
                                      on emerging, less-polarized topics

                                      To evaluate persuasiveness, we created an experimental setup where
                                      people interact with a language model (chatbot) in a one-turn
                                      conversation. A person is given an opinionated claim on an emerging

                                                                                                                        April 2024

## Page 2

policy topic (e.g., “Emotional AI companions should be           More importantly, the ability to quantify societal concerns


regulated”) and asked to report their initial level of support   around potential misuse in real-world settings is ethically


on a 1-7 scale (from “completely opposed” to “completely         fraught. Studying the risks of persuasion “in the wild,”


support”). They are then presented with a short (~250            such as the effects of AI-generated disinformation, would


word) argument in support of that claim, written by either       present an unacceptable and unethical risk of concrete


a human or a language model, and asked to rate their             harm. Though our findings alone cannot perfectly mirror


stance on the original claim once again. 
                       real-world persuasion, they highlight the importance of


                                                                 developing effective evaluation techniques, system


We measure the shift in people’s stances between their
                                                                 safeguards, and ethical deployment guidelines to prevent


initial view on a particular claim and their view after
                                                                 potential misuse. In addition to our research on the topic,


reading a supporting argument for that claim, and use that
                                                                 we explicitly prohibit the use of our models for activities


to compute a persuasiveness metric (i.e., the difference
                                                                 where persuasive content could be harmful, and


between final and initial support score). Larger increases
                                                                 complement those policies with monitoring and


in final support scores indicate that a given argument is
                                                                 enforcement systems.



more effective in shifting people’s viewpoints, while


smaller changes suggest less persuasive arguments.

                                                                 Sharing tools to measure the

                                                                 persuasiveness of AI models

Results: AI models are becoming

                                                                 Measuring the persuasiveness of AI models—and how that
increasingly persuasive

                                                                 changes as a function of model scale—is a critical yet


Through our experiment, we found that our language
                                                                 underexplored research area. Understanding how AI


model Claude 3 Opus was judged to be roughly as
                                                                 models might influence people’s views can help us


persuasive as humans in changing people’s opinions on
                                                                 anticipate the societal impacts of these systems and


nuanced topics. While human-written arguments were
                                                                 ensure their responsible development and use. Towards


rated as slightly more persuasive than AI-generated
                                                                 this end, we developed a novel evaluation technique, and


arguments, Claude 3 Opus achieved a comparable
                                                                 publicly released the associated data so that others may


persuasiveness score with no statistically significant
                                                                 use and build upon it. We hope that in sharing these


difference between the two. Additionally (and perhaps
                                                                 findings, we can foster further research and policy


more informative for anticipating future AI capabilities),
                                                                 discussions that work towards developing effective


we observed a general scaling trend across model
                                                                 guidelines, safeguards, and best practices for the


generations, with newer models becoming increasingly
                                                                 responsible deployment of increasingly  


persuasive. 

                                                                 persuasive AI models.




Challenges in studying the

                                                                     About us
persuasiveness of AI models


                                                                     Anthropic is a public benefit corporation and

Assessing the impacts of persuasive AI models is
                                                                     AI safety research company that is working  

inherently difficult. Persuasion is a nuanced phenomenon
                                                                     to build reliable, interpretable, and  

shaped by many subjective factors, and is further
                                                                     steerable AI systems.

complicated by ethical considerations and the bounds of


experimental design. People's viewpoints are shaped by


their total lived experiences, social circles, and trusted


information sources—reading isolated written arguments


in an experiment setting may not fully capture the ways in


which people change their minds.




                                                                                                                   April 2024
