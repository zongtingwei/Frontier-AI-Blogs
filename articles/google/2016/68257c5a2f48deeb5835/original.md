# Detecting diabetic eye disease with machine learning

Source: https://blog.google/innovation-and-ai/products/detecting-diabetic-eye-disease-machine-learning

# Detecting diabetic eye disease with machine learning

Diabetic retinopathy — an eye condition that affects people with diabetes — is the fastest growing cause of blindness, with nearly [415 million diabetic patients](http://www.idf.org/about-diabetes/facts-figures) at risk worldwide. The disease can be treated if detected early, but if not, it can lead to irreversible blindness.

One of the most common ways to detect diabetic eye disease is to have a specialist examine pictures of the back of the eye and determine whether there are signs of the disease, and if so, how severe it is. While annual screening is recommended for all patients with diabetes, many people live in areas without easy access to specialist care. That means millions of people aren’t getting the care they need to prevent loss of vision.

A few years ago, a Google research team began studying whether machine learning could be used to screen for diabetic retinopathy (DR). Today, in the [Journal of the American Medical Association](http://jamanetwork.com/journals/jama/fullarticle/2588763), we’ve published our results: a deep learning algorithm capable of interpreting signs of DR in retinal photographs, potentially helping doctors screen more patients, especially in underserved communities with limited resources.

![diabeticeye\_900x500.jpg](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/eye_900x500.width-100.format-webp.webp) 

Working with a team of doctors in India and the U.S., we created a dataset of 128,000 images and used them to train a deep neural network to detect diabetic retinopathy. We then compared our algorithm’s performance to another set of images examined by a panel of board-certified ophthalmologists. Our algorithm performs on par with the ophthalmologists, achieving both high [sensitivity and specificity](https://en.wikipedia.org/wiki/Sensitivity_and_specificity). For more details, see our post on the [Research blog](http://research.googleblog.com/2016/11/deep-learning-for-detection-of-diabetic.html).

We’re excited by the results, but there’s a lot more to do before an algorithm like this can be used widely. For example, interpretation of a 2D retinal photograph is only one step in the process of diagnosing diabetic eye disease — in some cases, doctors use a 3D imaging technology to examine various layers of a retina in detail. Our colleagues at DeepMind are working on applying machine learning to that method. In the future, these two complementary methods might be used together to assist doctors in the diagnosis of a wide spectrum of eye diseases.

Automated, highly accurate screening methods have the potential to assist doctors in evaluating more patients and quickly routing those who need help to a specialist. We hope this study will be one of many examples to come demonstrating the ability of machine learning to help solve important problems in healthcare.
