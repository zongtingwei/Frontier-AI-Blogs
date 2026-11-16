# Mosquitos get the swat with new forecasting technology

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/mosquitos-get-the-swat-with-new-forecasting-technology

# Mosquitos get the swat with new forecasting technology

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/OFFCast_website.width-200.format-webp.webp) 

Mosquitoes aren’t just the peskiest creatures on Earth; they infect more than [700 million people a year](https://www.sciencedirect.com/science/article/pii/B9780128123652000032) with dangerous diseases like Zika, Malaria, Dengue Fever, and Yellow Fever. Prevention is the best protection, and stopping mosquito bites before they happen is a critical step.

SC Johnson — a leading developer and manufacturer of pest control products, consumer packaged goods, and other professional products — has an outsized impact in reducing the transmission of mosquito-borne diseases. That’s why Google Cloud was honored to team up with one of the company’s leading pest control brands, OFF!®, to develop a new publicly available, predictive model of when and where mosquito populations are emerging nationwide.

As the planet warms and weather changes, OFF! noticed month-to-month and year-to-year fluctuations in consumer habits at a regional level, due to changes in mosquito populations. Because of these rapid changes, it’s difficult for people to know when to protect themselves. The [OFF!Cast Mosquito Forecast](https://off.com/en/mosquitoforecast)™, built on Google Cloud and available today, will predict mosquito outbreaks across the United States, helping communities protect themselves from both the nuisance of mosquitoes and the dangers of mosquito-borne diseases — with the goal of expanding to other markets, like Brazil and Mexico, in the near future.

Source: Sadie J. Ryan, Colin J. Carlson, Erin A. Mordecai, and Leah R. Johnson

![An animated gif titled ‘Mosquito Habitat: Current & Projected’ shows projections for the number of months per year when disease transmission from the Aedes aegypti mosquito is possible as it increases over time from 2019 to 2080. The projection is based on a worst-case scenario in which the impact of climate change is unmitigated.](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/forecast.gif) 

With the [OFF!Cast Mosquito Forecast](https://off.com/en/mosquitoforecast)™, anyone can get their local mosquito prediction as easily as a daily weather update. Powered by Google Cloud’s geospatial and data analytics technologies, OFF!Cast Mosquito Forecast is the world’s first public technology platform that predicts and shares mosquito abundance information. By applying data that is informed by the science of mosquito biology, OFF!Cast accurately predicts mosquito behavior and mosquito populations in specific geographical locations.

Starting today, anyone can easily explore OFF!Cast on a desktop or mobile device and get their local seven-day mosquito forecast for any zip code in the continental United States. People can also sign up to receive a weekly forecast. To make this forecasting tool as helpful as possible, OFF! modeled its user interface after popular weather apps, a familiar frame of reference for consumers.

SC Johnon’s OFF!Cast platform gives free, accurate and local seven-day mosquito forecasts for zip codes across the continental United States.

![Animated gif shows how you enter your zip code into the Off!Cast Mosquita forecast to see a 7-day mosquito forecast for your area, similar to a weather forecast. It shows the mosquito forecast range from medium, high to very high.](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/OFFCast_on_mobile_GIF.gif) 

### The technology behind the OFF!Cast Mosquito Forecast

To create this first-of-its-kind forecast, OFF! stood up a secure and production-scale Google Cloud Platform environment and tapped into Google Earth Engine, our cloud-based geospatial analysis platform that combines satellite imagery and geospatial data with powerful computing to help people and organizations understand how the planet is changing.

The OFF!Cast Mosquito Forecast is the result of multiple data sources coming together to provide consumers with an accurate view of mosquito activity. First, Google Earth Engine extracts billions of individual weather data points. Then, a scientific algorithm co-developed by the SC Johnson Center for Insect Science and Family Health and Climate Engine experts translates that weather data into relevant mosquito information. Finally, the collected information is put into the model and distilled into a color-coded, seven-day forecast of mosquito populations. The model is applied to the lifecycle of a mosquito, starting from when it lays eggs to when it could bite a human.

### It takes an ecosystem to battle mosquitos

Over the past [decade](https://googleblog.blogspot.com/2010/12/introducing-google-earth-engine.html), academics, scientists and NGOs have used Google Earth Engine and its earth observation data to make meaningful progress on climate research, natural resource protection, carbon emissions reduction and other sustainability goals. It has made it possible for organizations to [monitor global forest loss in near real-time](https://www.globalforestwatch.org/map/?map=eyJjZW50ZXIiOnsibGF0IjozOS42NjcxMjA0NzQ0MTQ4OCwibG5nIjotMTEuMTA5MjU4NjczNjQxOH0sInpvb20iOjUuMjAwNjU4MjU5Mjc1NDgzNSwiYmFzZW1hcCI6eyJ2YWx1ZSI6InBsYW5ldCIsIm5hbWUiOiJwbGFuZXRfbWVkcmVzX25vcm1hbGl6ZWRfYW5hbHl0aWNfMjAyMS0wNV9tb3NhaWMiLCJjb2xvciI6InJnYiJ9LCJkYXRhc2V0cyI6W3siZGF0YXNldCI6InRyZWUtY292ZXItbG9zcyIsIm9wYWNpdHkiOjEsInZpc2liaWxpdHkiOnRydWUsImxheWVycyI6WyJ0cmVlLWNvdmVyLWxvc3MiXX0seyJkYXRhc2V0IjoiZ2xhZC1kZWZvcmVzdGF0aW9uLWFsZXJ0cyIsIm9wYWNpdHkiOjEsInZpc2liaWxpdHkiOnRydWUsImxheWVycyI6WyJkZWZvcmVzdGF0aW9uLWFsZXJ0cy1nbGFkIl19LHsiZGF0YXNldCI6InJhZGQtZGVmb3Jlc3RhdGlvbi1hbGVydHMiLCJvcGFjaXR5IjoxLCJ2aXNpYmlsaXR5Ijp0cnVlLCJsYXllcnMiOlsiZGVmb3Jlc3RhdGlvbi1hbGVydHMtcmFkZCJdfSx7ImRhdGFzZXQiOiJmaXJlLWFsZXJ0cy12aWlycyIsIm9wYWNpdHkiOjEsInZpc2liaWxpdHkiOnRydWUsImxheWVycyI6WyJmaXJlLWFsZXJ0cy12aWlycyJdfSx7ImRhdGFzZXQiOiJwb2xpdGljYWwtYm91bmRhcmllcyIsImxheWVycyI6WyJkaXNwdXRlZC1wb2xpdGljYWwtYm91bmRhcmllcyIsInBvbGl0aWNhbC1ib3VuZGFyaWVzIl0sIm9wYWNpdHkiOjEsInZpc2liaWxpdHkiOnRydWV9XX0%3D&mapMenu=eyJtZW51U2VjdGlvbiI6ImRhdGFzZXRzIiwiZGF0YXNldENhdGVnb3J5IjoiZm9yZXN0Q2hhbmdlIn0%3D&mapPrompts=eyJzdGVwc0tleSI6InJlY2VudEltYWdlcnkiLCJzdGVwc0luZGV4IjowLCJmb3JjZSI6dHJ1ZX0%3D&menu=eyJkYXRhc2V0Q2F0ZWdvcnkiOiJmb3Jlc3RDaGFuZ2UiLCJtZW51U2VjdGlvbiI6ImRhdGFzZXRzIn0%3D) and has helped more than 160 countries [map and protect freshwater ecosystems](https://www.sdg661.app/map). Google Earth Engine is now available in preview with Google Cloud for [commercial use](https://earthengine.google.com/commercial/).

Our partner, [Climate Engine](https://climateengine.com/), was a key player in helping make the OFF!Cast Mosquito Forecast a reality. Climate Engine is a scientist-led company that works with Google Cloud and our customers to accelerate and scale the use of Google Earth Engine, in addition to those of Google Cloud Storage and BigQuery, among other tools. With Climate Engine, OFF! integrated insect data from [VectorBase](https://vectorbase.org/vectorbase/app), an organization that collects and counts mosquitoes and is funded by the U.S. National Institute of Allergy and Infectious Diseases.

The model powering the OFF!Cast Mosquito Forecast combines three inputs — knowledge of a mosquito’s lifecycle, detailed climate data inputs, and mosquito population counts from more than 5,000 locations provided by VectorBase. The model’s accuracy was validated against precise mosquito population data collected over six years from more than 33 million mosquitoes across 141 different species at more than 5,000 unique trapping locations.

A better understanding of entomology, especially things like degree days and how they affect mosquito populations, and helping communities take action is critically important to improving public health.

A version of this blog [post appeared on the Google Cloud blog.](https://cloud.google.com/blog/products/data-analytics/sc-johnson-forecasts-mosquitoes-with-google-earth-engine)
