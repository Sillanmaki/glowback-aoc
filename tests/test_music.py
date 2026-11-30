"""Deterministic tests of the music effect without Win32 audio capture."""
import ast
import cmath
import math
from pathlib import Path
import time
import unittest

# glowback.py initializes Windows APIs at import time; load only the pure DSP.
source = Path(__file__).resolve().parents[1] / "glowback.py"
tree = ast.parse(source.read_text(encoding="utf-8"))
names = {"_fft", "MusicAnalyser", "music_colors"}
nodes = [node for node in tree.body if getattr(node, "name", None) in names]
namespace = {"math": math, "cmath": cmath, "time": time}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), "exec"), namespace)
MusicAnalyser = namespace["MusicAnalyser"]
music_colors = namespace["music_colors"]


class MusicTests(unittest.TestCase):
    RATE = 24000
    DT = 1 / 30

    def frame(self, analyser, amplitude, index, sensitivity):
        samples = [amplitude * math.sin(2 * math.pi * 93.75 * i / self.RATE)
                   for i in range(analyser.N)]
        analyser.update(samples, self.DT, sensitivity, now=index * self.DT)

    def test_sensitivity_changes_beat_detection(self):
        low, high = MusicAnalyser(self.RATE), MusicAnalyser(self.RATE)
        for i in range(60):
            amplitude = 0.008 if i % 15 < 2 else 0.0
            self.frame(low, amplitude, i, 0)
            self.frame(high, amplitude, i, 100)
        self.assertEqual(low.beats, 0)
        self.assertEqual(high.beats, 4)

    def test_quiet_audio_does_not_light_spectrum_at_low_sensitivity(self):
        low, high = MusicAnalyser(self.RATE), MusicAnalyser(self.RATE)
        for i in range(60):
            self.frame(low, 0.008, i, 0)
            self.frame(high, 0.008, i, 100)
        self.assertEqual(max(low.level), 0.0)
        self.assertGreater(max(high.level), 0.1)

    def test_strong_hits_detected_at_all_sensitivities(self):
        for sensitivity in (0, 50, 100):
            with self.subTest(sensitivity=sensitivity):
                an = MusicAnalyser(self.RATE)
                for i in range(60):
                    self.frame(an, 0.3 if i % 15 < 2 else 0.0, i, sensitivity)
                self.assertEqual(an.beats, 4)

    def test_sustained_tone_does_not_repeat_beats(self):
        an = MusicAnalyser(self.RATE)
        for i in range(90):
            self.frame(an, 0.3, i, 100)
        self.assertEqual(an.beats, 1)

    def test_brightness_is_output_scaling(self):
        an = MusicAnalyser(self.RATE)
        self.frame(an, 0.3, 0, 50)
        for style in ("pulse", "spectrum", "wave"):
            args = ([(0.0, 0.0)], an, style, [(255, 255, 255)])
            full = music_colors(*args, 1.0, 0.0)[0]
            half = music_colors(*args, 0.5, 0.0)[0]
            self.assertGreater(full[0], 0)
            self.assertEqual(half, tuple(v * 0.5 for v in full))

    def test_silence_is_dark(self):
        an = MusicAnalyser(self.RATE)
        for i in range(60):
            self.frame(an, 0.0, i, 100)
        self.assertTrue(an.silent)
        self.assertEqual(an.beats, 0)
        for style in ("pulse", "spectrum", "wave"):
            self.assertEqual(music_colors([(0.0, 0.0)], an, style, [(255, 255, 255)],
                                          1.0, 2.0), [(0.0, 0.0, 0.0)])


if __name__ == "__main__":
    unittest.main()
