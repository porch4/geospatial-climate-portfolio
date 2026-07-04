# Data Dictionary and Source Notes

This folder holds the source data and derived data products for the Montgomery County transmission-line exposure project.

## Folder Layout

- `raw/`: source data as obtained
- `interim/`: cleaned or transformed intermediate data
- `processed/`: analysis-ready data products

## Current Source Registry

| Dataset | Path | Format | Purpose | Notes |
| --- | --- | --- | --- | --- |
| Montgomery County electric transmission lines | `data/raw/Montgomery_County_Electric_Transmission_Lines/Montgomery_County_Electric_Transmission_Lines.shp` | Shapefile | Initial infrastructure asset layer | Main vector layer for discovery, feature engineering, and visual QA |
| Montgomery County boundary | `data/raw/Montgomery_County_Boundary/Montgomery_CountyBoundary.shp` | Shapefile | Study-area boundary | Used to confirm spatial alignment and support clipping / QA |
| Transmission line companion table | `data/raw/Montgomery_County_Electric_Transmission_Lines.csv` | CSV | Nonspatial attribute companion | Keep as a reference unless the notebook explicitly needs the tabular version |

Source URLs and acquisition notes are tracked in [`src/infra_exposure/data_sources.py`](../src/infra_exposure/data_sources.py).

## Dataset Dictionary

### Montgomery County Electric Transmission Lines

- Geometry type: `LineString`
- Row count: 65
- CRS observed in Notebook 1: `EPSG:2272`
- Typical use: asset-level line exposure analysis and buffer-based feature engineering

Known fields:

| Field | Meaning |
| --- | --- |
| `OBJECTID` | Unique feature identifier from the source dataset |
| `Voltage` | Nominal transmission line voltage class, such as `66kV`, `132kV`, `220kV`, or `500kV` |
| `Shape__Len` / `Shape__Length` | Source length attribute; the shapefile field name may appear shortened in GeoPandas, while the companion CSV uses `Shape__Length` |
| `geometry` | Transmission line geometry |

### Montgomery County Boundary

- Geometry type: `Polygon`
- Row count: 1
- CRS observed in Notebook 1: `EPSG:3857`
- Typical use: study-area clipping, spatial QA, and map framing

Known fields:

| Field | Meaning |
| --- | --- |
| `Name` | County name |
| `PA_County_` | Source county code or identifier field carried through from the boundary layer |
| `FIPS_Count` | County-level identifier field from the source dataset |
| `Federal_ID` | Source federal identifier |
| `GEOID` | Geographic identifier |
| `Sq_Miles` | County area in square miles |
| `Web_URL` | County website URL |
| `geometry` | County polygon geometry |

## CRS Notes

- The transmission line layer and county boundary layer do not share a CRS in the raw notebook discovery step.
- The transmission lines are already in a projected CRS, which is useful for distance and buffer operations.
- The boundary is in Web Mercator, which is fine for previewing but should be reprojected before any analytical comparison.
- Any buffer, length, or distance work should use a projected CRS chosen deliberately for the study area.

## Derived Data Expectations

When later notebooks start writing outputs, keep derived files in the following places:

- `interim/`: clipped layers, reprojected layers, temporary joins, QA outputs
- `processed/`: asset-level feature tables, scoring outputs, map-ready tables

Suggested derived variables include:

- line length in projected units
- buffer-based exposure counts or intersections
- raster summary values around each asset
- a simple exposure score or prioritization heuristic

## Data QA Checklist

Before using a dataset in analysis, confirm:

- it loads without errors
- the CRS is documented
- the geometry type matches the intended analysis
- there are no missing or empty geometries
- invalid geometries are understood or corrected
- the dataset aligns with the study boundary visually

## Notes for Tomorrow

For Notebook 1, start with the raw layers only. Do not move anything into `processed/` until the first discovery pass is complete and the notebook comments explain the data well enough for a portfolio reader.
