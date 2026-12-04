# Subtitle CLI

Run with Python 3.10 or later; there are no third-party Python dependencies.

```sh
python skills/lyk-douyin-editor/scripts/captions.py \
  reviewed.srt captions.ass --width 720 --height 1280 \
  --font 'Noto Sans SC' --duration 96.9
```

Input must be UTF-8 SRT with consecutive cue IDs, ordered non-overlapping positive intervals and reviewed text. Supply the edited video's duration to check overrun. The output path must not already exist.

The converter preserves timing to ASS's centisecond precision, explicit line breaks and a consistent large font. It rejects more than two lines, obvious line overflow, markup and ASS control escapes. It uses a conservative width estimate of 12 CJK cells, not actual font metrics. The user or agent must split long Chinese sentences semantically using real word timestamps, or insert explicit newlines within the existing cue. The utility never invents speech timing.

Example input:

```text
1
00:00:00,000 --> 00:00:02,000
保持自然肤色
字幕清晰醒目
```

Burn the generated track with a compatible local FFmpeg build; the filename below deliberately uses a simple relative path to avoid filter-escaping ambiguity:

```sh
ffmpeg -i edited.mp4 -vf 'ass=captions.ass' \
  -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a copy \
  -movflags +faststart captioned.mp4
```

This command only burns captions. It does not correct HDR, cut speech, or guarantee a safe face position. For production, compose cuts, verified color treatment and captions into a source-based render when practical. Inspect the longest Chinese line, mixed English terms, opening and ending after rendering.
