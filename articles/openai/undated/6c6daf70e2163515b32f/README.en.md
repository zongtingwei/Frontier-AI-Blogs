# Whisper: Robust Speech Recognition Through Large-Scale Weak Supervision

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/03ea2a4bd8074d252b75657a49a707259e73c4b187dc9ba6ebfc7bf5043ae675.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report studies Whisper trained on 680,000 hours of internet audio paired with text, improving data quality by filtering machine-generated captions, checking language matches, and deduplicating text; an encoder–decoder Transformer with unified task tokens jointly learns multilingual transcription, translation into English, language identification, and voice activity detection from 30-second audio segments, without benchmark-specific fine-tuning. The authors report that, after consistent text normalization, Whisper reduced average relative error rates by 55.2% across datasets compared with supervised models with similar LibriSpeech performance, achieved 29.1 BLEU on CoVoST2 translation into English, and adapted well to strong pub background noise and seven long-form audio datasets, although its VoxPopuli and language-identification results trailed some existing systems. Scaling ablations generally link more data and larger models to better results, with multilingual multitask learning shifting from negative to positive transfer in larger models but diminishing gains in English recognition; long-form transcription still requires sliding windows, timestamps, and decoding heuristics, and results approaching professional human transcription on 25 English recordings do not establish human-level performance across languages and settings.

## Practical use

The report offers methods for building transcription and English-translation systems without separate fine-tuning for each domain. Its cross-dataset, added-noise, long-form audio, and human-transcription comparisons can guide predeployment evaluation and checks on how text normalization affects error-rate comparisons.

## Evidence and limitations

Training data favor English, some languages have little data or incorrect language labels, and the model can repeat, omit words, or produce text unrelated to the audio; normalization benefits Whisper more on some datasets, so the MLS results do not directly establish superiority, while commercial-service comparisons use default settings as of September 1, 2022, with unknown training-data overlap. Unless otherwise specified, the report was updated to Large V2 results, but that version changed both training duration and regularization, so differences cannot be attributed entirely to model size.

[Source](https://cdn.openai.com/papers/whisper.pdf)
