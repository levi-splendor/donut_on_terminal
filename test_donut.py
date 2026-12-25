import unittest
from donut import render_frame, WIDTH, HEIGHT, SHADES

class TestDonut(unittest.TestCase):

    def test_frame_size(self):
        rows = render_frame(0, 0).split("\n")
        self.assertEqual(len(rows), HEIGHT)
        for row in rows:
            self.assertEqual(len(row), WIDTH)

    def test_allowed_characters(self):
        frame = render_frame(1, 1)
        for character in frame:
            self.assertIn(character, SHADES + " \n")

    def test_rotation_changes_picture(self):
        self.assertNotEqual(render_frame(0, 0), render_frame(1, 1))

if __name__ == "__main__":
    unittest.main()