"""Inspect configuration without starting research or external services."""

import argparse
import json
from dataclasses import asdict

from financial_intelligence.config import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, help="Path to a local TOML configuration")
    args = parser.parse_args()
    try:
        config = load_config(args.config)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"status": "configuration-only", "config": asdict(config)}, indent=2))


if __name__ == "__main__":
    main()
