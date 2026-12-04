# Provenance and adaptation

This skill adapts ideas from [Koki Short Video Skill](https://github.com/kokiainet/koki-short-video-skill), especially its `vertical-talking-head` skill and optional styling reference. The supplied older repository URL redirects to this repository.

Reviewed upstream commit: `42c9b700f0728476472e30a66d1a3fd0bde19f7b` (2026-12-04 review date).

Retained principles: understand complete speech before editing; preserve meaningful repetition; prefer natural Chinese phrase captions; keep large consistent typography; inspect composed frames; preserve approved work; keep creator configuration separate from private media.

Intentional differences for this creator:

- Original speed rather than automatic 1.1× speed.
- Finished burned-caption MP4 for an end-to-end file-editing request, rather than project-only delivery.
- A working editor or local FFmpeg route, without requiring ChatCut or a specific remote server.
- No automatic cover, title, stock visuals, CTA or denoising when outside the requested treatment.
- Prefer short single-line Chinese phrases, with up to two explicit lines as the accepted fallback.
- Explicit HDR conversion review, source-based color revisions, and actual CJK line-break checks based on the initial editing session.

This is an independent personal adaptation, not an official Koki or ChatCut product. Upstream MIT attribution is included in the skill's `LICENSE` so it remains present after standalone installation. No upstream demo media, personal assets or fonts are redistributed.
