# Using large-scale brain simulations for machine learning and A.I.

Source: https://blog.google/innovation-and-ai/products/using-large-scale-brain-simulations-for

# Using large-scale brain simulations for machine learning and A.I.

You probably use [machine learning](http://en.wikipedia.org/wiki/Machine_learning) technology dozens of times a day without knowing it—it’s a way of training computers on real-world data, and it enables high-quality [speech recognition](https://www.google.com/insidesearch/features/voicesearch/index-chrome.html), practical [computer vision](https://www.google.com/mobile/goggles/#text), email [spam blocking](https://www.google.com/mail/help/fightspam/spamexplained.html) and even [self-driving cars](https://plus.google.com/116899029375914044550/posts/MVZBmrnzDio). But it’s far from perfect—you’ve probably chuckled at poorly transcribed text, a bad translation or a misidentified image. We believe machine learning could be far more accurate, and that smarter computers could make everyday tasks much easier. So our research team has been working on some new approaches to large-scale machine learning.

Today’s machine learning technology takes significant work to adapt to new uses. For example, say we’re trying to build a system that can distinguish between pictures of cars and motorcycles. In the standard machine learning approach, we first have to collect tens of thousands of pictures that have already been labeled as “car” or “motorcycle”—what we call *labeled data*—to train the system. But labeling takes a lot of work, and there’s comparatively little labeled data out there.

Fortunately, recent research on *[self-taught learning](http://www.cs.stanford.edu/~ang/papers/icml07-selftaughtlearning.pdf)* (PDF) and *[deep learning](http://deeplearning.stanford.edu/wiki/index.php/UFLDL_Tutorial)* suggests we might be able to rely instead on *unlabeled data*—such as random images fetched off the web or out of YouTube videos. These algorithms work by building artificial neural networks, which loosely simulate neuronal (i.e., the brain’s) learning processes.

Neural networks are very computationally costly, so to date, most networks used in machine learning have used only 1 to 10 million connections. But we suspected that by training much larger networks, we might achieve significantly better accuracy. So we developed a distributed computing infrastructure for training large-scale neural networks. Then, we took an artificial neural network and spread the computation across 16,000 of our [CPU cores](http://en.wikipedia.org/wiki/Central_processing_unit) (in [our data centers](https://www.google.com/about/datacenters/)), and trained models with more than 1 billion connections.

![Cat detection](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/cat_detection.width-100.format-webp.webp) 

We then ran experiments that asked, informally: If we think of our neural network as simulating a very small-scale “newborn brain,” and show it YouTube video for a week, what will it learn? Our hypothesis was that it would learn to recognize common objects in those videos. Indeed, to our amusement, one of our artificial neurons learned to respond strongly to pictures of... cats. Remember that this network had never been told what a cat was, nor was it given even a single image labeled as a cat. Instead, it “discovered” what a cat looked like by itself from only unlabeled YouTube stills. That’s what we mean by self-taught learning.

Using this large-scale neural network, we also significantly improved the state of the art on a standard image classification test—in fact, we saw a 70 percent relative improvement in accuracy. We achieved that by taking advantage of the vast amounts of unlabeled data available on the web, and using it to augment a much more limited set of labeled data. This is something we’re really focused on—how to develop machine learning systems that scale well, so that we can take advantage of vast sets of unlabeled training data.

We’re reporting on these experiments, led by Quoc Le, at [ICML](http://icml.cc/2012/) this week. You can get more details in [our Google+ post](https://plus.google.com/u/0/117790530324740296539/posts/EMyhnBetd2F) or read [the full paper](http://research.google.com/archive/unsupervised_icml2012.pdf) (PDF).

We’re actively working on scaling our systems to train even larger models. To give you a sense of what we mean by “larger”—while there’s no accepted way to compare artificial neural networks to biological brains, as a very rough comparison an adult human brain has around 100 *trillion* connections. So we still have lots of room to grow.

And this isn’t just about images—we’re actively working with other groups within Google on applying this artificial neural network approach to other areas such as speech recognition and natural language modeling. Someday this could make the tools you use every day work better, faster and smarter.
