"""Configuration boundaries must fail clearly before research is started."""

import tempfile
import unittest
from pathlib import Path

from financial_intelligence.config import load_config

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "configs" / "local.toml"


class ConfigTests(unittest.TestCase):
    def test_repository_example_loads(self) -> None:
        config = load_config(EXAMPLE)
        self.assertEqual(config.mode, "paper")
        self.assertEqual(config.population_size, 4)

    def test_unsupported_or_mistyped_settings_are_rejected(self) -> None:
        original = EXAMPLE.read_text()
        cases = [
            ('mode = "paper"', 'mode = "live"', "experiment.mode"),
            ("size = 4", "size = 0", "population.size"),
            ("size = 4", "size = true", "population.size"),
            ("seed = 42", "seed = -1", "experiment.seed"),
            ("seed = 42", "seed = false", "experiment.seed"),
            ('name = "local-research"', 'name = " "', "experiment.name"),
            ('cadence = "daily"', 'cadence = "hourly"', "schedule.cadence"),
            ("size = 4", "count = 4", "population"),
            ("[population]", "[agents]", "tables"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.toml"
            for before, after, message in cases:
                with self.subTest(setting=after):
                    path.write_text(original.replace(before, after))
                    with self.assertRaisesRegex(ValueError, message):
                        load_config(path)

    def test_invalid_toml_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.toml"
            path.write_text("[broken")
            with self.assertRaises(ValueError):
                load_config(path)


if __name__ == "__main__":
    unittest.main()
