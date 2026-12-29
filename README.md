# Self-Evolving Multi-Agent Autonomous Financial Intelligence

A research project exploring self-evolving AI agents for financial intelligence.

## Setup and run

```sh
conda env create -f environment.yml
conda activate financial-intelligence
python -m pip install --no-build-isolation --no-deps -e .
python -m financial_intelligence --config configs/local.toml
```

Currently in the research stage. The command only validates configuration.
