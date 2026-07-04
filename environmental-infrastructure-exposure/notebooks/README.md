# Notebook Workflow

This folder holds the notebook sequence for the Montgomery County transmission-line exposure project.

## Notebook Roles

### 01_data_discovery.ipynb

Goal:

- load the transmission line and county boundary datasets
- inspect CRS, geometry type, bounds, and missingness
- make the first visual QA map
- write the first set of data-quality notes

### 02_vector_feature_engineering.ipynb

Goal:

- choose a projected CRS
- reproject the study layers
- create and inspect buffers
- prepare vector features for later spatial joins

### 03_raster_feature_engineering.ipynb

Goal:

- bring in raster or gridded environmental layers
- extract raster-based context around infrastructure assets
- build the first environmental feature table

### 04_exposure_scoring_and_mapping.ipynb

Goal:

- combine the engineered features
- calculate a transparent exposure heuristic
- make the final map and summary table

## Notebook-to-Code Boundary

- Keep exploratory work, plots, and one-off checks in notebooks.
- Move reusable helpers, validation rules, and shared transformations into `src/infra_exposure/`.
- Keep notebook markdown clear enough that a portfolio reader can follow the reasoning without reading the source code first.

## Related Docs

- `../PROJECT_CONTEXT.md`
- `../TASK_BOARD.md`
- `../DECISION_LOG.md`
- `../project_plan.md`

## Tomorrow-Ready Workflow

If you are opening Notebook 1 fresh, work in this order:

1. Load both raw layers.
2. Record shape, CRS, geometry type, and sample rows.
3. Check missing, empty, and invalid geometries.
4. Compare bounds and plot the layers together.
5. Write a short conclusion and a next-step note for Notebook 2.
