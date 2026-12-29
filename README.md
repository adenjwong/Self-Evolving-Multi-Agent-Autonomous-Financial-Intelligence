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

## Research motivation

This project investigates whether shared representations can help AI agents learn from one another in financial analysis. The research draws on the following work:

Markus J. Buehler (2026). [By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science](https://www.alphaxiv.org/abs/2611.shared-representations-scientific-discovery). *alphaXiv*.
