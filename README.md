### Doruk Dumlu

Istanbul. I work on Turkish speech: how voice agents and TTS read numbers, dates, amounts and abbreviations,
and the open-source tools they depend on. I also build and ship iOS apps.

**[tr-voice-eval](https://github.com/dorukdumlu/tr-voice-eval)** measures Turkish in open-source voice tools.
espeak-ng, the phonemizer behind Piper, reads 49 of 102 bank and call-centre formats right as it ships; with my
branches for suffixes, units, money and dates, 81. Qwen 2.5 72B says a different value in 20 of them; a check that
reads the numbers back out of its answer refuses all 20 and none of its correct answers.

**Merged upstream**

<!-- merged:start -->
- 2026-12-04 · [wikimedia/sentencex#91](https://github.com/wikimedia/sentencex/pull/91) · Resolve BCP 47 codes with a region or other subtag to the base language
- 2026-12-04 · [wikimedia/sentencex#90](https://github.com/wikimedia/sentencex/pull/90) · Add Turkish: ordinals and abbreviations do not end a sentence
- 2026-11-28 · [seslen-tr/turkce-normalize#2](https://github.com/seslen-tr/turkce-normalize/pull/2) · Yüzde: noktalı ondalık ve sondaki işaret
- 2026-11-27 · [seslen-tr/turkce-tts-sinav#3](https://github.com/seslen-tr/turkce-tts-sinav/pull/3) · Metin hazırlama: bağımsız kaynak, 67 banka ve sigorta cümlesi
- 2026-11-27 · [seslen-tr/turkce-tts-sinav#2](https://github.com/seslen-tr/turkce-tts-sinav/pull/2) · Metin hazırlama: kaynak sütunu, birden çok doğru okunuş, gevşek karşılaştırma
- 2026-11-18 · [seslen-tr/turkce-normalize#1](https://github.com/seslen-tr/turkce-normalize/pull/1) · Para: noktalı ondalık tutar ve tek haneli kuruş
- 2026-07-23 · [pipecat-ai/pipecat#5097](https://github.com/pipecat-ai/pipecat/pull/5097) · feat(livekit): receive inbound SIP DTMF as InputDTMFFrame
<!-- merged:end -->

**Open**

<!-- open:start -->
- 2026-12-04 · [livekit/agents#8932](https://github.com/livekit/agents/pull/8932) · fix(tokenize): keep non-English abbreviations in one sentence in blingfire
- 2026-12-03 · [NVIDIA/NeMo-text-processing#547](https://github.com/NVIDIA/NeMo-text-processing/pull/547) · Add Turkish text normalization (tr)
- 2026-12-02 · [OHF-Voice/intents#4378](https://github.com/OHF-Voice/intents/pull/4378) · [tr] Add HassGetCurrentTime sentences
- 2026-12-02 · [espeak-ng/espeak-ng#2724](https://github.com/espeak-ng/espeak-ng/pull/2724) · tr: read ordinal numbers ("3. taksit" -> üçüncü taksit)
- 2026-11-30 · [OHF-Voice/intents#4383](https://github.com/OHF-Voice/intents/pull/4383) · [TR] HassClimateGetTemperature: read the room temperature, not the HVAC mode
<!-- open:end -->

The lists are rewritten every day by [`scripts/prs.py`](scripts/prs.py) from the GitHub search API.
