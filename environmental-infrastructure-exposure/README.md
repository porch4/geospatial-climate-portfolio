# Environmental Infrastructure Exposure

This is a portfolio and learning project for geospatial Python. The goal is to build hands-on skill with GeoPandas, CRS handling, spatial joins, buffers, raster overlays, feature engineering, and map visualization for climate, utility, and infrastructure risk applications.

Project-specific planning and workflow docs live alongside this README:

- `PROJECT_CONTEXT.md`
- `TASK_BOARD.md`
- `project_plan.md`
- `DECISION_LOG.md`
- `CODING_GUARDRAILS.md`

## Project Objective

Estimate environmental exposure around infrastructure assets using reproducible geospatial workflows that are clear enough to explain in a portfolio.

## Target Portfolio Skills

- GeoPandas workflows
- CRS handling and projection awareness
- Spatial joins and buffer-based analysis
- Raster overlays and raster feature engineering
- Exposure scoring and map-based QA
- Notebook-to-package project structure

## Planned Workflow

1. Discover and validate source datasets.
2. Engineer vector features from infrastructure and environmental layers.
3. Engineer raster features from gridded climate or hazard data.
4. Combine features into an exposure score.
5. Produce maps, tables, and QA outputs.

## Learning Guardrails

- This project is for learning, so do not implement the first working version of core geospatial logic for me.
- I will write the first implementation of CRS transformations, buffers, spatial joins, raster extraction, zonal statistics, distance calculations, and exposure scoring unless I explicitly ask later.
- Codex may scaffold files, add placeholders, write tests, improve docs, and review code.

## Expected Outputs

- Reusable analysis code in `src/infra_exposure/`
- Exploratory notebooks in `notebooks/`
- Tests for defined behavior
- Documentation in `docs/`
- Maps, tables, and figures in `outputs/`

## Current Status

- Project scaffold created
- `uv`-friendly packaging set up
- Guardrails documented
- Placeholder modules, notebooks, tests, and docs created

## Project Structure

- `src/infra_exposure/`: Python package with reusable analysis code
- `notebooks/`: exploratory and analysis notebooks
- `docs/`: project notes, methodology, and portfolio write-up
- `data/`: raw, interim, and processed datasets
- `outputs/`: generated maps, tables, and figures
- `tests/`: unit tests for core spatial and scoring logic

## Quick Start

1. Install `uv` if you do not already have it.
2. Create and sync the environment with `uv sync --extra dev`.
3. Run tests with `uv run pytest`.

## Common Commands

- `uv run pytest` to run the test suite
- `uv run jupyter lab` to open notebooks
- `uv add <package>` to add a dependency
- `uv lock` to refresh the lockfile
