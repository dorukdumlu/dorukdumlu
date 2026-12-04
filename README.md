### Doruk Dumlu

Istanbul. I work on Turkish speech: how voice agents and TTS read numbers, dates, amounts and abbreviations,
and the open-source tools they depend on. I also build and ship mobile apps.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tn-dark.svg">
  <img src="assets/tn-light.svg" alt="Of 102 Turkish bank and call-centre formats, read right: num2words 10, Qwen 2.5 7B 17, Qwen 2.5 72B 43, espeak-ng 49 as shipped and 81 with my changes, NeMo TN with my Turkish grammar 85, Claude Opus 5.5 98." width="720">
</picture>

<table>
<tr>
<td valign="top" width="50%">

**[tr-voice-eval](https://github.com/dorukdumlu/tr-voice-eval)**<br>
Measurements for Turkish in open-source voice tools: espeak-ng and Piper, NeMo text normalization, Home
Assistant intents, open LLMs as normalizers, and a check that reads the numbers back out of a model's answer
(it refuses all 20 wrong values from Qwen 2.5 72B).

</td>
<td valign="top" width="50%">

**No Contact Tracker**<br>
A breakup app built on the no contact rule: a day counter, an SOS button for urge moments, mood check-ins,
unsent letters.<br>
[App Store](https://apps.apple.com/us/app/id6764056973) · [Google Play](https://play.google.com/store/apps/details?id=com.dorukdumlu.nocontact)

</td>
</tr>
</table>

**Contributions to other projects**

<!-- prs:start -->
<table>
<tr>
<td valign="top" width="230"><img src="https://github.com/pipecat-ai.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/pipecat-ai/pipecat"><b>pipecat-ai/pipecat</b></a><br><sub>17.6k stars</sub></td>
<td><code>merged</code> <a href="https://github.com/pipecat-ai/pipecat/pull/5097">#5097</a> feat(livekit): receive inbound SIP DTMF as InputDTMFFrame</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/livekit.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/livekit/agents"><b>livekit/agents</b></a><br><sub>15.5k stars</sub></td>
<td><code>open</code> <a href="https://github.com/livekit/agents/pull/8932">#8932</a> fix(tokenize): keep non-English abbreviations in one sentence in blingfire</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/espeak-ng.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/espeak-ng/espeak-ng"><b>espeak-ng/espeak-ng</b></a><br><sub>7.1k stars</sub></td>
<td><code>open</code> <a href="https://github.com/espeak-ng/espeak-ng/pull/2724">#2724</a> tr: read ordinal numbers (&quot;3. taksit&quot; -&gt; üçüncü taksit)</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/OHF-Voice.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/OHF-Voice/intents"><b>OHF-Voice/intents</b></a><br><sub>638 stars</sub></td>
<td><code>open</code> <a href="https://github.com/OHF-Voice/intents/pull/4378">#4378</a> [tr] Add HassGetCurrentTime sentences<br>
<code>open</code> <a href="https://github.com/OHF-Voice/intents/pull/4383">#4383</a> [TR] HassClimateGetTemperature: read the room temperature, not the HVAC mode</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/NVIDIA.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/NVIDIA/NeMo-text-processing"><b>NVIDIA/NeMo-text-processing</b></a><br><sub>520 stars</sub></td>
<td><code>open</code> <a href="https://github.com/NVIDIA/NeMo-text-processing/pull/547">#547</a> Add Turkish text normalization (tr)</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/wikimedia.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/wikimedia/sentencex"><b>wikimedia/sentencex</b></a><br><sub>147 stars</sub></td>
<td><code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/91">#91</a> Resolve BCP 47 codes with a region or other subtag to the base language<br>
<code>merged</code> <a href="https://github.com/wikimedia/sentencex/pull/90">#90</a> Add Turkish: ordinals and abbreviations do not end a sentence</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/seslen-tr.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/seslen-tr/turkce-normalize"><b>seslen-tr/turkce-normalize</b></a><br><sub>1 star</sub></td>
<td><code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/2">#2</a> Yüzde: noktalı ondalık ve sondaki işaret<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-normalize/pull/1">#1</a> Para: noktalı ondalık tutar ve tek haneli kuruş</td>
</tr>
<tr>
<td valign="top" width="230"><img src="https://github.com/seslen-tr.png?size=40" width="20" height="20" align="top"> <a href="https://github.com/seslen-tr/turkce-tts-sinav"><b>seslen-tr/turkce-tts-sinav</b></a><br><sub>1 star</sub></td>
<td><code>merged</code> <a href="https://github.com/seslen-tr/turkce-tts-sinav/pull/3">#3</a> Metin hazırlama: bağımsız kaynak, 67 banka ve sigorta cümlesi<br>
<code>merged</code> <a href="https://github.com/seslen-tr/turkce-tts-sinav/pull/2">#2</a> Metin hazırlama: kaynak sütunu, birden çok doğru okunuş, gevşek karşılaştırma</td>
</tr>
</table>
<!-- prs:end -->

<sub>The table is rewritten every day by [`scripts/prs.py`](scripts/prs.py), the chart by
[`scripts/chart.py`](scripts/chart.py).</sub>
