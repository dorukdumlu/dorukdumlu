### Doruk Dumlu

Voice AI engineer in Istanbul. I built Ipsos's Turkish phone-survey agent alone, from the SIP trunk to the SPSS file, and took
it to production. I measure and fix how open-source voice tools read Turkish numbers, dates and amounts. I also build and
ship mobile apps.

**[dorukdumlu.com](https://dorukdumlu.com)** · [Case study: the phone-survey agent](https://dorukdumlu.com/work/phone-survey-agent/) · [Writing](https://dorukdumlu.com/blog/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tn-dark.svg">
  <img src="assets/tn-light.svg" alt="Of 102 Turkish bank and call-centre formats, read right: num2words 10, Qwen 2.5 7B 17, Qwen 2.5 72B 43, espeak-ng 49 as shipped and 81 with my changes, NeMo TN with my Turkish grammar 85, Claude Opus 5.5 98." width="720">
</picture>

<table>
<tr>
<td valign="top" width="33%">

**[tr-voice-eval](https://github.com/dorukdumlu/tr-voice-eval)**<br>
Measurements for Turkish in open-source voice tools: espeak-ng and Piper, NeMo text normalization, Home
Assistant intents, open LLMs as normalizers, and a check that reads the numbers back out of a model's answer
(it refuses all 20 wrong values from Qwen 2.5 72B).

</td>
<td valign="top" width="33%">

**[tr-tts-norm-bench](https://github.com/dorukdumlu/tr-tts-norm-bench)**<br>
67 lines a bank or insurer would say, through the open-source Turkish normalizers and four ASR models on 8 kHz
audio. A debt of 2450.75 TL came out as "iki yüz kırk beş bin"; two of the libraries shipped fixes after it was
published.

</td>
<td valign="top" width="33%">

**No Contact Tracker**<br>
A breakup app built on the no contact rule: a day counter, an SOS button for urge moments, mood check-ins,
unsent letters.<br>
<br><a href="https://apps.apple.com/us/app/id6764056973"><img src="assets/app-store.svg" alt="Download on the App Store" height="36"></a> <a href="https://play.google.com/store/apps/details?id=com.dorukdumlu.nocontact"><img src="assets/google-play.svg" alt="Get it on Google Play" height="36"></a>

</td>
</tr>
</table>

Also: [santral-numbers](https://github.com/dorukdumlu/santral-numbers), how often eight speech recognizers get a whole number right on
Turkish phone calls, and [turkce-cevap](https://github.com/dorukdumlu/turkce-cevap), a reader for short spoken answers with rules and no model.

**Writing**

- [A cough should not confirm a payment. A speech gate keeps it out at half the wait of Google's endpoint](https://dorukdumlu.com/blog/asr-nonspeech-streaming/)
- [Ğ is two bytes: how one caller's name could drop another call's hangup](https://dorukdumlu.com/blog/esl-content-length-bytes/)
- [ElevenLabs Flash read 23 of 67 Turkish banking lines right. With one setting, 64](https://dorukdumlu.com/blog/tts-numbers/)
- [One dot, three bugs: how a Turkish voice agent says "3."](https://dorukdumlu.com/blog/one-dot-three-bugs/)

[All posts](https://dorukdumlu.com/blog/)

**Work**

- **Ipsos**, AI systems engineer (contract), 2025–2026. Built its Turkish phone-survey agent alone and took it to production:
  FreeSWITCH SIP at 8 kHz, streaming STT, LLM and TTS, barge-in. p95 from final transcript to first audio 0.4 s on
  pre-recorded lines, 1.1 s when the LLM answers. In a parallel on-prem GPU track, a 14B LLM ran 120 concurrent sessions
  on one H100 with no errors.
  A change shipped only if the correct-data rate went up when an LLM played the respondent from a hidden answer sheet.
- **Medvix**, co-founder, 2025. Voice and chat agents for fertility clinics, in production at Bahçeci IVF: 25K+ call
  minutes a month. LiveKit over SIP, with layered patient-data defence: Presidio masking, constrained decoding, output
  validation and an NVIDIA Jetson gateway in each clinic. The company was sold in 2025.
- **No Contact Tracker**, my own app, 2026–. A breakup app on the no contact rule.
- **Outlier AI**, data engineer, 2024–2025. Data pipelines behind RLHF training and evaluation.

**Contributions to other projects**

<!-- prs:start -->
<table>
<tr>
<td valign="top" width="230"><img src="https://github.com/pipecat-ai.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/pipecat-ai/pipecat"><b>pipecat-ai/pipecat</b></a><br><sub>18.3k stars</sub></td>
<td><code>merged</code> <a href="https://github.com/pipecat-ai/pipecat/pull/7154">#7154</a> Update sentencex to 1.0.37<br>
<code>merged</code> <a href="https://github.com/pipecat-ai/pipecat/pull/5097">#5097</a> feat(livekit): receive inbound SIP DTMF as InputDTMFFrame<br>
<code>open</code> <a href="https://github.com/pipecat-ai/pipecat/pull/7819">#7819</a> Notice a dead STT websocket within seconds instead of 20 to 40<br>
<code>open</code> <a href="https://github.com/pipecat-ai/pipecat/pull/7722">#7722</a> Read Turkish day-first dates without a &quot;tarih&quot; cue<br>
<code>open</code> <a href="https://github.com/pipecat-ai/pipecat/pull/7258">#7258</a> fix(text): leave amounts in other number formats whole<br>
<code>open</code> <a href="https://github.com/pipecat-ai/pipecat/pull/7468">#7468</a> fix(text): keep German ordinal dates in one sentence while text streams in</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/k2-fsa.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/k2-fsa/sherpa-onnx"><b>k2-fsa/sherpa-onnx</b></a><br><sub>17.1k stars</sub></td>
<td><code>open</code> <a href="https://github.com/k2-fsa/sherpa-onnx/pull/4547">#4547</a> Add Turkish text normalization rule FSTs for Piper TTS models<br>
<code>open</code> <a href="https://github.com/k2-fsa/sherpa-onnx/pull/4543">#4543</a> Add Turkish lexicon generator for Piper TTS models</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/livekit.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/livekit/agents"><b>livekit/agents</b></a><br><sub>16.2k stars</sub></td>
<td><code>merged</code> <a href="https://github.com/livekit/agents/pull/6735">#6735</a> fix(cartesia): remove the stale four-language word_timestamps warning<br>
<code>open</code> <a href="https://github.com/livekit/agents/pull/9088">#9088</a> fix(cartesia): keep the space before the first word that differs from the sent text<br>
<code>open</code> <a href="https://github.com/livekit/agents/pull/8932">#8932</a> fix(tokenize): keep non-English abbreviations in one sentence in blingfire<br>
<code>open</code> <a href="https://github.com/livekit/agents/pull/9195">#9195</a> fix(workflows): confirm a GetDOBTask date that reads both ways in text mode</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/huggingface.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/huggingface/speech-to-speech"><b>huggingface/speech-to-speech</b></a><br><sub>14.5k stars</sub></td>
<td><code>open</code> <a href="https://github.com/huggingface/speech-to-speech/pull/963">#963</a> Keep all currency signs in text sent to TTS</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/espeak-ng.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/espeak-ng/espeak-ng"><b>espeak-ng/espeak-ng</b></a><br><sub>7.2k stars</sub></td>
<td><code>open</code> <a href="https://github.com/espeak-ng/espeak-ng/pull/2724">#2724</a> tr: read ordinal numbers (&quot;3. taksit&quot; -&gt; üçüncü taksit)</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/gradio-app.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/gradio-app/fastrtc"><b>gradio-app/fastrtc</b></a><br><sub>4.6k stars</sub></td>
<td><code>open</code> <a href="https://github.com/gradio-app/fastrtc/pull/455">#455</a> ReplyOnPause: stop the reply when the user starts talking, not when they stop</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/KoljaB.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/KoljaB/RealtimeTTS"><b>KoljaB/RealtimeTTS</b></a><br><sub>4.1k stars</sub></td>
<td><code>merged</code> <a href="https://github.com/KoljaB/RealtimeTTS/pull/417">#417</a> Keep non-ASCII letters at the start of a CoquiEngine sentence</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/idiap.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/idiap/coqui-ai-TTS"><b>idiap/coqui-ai-TTS</b></a><br><sub>2.4k stars</sub></td>
<td><code>merged</code> <a href="https://github.com/idiap/coqui-ai-TTS/pull/626">#626</a> fix(xtts): Turkish I to dotless ı, and stop lowercasing before the tokenizer<br>
<code>open</code> <a href="https://github.com/idiap/coqui-ai-TTS/pull/640">#640</a> fix(xtts): write Hindi numbers out and read Czech ordinals as cardinals<br>
<code>open</code> <a href="https://github.com/idiap/coqui-ai-TTS/pull/627">#627</a> fix(xtts): Turkish sentence-final numbers and decimal commas</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/OHF-Voice.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/OHF-Voice/intents"><b>OHF-Voice/intents</b></a><br><sub>642 stars</sub></td>
<td><code>merged</code> <a href="https://github.com/OHF-Voice/intents/pull/4383">#4383</a> [TR] HassClimateGetTemperature: read the room temperature, not the HVAC mode<br>
<code>open</code> <a href="https://github.com/OHF-Voice/intents/pull/4450">#4450</a> [tr] Add HassGetCurrentDate sentences<br>
<code>open</code> <a href="https://github.com/OHF-Voice/intents/pull/4378">#4378</a> [tr] Add HassGetCurrentTime sentences</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/NVIDIA.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/NVIDIA/NeMo-text-processing"><b>NVIDIA/NeMo-text-processing</b></a><br><sub>528 stars</sub></td>
<td><code>open</code> <a href="https://github.com/NVIDIA/NeMo-text-processing/pull/547">#547</a> Add Turkish text normalization (tr)</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/wikimedia.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/wikimedia/sentencex"><b>wikimedia/sentencex</b></a><br><sub>150 stars</sub></td>
<td><code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/97">#97</a> Keep a markdown emphasis closer with the sentence it closes<br>
<code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/96">#96</a> Keep a word-initial apostrophe with the sentence it starts<br>
<code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/91">#91</a> Resolve BCP 47 codes with a region or other subtag to the base language<br>
<code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/90">#90</a> Add Turkish: ordinals and abbreviations do not end a sentence</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/cartesia-ai.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/cartesia-ai/line"><b>cartesia-ai/line</b></a><br><sub>106 stars</sub></td>
<td><code>open</code> <a href="https://github.com/cartesia-ai/line/pull/269">#269</a> fix(history): resolve mutation anchors by content across rebuilds<br>
<code>open</code> <a href="https://github.com/cartesia-ai/line/pull/267">#267</a> fix(history): filter AgentSendCustom from LLM history (#262)</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/KoljaB.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/KoljaB/stream2sentence"><b>KoljaB/stream2sentence</b></a><br><sub>93 stars</sub></td>
<td><code>merged</code> <a href="https://github.com/KoljaB/stream2sentence/pull/31">#31</a> Keep Turkish company names and upper-case İ abbreviations in one sentence</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/huggingface.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/huggingface/open-tts-leaderboard"><b>huggingface/open-tts-leaderboard</b></a><br><sub>28 stars</sub></td>
<td><code>open</code> <a href="https://github.com/huggingface/open-tts-leaderboard/pull/117">#117</a> Transcribe Turkish with Whisper-large-v3 and add Turkish normalizer rules</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/davehorton.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/davehorton/node-esl"><b>davehorton/node-esl</b></a><br><sub>2 stars</sub></td>
<td><code>open</code> <a href="https://github.com/davehorton/node-esl/pull/5">#5</a> fix: keep header values that decodeURIComponent cannot decode<br>
<code>open</code> <a href="https://github.com/davehorton/node-esl/pull/6">#6</a> fix: queue the connect reply so later replies reach their own callbacks</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/seslen-tr.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/seslen-tr/turkce-normalize"><b>seslen-tr/turkce-normalize</b></a><br><sub>1 star</sub></td>
<td><code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/13">#13</a> TRY, TL gibi okunur: &quot;3.250,50 TRY&quot;, &quot;100 TRY&#x27;den&quot;, &quot;USD/TRY&quot;<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/12">#12</a> Büyük harften önceki açık sıra sayısı: &quot;3. Lig&#x27;de&quot;, &quot;5. Asliye Hukuk Mahkemesinde&quot;<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/11">#11</a> Cümle sonundaki sayı sıra sayısı okunmasın: &quot;yüzde 31. İSKİ&quot;, &quot;sayısı 8. Dr. Ali&quot;<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/10">#10</a> Ekli eksi sayı: &quot;Hava -5&#x27;e düştü&quot;, &quot;-2 nci kat&quot; okunuşunda eksi düşmesin<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/9">#9</a> Sıra sayısı: &quot;7.sınıf&quot;, &quot;3.sü&quot;, &quot;1., 2. ve 3.&quot;, &quot;5.-8. sıra&quot; yazımları<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/8">#8</a> dogrula(): açık sıra sayısı sıra ekiyle söylenmeli<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/4">#4</a> dogrula(): okunuştaki değerleri kaynaktaki rakamlarla karşılaştırma<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/7">#7</a> Son kullanma tarihi: başı sıfırlı ay ve dört haneli yıl<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/6">#6</a> Eğik çizgi: karar numarası, 7/24 ve son kullanma tarihi kesir okunmaz<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/5">#5</a> Para: önde simge ve ölçek birlikte okunur (₺10,7 milyon)<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/2">#2</a> Yüzde: noktalı ondalık ve sondaki işaret<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/1">#1</a> Para: noktalı ondalık tutar ve tek haneli kuruş</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/seslen-tr.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/seslen-tr/turkce-tts-sinav"><b>seslen-tr/turkce-tts-sinav</b></a><br><sub>1 star</sub></td>
<td><code>merged</code> <a href="https://github.com/seslen-tr/turkce-tts-sinav/pull/3">#3</a> Metin hazırlama: bağımsız kaynak, 67 banka ve sigorta cümlesi<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-tts-sinav/pull/2">#2</a> Metin hazırlama: kaynak sütunu, birden çok doğru okunuş, gevşek karşılaştırma</td>
</tr>
</table>
<!-- prs:end -->

B.Sc. Industrial Engineering, Yaşar University, 2024 · dorukdumlu@gmail.com

<sub>The table is rewritten every day by [`scripts/prs.py`](scripts/prs.py), the chart by
[`scripts/chart.py`](scripts/chart.py).</sub>
