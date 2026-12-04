# Production workflow

## Inspect and transcribe

Read any workspace instructions. Inventory only relevant media and tools. With `ffprobe`, check duration, frame rate, encoded dimensions, display rotation, audio, transfer, primaries and Dolby Vision side data. A 1920×1080 encoded stream with rotation can be a portrait recording.

Check the selected FFmpeg binary actually runs; inspect its filters for `zscale`, `tonemap`, `ass` or `subtitles` as needed. Check transcription functionality separately. If a plugin cannot perform the required operation, explain the concrete limitation and use an already authorized route. Do not bypass a sandbox or install an application without required approval.

Extract 16 kHz mono audio for ASR when needed, keeping raw video local unless a service upload is authorized. Preserve raw transcript and word timestamps. Use an available suitable local model; a particular machine or server name is not required. A failed optional model download should not block useful work indefinitely: stop the stalled attempt and continue with available evidence or state the specific missing capability.

For unclear words, review the audio if supported, inspect relevant user material, then make one targeted independent recognition pass. Do not endlessly repeat a low-quality recognizer or claim to have listened based solely on its output. If a consequential word remains uncertain, ask only for that word while continuing independent work. Keep it out of a purportedly final verified burned caption until resolved.

## Edit and preserve timing

Write keep intervals in source coordinates before rendering. Record frame rate as a rational value for noninteger rates. Use half-open intervals `[start, end)` and apply identical cuts to video and audio. Handle variable-frame-rate sources explicitly; do not assume every phone clip is exactly 30 fps.

Use silence detection only as a proposal mechanism. As a starting point, consider compressing clearly excessive pauses to about 0.25–0.35 seconds, preserving longer rhetorical beats and margin around quiet syllables. Do not mechanically cut every pause exceeding a tiny threshold. Review both sides of every semantic deletion.

For exact non-keyframe cuts, decode and re-encode; stream copy is not frame-accurate. Remap subtitle intervals through the same keep ranges and review boundary cues manually. Caption timing may start before a detected word; avoid deleting quiet speech based only on a noise threshold.

Preserve approved cuts and subtitle timing on later color or typography revisions. Keep an edit-decision file and regeneration script, or the editor project, so changes are reproducible. Do not call a set of scripts a native editor project.

## Color and encoding

For ordinary SDR, preserve its intended appearance instead of applying an HDR transform. For HDR, identify the transfer first and test candidate conversions. With a compatible FFmpeg build, a **candidate HLG** chain can be:

```text
zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,
tonemap=tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,
format=yuv420p
```

The chain assumes valid input metadata and is not a complete Dolby Vision reference renderer. Compare candidate settings, including brighter and darker facial moments, against a source-aware display. Raw HDR code values saved as an unconverted JPEG are not an accurate SDR reference. If a source-aware comparison is unavailable, disclose that constraint rather than claiming an exact appearance match.

Render the final cut, selected color transform and captions in one pass from the source when practical. Re-encoding an already bright SDR version and lowering its brightness does not recover the lost mapping. For typography-only changes, a high-quality intermediate can be used with an acknowledged extra encode.

H.264, `yuv420p`, AAC and `+faststart` are a practical MP4 starting point. For corrected SDR, tag BT.709 accurately and remove stale HDR/rotation metadata. Start around CRF 22–24, inspect results and adjust; output size depends on motion and noise. Do not force a particular size by destroying detail. Preserve usable audio or use a suitable AAC bitrate. Gentle seam fades may help clicks; noise reduction should address actual noise and preserve natural speech.

## Captions and verification

Use `scripts/captions.py` for strict SRT validation and ASS generation from already reviewed captions. It preserves timing and explicit newlines; it does not transcribe, infer semantic boundaries or verify word accuracy. A width estimate rejects obvious overflow, but does not replace font-metric/render inspection. Use real word timing to split long cues or author explicit line breaks.

Before delivery:

- Confirm SRT cue IDs, positive durations, chronological non-overlap and end within media duration.
- Verify final orientation, expected frame count for the selected timeline, frame rate, stream types and duration; explain codec priming or frame-boundary tolerances when relevant.
- Decode the whole MP4 to detect corruption. Check audio continuity and seams when listening tools are available; never mislabel decoding as listening.
- Inspect composed frames at the opening, longest caption, mixed-language terms, bright/dark facial moments, cut boundaries and ending. Check clipping, font fallback, readability, mouth overlap and skin appearance.
- Keep original media and review artifacts local. Share one clearly named current MP4 plus optional editable sidecars; do not upload source media or private data when publishing the skill.
