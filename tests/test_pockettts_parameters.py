#!/usr/bin/env python3
"""Check that the README documents the agreed PocketTTS settings."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


class PocketTTSParameterInstructionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = README.read_text(encoding="utf-8")
        start = text.find("## Unofficial PocketTTS setup")
        end = text.find("## Automated analysis", start + 1)
        if start < 0 or end < 0:
            raise RuntimeError("PocketTTS setup section or end marker is missing from README")
        cls.section = text[start:end]

    def test_reference_voice_import_instruction(self):
        self.assertIn("1. Press **IMPORT REFERENCE VOICE (.WAV)**", self.section)

    def test_parameters_and_values_are_documented_in_order(self):
        expected = [
            "2. Set **Temperature** to `0.3`.",
            "3. Set **LSD steps** to `1`.",
            "4. Set **CPU threads** to `4`.",
            "5. Set **Pause after sentence** to `0 ms`.",
            "6. Set **Maximum text tokens per segment** to `15`.",
        ]
        positions = []
        for instruction in expected:
            with self.subTest(instruction=instruction):
                position = self.section.find(instruction)
                self.assertGreaterEqual(position, 0, f"Missing instruction: {instruction}")
                positions.append(position)
        self.assertEqual(positions, sorted(positions), "Parameter instructions are out of order")

    def test_save_instruction_is_present_after_parameters(self):
        save_instruction = "**SAVE SELECTION AND PARAMETERS**"
        save_position = self.section.find(save_instruction)
        last_parameter = self.section.find("6. Set **Maximum text tokens per segment** to `15`.")
        self.assertGreaterEqual(save_position, 0, "Missing save instruction")
        self.assertGreater(save_position, last_parameter, "Save instruction must follow all parameters")


if __name__ == "__main__":
    unittest.main(verbosity=2)
