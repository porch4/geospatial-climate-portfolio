# Project Plan: Environmental Exposure Around Infrastructure

## 1. Project Overview

This project is a portfolio and learning project focused on geospatial data science for infrastructure, climate resilience, vegetation, and environmental exposure analysis.

The project uses public geospatial datasets to analyze environmental exposure around infrastructure assets, beginning with electric transmission lines in Montgomery County, Pennsylvania. The first version focuses on building a reproducible geospatial feature-engineering workflow that combines infrastructure data with environmental context layers and produces map-based outputs.

The broader goal is to build credibility as a climate / ecology data scientist who can work with geospatial, remote sensing, environmental, and utility/infrastructure data to solve applied risk, resilience, vegetation, grid, and ecosystem problems.

## 2. Project Question

The central project question is:

> Which infrastructure assets are most exposed to nearby vegetation, flood risk, terrain, land-cover conditions, or other environmental hazards?

The initial version of the project does not attempt to build a validated operational risk model. Instead, it focuses on building a transparent environmental exposure workflow that demonstrates geospatial data handling, spatial feature engineering, and map-based decision support.

## 3. Project Scope

### Initial Geography

The initial study area is:

- Montgomery County, Pennsylvania

Montgomery County is used as a manageable first geography for learning and portfolio development. Later versions may expand to Delaware County, the broader Philadelphia region, or a utility service-area proxy.

### Initial Asset Layer

The initial infrastructure asset layer is:

- Montgomery County electric transmission lines

This layer is used as the main infrastructure dataset for spatial inspection, buffering, feature engineering, and environmental exposure analysis.

### Initial Boundary Layer

The study-area boundary layer is:

- Montgomery County, Pennsylvania boundary polygon

The boundary layer is used to define the project geography, support visual QA, check spatial alignment, and optionally clip infrastructure and environmental layers to the study area.

### Potential Later Infrastructure Layers

Possible future infrastructure layers include:

- roads
- substations
- power plants
- critical facilities
- electric distribution proxies
- utility service territory proxies

### Potential Later Environmental Layers

Possible environmental exposure layers include:

- tree canopy
- land cover
- flood zones
- elevation
- slope
- hydrology
- wetlands
- impervious surface
- weather or climate exposure layers

## 4. Portfolio Objectives

This project is designed to demonstrate the following skills:

### Geospatial Python

- reading vector geospatial data
- inspecting geometry types
- inspecting and managing coordinate reference systems
- reprojecting layers
- creating buffers
- performing spatial joins
- clipping layers
- calculating distances
- validating geometries
- creating map-based QA outputs

### Raster and Environmental Data

Later stages of the project should demonstrate:

- reading raster data
- inspecting raster CRS, resolution, bounds, and nodata values
- clipping rasters to a study area
- extracting raster values around infrastructure assets
- calculating environmental features from raster data
- combining vector and raster sources into asset-level feature tables

### Feature Engineering

The project should produce infrastructure-level environmental features such as:

- canopy or vegetation exposure near assets
- flood-zone intersection
- land-cover context
- terrain or slope context
- distance to environmental features
- proximity to other infrastructure or critical facilities

### Decision-Support Framing

The project should communicate results in operational language, such as:

- inspection prioritization
- vegetation management prioritization
- environmental exposure screening
- infrastructure resilience planning
- maintenance planning support

## 5. Learning Objectives

The purpose of this project is not only to produce working code. It is also to develop hands-on fluency with geospatial data science.

By the end of the first phase, I should be able to:

- explain what an electric transmission line dataset represents
- load and inspect geospatial data in Python
- evaluate basic data quality for spatial datasets
- explain why CRS matters
- select an appropriate projected CRS for distance and buffer calculations
- create and interpret buffers around infrastructure assets
- use spatial joins to connect infrastructure to geographic context
- produce clear maps for QA and communication
- document limitations and assumptions professionally

## 6. Current Phase

The current phase is:

> Phase 1: Geospatial Foundations

The goal of Phase 1 is to become comfortable manipulating spatial data in Python and to produce a small but complete portfolio artifact.

### Phase 1 Deliverable

The Phase 1 deliverable is a clean geospatial analysis showing environmental exposure around infrastructure assets in Montgomery County, PA.

At minimum, the deliverable should include:

- a documented infrastructure dataset
- a documented study-area boundary
- CRS and geometry inspection
- visual QA map
- projected CRS selection
- buffer creation around transmission lines
- at least one environmental exposure layer
- asset-level or segment-level feature table
- simple exposure score or prioritization output
- final map
- README or portfolio writeup

## 7. Notebook Plan

### Notebook 1: Data Discovery

File:

notebooks/01_data_discovery.ipynb

Purpose:

Explore the Montgomery County electric transmission line dataset and the Montgomery County boundary layer.

Key tasks:

- load transmission line data
- load county boundary data
- inspect dataset shape, columns, and sample rows
- inspect CRS
- inspect geometry types
- check missing geometries
- check empty geometries
- check invalid geometries
- compare spatial bounds
- create simple overlay map
- document initial data-quality observations

Done criteria:

- both datasets load successfully
- CRS and geometry types are documented
- basic geometry-quality checks are complete
- transmission lines are visually checked against the county boundary
- limitations and next steps are written in markdown

### Notebook 2: Vector Feature Engineering

File:

notebooks/02_vector_feature_engineering.ipynb

Purpose:

Practice CRS-aware vector geospatial operations using the infrastructure and boundary layers.

Key tasks:

- choose an appropriate projected CRS
- reproject infrastructure and boundary layers
- optionally clip transmission lines to the county boundary
- create buffers around transmission lines
- inspect buffer outputs visually
- calculate line lengths
- prepare for spatial joins with environmental layers

Done criteria:

- projected CRS choice is explained
- buffer calculations are performed in projected coordinates
- line and buffer outputs are visually QA’d
- assumptions about clipping and cross-boundary lines are documented

### Notebook 3: Raster Feature Engineering

File:

notebooks/03_raster_feature_engineering.ipynb

Purpose:

Add environmental exposure features to the infrastructure assets using raster and gridded layers.

Potential tasks:

- load one or more environmental layers
- inspect CRS and geometry/raster metadata
- align environmental data to the infrastructure layer
- calculate environmental features near infrastructure assets
- create a feature table

Possible initial features:

- flood-zone intersection
- land-cover class near asset
- canopy exposure within buffer
- slope or elevation near asset

Done criteria:

- at least one environmental exposure feature is created
- feature definitions are documented
- the resulting feature table is saved or displayed
- limitations are documented

### Notebook 4: Exposure Scoring and Mapping

File:

notebooks/04_exposure_scoring_and_mapping.ipynb

Purpose:

Convert engineered features into a simple exposure score and map-based prioritization output.

Key tasks:

- normalize or rank selected exposure features
- create a transparent exposure score
- identify high-exposure assets or segments
- produce static and/or interactive maps
- write operational interpretation

Done criteria:

- exposure score is clearly defined
- high-exposure assets are mapped
- output is framed as a prioritization heuristic, not a validated risk model
- portfolio summary is drafted

## 8. Data Quality Checks

Notebook 1 should include the following basic checks:

- dataset shape
- column names
- geometry type counts
- CRS presence
- spatial bounds
- missing geometry count
- empty geometry count
- invalid geometry count
- missingness in important attributes
- duplicate records or IDs, if applicable
- visual overlay with boundary layer
- review of source metadata where available

The initial data-quality question is not whether the dataset is perfect. The goal is to determine whether the dataset is suitable for the intended learning and portfolio use.

## 9. Professional Coding Practices

This project should demonstrate professional data-science habits.

Expected practices include:

- use clear file and folder organization
- avoid hard-coded absolute paths
- use pathlib for paths
- document source datasets
- document CRS assumptions
- avoid distance or buffer calculations in geographic CRS
- keep notebooks readable and explanatory
- move reusable logic into src/ after first learning implementations
- use meaningful function names
- use docstrings and type hints where useful
- use tests for reusable utility functions
- use map-based QA for spatial operations
- keep outputs organized in outputs/

## 10. Codex Collaboration Rules

Codex may assist with:

- scaffolding files
- reviewing code
- improving documentation
- suggesting QA checks
- debugging errors
- refactoring code after I write a first version
- creating tests for behavior I define
- improving naming and code organization

Codex should not do the first implementation of the core geospatial skills unless explicitly asked.

I should personally write the first working version of:

- CRS inspection
- CRS transformation
- buffer creation
- spatial joins
- distance calculations
- raster loading
- raster extraction
- environmental feature engineering
- exposure scoring
- map creation

The preferred workflow is:

1. I attempt the core implementation manually.
2. Codex reviews the result.
3. Codex suggests focused corrections.
4. I make the changes.
5. Codex helps refactor or document the finished logic.

## 11. Initial Project Milestones

### Milestone 1: Data Discovery Complete

Target output:

- Notebook 1 completed
- transmission lines and boundary loaded
- CRS and geometry checks documented
- initial overlay map created
- data-quality observations written

### Milestone 2: Vector Feature Engineering Complete

Target output:

- projected CRS selected
- transmission lines reprojected
- buffers created
- line lengths calculated
- vector QA maps created

### Milestone 3: First Environmental Layer Added

Target output:

- one environmental layer loaded
- exposure feature calculated
- feature table created
- map or table output produced

### Milestone 4: Exposure Prioritization Complete

Target output:

- exposure score defined
- assets or segments ranked
- map of high-exposure areas created
- methodology caveats written

### Milestone 5: Portfolio Version Complete

Target output:

- cleaned notebooks
- README updated
- data dictionary updated
- methodology writeup completed
- final maps saved
- resume bullet drafted

## 12. Assumptions and Limitations

This project uses public datasets and should be interpreted as a portfolio demonstration, not an operational utility risk model.

Important limitations may include:

- public infrastructure data may be incomplete or outdated
- transmission-line features may represent segments rather than complete circuits
- some attributes such as voltage, owner, or status may be missing or incomplete
- public data may not reflect current utility asset inventories
- environmental exposure does not automatically imply realized risk
- the exposure score is a transparent heuristic, not a validated prediction model
- operational use would require utility validation, engineering review, and current asset data

## 13. Portfolio Framing

The project should be framed as:

> A geospatial feature-engineering and environmental exposure analysis that combines public infrastructure and environmental datasets to produce asset-level features, maps, and prioritization outputs for infrastructure resilience and utility decision-support applications.

A possible resume bullet:

> Built a Python geospatial feature-engineering workflow using GeoPandas and environmental datasets to evaluate infrastructure exposure, combining CRS-aware spatial processing, buffers, overlays, map-based QA, and transparent prioritization outputs.

A more utility-specific version:

> Developed a geospatial workflow to estimate vegetation and environmental exposure around electric transmission infrastructure, using public spatial data, buffer-based features, and map-based QA to support risk-based inspection and maintenance prioritization.

## 14. Immediate Next Steps

The next concrete tasks are:

1. Complete `notebooks/01_data_discovery.ipynb`.
2. Document source notes for the Montgomery County transmission line layer and boundary layer.
3. Inspect CRS, geometry types, bounds, missingness, and validity.
4. Create an overlay map of transmission lines and county boundary.
5. Write initial data-quality observations.
6. Start `notebooks/02_vector_feature_engineering.ipynb` by selecting a projected CRS and creating first buffers.
