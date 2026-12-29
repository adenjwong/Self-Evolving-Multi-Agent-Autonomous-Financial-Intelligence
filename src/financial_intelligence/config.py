"""Strict validation for the configuration surface supported by the scaffold."""

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ExperimentConfig:
    name: str
    mode: str
    seed: int
    population_size: int
    cadence: str


def load_config(path: str | Path) -> ExperimentConfig:
    """Load explicit settings and reject unsupported options."""
    with Path(path).open("rb") as stream:
        data = tomllib.load(stream)

    expected = {
        "experiment": {"name", "mode", "seed"},
        "population": {"size"},
        "schedule": {"cadence"},
    }
    if set(data) != set(expected):
        raise ValueError(f"Configuration must contain exactly these tables: {', '.join(expected)}")
    for table, keys in expected.items():
        if not isinstance(data[table], dict) or set(data[table]) != keys:
            raise ValueError(
                f"[{table}] must contain exactly these keys: {', '.join(sorted(keys))}"
            )

    experiment = data["experiment"]
    name = experiment["name"]
    if not isinstance(name, str) or not name.strip():
        raise ValueError("experiment.name must be a non-empty string")
    if experiment["mode"] != "paper":
        raise ValueError("experiment.mode must be 'paper'; live execution is not supported")
    seed = experiment["seed"]
    if type(seed) is not int or seed < 0:
        raise ValueError("experiment.seed must be a non-negative integer")
    size = data["population"]["size"]
    if type(size) is not int or size < 1:
        raise ValueError("population.size must be a positive integer")
    if data["schedule"]["cadence"] != "daily":
        raise ValueError("schedule.cadence must be 'daily' in the initial scaffold")

    return ExperimentConfig(name, "paper", seed, size, "daily")
