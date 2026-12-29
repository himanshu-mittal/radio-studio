# Narration and listening test

The café sample contains a conversational aside, a brief chuckle, breaths, a shift to concise numerical statements, and sparse sound punctuation. The pickle sample moves faster, shifts from a customer objection into explanation and slows to enumerate material details. Neither clip establishes whether the voice is human or synthetic. Never clone a reference voice as part of this workflow.

On 16 kHz mono audio, group 10 ms windows below RMS 0.009 and keep interior gaps of 180–800 ms. Median gaps were 340 ms for the café excerpt (15 gaps), 230 ms for pickles (15) and 370 ms for the old 23-clip kirana edit (27). These are different passages. Browser stalls, effects, compression and thresholds confound the comparison. Do not hard-code a pause or conclude speed caused the difference.

## Original audition

“दोपहर के एक बजे। मीना की दुकान पर बीस लोग आए। बिल बने सिर्फ़ बारह। बाकी आठ? वो घड़ी देखते रहे और फिर चले गए। अब बताइए, मीना को दाम घटाने चाहिए या इंतज़ार?”

Direct a natural Hindi speaker to ask one shopkeeper the question. Underplay the setup. Land बारह quietly, pause on आठ, sound curious at the end. Keep it one continuous read. Record a human phone read in a quiet soft room as a control if available. For long scripts use connected thought groups with consistent voice, mic and emotional continuity. Test numbers in words, Hindi and English transitions, the merchant’s name and final consonants. Never accelerate every line separately. Use one quiet cue at a reveal if helpful. Leave clean speech as the default.

## Candidate shortlist

- [Gemini Flash TTS](https://ai.google.dev/gemini-api/docs/speech-generation). Official speech guide lists Hindi and natural-language delivery direction. First test for connected storytelling.
- [Eleven v3](https://elevenlabs.io/docs/overview/models). Available as a model choice through the Runway speech connector. Test expressive contrast against a restrained second take. Check the actual Hindi voice and credit quote first.
- [Sarvam Bulbul](https://docs.sarvam.ai/api-reference-docs/text-to-speech/convert). Candidate for Hindi pronunciation and code switching. Verify current access and model version before use. Vendor pages for Sarvam and ElevenLabs were inaccessible during this study.
- Sound with an authorized original Hindi voice is another in-workspace option. Kokoro is the existing offline timing baseline. [OpenAI speech guide](https://developers.openai.com/api/docs/guides/text-to-speech/) flags older speech endpoints for deprecation. Check lifecycle before building a dependency.

These are candidates. See the pilot report for OpenAI tests. Render the same passage with matched loudness and no effects. Score blind on natural Hindi 35%, emotional transitions 25%, intelligible prices and English insertions 20%, continuity 10%, listener preference 10%. Reject number errors, missing syllables and obvious speaker shifts regardless of score. Re-test two finalists on another story before making a default.

[YouTube Shorts guidance](https://support.google.com/youtube/answer/15424877?hl=en)

## OpenAI audition runner

Use Node 20+ with the Radio Studio dependencies installed and Python 3. For a standalone copy install ws@8.23.4 in the skill directory. Run from the plugin root or the standalone skill directory.

- macOS: `/opt/homebrew/bin/with-openai-key python3 narration_test.py --check`. The helper owns the Keychain service and account. The launcher can also invoke that helper once if the environment variable is absent on macOS.
- Cloud: provision OPENAI_API_KEY as a runtime secret and run `python3 narration_test.py --check`. No Mac access is required or attempted on Linux.
- Never print the credential, save it in files, or pass its value as a command argument. The check verifies presence and offline dependencies, not API access.
- To generate the audition remove --check. The pilot candidate uses gpt-4o-mini-tts with cedar. Use --voice marin for a comparison and --out for a new file. Optional --mode realtime runs an experiment only. Each generation consumes API quota. No automatic network retry, microphone input or publishing.
