"""Checks for the new synthetic example, independent of the MATLAB archive."""

import math
import unittest

import demo


class AdaptiveFilterTests(unittest.TestCase):
    def test_first_update(self):
        # First residual is 2. The first reference is 3 and the next is 1.
        for normalized, step in [(False, 0.025), (True, 0.02 / (0.01 + 9))]:
            with self.subTest(normalized=normalized):
                out = demo.cancel([2, 0], [3, 1], normalized=normalized)
                self.assertEqual(out[0], 2)
                self.assertAlmostEqual(out[1], -6 * step)

    def test_silent_reference_preserves_input(self):
        signal = [1, -2, 0, 4]
        for normalized in (False, True):
            out = demo.cancel(signal, [0] * len(signal), normalized=normalized)
            self.assertEqual(out, signal)

    def test_misaligned_signals_rejected(self):
        with self.assertRaises(ValueError):
            demo.cancel([1, 2], [1], normalized=True)
        with self.assertRaises(ValueError):
            demo.snr_db([1, 2], [1], start=0)

    def test_scoring_excludes_warmup(self):
        clean = [1, 2, 2]
        self.assertAlmostEqual(demo.snr_db(clean, [99, 1, 1], start=1), 6.020599913)
        self.assertEqual(demo.snr_db(clean, clean, start=0), math.inf)

    def test_example_is_repeatable_and_improves_snr_for_this_fixture(self):
        signals = demo.run()
        self.assertEqual(signals, demo.run())
        clean, mixture, lms, nlms = signals
        for signal in signals:
            self.assertEqual(len(signal), demo.SECONDS * demo.FS)
            self.assertTrue(all(map(math.isfinite, signal)))
        for filtered in (lms, nlms):
            self.assertGreater(demo.snr_db(clean, filtered), demo.snr_db(clean, mixture))


if __name__ == "__main__":
    unittest.main()
