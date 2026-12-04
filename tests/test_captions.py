import importlib.util
from pathlib import Path
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/lyk-douyin-editor/scripts/captions.py'
spec = importlib.util.spec_from_file_location('captions', SCRIPT)
c = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = c
spec.loader.exec_module(c)


class CaptionsTest(unittest.TestCase):
    def test_bom_crlf_and_two_lines(self):
        cues = c.parse_srt('\ufeff1\r\n00:00:00,100 --> 00:00:01,200\r\n保持自然肤色\r\n字幕清晰醒目\r\n')
        result = c.make_ass(cues)
        self.assertIn(r'保持自然肤色\N字幕清晰醒目', result)
        self.assertIn('0:00:00.10,0:00:01.20', result)

    def test_invalid_time(self):
        for value in ['00:60:00,000', '00:00:61,000', '-1:00:00,000']:
            with self.assertRaises(ValueError): c.milliseconds(value)

    def test_overlap(self):
        text = '1\n00:00:00,000 --> 00:00:02,000\n甲\n\n2\n00:00:01,000 --> 00:00:03,000\n乙'
        with self.assertRaises(ValueError): c.parse_srt(text)

    def test_touching_cues(self):
        text = '1\n00:00:00,000 --> 00:00:01,000\n甲\n\n2\n00:00:01,000 --> 00:00:02,000\n乙'
        self.assertEqual(len(c.parse_srt(text)), 2)

    def test_missing_ids_and_zero_duration(self):
        for text in ['2\n00:00:00,000 --> 00:00:01,000\n甲', '1\n00:00:00,000 --> 00:00:00,000\n甲', '']:
            with self.assertRaises(ValueError): c.parse_srt(text)

    def test_chinese_overflow(self):
        with self.assertRaises(ValueError): c.make_ass([c.Cue(0, 1000, ('字'*13,))])

    def test_no_ass_injection(self):
        for value in [r'{\fs8}字', r'字\N字', '<b>字</b>']:
            with self.assertRaises(ValueError): c.make_ass([c.Cue(0, 1000, (value,))])

    def test_duration_and_line_limits(self):
        with self.assertRaises(ValueError): c.make_ass([c.Cue(0, 1001, ('字',))], duration=0.5)
        with self.assertRaises(ValueError): c.make_ass([c.Cue(0, 1000, ('甲', '乙', '丙'))])

    def test_rounding_carry_and_tiny_cue(self):
        self.assertEqual(c.ass_time(59999), '0:01:00.00')
        with self.assertRaises(ValueError): c.make_ass([c.Cue(0, 1, ('字',))])

    def test_resolution_scaling(self):
        result = c.make_ass([c.Cue(0, 1000, ('字幕',))], 1080, 1920)
        self.assertIn('Noto Sans SC,75,', result)
        self.assertIn('PlayResY: 1920', result)


if __name__ == '__main__':
    unittest.main()
