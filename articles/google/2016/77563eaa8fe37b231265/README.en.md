# DeepMind Reports Machine Learning Reductions in Google Data Center Cooling Energy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-07-20

The blog describes training ensembles of deep neural networks on historical temperature, power, pump-speed, setpoint, and other sensor data from thousands of data-center sensors to predict average future PUE. Two additional ensembles predicted temperature and pressure over the next hour to simulate recommended actions and check operating constraints. Google reported that a live data-center test consistently reduced cooling energy by 40%, corresponding to a 15% reduction in overall PUE overhead after electrical losses and other inefficiencies, and produced the site's lowest PUE at that time.

## Practical use

It shows how predictive models, control recommendations, and safety-constraint checks can be combined in an industrial energy-efficiency workflow.

## Evidence and limitations

The figures are Google's contemporaneous self-reported results from its own site, not independent cross-data-center validation. Different architectures and environments may limit transfer, while broader deployment and other industrial applications were only plans.

[Source](https://deepmind.google/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-by-40)
