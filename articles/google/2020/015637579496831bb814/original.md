# Detecting hidden signs of anemia from the eye

Source: https://blog.google/innovation-and-ai/technology/health/anemia-detection-retina

# Detecting hidden signs of anemia from the eye

Beyond helping us navigate the world, the human eye can reveal signs of underlying disease, which care providers can now uncover during a simple, non-invasive screening (a photograph taken of the back of the eye). We’ve previously shown that deep learning applied to these photos can help identify diabetic eye disease as well as [cardiovascular risk factors](https://ai.googleblog.com/2018/02/assessing-cardiovascular-risk-factors.html). Today, we’re sharing how we’re continuing to use deep learning to detect [anemia](https://www.who.int/topics/anaemia/en/).

Anemia is a major public health problem that affects [1.6 billion people](https://www.who.int/vmnis/anaemia/prevalence/summary/anaemia_data_status_t2/en/) globally, and can cause tiredness, weakness, dizziness and drowsiness. The diagnosis of anemia typically involves a blood test to measure the amount of hemoglobin (a critical protein in your red blood cells that carries oxygen). If your hemoglobin is lower than normal, that indicates anemia. Women during pregnancy are at particularly high risk of anemia with [more than 2 in 5](https://www.who.int/elena/titles/assessment-methods-pregnancy/en/) affected, and anemia can also be an [early sign of colon cancer](https://www.nejm.org/doi/full/10.1056/NEJM199312023292303) in otherwise healthy individuals.

### Our findings

In our latest work, "[Detection of anemia from retinal fundus images via deep learning](https://rdcu.be/bZAqc)" published in “[Nature Biomedical Engineering](https://www.nature.com/articles/s41551-019-0487-z)” we find that a deep learning model can quantify hemoglobin using de-identified photographs of the back of the eye and common metadata (e.g. age, self-reported sex) from the [UK Biobank](https://www.ukbiobank.ac.uk/), a population-based study. Compared to just using metadata, deep learning improved the detection of anemia (as measured using the [AUC](https://en.wikipedia.org/wiki/Receiver_operating_characteristic#Area_under_the_curve)), from 74 percent to 88 percent.

To ensure these promising findings were not the result of chance or false correlations, other scientists [helped to validate the model](https://www.nature.com/articles/s41551-019-0504-2)—which was initially developed on a dataset of primarily Caucasian ancestry—on a separate dataset from Asia. The performance of the model was similar on both datasets, suggesting the model could be useful in a variety of settings.

Multiple “explanation” techniques suggest that the optic disc is important for detecting anemia from images of the back of the eye.

![Optic disc](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/pasted_image_0_3_HSiVrtc.width-1200.format-webp.webp) 

Because this research uncovered new findings about the [effects of anemia on the eye](https://jamanetwork.com/journals/jama/article-abstract/454080), we wanted to identify which parts of the eye contained signs of anemia. Our analysis revealed that much of the information comes from the [optic disc](https://en.wikipedia.org/wiki/Optic_disc) and surrounding blood vessels. The optic disc is where nerves and blood vessels enter and exit the eye, and normally appears much brighter than the surrounding areas on a photograph of the back of the eye.

### Key takeaways

This method to non-invasively screen for anemia could add value to existing [diabetic eye disease screening](https://www.blog.google/technology/health/new-milestones-helping-prevent-eye-disease-verily/) programs, or support an anemia screening that would be quicker and easier than a blood test. Additionally, this work is another example of using deep learning with explainable insights to discover new biomedical knowledge, extending our previous work on [cardiovascular risk factors](https://ai.googleblog.com/2018/02/assessing-cardiovascular-risk-factors.html), [refractive error](https://iovs.arvojournals.org/article.aspx?articleid=2683803), and [progression of macular degeneration](https://arxiv.org/abs/1904.05478). We hope this will inspire additional research to reveal new scientific insights from existing medical tests, and to help improve early interventions and health outcomes.

To read more about our latest research for improving the diagnosis of eye diseases, visit [Nature Communications](https://doi.org/10.1038/s41467-019-13922-8) and [Ophthalmology](https://www.sciencedirect.com/science/article/pii/S0161642019318755). You can find more research from Google Health team [here](https://health.google/health-research/).
