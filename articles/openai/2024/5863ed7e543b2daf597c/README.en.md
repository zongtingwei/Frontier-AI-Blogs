# Grab builds smarter maps for Southeast Asia with vision fine-tuning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-20

Grab used GPT-4o vision fine-tuning on street-level imagery from 360-degree cameras to automatically locate map features such as speed limit signs, turn restrictions, and lane counts. With only 100 fine-tuning samples, speed limit sign matching accuracy rose from a 67% baseline to 80%, lane count accuracy improved by 20%, and manual intervention was reduced in complex scenes like elevated roads and occlusion. GrabMaps supported Grab's operations across eight Southeast Asian countries and offered location intelligence to enterprise customers.

## Practical use

Provides concrete few-shot (100 samples) gains for vision fine-tuning, useful as a cost and method reference for map feature extraction and automated street-view image labeling.

## Evidence and limitations

Results are Grab's self-reported experiments limited to specific tasks like speed limit matching and lane counting, with no third-party validation or coverage of the full map production pipeline; the voice assistant and customer service chatbot mentioned are still in development.

[Source](https://openai.com/index/grab)
