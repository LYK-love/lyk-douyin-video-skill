#!/usr/bin/env python3
"""Validate reviewed SRT captions and render an explicitly wrapped ASS track."""
import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import unicodedata


@dataclass(frozen=True)
class Cue:
    start: int
    end: int
    lines: tuple[str, ...]


def milliseconds(value):
    match = re.fullmatch(r'(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})', value)
    if not match:
        raise ValueError(f'Invalid timestamp: {value}')
    h, m, s, ms = map(int, match.groups())
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def parse_srt(text):
    text = text.lstrip('\ufeff').replace('\r\n', '\n').strip()
    if not text:
        raise ValueError('Empty subtitle track')
    cues = []
    for index, block in enumerate(re.split(r'\n\s*\n', text), 1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0].strip() != str(index):
            raise ValueError(f'Cue {index}: missing text or non-contiguous ID')
        times = lines[1].split(' --> ')
        if len(times) != 2:
            raise ValueError(f'Cue {index}: invalid time separator')
        start, end = map(milliseconds, times)
        if end <= start or (cues and start < cues[-1].end):
            raise ValueError(f'Cue {index}: non-positive duration or overlap')
        content = tuple(line.strip() for line in lines[2:])
        if any(not line for line in content):
            raise ValueError(f'Cue {index}: empty line')
        cues.append(Cue(start, end, content))
    return cues


def text_width(text):
    """Conservative CJK-cell estimate; actual font rendering is authoritative."""
    return sum(0 if unicodedata.combining(c) else
               1 if unicodedata.east_asian_width(c) in 'WF' else .6
               for c in text)


def ass_time(ms):
    cs = (ms + 5) // 10
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'


def make_ass(cues, width=720, height=1280, font='Noto Sans SC', duration=None):
    if width <= 0 or height <= 0 or not cues:
        raise ValueError('Positive canvas dimensions and at least one cue required')
    if any(c in font for c in ',\n\r'):
        raise ValueError('Invalid font name')
    if duration is not None and (duration <= 0 or cues[-1].end > duration * 1000 + 1):
        raise ValueError('Subtitle track exceeds media duration')
    for i, cue in enumerate(cues, 1):
        if len(cue.lines) > 2:
            raise ValueError(f'Cue {i}: at most two explicit lines supported')
        if any(text_width(line) > 12 for line in cue.lines):
            raise ValueError(f'Cue {i}: split semantically using word timing or add an explicit newline')
        if any(re.search(r'[{}\\<>\x00-\x1f]', line) for line in cue.lines):
            raise ValueError(f'Cue {i}: remove markup, control characters or ASS escapes')
        if ass_time(cue.start) == ass_time(cue.end):
            raise ValueError(f'Cue {i}: too short for ASS centisecond timing')
    scale = width / 720
    header = f'''[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{font},{50*scale:g},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,{3.2*scale:g},{scale:g},2,{round(55*scale)},{round(75*scale)},{round(180*height/1280)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    rows = []
    for cue in cues:
        content = r'\N'.join(cue.lines)
        rows.append(f'Dialogue: 0,{ass_time(cue.start)},{ass_time(cue.end)},Default,,0,0,0,,{content}')
    return header + '\n'.join(rows) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--width', type=int, default=720)
    parser.add_argument('--height', type=int, default=1280)
    parser.add_argument('--font', default='Noto Sans SC')
    parser.add_argument('--duration', type=float, help='Edited media duration in seconds')
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError('Input and output must differ')
        data = make_ass(parse_srt(args.input.read_text(encoding='utf-8-sig')),
                        args.width, args.height, args.font, args.duration)
        with args.output.open('x', encoding='utf-8') as output:
            output.write(data)
    except (ValueError, OSError) as error:
        parser.exit(2, f'Error: {error}\n')
    print(f'Wrote {args.output}; inspect rendered frames before delivery.')


if __name__ == '__main__':
    main()
