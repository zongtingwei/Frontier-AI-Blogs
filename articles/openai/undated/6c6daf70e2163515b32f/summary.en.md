---
article_id: 6c6daf70e2163515b32f
source_content_hash: bba9fdb09ee2a49bcd85ac19d4787ddda1aefec42f148b4c63b1aee4a653a808
source_summary_hash: 6b738ad0e8011ee8c2ba77c293a77a80d47bdb3a4b88315a6de2d4e21fc608ba
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: tasks are jointly represented as a sequence of tokens to be predicted
  by the decoder
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: b09355efae1750c146d6dfe3dda37c997a5715c3483be1e3d4022d37566a52a2
---

# Whisper: Robust Speech Recognition Through Large-Scale Weak Supervision

The report studies Whisper trained on 680,000 hours of internet audio paired with text, improving data quality by filtering machine-generated captions, checking language matches, and deduplicating text; an encoder–decoder Transformer with unified task tokens jointly learns multilingual transcription, translation into English, language identification, and voice activity detection from 30-second audio segments, without benchmark-specific fine-tuning. The authors report that, after consistent text normalization, Whisper reduced average relative error rates by 55.2% across datasets compared with supervised models with similar LibriSpeech performance, achieved 29.1 BLEU on CoVoST2 translation into English, and adapted well to strong pub background noise and seven long-form audio datasets, although its VoxPopuli and language-identification results trailed some existing systems. Scaling ablations generally link more data and larger models to better results, with multilingual multitask learning shifting from negative to positive transfer in larger models but diminishing gains in English recognition; long-form transcription still requires sliding windows, timestamps, and decoding heuristics, and results approaching professional human transcription on 25 English recordings do not establish human-level performance across languages and settings.

## Practical use

The report offers methods for building transcription and English-translation systems without separate fine-tuning for each domain. Its cross-dataset, added-noise, long-form audio, and human-transcription comparisons can guide predeployment evaluation and checks on how text normalization affects error-rate comparisons.

## Evidence and limitations

Training data favor English, some languages have little data or incorrect language labels, and the model can repeat, omit words, or produce text unrelated to the audio; normalization benefits Whisper more on some datasets, so the MLS results do not directly establish superiority, while commercial-service comparisons use default settings as of September 1, 2022, with unknown training-data overlap. Unless otherwise specified, the report was updated to Large V2 results, but that version changed both training duration and regularization, so differences cannot be attributed entirely to model size.

[Source](https://cdn.openai.com/papers/whisper.pdf)
