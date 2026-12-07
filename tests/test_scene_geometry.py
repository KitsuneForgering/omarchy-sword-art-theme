"""Check that scene landmarks follow the wallpaper's center crop."""

import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("scene_geometry", ROOT / "tools/scene_geometry.py")
geometry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(geometry)


class SceneCropTests(unittest.TestCase):
    def test_same_aspect_keeps_positions(self):
        window = geometry.crop_window((1920, 1080), (1600, 900))
        self.assertEqual(window, (0.0, 0.0, 1.0, 1.0))
        self.assertEqual(geometry.project_point(275.2, 328.5, 1600, 900, window),
                         (275.2, 328.5))

    def test_4_by_3_crop_keeps_lantern_and_effect_aligned(self):
        window = geometry.crop_window((1920, 1080), (800, 600))
        self.assertEqual(window, (0.125, 0.0, 0.75, 1.0))
        x, y = geometry.project_point(0.172 * 800, 0.365 * 600, 800, 600, window)
        self.assertAlmostEqual(x, 50.1333333333)
        self.assertAlmostEqual(y, 219.0)
        # A point in the cropped-away left margin remains off-screen.
        left, _ = geometry.project_point(0, 0, 800, 600, window)
        self.assertLess(left, 0)

    def test_ultrawide_crops_top_and_bottom_and_maps_fog_bounds(self):
        window = geometry.crop_window((1920, 1080), (2560, 1080))
        self.assertEqual(window, (0.0, 0.125, 1.0, 0.75))
        self.assertEqual(geometry.project_box((256, 135, 1280, 945), 2560, 1080, window),
                         (256.0, 0.0, 1280.0, 1080.0))

    def test_rejects_zero_dimensions(self):
        with self.assertRaises(ValueError):
            geometry.crop_window((1920, 0), (800, 600))


if __name__ == "__main__":
    unittest.main()
