# TTS pricing and cheaper alternatives to ElevenLabs v4 for Norwegian (bokmål) math narration

Research date: 2026-12-23. Workload assumed: 5,500 characters per video, 940 videos left, so 5.17M characters in total. All prices are USD list prices, read on 2026-12-23 from the URL given, unless a line says otherwise. "Per video" = 5,500 characters. "Total" = 5.17M characters, with no free tier unless stated.

## 1. ElevenLabs today: plans, credits per character, API vs website, top-ups, rollover, grants, v4 Turbo / Flash

### Takeaway
On the API, ElevenLabs bills a flat dollar rate on every plan: v4, v3 and Multilingual v2 cost $0.08 per 1K characters ($80 per 1M, $0.44 per video, about $414 for the remaining 940 videos). v4 Turbo and Flash cost half that ($40 per 1M, $0.22 per video, about $207). The measured "0.4 credits per character" is the Starter plan's API conversion rate (30k credits = 75k v4 characters), not a separate model price. The top-up price per credit is not published. Top-ups are held as a USD balance and converted at the plan's rate, so the "$2 = 10,000 credits" claim matches the Starter rate, and a $20 top-up that showed only 50,000 credits does not.

### Cited Findings
- API price per 1K characters: v4 $0.08, v4 Turbo $0.04, v3 $0.08, v3 Conversational $0.04, Multilingual v2 $0.08, Flash/Turbo $0.04. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Characters included on the API (v4/v3/Multilingual v2, and Turbo-class): Free 10,000 / 20,000; Starter ($6/mo) 75,000 / 150,000; Creator ($22/mo) 275,000 / 550,000; Pro ($99/mo) 1,238,000 / 2,475,000; Scale ($299/mo) 3,738,000 / 7,475,000; Business ($990/mo) 12,375,000 / 24,750,000; Enterprise custom. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- The API pricing page says the API dollar prices are the same on every plan, while self-serve plans deduct credits at a plan-specific rate. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Plan prices and monthly credits: Free $0 / 10k; Starter $6 ($1 first month, offer "Ends December 29") / 30k; Creator $22 ($11 first month) / 121k; Pro $99 / 600k; Scale $299 / 1.8M; Business $990 / 6M; Enterprise custom. Annual: Starter $60/yr ($5/mo), Creator $220/yr ($18.33/mo), Pro $990/yr ($82.50/mo), Scale $2,990/yr ($249.17/mo), Business $9,900/yr ($825/mo). — [ElevenLabs pricing](https://elevenlabs.io/pricing)
- Annual plans include "two free months" in the annual price, and you cannot switch from annual back to monthly. — [ElevenLabs billing docs](https://elevenlabs.io/docs/overview/administration/billing)
- Credits per character on the main pricing page: on the website every model costs 1 credit per character. On the API, v4, v3 and Multilingual v2 cost 1 credit per character, and Turbo, Flash and v3 Conversational cost 0.5. — [ElevenLabs pricing](https://elevenlabs.io/pricing). This conflicts with the API page: Starter's 30k credits buy 75k v4 API characters, which is 0.4 credits per character and matches the user's measurement. Creator works out to about 0.44, and Pro, Scale and Business to about 0.48. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- PAYG top-ups: "Each plan has its own credit-to-dollar rate." The balance is stored as a dollar value and shown as credits elsewhere. A downgrade can lower the credit count even though the dollar value stays the same. "API usage has lower rates than UI usage." The minimum top-up is $5. Auto top-up defaults to $20 when the balance falls below $10. Top-ups expire 12 months after purchase and are non-refundable. Starter's monthly top-up cap without 2FA is $100. — [ElevenLabs Pay As You Go docs](https://elevenlabs.io/docs/overview/administration/pay-as-you-go)
- The API pricing page says self-serve plans buy PAYG credits "at the plan's rate", but gives no separate top-up price. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Rollover: on paid plans, unused credits roll over for up to two months, up to 2x quota, with the balance capped at 3x. Rollover is lost if you downgrade or cancel. On upgrade, unused quota moves to the new plan. — [ElevenLabs pricing](https://elevenlabs.io/pricing); [ElevenLabs billing docs](https://elevenlabs.io/docs/overview/administration/billing)
- Grants: the Startup Grants Program gives "12 Months free" and "33M Characters", but it is for building real-time conversational AI agents into a new product or startup. No education grant is listed. — [ElevenLabs pricing](https://elevenlabs.io/pricing)
- Models and Norwegian: `eleven_v4` ("most emotive, high quality", 90+ languages incl. Norwegian `no`, 100,000-character limit per request); `eleven_v4_turbo` (90+ languages, ~100 ms median latency, character limit not stated); `eleven_v3` (70+ languages incl. `no`, 5,000-character limit); `eleven_flash_v2_5` (32 languages, Norwegian added, 40,000-character limit, "50% lower price per character"); `eleven_turbo_v2_5` is deprecated and "functionally equivalent" to Flash v2.5; `eleven_multilingual_v2` (29 languages, Norwegian NOT listed, 10,000-character limit, "most stable on long-form"). — [ElevenLabs models docs](https://elevenlabs.io/docs/models)
- v4 and v4 Turbo launched on 2026-09-28. Search-result summaries of the launch coverage give list prices of $80 per 1M (v4) and $40 per 1M (Turbo), with a promo of $22 / $11 that ended 2026-10-12. The same summaries call v4 the long-form quality model and Turbo the real-time agent model, and report the biggest quality gains in Japanese, Brazilian Portuguese, Mandarin and Cantonese, with nothing on Norwegian. I read these as search snippets, not full articles. — [TechCrunch 2026-09-28](https://techcrunch.com/2026/09/28/elevenlabs-new-v4-speech-model-supports-more-expression-control-and-90-languages/); [ElevenLabs v4 blog](https://elevenlabs.io/blog/eleven-v4)
- `POST /v1/text-to-speech/{voice_id}/with-timestamps` returns character-level `alignment` (`characters`, `character_start_times_seconds`, `character_end_times_seconds`) and `normalized_alignment`, with no word level. Any model with `can_do_text_to_speech` is accepted. The default model is `eleven_multilingual_v2`. The docs name no model restrictions. `language_code` enforces language and text normalization, but "is not supported for multilingual_v2 models". `apply_text_normalization` takes `auto`, `on` or `off`. — [ElevenLabs with-timestamps API reference](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps)

### Inferences
- The $0.08 per 1K characters is the real unit price. The plan only sets how much is prepaid. 940 videos on v4 cost about $414 whatever the plan, minus annual savings. One cheap path is one month of Scale ($299, 3.738M v4 characters) plus one month of Pro ($99, 1.238M), which is $398 for 4.98M characters. Pro annual ($990) gives about 14.9M v4 characters a year, far more than needed.
- Top-up arithmetic: at Starter's rate ($6 / 30k credits = $0.0002 per credit), $20 should show 100,000 credits, and "$2 = 10,000" is consistent. A $20 top-up that shows 50,000 credits implies $0.0004 per credit. Possible causes, none confirmed: the display used the website (UI) rate, the Free-plan rate, or a different plan rate. The dollar balance under Subscription > ElevenAPI is the authoritative figure. At API v4 rates, $20 buys 250,000 v4 characters (about 45 videos) if the dollars are charged at $0.08 per 1K.
- Switching to `eleven_v4_turbo` or `eleven_flash_v2_5` halves the cost to about $0.22 per video. Flash v2.5 is documented as Norwegian-capable and generally works with the timestamps endpoint, because the endpoint accepts any TTS-capable model. Do not switch to Multilingual v2: its docs list no Norwegian.
- For decimal commas ("2,5") and Norwegian number words, set `language_code="no"` on v4, v3 or Flash. It is unsupported only on multilingual_v2.

### Gaps
- No official per-credit top-up price for Starter. The 50k-credits-for-$20 discrepancy could not be explained from public docs.
- Whether `eleven_v4_turbo` is served by `/with-timestamps` is not stated. One third-party summary said Turbo is served over WebSocket for agents. Test with one call.
- No Norwegian-specific listening comparison of v4 vs v4 Turbo vs Flash v2.5 was found.
- The `elevenlabs.io/pricing/creative` page (ElevenCreative) returned 404. The separate UI price list was not read.
- The "Extra minute" figures in the pricing table (about $0.17–0.36) were hard to map to plans and are unverified.

## 2. Google Cloud TTS for nb-NO (Chirp 3 HD, WaveNet, Standard, Neural2, Studio, Gemini-TTS)

### Takeaway
Google is the cheapest major cloud for Norwegian. nb-NO has 30 Chirp 3 HD voices ($30 per 1M, $0.165 per video, with 1M free characters a month, about 181 videos), plus Standard and WaveNet F/G ($4 per 1M, $0.022 per video, 4M free a month). There are no nb-NO Neural2 or Studio voices. Chirp 3 HD does not support `<mark>`, so you get no timepoints and need forced alignment. Gemini-TTS supports nb-NO in Preview at about $0.09 per video, also without timestamps.

### Cited Findings
- Prices per 1M characters and monthly free tiers: Standard $4 (4M free); WaveNet $4 (4M free); Neural2 $16 (1M free); Polyglot (Preview) $16 (1M free); Studio $160 (1M free); Chirp 3 HD $30 (1M free); Instant custom voice $60 (no free tier). — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- Billing counts all characters, including spaces and newlines, and all SSML tags except `<mark>`. Multi-byte characters bill as one character each. — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- Gemini-TTS is billed per token with no free tier. 2.5 Flash TTS: $0.50 per 1M text input tokens and $10 per 1M audio output tokens. 2.5 Pro TTS: $1 / $20. 3.1 Flash TTS (Preview): $1 / $20. 3.8 Flash TTS (Preview): $0.50 / $9 until 2026-12-31, then $1 / $18 from 2027-01-01. 3.8 Flash-Lite TTS (Preview): $0.50 / $6 until 2026-12-31, then $1 / $12. Audio runs at 25 tokens per second. — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- nb-NO voices in the voice list: 30 Chirp 3 HD voices (`nb-NO-Chirp3-HD-Achernar`, Achird, Algenib, Algieba, Alnilam, Aoede, Autonoe, Callirrhoe, Charon, Despina, Enceladus, Erinome, Fenrir, Gacrux, Iapetus, Kore, Laomedeia, Leda, Orus, Puck, Pulcherrima, Rasalgethi, Sadachbia, Sadaltager, Schedar, Sulafat, Umbriel, Vindemiatrix, Zephyr, Zubenelgenubi), plus `nb-NO-Standard-F`, `nb-NO-Standard-G`, `nb-NO-Wavenet-F` and `nb-NO-Wavenet-G`. No nb-NO Neural2 or Studio voices appear. — [Google voice list](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types) (I extracted this from the page HTML on 2026-12-23.)
- Chirp 3 HD supports nb-NO (only Punjabi and zh-HK are marked Preview, so nb-NO appears to be GA). SSML works only for synchronous `SynthesizeSpeech`, with a listed set of elements, and "Cloud TTS ignores any elements that aren't on this list". `<mark>` is not on the list. Pause tags work in the `markup` field for nb-NO. Custom pronunciations are not available for nb-NO. Speaking rate is 0.25–4.0. — [Chirp 3 HD docs](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd)
- Release notes say Chirp 3 HD got SSML in November 2025, with phoneme, p, s, sub and say-as only. Studio voices do not support `<mark>`, `<emphasis>`, `<prosody pitch>` or `<lang>`. — [Google TTS release notes](https://docs.cloud.google.com/text-to-speech/docs/release-notes) (via search summary); [Google voice list](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types)
- Gemini-TTS supports nb-NO at **Preview** readiness. Limits on the Cloud TTS API: text ≤4,000 bytes and prompt ≤4,000 bytes (≤8,000 combined). Output is about 655 seconds at most, and longer audio is truncated. The docs mention no timestamps and no SSML; they use bracket tags such as `[short pause]`. 3.8 Flash and Flash-Lite TTS are GA only through the Agent Platform API and Agent Studio, not the Cloud TTS API. — [Gemini-TTS docs](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts)

### Inferences
- Per-video cost: WaveNet or Standard $0.022; Chirp 3 HD $0.165; Gemini 2.5 Flash TTS about $0.09 (a 6-minute video is about 9,000 audio tokens × $10/1M, and text input is negligible); Gemini 3.8 Flash-Lite TTS about $0.054 until 2026-12-31, then about $0.108.
- Free tiers are per month and per voice type. If production is spread at ≤181 videos a month, Chirp 3 HD costs $0. Rendering all 940 in one month costs about (5.17M − 1M) × $30/1M ≈ $125.
- Timestamps: Chirp 3 HD and Gemini-TTS have none. Standard and WaveNet are the nb-NO voices where SSML `<mark>` timepoints (v1beta1 `enable_time_pointing`) should work. I did not confirm that on a timepoints doc page in this session. Even so, `<mark>` gives timings only where you place marks, not per character, so the animation-timing code would need adapting.
- Gemini-TTS's 4,000-byte text limit means a 5,500-character Norwegian script (æ, ø, å are 2 bytes in UTF-8) must be split into 2–3 requests, and voice consistency across chunks must be checked.

### Gaps
- I found no explicit Google doc stating `<mark>` and timepoint support per voice family. Verify on the "timepoints" or SSML reference page before relying on WaveNet marks.
- No Norwegian quality evaluation of Chirp 3 HD or Gemini-TTS was found.
- No long-audio (batch) synthesis details for Chirp 3 HD.

## 3. Azure AI Speech nb-NO (Pernille, Finn, Iselin, MAI-Voice-2.1 HD, Dragon)

### Takeaway
Azure standard neural nb-NO voices (Pernille, Finn, Iselin) cost $15 per 1M ($0.0825 per video, about $78 total), with 0.5M free characters a month. They support full SSML, word-boundary events and batch synthesis, the most complete timestamp story among the cheap options. New nb-NO HD voices exist: MAI-Voice-2.1 "Grant" (male, `educational` style) and "Harper" (female, `narrator` and `audiobook` styles). The general Neural HD meter is $22 per 1M ($0.121 per video), but MAI-Voice pricing and word-boundary support are not confirmed.

### Cited Findings
- Retail price API (West Europe and East US, consumption): "S1 Neural Text To Speech Characters" $15 per 1M (effective 2024-02-01); "Neural HD Text to Speech Characters" $22 per 1M (effective 2026-03-01); "S1 Neural Long Audio Characters" $100 per 1M (legacy long-audio API); "CNV Neural HD Synthesis" (custom voice HD) $48 per 1M; "Text to Speech - Personal Voice" $24 per 1M. Commitment tiers start at 80M characters for $960 a month. — [Azure Retail Prices API](https://prices.azure.com/api/retail/prices) (queried 2026-12-23)
- The public pricing page shows the structure but renders amounts as "$-". Free tier F0 is "0.5 million characters free per month" for neural voices. Rows: "Neural/Neural HD Flash (real-time and batch)", "Neural HD (real-time, partner voices, and batch)", and a separate "MAI-Voice" row. — [Azure Speech pricing](https://azure.microsoft.com/en-us/pricing/details/speech/)
- nb-NO voices: Standard `nb-NO-PernilleNeural` (F), `nb-NO-FinnNeural` (M), `nb-NO-IselinNeural` (F); Neural HD `nb-NO-Grant:MAI-Voice-2.1` (M, style `educational`) and `nb-NO-Grant:MAI-Voice-2.1-Flash`; Neural HD `nb-NO-Harper:MAI-Voice-2.1` (F, styles agent, audiobook, customer_call_center, narrator) and `nb-NO-Harper:MAI-Voice-2.1-Flash`; Multilingual `nb-NO-Iselin:DragonLatestNeural` and `nb-NO-Pernille:DragonLatestNeural`. — [Azure language support (TTS tab)](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts) (extracted from HTML on 2026-12-23)
- HD voices doc (updated 2026-12-16): Azure Speech HD voices are "Real-time only" (no batch). Non-HD voices support real-time and batch with the full SSML set. DragonHD does not support `<bookmark>`, `<prosody>`, `<emphasis>` or `<math>`. It supports `<phoneme>`, `<lexicon>` (alias only), `<say-as>`, `<sub>` and `<break>`. Word-boundary events are documented for Dragon HD Omni (Text, AudioOffset, TextOffset). `enhancePronunciation=true` is available for NeuralHD voices. The doc does not mention MAI-Voice. — [Azure HD voices](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/high-definition-voices)

### Inferences
- Per video: standard neural $0.0825; Neural HD $0.121 if MAI-Voice-2.1 bills on the $22 "Neural HD" meter. The Flash variants likely bill at the $15 "Neural/Neural HD Flash" row. Both points are my reading of the pricing-page row labels and are not confirmed.
- Free tier: 0.5M characters a month covers about 90 videos a month on standard neural.
- Pernille, Finn and Iselin support the Speech SDK `synthesis_word_boundary` events and batch synthesis with word boundaries. These are standard Azure features for non-HD neural voices, so the timing data comes from the API without alignment. I did not open the batch-synthesis doc this session to confirm the `wordBoundaryEnabled` property name.
- Grant's `educational` style is the one Norwegian voice found that is explicitly styled for teaching. It is worth a listening test. If MAI-Voice has no word boundaries, add forced alignment.
- Avoid the legacy Long Audio API ($100 per 1M). Batch synthesis bills at the standard rows.

### Gaps
- The MAI-Voice-2.1 price is unconfirmed: the public page hides amounts and the retail API showed no MAI-specific meter.
- Word-boundary and batch support for MAI-Voice-2.1 voices is not documented in the HD page.
- Whether `<math>` (MathML) works for nb-NO on standard voices was not checked.

## 4. OpenAI TTS (gpt-4o-mini-tts, tts-1, tts-1-hd, successors)

### Takeaway
Not viable. `/v1/audio/speech` models (tts-1, tts-1-hd, gpt-4o-mini-tts) shut down on 2027-01-06, two weeks from now. The replacement, `gpt-realtime-2.1-mini`, works only through the Realtime API. There are no timestamps, voices are English-optimized, and you must disclose AI voices to listeners.

### Cited Findings
- Prices: gpt-4o-mini-tts costs $0.60 per 1M text input tokens and $12 per 1M audio output tokens. tts-1 costs $15 per 1M characters; tts-1-hd costs $30 per 1M characters. gpt-realtime-2.1-mini costs $0.60 per 1M text input tokens and $20 per 1M audio output tokens. No per-minute estimate is listed. — [OpenAI pricing](https://developers.openai.com/api/docs/pricing)
- tts-1, tts-1-hd and gpt-4o-mini-tts are deprecated and shut down on January 6, 2027. The recommended replacement is `gpt-realtime-2.1-mini` via the Realtime API, which "isn't a supported model for `/v1/audio/speech`". — [OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech); [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)
- Norwegian is a supported language. Voices are "optimized for English" but the model "performs well" in the listed languages. The guide mentions no timestamps. Usage policies require "a clear disclosure to end users that the TTS voice they are hearing is AI-generated and not a human voice." — [OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech)
- Developer forum posts report instruction-following and truncation complaints on the gpt-4o-mini-tts-2025-12-15 snapshot. These are anecdotal. — [OpenAI community](https://community.openai.com/t/just-informed-that-gpt-4o-mini-tts-is-about-to-be-deprecated/1361190) (via search summary)

### Inferences
- tts-1 would be $0.0825 per video, and tts-1-hd $0.165, but neither will exist after 2027-01-06. Building on the Realtime API for batch narration is extra work with no timestamp benefit.
- The disclosure rule means an on-screen or description line would be needed on YouTube if OpenAI were used.

### Gaps
- No Norwegian quality reports for OpenAI voices were found.

## 5. Other hosted options (Cartesia, Amazon Polly, PlayHT, Speechify, Murf, WellSaid, Hume, Narakeet)

### Takeaway
Cartesia Sonic-3.6 supports Norwegian and gives word and phoneme timestamps at $37–50 per 1M (about $0.21–0.28 per video), not much cheaper than ElevenLabs v4 Turbo. Amazon Polly has one older neural nb-NO voice (Ida, $16 per 1M) with speech marks. PlayHT is shut down. Speechify claims $6–10 per 1M, but Norwegian support is unconfirmed. Murf, WellSaid and Narakeet were not researched.

### Cited Findings
- Cartesia plans: Free $0 / 20K credits (no commercial use: "Commercial use needs a paid plan, from $5 a month"); Pro $5 / 100K; Startup $49 / 1.25M; Scale $299 / 8M; Enterprise custom. Sonic-3.6 costs 1 credit per character. Overage per 1M credits: Pro $65, Startup $45, Scale $38. Overages are off by default, and requests are blocked once credits run out. — [Cartesia pricing](https://cartesia.ai/pricing)
- Sonic 3.6 supports 44 languages, including "Norwegian (`no`)". — [Cartesia models docs](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest)
- The Cartesia WebSocket TTS API has `add_timestamps` ("word-level timestamps") and `add_phoneme_timestamps`. No language restriction or maximum transcript length is stated. — [Cartesia WebSocket API](https://docs.cartesia.ai/api-reference/tts/websocket)
- Amazon Polly nb-NO voices: Liv (female, Standard only) and Ida (female, Neural only). There are no Generative or Long-Form Norwegian voices. — [Polly available voices](https://docs.aws.amazon.com/polly/latest/dg/available-voices.html)
- Polly prices per 1M characters: Standard $4 (5M free a month); Neural $16 (1M free a month for the first 12 months); Long-Form $100; Generative $30. Speech Marks requests are billed for Standard, Neural and Long-Form. — [Polly pricing](https://aws.amazon.com/polly/pricing/)
- PlayHT: Meta acquired the PlayAI team in July 2025. The public API went dark around 2025-07-26 and the service closed on 2025-12-31, with no migration path. These sources are secondary or marketing pages. — [Murf transition guide](https://murf.ai/blog/play-ai-transition-guide); [texttolab](https://texttolab.com/blog/play-ht-shutdown-alternatives); [stork.ai](https://www.stork.ai/blog/playht-alternatives-2026)
- A 2026 alternatives article is titled "PlayHT, LMNT and Hume TTS Have Shut Down". This is unverified, and I found no primary Hume source. — [stork.ai](https://www.stork.ai/blog/playht-alternatives-2026.md)
- Speechify API: its own blog claims Simba 3.2 at about $6–10 per 1M characters. A third party lists $10 (Starter), $8 (Pro) and $6 (Scale) per 1M, with conflicting free-tier figures (500K vs 50K). It claims "50+ languages", but Norwegian is not confirmed. — [Speechify blog](https://speechify.com/blog/evaluating-cost-text-to-speech-apis/); [CostBench](https://costbench.com/software/voice-apis/speechify-api/)

### Inferences
- Cartesia per video: $0.275 (Pro list) down to about $0.206 (Scale), so roughly $190–260 for 940 videos. It is a timestamp-native alternative to ElevenLabs, but only about 10–50% cheaper than v4 Turbo or Flash.
- Polly Ida per video: $0.088. Polly speech marks (word and SSML marks) give timings directly. Ida is an older neural voice, which is likely a step down in naturalness from ElevenLabs. No listening test supports this.

### Gaps
- Cartesia rates for other Sonic models were not listed, and I found no Norwegian quality reports.
- Not researched for lack of budget: Murf, WellSaid (historically English-focused), Narakeet and Hume (status unclear).
- Speechify's Norwegian support and timestamp support are unknown.

## 6. Open-source models runnable locally on a Mac, and forced alignment

### Takeaway
Free local options with commercial-friendly licences exist for Norwegian: Piper `no_NO-talesyntese-medium` (CC0 data), the new CC0 Piper voice `rasmusjs/nb_NO-vox-medium` (derived from an NB AI-Lab checkpoint, 2026-11-07), and Chatterbox Multilingual (MIT, lists Norwegian). They are likely below ElevenLabs quality, and none gives timestamps out of the box, so add forced alignment. NB AI-Lab's own TTS repos are not publicly accessible. Several F5-TTS Norwegian derivatives carry non-commercial or unclear licences.

### Cited Findings
- Piper voices index lists `no_NO-talesyntese-medium` and `no_NO-nvcc-medium`. The talesyntese model card: 1 speaker, medium quality, 22,050 Hz, dataset from Språkbanken (nb.no) under **CC0**, fine-tuned from a CC0 Flemish base, "Requires Piper 1.5 or higher". — [Piper voices.json](https://huggingface.co/rhasspy/piper-voices/raw/main/voices.json); [talesyntese MODEL_CARD](https://huggingface.co/rhasspy/piper-voices/blob/main/no/no_NO/talesyntese/medium/MODEL_CARD)
- `rasmusjs/nb_NO-vox-medium` was created 2026-11-07, is licensed **cc0-1.0**, and has base model `NbAiLab/nb-tts-norwegian-piper-trimmed`. — [Hugging Face API / model page](https://huggingface.co/rasmusjs/nb_NO-vox-medium)
- `NbAiLab/nb-tts-norwegian-voices` is described in search snippets as a two-voice Norwegian MOSS-TTS-Local fine-tune. The page and the Hugging Face API returned 401 on 2026-12-23 (private or gated), so the licence is unknown. The only public NbAiLab repo matching "tts" is `NbAiLab/salmon-f5-tts-north-sami` (North Sámi, cc-by-nc-4.0). — [NbAiLab nb-tts-norwegian-voices](https://huggingface.co/NbAiLab/nb-tts-norwegian-voices); [NbAiLab salmon F5](https://huggingface.co/NbAiLab/salmon-f5-tts-north-sami)
- `akhbar/F5_Norwegian` (2024-12-16) is tagged afl-3.0 and fine-tuned from SWivid/F5-TTS. — [Hugging Face](https://huggingface.co/akhbar/F5_Norwegian)
- Chatterbox Multilingual (Resemble AI) lists Norwegian (`no`) and is licensed MIT (0.5B Llama backbone). v3 claims 25 languages with embedded watermarking. Norwegian sits in a middle band of about 1–5% CER and is not one of the tuned "Language Pack" fine-tunes. NVIDIA's hosted build is under the NVIDIA Open Model Agreement. — [Chatterbox HF README](https://huggingface.co/ResembleAI/chatterbox/blob/main/README.md); [Resemble Chatterbox Multilingual v3](https://www.resemble.ai/resources/chatterbox-multilingual-v3-tts-with-embedded-watermarking-for-25-languages); [NVIDIA model card](https://build.nvidia.com/resembleai/chatterbox-multilingual-tts/modelcard)
- NB-Whisper (NB AI-Lab ASR) is Apache 2.0. — [NbAiLabBeta/nb-whisper-large](https://huggingface.co/NbAiLabBeta/nb-whisper-large)
- A community `cosy-norwegian` (CosyVoice fine-tune) and `trymtv/speecht5_tts_nps` (SpeechT5 on NPSC) exist. Their licences and quality were not checked. — [AlexKjes/cosy-norwegian](https://huggingface.co/AlexKjes/cosy-norwegian); [trymtv/speecht5_tts_nps](https://huggingface.co/trymtv/speecht5_tts_nps)

### Inferences
- Piper (VITS) runs in real time on a Mac CPU and its voices here are CC0, but it will sound flatter than ElevenLabs v4. It suits drafts or a fallback.
- Chatterbox Multilingual (MIT) is the most promising open model that names Norwegian. Its 1–5% CER band suggests some mispronunciations on math terms. Its watermark is inaudible by design, but check whether that matters.
- The F5-TTS base checkpoints are, to my knowledge, CC-BY-NC because of their training data. The afl-3.0 tag on `akhbar/F5_Norwegian` may therefore not clear commercial use. Treat it as non-commercial until verified. Kokoro (no Norwegian) and Coqui XTTS-v2 (no Norwegian, non-commercial CPML) are not usable. Both points are from background knowledge, not checked this session.
- Forced alignment for providers without timestamps: the script text is known, so align it to the audio. Options: Whisper or NB-Whisper word timestamps (Apache 2.0), WhisperX or a CTC forced aligner with a Norwegian wav2vec2 model, aeneas, or MFA. This yields word-level, not character-level, timings. The current character-timestamp animation code would need a word-to-character interpolation step.

### Gaps
- No MOS or listening comparison of Norwegian open models vs commercial APIs was found.
- The NB AI-Lab TTS licence and quality are unknown (repo gated).
- Piper engine licence (the piper1 rewrite is GPL-3.0, from memory) is not verified. Audio output is generally not covered by the engine licence.

## 7. Commercial-use terms for monetised YouTube videos

### Takeaway
Paid ElevenLabs (Starter and up) and paid Cartesia plans include commercial rights. Their free tiers do not. OpenAI requires AI-voice disclosure. YouTube allows AI narration but demonetises "inauthentic" (generic or repetitive, mass-produced) content, and it can do so channel-wide. That is a real risk for 940 templated videos, whichever TTS is used.

### Cited Findings
- ElevenLabs: "Commercial License" is listed from Starter upward. Free does not include it. — [ElevenLabs pricing](https://elevenlabs.io/pricing)
- Cartesia: "Commercial use needs a paid plan, from $5 a month." — [Cartesia pricing](https://cartesia.ai/pricing)
- OpenAI: you must disclose to end users that the TTS voice is AI-generated. — [OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech)
- Open models: Piper talesyntese data is CC0. `rasmusjs/nb_NO-vox-medium` is CC0-1.0. Chatterbox is MIT. — see section 6 sources.
- YouTube Partner Program "inauthentic content": three non-monetisable categories, (1) generic or repetitive content, (2) unsatisfying or off-putting content, and (3) AI personas on sensitive topics. AI use alone does not disqualify a channel. "If you have videos that violate our guidelines, or if we cannot clearly tell that you made the content, monetization may be removed from your entire channel." This was clarified in July 2026; the rule was renamed from "repetitious" in July 2025. — [YouTube monetization policies](https://support.google.com/youtube/answer/1311392); [TechCrunch 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/); [Tubefilter 2026-07-13](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)

### Inferences
- The TTS vendor choice matters less for monetisation than how varied the videos are. Hundreds of videos with the same template and voice risk the "generic or repetitive" label. Distinct worked examples and original Manim visuals per topic help.
- Google Cloud, Azure and Polly generally let customers use synthesized audio commercially under their standard service terms. I did not open those terms this session.

### Gaps
- Google Cloud TTS, Azure Speech and Amazon Polly service terms on redistributing output were not read.
- I did not check whether YouTube's altered or synthetic content disclosure applies to AI narration that does not imitate a real person.

## 8. Published Norwegian TTS quality comparisons and user reports

### Takeaway
I found no independent Norwegian side-by-side benchmark. The only Norwegian-specific claims are vendor or affiliate content. A blind listening test of 2–3 candidates on one real script (with "x i andre", "kvadratroten av", "f derivert av x" and decimal commas) is the only reliable way to decide.

### Cited Findings
- A Norwegian agency blog says ElevenLabs Norwegian has natural stress, rhythm and pronunciation for most sentences. It is promotional content. — [smartbyra.no](https://smartbyra.no/ai-verktoy/beste-ai-verktoy-for-lyd-og-podkast/fungerer-elevenlabs-med-norsk-tekst)
- A Norwegian developer article ranks ElevenLabs the most expensive ($50–100 per 1M) and Google and Polly cheapest (about $4 per 1M). It has no listening test. — [techsy.io](https://techsy.io/no/blogg/beste-tekst-til-tale-apier-utviklere)
- G2 reviewers praise Azure's audio quality and ElevenLabs' voice variety. This is generic and not Norwegian-specific. — [G2 comparison](https://www.g2.com/compare/azure-text-to-speech-api-vs-elevenlabsio)
- Chatterbox's own CER banding puts Norwegian at about 1–5% CER. — [Resemble Chatterbox v3](https://www.resemble.ai/resources/chatterbox-multilingual-v3-tts-with-embedded-watermarking-for-25-languages)

### Inferences
- Shortlist to test on one script, ordered by cost: Azure `nb-NO-FinnNeural` / `PernilleNeural` ($0.08 per video, word boundaries built in); Azure `nb-NO-Grant:MAI-Voice-2.1` with the educational style (about $0.12, timestamps unclear); Google `nb-NO-Chirp3-HD-*` ($0.165, likely free under 1M characters a month, needs alignment); ElevenLabs `eleven_flash_v2_5` or `eleven_v4_turbo` with Dennis ($0.22, drop-in with the existing `with-timestamps` code); and v4 as the baseline ($0.44).

### Gaps
- No Reddit, Hacker News or r/norge threads comparing Norwegian TTS voices surfaced in searches.

## 9. Cost comparison summary (per 1M characters, per 5,500-character video, and 940 videos)

### Takeaway
Cheapest options that still have timestamps are Azure standard neural ($0.08 per video) and Google WaveNet with marks ($0.02, older voices). The cheapest high-quality drop-in is ElevenLabs Flash v2.5 or v4 Turbo ($0.22 per video, same code path). Google Chirp 3 HD can be nearly free if spread over months, but it needs forced alignment.

### Cited Findings
All rows use the sources cited in sections 1–6, read on 2026-12-23. "Total" = 5.17M characters at list price with no free tier.

| Option | $/1M chars | $/video | Total for 940 | Free tier | nb-NO | Timestamps |
|---|---|---|---|---|---|---|
| ElevenLabs v4 / v3 (API) | 80 | 0.44 | ~414 | Free plan 10k chars (no commercial use) | Yes | Character-level (`with-timestamps`) |
| ElevenLabs v4 Turbo / Flash v2.5 (API) | 40 | 0.22 | ~207 | same | Yes | Character-level (Flash: endpoint accepts any TTS model; v4 Turbo unverified) |
| Cartesia Sonic-3.6 | 37.4–65 | 0.21–0.36 | ~193–336 | 20k credits (no commercial use) | Yes (`no`) | Word + phoneme |
| Google Chirp 3 HD | 30 | 0.165 | ~155 (≈0 if ≤1M chars a month) | 1M chars a month | Yes, 30 voices | None (no `<mark>`) |
| Azure Neural HD (MAI-Voice-2.1 Grant/Harper) | 22 (unconfirmed for MAI) | 0.121 | ~114 | 0.5M a month (F0, neural) | Yes | Unclear (HD: no `<bookmark>`) |
| Gemini 2.5 Flash TTS (Google) | token-priced | ~0.09 | ~85 | None | Preview | None |
| Amazon Polly Ida (neural) | 16 | 0.088 | ~83 | 1M a month, first 12 months | 1 voice | Speech marks |
| Azure Neural (Pernille/Finn/Iselin) | 15 | 0.0825 | ~78 | 0.5M a month | Yes, 3 voices | Word boundary |
| OpenAI tts-1 / tts-1-hd | 15 / 30 | 0.08 / 0.165 | — | — | Yes | None; retiring 2027-01-06 |
| Google WaveNet / Standard nb-NO | 4 | 0.022 | ~21 (≈0 under 4M a month) | 4M a month | F, G | SSML `<mark>` (unverified) |
| Polly Liv (standard) | 4 | 0.022 | ~21 | 5M a month | 1 voice | Speech marks |
| Local Piper / Chatterbox | 0 | 0 | 0 | — | Yes | None (forced alignment) |

### Inferences
- Moving from v4 to Flash v2.5 or v4 Turbo saves about $207 with no code change except `model_id`. Moving to Azure standard neural saves about $336 but needs a provider adapter and a listening test. Google Chirp 3 HD could cost about $0 over 5–6 months but needs forced alignment.
- On ElevenLabs, buying a larger plan does not lower the API unit price. Only annual billing does, through two free months, which is about a 17% saving.

### Gaps
- None of the per-video figures has been checked against a real invoice, except the user's own ElevenLabs measurement.
