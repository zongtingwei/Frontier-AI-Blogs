---
article_id: 1972a6107d7cc016e042
source_content_hash: 241fd75728994229be92f3f43a5bb50229890bd1b14aef594ae41ab9c44696ec
source_summary_hash: 0160bed547596d6464d2c9f2424c131e04f2b8d4319fb60b86c9bc61478bf8f2
generated_at: '2026-11-16T07:19:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a highly accurate global precipitation map at 15-minute temporal resolution
  and roughly 10-kilometer resolution
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:20:38+00:00'
  input_hash: 85a5e31459bae499b3822a0667fa07e22a55eeaf1caf31817dd322852dbdc475
---

# DeepMind releases SatWeave and PARDIG, the datasets behind its AI weather models

Google DeepMind introduced SatWeave and PARDIG, both used in its then-released WeatherNext 3 model; SatWeave combines imagery from multiple geostationary satellites into a 17-channel global mosaic updated hourly, with more than a decade of historical archives and real-time data. PARDIG is an AI-based global precipitation reanalysis dataset trained against sparse observations from NASA GPM spaceborne radar, using SatWeave imagery and ECMWF atmospheric fields as inputs to produce precipitation maps every 15 minutes at roughly 10-kilometer resolution. The blog reports that PARDIG outperformed IMERG-Final in evaluations against radar networks in the United States, Europe and Japan and more than 36,000 weather stations, improving hourly detection skill for light-to-moderate precipitation by more than 30%.

## Practical use

The datasets support weather, hydrological and climate modeling and downstream applications: SatWeave’s hourly global imagery can support prediction research for solar power generation and wildfire monitoring, while PARDIG’s real-time data and 1999–2026 archive can support flood, landslide and drought modeling, particularly in areas without ground-based radar coverage. Both datasets are available on Google Cloud Storage, and PARDIG’s historical catalog is also available in Google Earth Engine.

## Evidence and limitations

The evaluation findings are company-reported comparisons against ground-based radar networks and weather stations; PARDIG’s roughly 10-kilometer resolution and average latency of about five hours do not imply ground-radar-level accuracy. Its claimed global reliability is an expectation, rather than a finding verified through measurements in every region.

[Source](https://deepmind.google/blog/opening-the-datasets-behind-our-ai-weather-models)
