---
name: lyk-douyin-editor
description: "Edit Chinese talking-head recordings into natural-looking Douyin videos without requiring a supplied transcript. Understand retakes, preserve complete ideas, correct HDR color, burn large readable captions, and export a compact MP4. Use for this creator's recurring Douyin style and revisions to those edits."
---

# LYK Douyin Editor

Use the user's language in conversation. This skill captures a personal talking-head style, informed by Koki's workflow and an actual editing/revision session. Read [the style contract](references/style.md) before editing, and [the production workflow](references/production.md) for execution and validation. Current explicit instructions override these defaults.

## Deliverable and route

- For an end-to-end editing request, deliver a playable MP4 with **burned-in large captions**, plus the editable subtitle and cut-decision files. An external SRT alone is not the finished product. A subtitle-only request does not authorize a video render.
- Preserve original footage and approved edit decisions. Make revisions in a new version; do not silently overwrite the source or discard approved subtitles.
- The user need not supply a transcript. Inspect current tools and transcribe the footage. Prefer a working selected editor; local FFmpeg is an established route for file-based work. Do not impose ChatCut, a remote GPU server, or a new editor on an existing workflow.
- Check actual executable and media access before declaring a permission blocker. A remembered server alias is not a dependency. A plugin's project-management tools do not prove transcription or export tools are available.
- Use current authorization for reversible work without repeated approvals. Installing this skill does not authorize account connections, media publication, paid generation, or credential changes.

## Editorial decisions

Understand the full recording before cutting. Keep the most complete, fluent version of each idea; the latest coherent take is usually the intended one. Preserve necessary context from earlier attempts. Remove abandoned starts, obvious retries and duplicate attempts, not meaningful emphasis or rhetorical progression.

Keep the creator's argument, tone, natural breathing and original speed. Do not manufacture a new sentence by joining unrelated fragments, force a preset duration, or silently add 1.1× speed. Pause detection proposes candidate edits; inspect syllable boundaries and nearby words before accepting them.

## Visual and caption decisions

Natural skin tone is a priority. No beauty, smoothing, brightening or aggressive noise reduction by default. Inspect HDR transfer metadata before processing. For HDR sources, compare source-aware previews and candidate SDR conversions at several matching times; a technically valid conversion can still over-brighten faces. Return to the source for a color revision.

Use bold white Chinese captions with a dark outline. Start around 76–88 px at 1080×1920, scaled proportionally (about 50–58 px at 720×1280). Prefer one natural phrase per card; use word timing for semantic splits. Up to two explicitly wrapped lines are an accepted fallback. Never solve overflow by shrinking selected cards, clipping text, or trusting automatic CJK wrapping. Check actual composed frames, including names, English terms and the longest cue.

Correct ASR mistakes using audio and supplied context. Do not present phonetic guesses as verified names or terms, and resolve material uncertainty before burning the text. If listening is unavailable, disclose that limitation and do not claim a listening review. See the production reference for bounded recovery.

## Finish

Verify subtitle timing against the edited timeline, complete decoding, orientation, color tags, audio/video duration and representative composed frames. Report which checks were performed, not a blanket quality claim. Deliver one clear link to the current version with duration and file size. Keep media, local paths, transcripts and credentials out of public skill repositories.

For the origin and intentional differences from Koki, see [provenance](references/provenance.md).
