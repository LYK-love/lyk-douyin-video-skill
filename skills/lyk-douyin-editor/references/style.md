# Personal style contract

## Established preferences

- Chinese speech-led Douyin videos, usually a single speaker and an existing vertical recording.
- Independently understand the recording; no script handoff required.
- Keep complete statements and intentional emphasis. Prefer later coherent retakes, but never mechanically discard an earlier necessary setup.
- Natural color and visible skin texture. No added beauty treatment. Avoid a pale, overexposed face after HDR conversion.
- Large burned-in captions are part of the delivered MP4. Retain SRT/ASS as editable sidecars as well.
- Original speed, natural voice, no unsolicited music, elaborate intro, title cards or unrelated B-roll. Add relevant diagrams, cover/title or an editable editor project when the user requests them or includes them in the task scope.
- Compact uploads are acceptable. Keep 1080×1920 when useful; 720×1280 is an accepted compressed delivery, not a mandatory downgrade. Preserve frame rate unless there is a concrete reason to convert it.
- Keep the raw video. Revision requests change the requested dimension, not the approved speech edit.

## Caption starting points

| Property | 720×1280 | 1080×1920 |
| --- | --- | --- |
| Main type size | 50–58 px | 76–88 px |
| Outline | 3–3.5 px | 4.5–5.25 px |
| Typeface | Available bold Chinese sans serif | Same |
| Text | White, subtle dark shadow | Same |
| Layout | Prefer one short semantic line; two lines maximum | Same |

Font metrics differ: these are starting values, not a guarantee. Do not bundle proprietary system fonts. Noto Sans SC is a portable choice when available; an installed Heiti/PingFang-style font is a possible local substitute.

Plan roughly 10–13 Chinese characters per line, then measure and render. Keep names, negation and numbers with their units together. English book titles remain correctly capitalized; do not apply Koki's English all-caps word-flash preset to mixed Chinese narration.

At 720×1280, a bottom margin around 180–210 px and left/right margins around 55/75 px are useful initial values. Adjust to the actual face and composition. Do not promise universal platform-safe coordinates: interface overlays vary. Inspect a phone-sized preview, including mouth position, longest text and both lines.

Prefer splitting a long sentence into successive short phrases using genuine word timestamps. Do not assign equal durations by character count. Where reliable word timing is absent, retain the existing cue timing with explicit two-line layout rather than inventing synchronization.

## Lessons from the initial session

1. Small captions and an external SRT failed the intended short-video delivery. Burn large captions by default for this style.
2. An HLG-to-SDR transform with `npl=100` and Mobius made the tested face too bright. A candidate using `npl=203` looked more restrained. This is evidence for that recording, **not a universal HDR preset**.
3. Increasing ASS font size did not make Chinese wrap reliably; a long line clipped at both edges. Add explicit semantic breaks and inspect the render.
4. A successful encode, correct color tags and a passing SRT parser are insufficient for visual quality. Compare representative source-aware and finished frames before delivery.
5. Transcription access and filesystem access are separate. Inspect local models, tool functionality and actual errors before asking the user to reconfigure anything.
