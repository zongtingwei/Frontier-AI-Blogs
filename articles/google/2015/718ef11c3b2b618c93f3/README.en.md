# Google Maps APIs Add Predictive Travel Time

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-11-10

The blog announces that Google is bringing predictive travel time, a feature from consumer Google Maps, to the Maps APIs. It uses historical time-of-day and day-of-week traffic data to estimate travel times at a future date, with an optional traffic_model parameter letting developers choose optimistic, pessimistic, or best_guess estimates for scenarios such as delivery scheduling, thermostat control, and arrival time estimates. Real estate site Redfin will use the Google Maps Distance Matrix API to improve predictions of drive times between homes. The feature is available for Standard and Premium Plan customers in the Directions and Distance Matrix APIs, and Premium Plan only in the JavaScript Maps API.

## Practical use

Gives developers concrete parameters and scenario examples for predicting future travel times from historical traffic data, useful for building delivery scheduling or arrival-time applications.

## Evidence and limitations

Predictions are estimates based on historical traffic data and future conditions vary; the blog provides no quantified accuracy data, and the Redfin quote is a company self-description.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/predicting-future-travel-times-with-the-google-maps-apis)
