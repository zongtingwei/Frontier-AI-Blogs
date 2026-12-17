# LiveAV-Bench: Evaluating Real-Time Audio-Visual Full-Duplex Assistants

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/eb695496f3e6446b6c8638ad5c755dbba97206386c54d9bfcb93dc201890de95.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-16

Google DeepMind's LiveAV-Bench evaluates real-time audio-visual full-duplex assistants that can simultaneously see, hear, and speak. The benchmark uses 861 real camera and screen recordings (16.4 hours) with 1,944 scored moments on live streams across 13 scenarios, covering visual question answering and abstention, turn management (pauses, backchannels, interruptions, side speech, background speech), and proactive visual responses like event calling and visual redirects. Scoring combines code-based timing (200 ms word-level grid, 30 ms audio frames) with LLM judges agreeing with humans at 78.6% (vs. 79.8% inter-rater). Results aggregate along Natural, Smart, and Fast axes into a weighted geometric LiveAV index (40/40/20); four deployed models score 47.1-72.8, with Gemini Live Duplex 1 leading on Natural (75.2 vs. 44.9-60.2) and Fast (93.2, median TTFA 0.6 s), while proactive visual responses (0.4-29.3) and the pause-vs-response-speed tradeoff remain open problems.

## Practical use

Provides a systematic evaluation methodology for real-time audio-visual full-duplex assistants, including scenario design, code-based timing rules, LLM judge validation, and model comparisons, useful for building similar benchmarks or identifying weaknesses in turn management and proactive visual responses.

## Evidence and limitations

Audio is synthesized clean English speech without ambient noise; tapes are fixed and non-branching, video is 1 FPS, and scoring depends on transcription which may introduce errors. The Live API shows run-to-run variance and network latency (RTT not subtracted), the 40/40/20 weighting is an author choice, mutual social cues and multi-party conversations are not covered, and results reflect December 2026 model versions and endpoint configurations.

[Source](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/liveav-bench__evaluating_real-time_audio-visual_full-duplex_assistants.pdf)
