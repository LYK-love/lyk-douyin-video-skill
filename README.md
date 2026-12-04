# LYK Douyin Video Skill
> You can use AI to translate or explain this document and the rest of the project's documentation in your preferred language.
>
> 你可以使用 AI 将本文档和本项目的其他文档翻译成你偏好的语言，或为你解读其中的内容。

A personal agent skill for editing Chinese talking-head recordings into Douyin-ready videos.

It combines independent transcription and retake decisions with natural-looking color, large burned-in captions, and compact MP4 delivery. The workflow preserves complete ideas, original footage and approved edits.

This is an editing skill with a small subtitle utility, not an autonomous video editor, a hosted transcription service or an official ChatCut plugin. No footage, credentials, proprietary fonts or creator-specific source files are included.

## Install

Ask Codex:

```text
Use $skill-installer to install the skill from
https://github.com/LYK-love/lyk-douyin-video-skill/tree/main/skills/lyk-douyin-editor
Keep any existing installation unless I explicitly authorize replacement.
```

The entire `skills/lyk-douyin-editor` folder is portable to compatible agent-skill directories. Python 3.10+ is needed only for the included subtitle utility. Actual video processing requires a working editor or FFmpeg, a suitable transcription tool and available fonts; these are not installed automatically.

## Use

```text
Use $lyk-douyin-editor to edit ./input/recording.mov for Douyin.
Understand and transcribe it yourself. Remove failed retakes, retain the full
meaning, preserve natural skin tone, and burn large Chinese captions into
an upload-friendly MP4. Keep the source and editable cut/subtitle files.
```

The personal style defaults to original speed, natural skin texture and no unsolicited music, beauty treatment or title sequence. Short single-line Chinese phrases are preferred; explicit two-line captions are the fallback. Source-aware color comparison is required for HDR conversion decisions; no single tone-mapping setting is universally correct.

See [the skill](skills/lyk-douyin-editor/SKILL.md), [workflow and design](docs/design.md), and [subtitle CLI](docs/cli.md).

## Validate

```sh
python -m unittest discover -s tests -v
python skills/lyk-douyin-editor/scripts/captions.py --help
```

The tests cover subtitle timing, overlap, overflow, ASS markup rejection and canvas scaling. They do not certify visual appearance, transcription accuracy or audio quality; the skill requires separate rendered-frame and available listening checks.

## Attribution

Adapted in part from [Koki Short Video Skill](https://github.com/kokiainet/koki-short-video-skill), reviewed at commit `42c9b700f0728476472e30a66d1a3fd0bde19f7b`, and refined through a real personal editing session. [Provenance](skills/lyk-douyin-editor/references/provenance.md) records intentional differences. MIT attribution is retained in both repository and installable-skill licenses. This project is not affiliated with Koki or ChatCut.

This project was written collaboratively by humans and AI.
