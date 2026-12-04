# Workflow and design

The central failure mode is delivering a technically valid encode that does not match the creator's visual or editorial intent. This skill separates semantic decisions, timing, appearance and technical verification.

The agent first inspects tools and source metadata, then understands the complete recording and records keep intervals. Captions follow the edited timeline. Color and typography revisions preserve accepted cuts. The final render is checked visually as well as structurally, and source media stays local.

`SKILL.md` is the entrypoint. References hold the personal style, production details and upstream provenance. The caption utility converts reviewed SRT to ASS while rejecting obvious timing/layout errors. It does not replace transcription, semantic caption grouping, audio review or a video editor.

The design intentionally avoids fixed server aliases, private absolute paths, a required editor, automatic speed changes, mandatory title sequences and universal HDR settings. Optional remote services retain their own authorization and pricing requirements.

An installed skill remains self-contained, including its license and provenance. The public repository contains no sample recording from the creator. Git ignores common media and private configuration paths, but publication still requires reviewing the staged files.

For a future change, reproduce the actual failure, update the smallest relevant instruction or helper, run tests and inspect real output when rendering changes. Avoid accumulating unrelated platform or tool requirements.
