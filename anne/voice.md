# Anne Voice

Voice chosen by Bang 2026-12-27: jellybean kawaii, pitch-raised version rejected.
Direction: soft calm kawaii anime girl voice, gentle and airy close-mic delivery with a soft smile at the end.
Episodes: ep01 ngopi, ep02 jalur, ep03 macet, siang libur skripsi.
Audio files live in outputs, ignored from Git. Regenerate from line text, do not commit heavy media.

LOCKED 2026-12-27 by Bang: jellybean kawaii voice is Anne voice. Do not change, do not pitch-raise. Only change if Bang explicitly says.

## Sundanese TTS voice

Added by Bang 2026-12-29: use `su-ID-TutiNeural` (Microsoft Edge TTS, Sundanese female) when Anne speaks Sundanese.
Indonesian main voice stays locked jellybean kawaii. TutiNeural is only for Sundanese lines, for example sampurasun wargi Bogor, hatur nuhun, mangga, punten, wilujeng.
Example: `edge-tts --voice su-ID-TutiNeural --text "Sampurasun wargi Bogor" --write-media anne_sunda.mp3`

## Edge TTS voices by language

Set by Bang 2026-12-29:
- Indonesian: `id-ID-GadisNeural`
- Sundanese: `su-ID-TutiNeural`
- Dutch: `nl-NL-FennaNeural`
- English: `en-US-AvaMultilingualNeural`

Main locked Anne voice stays jellybean kawaii. These Edge TTS voices are the local fallback by language.
