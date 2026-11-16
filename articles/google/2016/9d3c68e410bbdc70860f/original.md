# DeepMind AI reduces energy used for cooling Google data centers by 40%

Source: https://blog.google/company-news/outreach-and-initiatives/environment/deepmind-ai-reduces-energy-used-for

# DeepMind AI reduces energy used for cooling Google data centers by 40%

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/google-datacenter-tech-05.width-200.format-webp.webp) 

From smartphone assistants to image recognition and translation, machine learning already helps us in our everyday lives. But it can also help us to tackle some of the world’s most challenging physical problems -- such as energy consumption.  Large-scale commercial and industrial systems like data centers consume a lot of energy, and while much has been done to [stem the growth of energy use](http://googlegreenblog.blogspot.co.uk/2016/06/data-centers-get-fit-on-efficiency.html), there remains a lot more to do given the world’s increasing need for computing power.

Reducing energy usage has been a major focus for us over the past  10 years: we have built our own [super-efficient servers](http://www.google.com/about/datacenters/efficiency/internal/#servers) at Google, invented [more efficient ways to cool our data centers](http://www.google.com/about/datacenters/efficiency/internal/#water-and-cooling) and invested heavily in [green energy sources](https://googleblog.blogspot.com/2015/12/powering-internet-with-renewable-energy.html), with the goal of being powered 100 percent by renewable energy. Compared to five years ago, we now get around 3.5 times the computing power out of the same amount of energy, and we continue to make many improvements each year.

Major breakthroughs, however, are few and far between -- which is why we are excited to share that by applying DeepMind’s machine learning to our own Google data centers, we’ve managed to reduce the amount of energy we use for cooling by up to 40 percent. In any large scale energy-consuming environment, this would be a huge improvement. Given how sophisticated Google’s data centers are already, it’s a phenomenal step forward.

The implications are significant for Google’s data centers, given its potential to greatly improve energy efficiency and reduce emissions overall. This will also help other companies who run on Google’s cloud to [improve their own energy efficiency](http://googlegreenblog.blogspot.co.uk/2016/06/data-centers-get-fit-on-efficiency.html). While Google is only one of many data center operators in the world, many are not powered by renewable energy as we are. Every improvement in data center efficiency reduces total emissions into our environment and with technology like DeepMind’s, we can use machine learning to consume less energy and help address one of the biggest challenges of all -- climate change.

One of the primary sources of energy use in the data center environment is cooling. Just as your laptop generates a lot of heat, our data centers -- which contain servers powering Google Search, Gmail, YouTube, etc. -- also generate a lot of heat that must be removed to keep the servers running. This cooling is typically accomplished via large industrial equipment such as pumps, chillers and cooling towers. However, dynamic environments like data centers make it difficult to operate optimally for several reasons:

1. The equipment, how we operate that equipment, and the environment interact with each other in complex, nonlinear ways. Traditional formula-based engineering and human intuition often do not capture these interactions.
2. The system cannot adapt quickly to internal or external changes (like the weather). This is because we cannot come up with rules and heuristics for every operating scenario.
3. Each data center has a unique architecture and environment. A custom-tuned model for one system may not be applicable to another. Therefore, a general intelligence framework is needed to understand the data center’s interactions.

To address this problem, we began applying [machine learning](http://googleblog.blogspot.com/2014/05/better-data-centers-through-machine.html) two years ago to operate our data centers more efficiently. And over the past few months, DeepMind researchers began working with Google’s data center team to significantly improve the system’s utility. Using a system of neural networks trained on different operating scenarios and parameters within our data centers, we created a more efficient and adaptive framework to understand data center dynamics and optimize efficiency.

We accomplished this by taking the historical data that had already been collected by thousands of sensors within the data center -- data such as temperatures, power, pump speeds, setpoints, etc. -- and using it to train an ensemble of deep neural networks. Since our objective was to improve data center energy efficiency, we trained the neural networks on the average future PUE (Power Usage Effectiveness), which is defined as the ratio of the total building energy usage to the IT energy usage. We then trained two additional ensembles of deep neural networks to predict the future temperature and pressure of the data center over the next hour. The purpose of these predictions is to simulate the recommended actions from the PUE model, to ensure that we do not go beyond any operating constraints.

We tested our model by deploying on a live data center. The graph below shows a typical day of testing, including when we turned the machine learning recommendations on, and when we turned them off.

Google DeepMind graph showing results of machine learning test on power usage effectiveness in Google data centers

![chart](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Green_-_07_20_16_-_Deepmind_Redu.width-1200.format-webp.webp) 

Our machine learning system was able to consistently achieve a 40 percent reduction in the amount of energy used for cooling, which equates to a 15 percent reduction in overall PUE overhead after accounting for electrical losses and other non-cooling inefficiencies. It also produced the lowest PUE the site had ever seen.

Because the algorithm is a general-purpose framework to understand complex dynamics, we plan to apply this to other challenges in the data center environment and beyond in the coming months. Possible applications of this technology include improving power plant conversion efficiency (getting more energy from the same unit of input), reducing semiconductor manufacturing energy and water usage, or helping manufacturing facilities increase throughput.

We are planning to roll out this system more broadly and will share how we did it in an upcoming publication, so that other data center and industrial system operators -- and ultimately the environment -- can benefit from this major step forward.
