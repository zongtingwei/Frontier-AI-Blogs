---
article_id: b15694e4dd126b539f24
source_content_hash: 66bbd6a1e56f32efaf4204193c7e1c29d4ff8a7246fc2a1fd7bd58c470d0fc81
source_summary_hash: b16be079b95256f790dbc8d563050ca1ba17f6d7225726bdc3378e12820b63df
generated_at: '2026-11-16T15:49:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'we observed an 11.6% reduction in contrail formation

  rate for the 1232 flights marked as eligible'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 6da0393f2de822c6817bf60e26b6306fcf797448b0ded5139c7838a424b9a742
---

# Efficacy of Scalable Airline-led Contrail Avoidance

American Airlines, Flightkeys, Contrails.org, and Google ran a 17-week randomized controlled trial (Jan 15–May 13, 2025) integrating an ML contrail-formation probability model trained on GOES-East satellite data into Flightkeys' flight planning system, covering 28 eastbound US–Europe route pairs. City pairs were randomly assigned to treatment or control with 50% probability every 2–3 weeks; flights with predicted contrail impact above 10 tonnes CO2e entered the trial, and controllers voluntarily chose whether to issue avoidance plans. Using the CoAtSaC automated satellite attribution algorithm, the intention-to-treat group (L1, 1,232 flights) showed an 11.6% reduction in contrail formation rate (p=0.011), the per-protocol L3 group (112 flights) a 62.0% reduction (p<0.001) with an estimated 69.3% reduction in climatological warming; adjusted fuel consumption showed no statistically significant difference in L2/L3. Controller adoption (L2/L1) was only 15.4%, with 7.8% actually flying as planned—the main bottleneck for scaling; the report also includes counterfactual analyses confirming avoidance effects and notes limits like the fraction of satellite-observable contrails.

## Practical use

Provides the first RCT evidence for scalable contrail avoidance integrated into a commercial airline's standard planning workflow, useful for understanding real-world adoption barriers (OTS track constraints, controller workload, lack of vertical profile views) and the design of automated satellite verification, offering an operational and statistical framework for airlines and air traffic authorities planning future trials or deployments.

## Evidence and limitations

Results come from a 17-week trial on eastbound night routes between the US and Europe, and validation depends on GOES-East-observable contrails, so reductions in unobservable contrails may be smaller. Low randomization frequency caused aircraft-type imbalance (74% Boeing 777 in control), fuel analysis is affected by residual confounding, controller participation was voluntary with wide variation in adoption across city pairs and controllers, limiting generalizability to other operating environments.

[Source](https://arxiv.org/pdf/2603.06909)
